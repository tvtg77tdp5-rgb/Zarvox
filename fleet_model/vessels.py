from dataclasses import dataclass
from enum import Enum


class ShipType(Enum):
    CARRIER = "carrier"
    CRUISER = "cruiser"
    DESTROYER = "destroyer"
    FRIGATE = "frigate"
    CORVETTE = "corvette"
    SSBN = "ssbn"
    SSGN = "ssgn"
    SSN = "ssn"
    SSK = "ssk"
    LANDING = "landing"
    AUXILIARY = "auxiliary"


ACTIVE_STATUSES = frozenset({"active", "building"})


@dataclass(frozen=True)
class Armament:
    strike_vls: int = 0
    sam_vls: int = 0
    slbm_tubes: int = 0
    ashm_launchers: int = 0
    torpedo_tubes: int = 0
    cruise_via_torpedo: int = 0
    gun_mm: int = 0


@dataclass(frozen=True)
class Vessel:
    name: str
    klass: str
    ship_type: ShipType
    fleet: str
    displacement_t: int
    armament: Armament
    status: str
    readiness: float

    @property
    def is_active(self) -> bool:
        return self.status in ACTIVE_STATUSES


def _v(name, klass, stype, fleet, disp, status, readiness, **arm):
    return Vessel(
        name=name,
        klass=klass,
        ship_type=stype,
        fleet=fleet,
        displacement_t=disp,
        armament=Armament(**arm),
        status=status,
        readiness=readiness,
    )


NORTHERN = "Northern"
PACIFIC = "Pacific"
BLACK_SEA = "Black Sea"
BALTIC = "Baltic"
CASPIAN = "Caspian"

