import json
import threading
import unittest
import urllib.error
import urllib.request

from fleet_model.analysis import (
    PROJECTION_WEIGHTS,
    active_vessels,
    by_fleet,
    by_type,
    land_attack_salvo,
    summarize,
)
from fleet_model.simulation import simulate_availability
from fleet_model.glossary import FLEET_INFO, SHIP_TYPE_INFO, TERMS, lookup
from fleet_model.icons import SHIP_ICONS
from fleet_model.vessels import (
    BLACK_SEA,
    FLEET_DATA,
    NORTHERN,
    Armament,
    ShipType,
    Vessel,
)
from fleet_model.web import make_server, render_static_html


def make_vessel(name, status="active", readiness=1.0, **arm):
    return Vessel(
        name=name,
        klass="Test-class",
        ship_type=ShipType.CORVETTE,
        fleet="Test",
        displacement_t=1000,
        armament=Armament(**arm),
        status=status,
        readiness=readiness,
    )


class TestAnalysis(unittest.TestCase):
    def test_all_fleets_represented(self):
        fleets = by_fleet(FLEET_DATA)
        for expected in ("Northern", "Pacific", "Black Sea", "Baltic", "Caspian"):
            self.assertIn(expected, fleets)

    def test_summary_counts_and_sums(self):
        s = summarize(FLEET_DATA)
        active = active_vessels(FLEET_DATA)
        self.assertEqual(s.vessels, len(FLEET_DATA))
        self.assertEqual(s.active, len(active))
        self.assertEqual(s.displacement_t, sum(v.displacement_t for v in active))
        self.assertEqual(s.strike_vls, sum(v.armament.strike_vls for v in active))
        self.assertEqual(s.slbm_tubes, sum(v.armament.slbm_tubes for v in active))

    def test_inactive_vessels_excluded(self):
        vessels = [
            make_vessel("a", status="active", readiness=1.0, strike_vls=8),
            make_vessel("b", status="sunk", readiness=0.0, strike_vls=8),
            make_vessel("c", status="refit", readiness=0.0, strike_vls=8),
        ]
        s = summarize(vessels)
        self.assertEqual(s.active, 1)
        self.assertEqual(s.strike_vls, 8)
        self.assertEqual(s.displacement_t, 1000)

    def test_land_attack_salvo_adds_torpedo_cruise(self):
        vessels = [
            make_vessel("a", strike_vls=8),
            make_vessel("b", cruise_via_torpedo=4),
        ]
        self.assertEqual(land_attack_salvo(vessels), 12)

    def test_projection_uses_readiness_weight(self):
        vessels = [make_vessel("a", readiness=0.5)]
        s = summarize(vessels)
        self.assertAlmostEqual(s.projection, PROJECTION_WEIGHTS[ShipType.CORVETTE] * 0.5)

    def test_by_fleet_partitions_all_vessels(self):
        total_active = sum(s.active for s in by_fleet(FLEET_DATA).values())
        self.assertEqual(total_active, summarize(FLEET_DATA).active)

    def test_by_type_covers_all_active(self):
        total_active = sum(s.active for s in by_type(FLEET_DATA).values())
        self.assertEqual(total_active, summarize(FLEET_DATA).active)

    def test_black_sea_has_sunk_moskva_but_excluded(self):
        moskva = next(v for v in FLEET_DATA if v.name == "Moskva")
        self.assertEqual(moskva.status, "sunk")
        self.assertNotIn(moskva, active_vessels(FLEET_DATA))
        self.assertNotIn(NORTHERN, by_fleet(FLEET_DATA)[BLACK_SEA].vessels * ["x"])


class TestSimulation(unittest.TestCase):
    def test_deterministic_with_seed(self):
        r1 = simulate_availability(FLEET_DATA, trials=500, seed=42)
        r2 = simulate_availability(FLEET_DATA, trials=500, seed=42)
        self.assertEqual(r1, r2)

    def test_certain_vessel_always_available(self):
        vessels = [make_vessel("always", readiness=1.0)]
        result = simulate_availability(vessels, trials=200, seed=1)
        self.assertEqual(result.min_available, 1)
        self.assertEqual(result.max_available, 1)
        self.assertAlmostEqual(result.mean, 1.0)

    def test_unavailable_vessel_never_available(self):
        vessels = [make_vessel("never", status="sunk", readiness=1.0)]
        result = simulate_availability(vessels, trials=200, seed=1)
        self.assertEqual(result.max_available, 0)

    def test_bounds(self):
        result = simulate_availability(FLEET_DATA, trials=500, seed=7)
        active_count = len(active_vessels(FLEET_DATA))
        self.assertGreaterEqual(result.min_available, 0)
        self.assertLessEqual(result.max_available, active_count)
        self.assertLessEqual(result.p05, result.p50)
        self.assertLessEqual(result.p50, result.p95)

    def test_invalid_trials(self):
        with self.assertRaises(ValueError):
            simulate_availability(FLEET_DATA, trials=0)


