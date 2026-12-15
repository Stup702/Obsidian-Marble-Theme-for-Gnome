#!/usr/bin/env python3
"""
Generate sleek, subdued Obsidian-Gold scalable SVG folder icons
that replace Yaru's drab grey-olive folders while inheriting all other icons.
"""

import os

ICON_ROOT = "/home/stup/Themes for gnome/Obsidian-Gold-Icons"
PLACES_DIR = os.path.join(ICON_ROOT, "scalable", "places")

INDEX_THEME = """[Icon Theme]
Name=Obsidian-Gold-Icons
Comment=Subdued matte obsidian folders with delicate brushed-gold trim
Inherits=Yaru-dark,Yaru,Adwaita,hicolor
Example=folder

Directories=scalable/places

[scalable/places]
Context=Places
Size=64
MinSize=16
MaxSize=512
Type=Scalable
"""

# Subtle gold-etched vector emblems (centered around 32, 39 in a 64x64 viewBox)
EMBLEMS = {
    "folder": "",
    "folder-documents": """
    <g fill="none" stroke="url(#goldEmblem)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" opacity="0.88">
      <path d="M25.5 30.5 H35 L38.5 34 V47.5 H25.5 Z"/>
      <path d="M35 30.5 V34 H38.5"/>
      <line x1="28.5" y1="38" x2="35.5" y2="38"/>
      <line x1="28.5" y1="41.5" x2="35.5" y2="41.5"/>
      <line x1="28.5" y1="45" x2="33" y2="45"/>
    </g>""",
    "folder-download": """
    <g fill="none" stroke="url(#goldEmblem)" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" opacity="0.9">
      <line x1="32" y1="30.5" x2="32" y2="42.5"/>
      <polyline points="27.2,38.2 32,43 36.8,38.2"/>
      <line x1="25.5" y1="46.5" x2="38.5" y2="46.5"/>
    </g>""",
    "folder-music": """
    <g fill="none" stroke="url(#goldEmblem)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" opacity="0.9">
      <path d="M29.5 44 V33.5 L38.5 31.5 V42"/>
      <circle cx="27.5" cy="44.2" r="2.2" fill="url(#goldEmblem)" stroke="none"/>
      <circle cx="36.5" cy="42.2" r="2.2" fill="url(#goldEmblem)" stroke="none"/>
    </g>""",
    "folder-pictures": """
    <g fill="none" stroke="url(#goldEmblem)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" opacity="0.88">
      <rect x="24" y="32" width="16" height="13.5" rx="1.8"/>
      <circle cx="28.5" cy="36.2" r="1.3" fill="url(#goldEmblem)" stroke="none"/>
      <polyline points="25.2,44.2 30.2,39.2 33.4,42.2 35.8,39.8 39,43.8"/>
    </g>""",
    "folder-videos": """
    <g fill="none" stroke="url(#goldEmblem)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" opacity="0.88">
      <rect x="24" y="32.2" width="16" height="13" rx="2"/>
      <polygon points="30.2,36 30.2,41.6 35.4,38.8" fill="url(#goldEmblem)" stroke="none"/>
    </g>""",
    "folder-publicshare": """
    <g fill="none" stroke="url(#goldEmblem)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" opacity="0.88">
      <circle cx="27.5" cy="39" r="2.1"/>
      <circle cx="36.8" cy="34.2" r="2.1"/>
      <circle cx="36.8" cy="43.8" r="2.1"/>
      <line x1="29.4" y1="38" x2="34.9" y2="35.2"/>
      <line x1="29.4" y1="40" x2="34.9" y2="42.8"/>
    </g>""",
    "folder-templates": """
    <g fill="none" stroke="url(#goldEmblem)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" opacity="0.88">
      <path d="M25.5 31.5 H38.5 V46.5 H25.5 Z"/>
      <line x1="25.5" y1="36" x2="38.5" y2="36"/>
      <line x1="30.5" y1="36" x2="30.5" y2="46.5"/>
    </g>""",
    "user-home": """
    <g fill="none" stroke="url(#goldEmblem)" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round" opacity="0.9">
      <polyline points="24.2,38.5 32,31.5 39.8,38.5"/>
      <path d="M26.5 37 V46 H37.5 V37"/>
      <path d="M30.4 46 V41.2 H33.6 V46"/>
    </g>""",
    "user-desktop": """
    <g fill="none" stroke="url(#goldEmblem)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" opacity="0.9">
      <rect x="24" y="32" width="16" height="11.2" rx="1.6"/>
      <line x1="32" y1="43.2" x2="32" y2="46.2"/>
      <line x1="28.2" y1="46.2" x2="35.8" y2="46.2"/>
    </g>""",
    "folder-remote": """
    <g fill="none" stroke="url(#goldEmblem)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" opacity="0.88">
      <path d="M26.5 43.2 H37.2 A3.3 3.3 0 0 0 37.5 36.7 A4.6 4.6 0 0 0 28.8 35.3 A3.6 3.6 0 0 0 26.5 43.2 Z"/>
    </g>""",
    "folder-recent": """
    <g fill="none" stroke="url(#goldEmblem)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" opacity="0.88">
      <circle cx="32" cy="39" r="6.8"/>
      <polyline points="32,35.2 32,39 34.8,40.8"/>
    </g>""",
    "folder-saved-search": """
    <g fill="none" stroke="url(#goldEmblem)" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round" opacity="0.88">
      <circle cx="30.8" cy="37.8" r="5"/>
      <line x1="34.5" y1="41.5" x2="38.5" y2="45.5"/>
    </g>""",
}

