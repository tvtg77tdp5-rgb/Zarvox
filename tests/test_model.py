import unittest

from fleet_model.analysis import (
    PROJECTION_WEIGHTS,
    active_vessels,
    by_fleet,
    by_type,
    land_attack_salvo,
    summarize,
)
from fleet_model.simulation import simulate_availability
from fleet_model.vessels import (
    BLACK_SEA,
    FLEET_DATA,
    NORTHERN,
    Armament,
    ShipType,
    Vessel,
)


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


if __name__ == "__main__":
    unittest.main()
