from collections import defaultdict
from dataclasses import dataclass

from .vessels import ShipType, Vessel, ACTIVE_STATUSES

PROJECTION_WEIGHTS = {
    ShipType.CARRIER: 100.0,
    ShipType.CRUISER: 60.0,
    ShipType.DESTROYER: 30.0,
    ShipType.FRIGATE: 15.0,
    ShipType.CORVETTE: 5.0,
    ShipType.SSBN: 40.0,
    ShipType.SSGN: 25.0,
    ShipType.SSN: 10.0,
    ShipType.SSK: 3.0,
    ShipType.LANDING: 8.0,
    ShipType.AUXILIARY: 1.0,
}


@dataclass(frozen=True)
class FleetSummary:
    vessels: int
    active: int
    displacement_t: int
    strike_vls: int
    sam_vls: int
    slbm_tubes: int
    ashm_launchers: int
    cruise_via_torpedo: int
    projection: float

    @property
    def land_attack_salvo(self) -> int:
        return self.strike_vls + self.cruise_via_torpedo


def active_vessels(vessels):
    return [v for v in vessels if v.status in ACTIVE_STATUSES]


def summarize(vessels) -> FleetSummary:
    active = active_vessels(vessels)
    return FleetSummary(
        vessels=len(vessels),
        active=len(active),
        displacement_t=sum(v.displacement_t for v in active),
        strike_vls=sum(v.armament.strike_vls for v in active),
        sam_vls=sum(v.armament.sam_vls for v in active),
        slbm_tubes=sum(v.armament.slbm_tubes for v in active),
        ashm_launchers=sum(v.armament.ashm_launchers for v in active),
        cruise_via_torpedo=sum(v.armament.cruise_via_torpedo for v in active),
        projection=sum(PROJECTION_WEIGHTS[v.ship_type] * v.readiness for v in active),
    )


def by_fleet(vessels) -> dict:
    grouped = defaultdict(list)
    for v in vessels:
        grouped[v.fleet].append(v)
    return {fleet: summarize(group) for fleet, group in sorted(grouped.items())}


def land_attack_salvo(vessels) -> int:
    return summarize(vessels).land_attack_salvo


def by_type(vessels) -> dict:
    grouped = defaultdict(list)
    for v in active_vessels(vessels):
        grouped[v.ship_type].append(v)
    return {t: summarize(group) for t, group in sorted(grouped.items(), key=lambda kv: kv[0].value)}