FLEET_DATA = [
    _v("Admiral Kuznetsov", "Kuznetsov-class", ShipType.CARRIER, NORTHERN, 58500, "refit", 0.05,
       sam_vls=192, ashm_launchers=12, torpedo_tubes=0, gun_mm=30),
    _v("Pyotr Velikiy", "Kirov-class", ShipType.CRUISER, NORTHERN, 28000, "active", 0.8,
       ashm_launchers=20, sam_vls=96, torpedo_tubes=10, gun_mm=130),
    _v("Admiral Nakhimov", "Kirov-class", ShipType.CRUISER, NORTHERN, 28000, "refit", 0.05,
       strike_vls=80, sam_vls=96, torpedo_tubes=10, gun_mm=130),
    _v("Marshal Ustinov", "Slava-class", ShipType.CRUISER, NORTHERN, 11500, "active", 0.8,
       ashm_launchers=16, sam_vls=64, torpedo_tubes=10, gun_mm=130),
    _v("Admiral Gorshkov", "Admiral Gorshkov-class", ShipType.FRIGATE, NORTHERN, 5400, "active", 0.85,
       strike_vls=16, sam_vls=32, torpedo_tubes=4, gun_mm=130),
    _v("Admiral Kasatonov", "Admiral Gorshkov-class", ShipType.FRIGATE, NORTHERN, 5400, "active", 0.85,
       strike_vls=16, sam_vls=32, torpedo_tubes=4, gun_mm=130),
    _v("Admiral Golovko", "Admiral Gorshkov-class", ShipType.FRIGATE, NORTHERN, 5400, "active", 0.6,
       strike_vls=16, sam_vls=32, torpedo_tubes=4, gun_mm=130),
    _v("Vice-Admiral Kulakov", "Udaloy-class", ShipType.DESTROYER, NORTHERN, 7500, "active", 0.7,
       ashm_launchers=8, sam_vls=64, torpedo_tubes=8, gun_mm=100),
    _v("Yuriy Dolgorukiy", "Borei-class", ShipType.SSBN, NORTHERN, 24000, "active", 0.85,
       slbm_tubes=16, torpedo_tubes=8),
    _v("Knyaz Vladimir", "Borei-class", ShipType.SSBN, NORTHERN, 24000, "active", 0.85,
       slbm_tubes=16, torpedo_tubes=8),
    _v("Knyaz Oleg", "Borei-class", ShipType.SSBN, NORTHERN, 24000, "active", 0.85,
       slbm_tubes=16, torpedo_tubes=8),
    _v("Imperator Aleksandr III", "Borei-class", ShipType.SSBN, NORTHERN, 24000, "active", 0.85,
       slbm_tubes=16, torpedo_tubes=8),
    _v("Knyaz Pozharsky", "Borei-class", ShipType.SSBN, NORTHERN, 24000, "active", 0.7,
       slbm_tubes=16, torpedo_tubes=8),
    _v("Ekaterinburg", "Delta IV-class", ShipType.SSBN, NORTHERN, 18200, "active", 0.75,
       slbm_tubes=16, torpedo_tubes=4),
    _v("Tula", "Delta IV-class", ShipType.SSBN, NORTHERN, 18200, "active", 0.75,
       slbm_tubes=16, torpedo_tubes=4),
    _v("Bryansk", "Delta IV-class", ShipType.SSBN, NORTHERN, 18200, "active", 0.7,
       slbm_tubes=16, torpedo_tubes=4),
    _v("Karelia", "Delta IV-class", ShipType.SSBN, NORTHERN, 18200, "refit", 0.3,
       slbm_tubes=16, torpedo_tubes=4),
    _v("Novomoskovsk", "Delta IV-class", ShipType.SSBN, NORTHERN, 18200, "active", 0.75,
       slbm_tubes=16, torpedo_tubes=4),
    _v("Verkhoturye", "Delta IV-class", ShipType.SSBN, NORTHERN, 18200, "active", 0.7,
       slbm_tubes=16, torpedo_tubes=4),
    _v("Omsk", "Oscar II-class", ShipType.SSGN, NORTHERN, 24000, "active", 0.6,
       ashm_launchers=24, torpedo_tubes=8),
    _v("Orel", "Oscar II-class", ShipType.SSGN, NORTHERN, 24000, "refit", 0.1,
       ashm_launchers=24, torpedo_tubes=8),
    _v("Severodvinsk", "Yasen-class", ShipType.SSGN, NORTHERN, 13800, "active", 0.75,
       strike_vls=32, torpedo_tubes=10),
    _v("Kazan", "Yasen-M-class", ShipType.SSGN, NORTHERN, 13800, "active", 0.8,
       strike_vls=32, torpedo_tubes=10),
    _v("Vepr", "Akula-class", ShipType.SSN, NORTHERN, 12770, "reserve", 0.2,
       torpedo_tubes=8, cruise_via_torpedo=4),
    _v("Pyotr Morgunov", "Ivan Gren-class", ShipType.LANDING, NORTHERN, 6500, "active", 0.7),

    _v("Varyag", "Slava-class", ShipType.CRUISER, PACIFIC, 11500, "active", 0.8,
       ashm_launchers=16, sam_vls=64, torpedo_tubes=10, gun_mm=130),
    _v("Admiral Tributs", "Udaloy-class", ShipType.DESTROYER, PACIFIC, 7500, "active", 0.7,
       ashm_launchers=8, sam_vls=64, torpedo_tubes=8, gun_mm=100),
    _v("Admiral Panteleyev", "Udaloy-class", ShipType.DESTROYER, PACIFIC, 7500, "active", 0.65,
       ashm_launchers=8, sam_vls=64, torpedo_tubes=8, gun_mm=100),
    _v("Admiral Levchenko", "Udaloy-class", ShipType.DESTROYER, PACIFIC, 7500, "active", 0.5,
       ashm_launchers=8, sam_vls=64, torpedo_tubes=8, gun_mm=100),
    _v("Admiral Vinogradov", "Udaloy-class", ShipType.DESTROYER, PACIFIC, 7500, "refit", 0.3,
       ashm_launchers=8, sam_vls=64, torpedo_tubes=8, gun_mm=100),
    _v("Steregushchiy", "Steregushchiy-class", ShipType.CORVETTE, PACIFIC, 2500, "active", 0.8,
       ashm_launchers=8, sam_vls=12, torpedo_tubes=4, gun_mm=100),
    _v("Soobrazitelny", "Steregushchiy-class", ShipType.CORVETTE, PACIFIC, 2500, "active", 0.8,
       ashm_launchers=8, sam_vls=12, torpedo_tubes=4, gun_mm=100),
    _v("Boikiy", "Steregushchiy-class", ShipType.CORVETTE, PACIFIC, 2500, "active", 0.8,
       ashm_launchers=8, sam_vls=12, torpedo_tubes=4, gun_mm=100),
    _v("Sovershenny", "Steregushchiy-class", ShipType.CORVETTE, PACIFIC, 2500, "active", 0.75,
       ashm_launchers=8, sam_vls=12, torpedo_tubes=4, gun_mm=100),
    _v("Gremyashchiy", "Gremyashchiy-class", ShipType.CORVETTE, PACIFIC, 2400, "active", 0.8,
       strike_vls=8, sam_vls=16, torpedo_tubes=4, gun_mm=100),
    _v("Provorny", "Gremyashchiy-class", ShipType.CORVETTE, PACIFIC, 2400, "active", 0.7,
       strike_vls=8, sam_vls=16, torpedo_tubes=4, gun_mm=100),
    _v("Karakurt-1", "Karakurt-class", ShipType.CORVETTE, PACIFIC, 800, "active", 0.85,
       strike_vls=8, gun_mm=76),
    _v("Karakurt-2", "Karakurt-class", ShipType.CORVETTE, PACIFIC, 800, "active", 0.85,
       strike_vls=8, gun_mm=76),
    _v("Karakurt-3", "Karakurt-class", ShipType.CORVETTE, PACIFIC, 800, "active", 0.8,
       strike_vls=8, gun_mm=76),
    _v("Aleksandr Nevskiy", "Borei-class", ShipType.SSBN, PACIFIC, 24000, "active", 0.85,
       slbm_tubes=16, torpedo_tubes=8),
    _v("Vladimir Monomakh", "Borei-class", ShipType.SSBN, PACIFIC, 24000, "active", 0.85,
       slbm_tubes=16, torpedo_tubes=8),
    _v("Ryazan", "Delta III-class", ShipType.SSBN, PACIFIC, 13500, "active", 0.6,
       slbm_tubes=16, torpedo_tubes=4),
    _v("Irkutsk", "Oscar II-class", ShipType.SSGN, PACIFIC, 24000, "refit", 0.1,
       strike_vls=72, torpedo_tubes=8),
    _v("Novosibirsk", "Yasen-M-class", ShipType.SSGN, PACIFIC, 13800, "active", 0.8,
       strike_vls=32, torpedo_tubes=10),
    _v("Krasnoyarsk", "Yasen-M-class", ShipType.SSGN, PACIFIC, 13800, "active", 0.75,
       strike_vls=32, torpedo_tubes=10),
    _v("K-571 Krasnoyarsk SSN", "Akula-class", ShipType.SSN, PACIFIC, 12770, "active", 0.6,
       torpedo_tubes=8, cruise_via_torpedo=4),
    _v("Kilo-1", "Improved Kilo-class", ShipType.SSK, PACIFIC, 3950, "active", 0.75,
       torpedo_tubes=6, cruise_via_torpedo=4),
    _v("Kilo-2", "Improved Kilo-class", ShipType.SSK, PACIFIC, 3950, "active", 0.75,
       torpedo_tubes=6, cruise_via_torpedo=4),
    _v("Kilo-3", "Kilo-class", ShipType.SSK, PACIFIC, 3100, "active", 0.6,
       torpedo_tubes=6, cruise_via_torpedo=4),
    _v("Kilo-4", "Kilo-class", ShipType.SSK, PACIFIC, 3100, "active", 0.6,
       torpedo_tubes=6, cruise_via_torpedo=4),

    _v("Moskva", "Slava-class", ShipType.CRUISER, BLACK_SEA, 11500, "sunk", 0.0,
       ashm_launchers=16, sam_vls=64, torpedo_tubes=10, gun_mm=130),
    _v("Admiral Grigorovich", "Admiral Grigorovich-class", ShipType.FRIGATE, BLACK_SEA, 4000, "active", 0.8,
       strike_vls=8, sam_vls=24, torpedo_tubes=4, gun_mm=76),
    _v("Admiral Essen", "Admiral Grigorovich-class", ShipType.FRIGATE, BLACK_SEA, 4000, "active", 0.8,
       strike_vls=8, sam_vls=24, torpedo_tubes=4, gun_mm=76),
    _v("Admiral Makarov", "Admiral Grigorovich-class", ShipType.FRIGATE, BLACK_SEA, 4000, "active", 0.8,
       strike_vls=8, sam_vls=24, torpedo_tubes=4, gun_mm=76),
    _v("Buyan-M-1", "Buyan-M-class", ShipType.CORVETTE, BLACK_SEA, 950, "active", 0.85,
       strike_vls=8, gun_mm=100),
    _v("Buyan-M-2", "Buyan-M-class", ShipType.CORVETTE, BLACK_SEA, 950, "active", 0.85,
       strike_vls=8, gun_mm=100),
    _v("Buyan-M-3", "Buyan-M-class", ShipType.CORVETTE, BLACK_SEA, 950, "active", 0.8,
       strike_vls=8, gun_mm=100),
    _v("Karakurt-4", "Karakurt-class", ShipType.CORVETTE, BLACK_SEA, 800, "active", 0.85,
       strike_vls=8, gun_mm=76),
    _v("Karakurt-5", "Karakurt-class", ShipType.CORVETTE, BLACK_SEA, 800, "active", 0.85,
       strike_vls=8, gun_mm=76),
    _v("Karakurt-6", "Karakurt-class", ShipType.CORVETTE, BLACK_SEA, 800, "active", 0.8,
       strike_vls=8, gun_mm=76),
    _v("Novorossiysk", "Improved Kilo-class", ShipType.SSK, BLACK_SEA, 3950, "active", 0.75,
       torpedo_tubes=6, cruise_via_torpedo=4),
    _v("Rostov-on-Don", "Improved Kilo-class", ShipType.SSK, BLACK_SEA, 3950, "sunk", 0.0,
       torpedo_tubes=6, cruise_via_torpedo=4),
    _v("Stary Oskol", "Improved Kilo-class", ShipType.SSK, BLACK_SEA, 3950, "active", 0.75,
       torpedo_tubes=6, cruise_via_torpedo=4),
    _v("Kolpino", "Improved Kilo-class", ShipType.SSK, BLACK_SEA, 3950, "active", 0.7,
       torpedo_tubes=6, cruise_via_torpedo=4),
    _v("Velikiy Novgorod", "Improved Kilo-class", ShipType.SSK, BLACK_SEA, 3950, "active", 0.7,
       torpedo_tubes=6, cruise_via_torpedo=4),
    _v("Alrosa", "Kilo-class", ShipType.SSK, BLACK_SEA, 3100, "refit", 0.2,
       torpedo_tubes=6, cruise_via_torpedo=4),
    _v("Ropucha-1", "Ropucha-class", ShipType.LANDING, BLACK_SEA, 4080, "active", 0.6),
    _v("Ropucha-2", "Ropucha-class", ShipType.LANDING, BLACK_SEA, 4080, "active", 0.6),
    _v("Ropucha-3", "Ropucha-class", ShipType.LANDING, BLACK_SEA, 4080, "damaged", 0.2),
    _v("Ivan Gren", "Ivan Gren-class", ShipType.LANDING, BLACK_SEA, 6500, "active", 0.7),

    _v("Zeleny Dol", "Buyan-M-class", ShipType.CORVETTE, BALTIC, 950, "active", 0.85,
       strike_vls=8, gun_mm=100),
    _v("Serpukhov", "Buyan-M-class", ShipType.CORVETTE, BALTIC, 950, "active", 0.85,
       strike_vls=8, gun_mm=100),
    _v("Buyan-M-4", "Buyan-M-class", ShipType.CORVETTE, BALTIC, 950, "active", 0.8,
       strike_vls=8, gun_mm=100),
    _v("Mytishchi", "Karakurt-class", ShipType.CORVETTE, BALTIC, 800, "active", 0.85,
       strike_vls=8, gun_mm=76),
    _v("Sovetsk", "Karakurt-class", ShipType.CORVETTE, BALTIC, 800, "active", 0.85,
       strike_vls=8, gun_mm=76),
    _v("Odintsovo", "Karakurt-class", ShipType.CORVETTE, BALTIC, 800, "active", 0.8,
       strike_vls=8, gun_mm=76),
    _v("Steregushchiy-5", "Steregushchiy-class", ShipType.CORVETTE, BALTIC, 2500, "active", 0.8,
       ashm_launchers=8, sam_vls=12, torpedo_tubes=4, gun_mm=100),
    _v("Dmitrov", "Kilo-class", ShipType.SSK, BALTIC, 3100, "active", 0.6,
       torpedo_tubes=6, cruise_via_torpedo=4),
    _v("Kilo-5", "Kilo-class", ShipType.SSK, BALTIC, 3100, "active", 0.55,
       torpedo_tubes=6, cruise_via_torpedo=4),
    _v("Ropucha-4", "Ropucha-class", ShipType.LANDING, BALTIC, 4080, "active", 0.6),
    _v("Ropucha-5", "Ropucha-class", ShipType.LANDING, BALTIC, 4080, "active", 0.6),

    _v("Velikiy Ustyug", "Buyan-M-class", ShipType.CORVETTE, CASPIAN, 950, "active", 0.85,
       strike_vls=8, gun_mm=100),
    _v("Grad Astrakhan", "Buyan-M-class", ShipType.CORVETTE, CASPIAN, 950, "active", 0.85,
       strike_vls=8, gun_mm=100),
    _v("Astrakhan", "Buyan-class", ShipType.AUXILIARY, CASPIAN, 500, "active", 0.9,
       gun_mm=100),
]
