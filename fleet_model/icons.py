from .vessels import ShipType

_SVG_OPEN = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 32" width="64" height="32" fill="#1f3a5f" aria-hidden="true">'

SHIP_ICONS = {
    ShipType.CARRIER: _SVG_OPEN + '<path d="M4 20h56l-5 7H9z"/><rect x="10" y="15" width="38" height="5"/><rect x="44" y="8" width="9" height="12"/><rect x="47" y="5" width="2" height="3"/></svg>',
    ShipType.CRUISER: _SVG_OPEN + '<path d="M4 20h56l-5 7H9z"/><rect x="14" y="12" width="16" height="8"/><rect x="32" y="9" width="10" height="11"/><rect x="20" y="6" width="3" height="6"/><rect x="10" y="16" width="4" height="4"/></svg>',
    ShipType.DESTROYER: _SVG_OPEN + '<path d="M4 21h56l-5 6H9z"/><rect x="16" y="14" width="14" height="7"/><rect x="32" y="10" width="8" height="11"/><rect x="22" y="8" width="2" height="6"/><circle cx="12" cy="17" r="2.5"/></svg>',
    ShipType.FRIGATE: _SVG_OPEN + '<path d="M6 21h52l-5 6H11z"/><rect x="18" y="15" width="12" height="6"/><rect x="32" y="11" width="7" height="10"/><rect x="23" y="9" width="2" height="6"/><circle cx="14" cy="18" r="2"/></svg>',
    ShipType.CORVETTE: _SVG_OPEN + '<path d="M8 22h48l-4 5H12z"/><rect x="20" y="16" width="10" height="6"/><rect x="32" y="13" width="6" height="9"/><rect x="24" y="12" width="2" height="4"/></svg>',
    ShipType.SSBN: _SVG_OPEN + '<path d="M6 22c0-2 4-3 10-3h30c6 0 12 1 12 3s-6 3-12 3H16c-6 0-10-1-10-3z"/><rect x="18" y="14" width="22" height="5"/><rect x="40" y="12" width="6" height="7"/></svg>',
    ShipType.SSGN: _SVG_OPEN + '<path d="M6 22c0-2 4-3 10-3h30c6 0 12 1 12 3s-6 3-12 3H16c-6 0-10-1-10-3z"/><rect x="14" y="13" width="28" height="6"/><rect x="42" y="15" width="5" height="4"/></svg>',
    ShipType.SSN: _SVG_OPEN + '<path d="M6 22c0-2 4-3 10-3h30c6 0 12 1 12 3s-6 3-12 3H16c-6 0-10-1-10-3z"/><rect x="26" y="14" width="6" height="5"/></svg>',
    ShipType.SSK: _SVG_OPEN + '<path d="M8 22c0-2 4-3 9-3h26c6 0 11 1 11 3s-5 3-11 3H17c-5 0-9-1-9-3z"/><rect x="26" y="15" width="5" height="4"/></svg>',
    ShipType.LANDING: _SVG_OPEN + '<path d="M4 20h56l-6 7H10z"/><rect x="12" y="12" width="26" height="8"/><rect x="40" y="14" width="10" height="6"/><rect x="16" y="8" width="4" height="4"/></svg>',
    ShipType.AUXILIARY: _SVG_OPEN + '<path d="M10 23h44l-4 5H14z"/><rect x="24" y="17" width="10" height="6"/><rect x="28" y="13" width="2" height="4"/></svg>',
}

BANNER = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 40" width="320" height="40" aria-hidden="true">'
    '<rect width="320" height="40" rx="6" fill="#1f3a5f"/>'
    '<path d="M0 30 q20 -8 40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 v10 h-320 z" fill="#3d6ea5"/>'
    '<path d="M150 26 l60 0 l-6 8 l-48 0 z" fill="#f7f8fa"/>'
    '<rect x="168" y="18" width="18" height="8" fill="#f7f8fa"/>'
    '<rect x="188" y="14" width="6" height="12" fill="#f7f8fa"/>'
    '<circle cx="40" cy="12" r="5" fill="#f7f8fa" opacity="0.8"/>'
    '</svg>'
)