SVG_TEMPLATE = """<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">
  <defs>
    <!-- Soft drop shadow -->
    <filter id="shadow" x="-10%" y="-10%" width="120%" height="125%">
      <feDropShadow dx="0" dy="2" stdDeviation="2.2" flood-color="#000000" flood-opacity="0.55"/>
    </filter>
    <!-- Deep obsidian back plate -->
    <linearGradient id="backPlate" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#22252f"/>
      <stop offset="100%" stop-color="#13151b"/>
    </linearGradient>
    <!-- Clean matte slate-obsidian front body (zero muddy brown) -->
    <linearGradient id="frontBody" x1="0" y1="0" x2="0.18" y2="1">
      <stop offset="0%" stop-color="#2b2f3b"/>
      <stop offset="48%" stop-color="#1e212a"/>
      <stop offset="100%" stop-color="#15171e"/>
    </linearGradient>
    <!-- Delicate brushed champagne-gold top seam -->
    <linearGradient id="goldTrim" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#8b6b2d" stop-opacity="0.75"/>
      <stop offset="28%" stop-color="#e8c878" stop-opacity="0.98"/>
      <stop offset="55%" stop-color="#f7e2a4" stop-opacity="1.0"/>
      <stop offset="82%" stop-color="#c99f49" stop-opacity="0.90"/>
      <stop offset="100%" stop-color="#7c5e24" stop-opacity="0.65"/>
    </linearGradient>
    <!-- Subtle diagonal gold marble vein whisper inside folder -->
    <linearGradient id="veinWhisper" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#d4af59" stop-opacity="0.0"/>
      <stop offset="45%" stop-color="#e8c97a" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#b48a38" stop-opacity="0.0"/>
    </linearGradient>
    <!-- Gold emblem gradient -->
    <linearGradient id="goldEmblem" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#f2d68d"/>
      <stop offset="55%" stop-color="#cfa650"/>
      <stop offset="100%" stop-color="#9e7830"/>
    </linearGradient>
  </defs>

  <g filter="url(#shadow)">
    <!-- Back folder shell with clean architectural tab -->
    <path d="M9 14.5 C9 12.6 10.6 11 12.5 11 H24.2 C25.4 11 26.5 11.6 27.2 12.6 L29.6 15.8 C30.1 16.5 30.9 16.9 31.8 16.9 H51.5 C53.4 16.9 55 18.5 55 20.4 V49.5 C55 51.4 53.4 53 51.5 53 H12.5 C10.6 53 9 51.4 9 49.5 Z"
          fill="url(#backPlate)" stroke="#333846" stroke-width="0.75"/>

    <!-- Subtle gold lip tucked along the top tab edge -->
    <path d="M12.5 11.4 H24.1 C25.2 11.4 26.2 11.9 26.8 12.8 L29.2 16.0 C29.8 16.8 30.7 17.3 31.8 17.3 H51.5"
          fill="none" stroke="url(#goldTrim)" stroke-width="1.25" stroke-linecap="round"/>

    <!-- Front obsidian folder body -->
    <rect x="7" y="21.5" width="50" height="33" rx="4.2" ry="4.2"
          fill="url(#frontBody)" stroke="#2e3340" stroke-width="0.8"/>

    <!-- Crisp brushed-gold hairline across the upper rim of the front flap -->
    <line x1="10.5" y1="22.1" x2="53.5" y2="22.1"
          stroke="url(#goldTrim)" stroke-width="1.1" stroke-linecap="round" opacity="0.82"/>

    <!-- Ultra-subtle diagonal gold marble filament across lower corner -->
    <path d="M36 54 C41 47 45 43 56.5 36.5" fill="none" stroke="url(#veinWhisper)" stroke-width="1.2"/>
    <path d="M42 54 C46 50 50 47.5 56.5 44.5" fill="none" stroke="url(#veinWhisper)" stroke-width="0.7"/>

    <!-- Crisp dark inner bottom bevel -->
    <line x1="10" y1="53.6" x2="54" y2="53.6" stroke="#0b0c10" stroke-width="1.0" opacity="0.75"/>
  </g>
{emblem}
</svg>
"""


def main():
    os.makedirs(PLACES_DIR, exist_ok=True)
    with open(os.path.join(ICON_ROOT, "index.theme"), "w", encoding="utf-8") as f:
        f.write(INDEX_THEME)

    for name, emblem in EMBLEMS.items():
        path = os.path.join(PLACES_DIR, f"{name}.svg")
        with open(path, "w", encoding="utf-8") as f:
            f.write(SVG_TEMPLATE.format(emblem=emblem))

    # Symlinks for common aliases
    aliases = {
        "inode-directory.svg": "folder.svg",
        "folder-open.svg": "folder.svg",
        "folder-visiting.svg": "folder.svg",
        "folder-drag-accept.svg": "folder.svg",
        "folder-downloads.svg": "folder-download.svg",
    }
    for link_name, target in aliases.items():
        link_path = os.path.join(PLACES_DIR, link_name)
        if os.path.lexists(link_path):
            os.remove(link_path)
        os.symlink(target, link_path)

    print(f"Generated {len(EMBLEMS)} folder icons + {len(aliases)} aliases in {PLACES_DIR}")


if __name__ == "__main__":
    main()
