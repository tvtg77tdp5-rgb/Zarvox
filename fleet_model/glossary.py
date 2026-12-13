from .vessels import ShipType

TERMS = {
    "displacement": "How heavy a ship is, in tonnes of water it pushes aside. Bigger displacement generally means a bigger, more capable ship.",
    "vls": "Vertical Launch System: cells set into the deck that missiles launch from straight upward. 'Strike VLS' cells hold cruise missiles (e.g. Kalibr) that can hit land or sea targets; 'SAM VLS' cells hold air-defence missiles.",
    "land-attack salvo": "The estimated number of cruise missiles the fleet could fire at land targets in a first wave.",
    "slbm": "Submarine-Launched Ballistic Missile: a nuclear-armed missile fired from a submarine. These are the backbone of strategic deterrence, not used in conventional strikes.",
    "ssbn": "Ballistic-missile submarine (nuclear-powered). Carries SLBMs; exists to deter nuclear attack.",
    "ssgn": "Cruise-missile submarine (nuclear-powered). Built to attack aircraft carriers and land targets with many cruise missiles.",
    "ssn": "Nuclear-powered attack submarine. Hunts other submarines and surface ships; does not carry ballistic missiles.",
    "ssk": "Diesel-electric submarine (the 'K' comes from the Russian 'Kilo' class name). Quiet and cheap; used for coastal defence and Kalibr cruise-missile strikes.",
    "anti-ship missile": "A missile designed to sink other ships.",
    "sam": "Surface-to-Air Missile: air defence, for shooting down aircraft and incoming missiles.",
    "cruise missile": "A guided missile that flies like a small aircraft at low altitude; can travel hundreds of kilometres and is hard to intercept.",
    "torpedo": "A self-propelled underwater weapon. Some submarines can also launch cruise missiles through their torpedo tubes.",
    "readiness": "The estimated probability that a ship is actually deployable right now, accounting for repairs, maintenance and crew availability.",
    "power projection": "A rough score of how much military weight a fleet can bring to bear away from home. Each ship type has a weight (carriers most, small boats least), scaled by readiness.",
    "status": "active / building / refit / reserve / damaged / sunk. Only 'active' and 'building' hulls count toward the capability totals.",
}

SHIP_TYPE_INFO = {
    ShipType.CARRIER: ("Aircraft carrier", "A floating airbase. Russia has one, Admiral Kuznetsov, currently in long-term refit."),
    ShipType.CRUISER: ("Cruiser", "A large surface warship. Russia's cruisers (Kirov and Slava classes) carry heavy anti-ship missile armament."),
    ShipType.DESTROYER: ("Destroyer", "An ocean-going escort ship; Russia's are mostly Udaloy-class anti-submarine destroyers."),
    ShipType.FRIGATE: ("Frigate", "A medium escort warship. Modern Admiral Gorshkov-class frigates carry 16 cruise-missile cells."),
    ShipType.CORVETTE: ("Corvette", "A small warship for coastal waters. Many recent Russian corvettes are small missile boats with 8 Kalibr cruise missiles each."),
    ShipType.SSBN: ("Ballistic-missile submarine", "Nuclear submarine carrying SLBMs (Borei and Delta classes) — the strategic nuclear deterrent."),
    ShipType.SSGN: ("Cruise-missile submarine", "Nuclear submarine built to attack carrier groups and land targets (Oscar II and Yasen classes)."),
    ShipType.SSN: ("Attack submarine", "Nuclear submarine that hunts other submarines and ships (Akula class)."),
    ShipType.SSK: ("Diesel submarine", "Quiet diesel-electric submarine (Kilo class) for coastal defence and Kalibr strikes."),
    ShipType.LANDING: ("Landing ship", "Amphibious ship that carries troops, vehicles and landing craft to a beach."),
    ShipType.AUXILIARY: ("Auxiliary / patrol craft", "Small support and patrol vessels, e.g. in the Caspian Flotilla."),
}

FLEET_INFO = {
    "Northern": "Main base Severomorsk (near Murmansk). Home of the nuclear submarine force and the only aircraft carrier; the strongest fleet.",
    "Pacific": "Main base Vladivostok. Covers the Asia-Pacific; second-largest fleet.",
    "Black Sea": "Main base Sevastopol (Crimea). Small but missile-heavy: frigates, corvettes and diesel submarines.",
    "Baltic": "Main base Baltiysk (near Kaliningrad). Mostly small missile corvettes and older diesel submarines.",
    "Caspian": "Caspian Flotilla. Small missile ships able to strike targets around the Caspian Sea.",
}


def lookup(term):
    key = term.strip().lower()
    if key in TERMS:
        return f"{key}: {TERMS[key]}"
    for ship_type, (label, description) in SHIP_TYPE_INFO.items():
        if key in (ship_type.value, label.lower()):
            return f"{label}: {description}"
    for fleet, description in FLEET_INFO.items():
        if key == fleet.lower():
            return f"{fleet} Fleet: {description}"
    return None