class TestWeb(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = make_server("127.0.0.1", 0)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = f"http://127.0.0.1:{cls.server.server_address[1]}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=5)

    def get(self, path):
        with urllib.request.urlopen(self.base + path, timeout=10) as resp:
            return resp.status, resp.read()

    def get_json(self, path):
        status, body = self.get(path)
        return status, json.loads(body)

    def test_index_page(self):
        status, body = self.get("/")
        self.assertEqual(status, 200)
        self.assertIn(b"Russian Fleet Capability Model", body)

    def test_api_summary(self):
        status, data = self.get_json("/api/summary")
        self.assertEqual(status, 200)
        self.assertEqual(data["active"], summarize(FLEET_DATA).active)
        self.assertGreater(data["land_attack_salvo"], 0)

    def test_api_fleets_and_types(self):
        _, fleets = self.get_json("/api/fleets")
        _, types = self.get_json("/api/types")
        self.assertEqual(len(fleets), 5)
        self.assertTrue(any(t["name"] == "ssbn" for t in types))

    def test_api_vessels(self):
        status, data = self.get_json("/api/vessels")
        self.assertEqual(status, 200)
        self.assertEqual(len(data), len(FLEET_DATA))
        for row in data:
            self.assertTrue(row["name"])
            self.assertIn("<svg", row["icon"])
        names = [r["name"] for r in data]
        self.assertIn("Pyotr Velikiy", names)
        self.assertIn("Moskva", names)

    def test_api_info(self):
        status, data = self.get_json("/api/info")
        self.assertEqual(status, 200)
        self.assertIn("terms", data)
        self.assertEqual(len(data["ship_types"]), len(list(ShipType)))
        self.assertTrue(all("<svg" in t["icon"] for t in data["ship_types"]))

    def test_api_simulate(self):
        status, data = self.get_json("/api/simulate?trials=200&seed=42")
        self.assertEqual(status, 200)
        self.assertEqual(data["trials"], 200)
        self.assertGreater(data["mean"], 0)

    def test_api_simulate_bad_params(self):
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            self.get("/api/simulate?trials=abc")
        self.assertEqual(ctx.exception.code, 400)

    def test_404(self):
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            self.get("/nope")
        self.assertEqual(ctx.exception.code, 404)


class TestGlossary(unittest.TestCase):
    def test_every_ship_type_documented(self):
        for t in ShipType:
            self.assertIn(t, SHIP_TYPE_INFO)
            self.assertIn(t, SHIP_ICONS)
            self.assertIn("<svg", SHIP_ICONS[t])

    def test_every_fleet_documented(self):
        fleets_in_data = {v.fleet for v in FLEET_DATA}
        for fleet in fleets_in_data:
            self.assertIn(fleet, FLEET_INFO)

    def test_glossary_non_empty(self):
        self.assertGreaterEqual(len(TERMS), 10)

    def test_lookup(self):
        self.assertIn("Vertical Launch System", lookup("VLS"))
        self.assertIn("Ballistic-missile", lookup("ssbn"))
        self.assertIn("Severomorsk", lookup("Northern"))
        self.assertIsNone(lookup("not-a-term"))


class TestStaticReport(unittest.TestCase):
    def test_render_embeds_data(self):
        html = render_static_html()
        self.assertIn("window.__DATA__", html)
        self.assertIn(f'"active": {summarize(FLEET_DATA).active}', html)
        self.assertIn("window.__STATIC_SIM__", html)
        self.assertIn("/api/info", html)
        self.assertIn("Pyotr Velikiy", html)
        self.assertIn("<svg", html)
        self.assertNotIn("BANNER_PLACEHOLDER", html)


if __name__ == "__main__":
    unittest.main()
