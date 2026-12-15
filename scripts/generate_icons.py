#!/usr/bin/env python3
"""
Generate sleek, subdued Obsidian-Gold scalable SVG folder icons AND
dark obsidian document/MIME icons with subtle muted color cues.
Inherits app & symbolic icons from Yaru-dark / Yaru / Adwaita.
"""

import os

ICON_ROOT = "/home/stup/Themes for gnome/Obsidian-Gold-Icons"
PLACES_DIR = os.path.join(ICON_ROOT, "scalable", "places")
MIME_DIR = os.path.join(ICON_ROOT, "scalable", "mimetypes")

INDEX_THEME = """[Icon Theme]
Name=Obsidian-Gold-Icons
Comment=Subdued matte obsidian folders and dark document icons with brushed-gold & muted type accents
Inherits=Yaru-dark,Yaru,Adwaita,hicolor
Example=folder

Directories=scalable/places,scalable/mimetypes

[scalable/places]
Context=Places
Size=64
MinSize=16
MaxSize=512
Type=Scalable

[scalable/mimetypes]
Context=MimeTypes
Size=64
MinSize=16
MaxSize=512
Type=Scalable
"""

# ---------------------------------------------------------------------------
# 1. FOLDER ICONS (Places)
# ---------------------------------------------------------------------------
FOLDER_EMBLEMS = {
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

FOLDER_SVG = """<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">
  <defs>
    <filter id="shadow" x="-10%" y="-10%" width="120%" height="125%">
      <feDropShadow dx="0" dy="2" stdDeviation="2.2" flood-color="#000000" flood-opacity="0.55"/>
    </filter>
    <linearGradient id="backPlate" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#22252f"/>
      <stop offset="100%" stop-color="#13151b"/>
    </linearGradient>
    <linearGradient id="frontBody" x1="0" y1="0" x2="0.18" y2="1">
      <stop offset="0%" stop-color="#2b2f3b"/>
      <stop offset="48%" stop-color="#1e212a"/>
      <stop offset="100%" stop-color="#15171e"/>
    </linearGradient>
    <linearGradient id="goldTrim" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#8b6b2d" stop-opacity="0.75"/>
      <stop offset="28%" stop-color="#e8c878" stop-opacity="0.98"/>
      <stop offset="55%" stop-color="#f7e2a4" stop-opacity="1.0"/>
      <stop offset="82%" stop-color="#c99f49" stop-opacity="0.90"/>
      <stop offset="100%" stop-color="#7c5e24" stop-opacity="0.65"/>
    </linearGradient>
    <linearGradient id="veinWhisper" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#d4af59" stop-opacity="0.0"/>
      <stop offset="45%" stop-color="#e8c97a" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#b48a38" stop-opacity="0.0"/>
    </linearGradient>
    <linearGradient id="goldEmblem" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#f2d68d"/>
      <stop offset="55%" stop-color="#cfa650"/>
      <stop offset="100%" stop-color="#9e7830"/>
    </linearGradient>
  </defs>

  <g filter="url(#shadow)">
    <path d="M9 14.5 C9 12.6 10.6 11 12.5 11 H24.2 C25.4 11 26.5 11.6 27.2 12.6 L29.6 15.8 C30.1 16.5 30.9 16.9 31.8 16.9 H51.5 C53.4 16.9 55 18.5 55 20.4 V49.5 C55 51.4 53.4 53 51.5 53 H12.5 C10.6 53 9 51.4 9 49.5 Z"
          fill="url(#backPlate)" stroke="#333846" stroke-width="0.75"/>
    <path d="M12.5 11.4 H24.1 C25.2 11.4 26.2 11.9 26.8 12.8 L29.2 16.0 C29.8 16.8 30.7 17.3 31.8 17.3 H51.5"
          fill="none" stroke="url(#goldTrim)" stroke-width="1.25" stroke-linecap="round"/>
    <rect x="7" y="21.5" width="50" height="33" rx="4.2" ry="4.2"
          fill="url(#frontBody)" stroke="#2e3340" stroke-width="0.8"/>
    <line x1="10.5" y1="22.1" x2="53.5" y2="22.1"
          stroke="url(#goldTrim)" stroke-width="1.1" stroke-linecap="round" opacity="0.82"/>
    <path d="M36 54 C41 47 45 43 56.5 36.5" fill="none" stroke="url(#veinWhisper)" stroke-width="1.2"/>
    <path d="M42 54 C46 50 50 47.5 56.5 44.5" fill="none" stroke="url(#veinWhisper)" stroke-width="0.7"/>
    <line x1="10" y1="53.6" x2="54" y2="53.6" stroke="#0b0c10" stroke-width="1.0" opacity="0.75"/>
  </g>
{emblem}
</svg>
"""

# ---------------------------------------------------------------------------
# 2. DOCUMENT / MIME ICONS (Obsidian cards + subtle muted type accents)
# ---------------------------------------------------------------------------
DOC_SVG = """<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">
  <defs>
    <filter id="docShadow" x="-12%" y="-10%" width="124%" height="126%">
      <feDropShadow dx="0" dy="2" stdDeviation="2.1" flood-color="#000000" flood-opacity="0.58"/>
    </filter>
    <linearGradient id="cardBg" x1="0" y1="0" x2="0.2" y2="1">
      <stop offset="0%" stop-color="#252934"/>
      <stop offset="55%" stop-color="#1a1d26"/>
      <stop offset="100%" stop-color="#13151c"/>
    </linearGradient>
    <linearGradient id="foldBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#323747"/>
      <stop offset="100%" stop-color="#1d202a"/>
    </linearGradient>
    <linearGradient id="accentBar" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.25"/>
      <stop offset="50%" stop-color="{accent}" stop-opacity="0.92"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.25"/>
    </linearGradient>
  </defs>

  <g filter="url(#docShadow)">
    <!-- Smoked obsidian document card with cut top-right corner -->
    <path d="M13 7.5 C13 6.1 14.1 5 15.5 5 H40.5 L51 15.5 V56.5 C51 57.9 49.9 59 48.5 59 H15.5 C14.1 59 13 57.9 13 56.5 Z"
          fill="url(#cardBg)" stroke="#333848" stroke-width="0.95"/>
    <!-- Subtle folded dog-ear corner -->
    <path d="M40.5 5 V13.2 C40.5 14.5 41.5 15.5 42.8 15.5 H51 Z"
          fill="url(#foldBg)" stroke="#3c4254" stroke-width="0.7" stroke-linejoin="round"/>
    <!-- Whisper-thin accent crease along fold -->
    <path d="M40.5 5.4 L50.6 15.5" fill="none" stroke="{accent}" stroke-width="1.0" opacity="0.68"/>
    <!-- Subtle muted type-color hairline along bottom rim -->
    <line x1="17" y1="56.5" x2="47" y2="56.5" stroke="url(#accentBar)" stroke-width="1.6" stroke-linecap="round"/>
  </g>
{body}
</svg>
"""

VIDEO_SVG = """<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">
  <defs>
    <filter id="vidShadow" x="-12%" y="-10%" width="124%" height="126%">
      <feDropShadow dx="0" dy="2" stdDeviation="2.2" flood-color="#000000" flood-opacity="0.62"/>
    </filter>
    <linearGradient id="vidBg" x1="0" y1="0" x2="0.18" y2="1">
      <stop offset="0%" stop-color="#312e42"/>
      <stop offset="55%" stop-color="#222030"/>
      <stop offset="100%" stop-color="#171622"/>
    </linearGradient>
    <linearGradient id="vidTopRim" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#8b6b2d" stop-opacity="0.55"/>
      <stop offset="50%" stop-color="#ebd084" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#8b6b2d" stop-opacity="0.55"/>
    </linearGradient>
    <linearGradient id="vidBottomBar" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#9e82bd" stop-opacity="0.35"/>
      <stop offset="50%" stop-color="#e3c06c" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#9e82bd" stop-opacity="0.35"/>
    </linearGradient>
  </defs>
  <g filter="url(#vidShadow)">
    <!-- Raised slate-obsidian cinema frame with crisp border -->
    <rect x="6" y="11" width="52" height="42" rx="5.5" fill="url(#vidBg)" stroke="#5b5474" stroke-width="1.15"/>
    <!-- Delicate brushed-gold top rim matching folders -->
    <line x1="11" y1="12.1" x2="53" y2="12.1" stroke="url(#vidTopRim)" stroke-width="1.0" stroke-linecap="round"/>
    <!-- Dark filmstrip side tracks -->
    <rect x="8.5" y="14" width="7" height="36" rx="1.8" fill="#12111a" opacity="0.88"/>
    <rect x="48.5" y="14" width="7" height="36" rx="1.8" fill="#12111a" opacity="0.88"/>
    <!-- High-visibility light-catching sprocket perforations -->
    <g fill="#9389b0" opacity="0.82">
      <rect x="10" y="16.5" width="4" height="4.4" rx="1"/>
      <rect x="10" y="24.5" width="4" height="4.4" rx="1"/>
      <rect x="10" y="32.5" width="4" height="4.4" rx="1"/>
      <rect x="10" y="40.5" width="4" height="4.4" rx="1"/>
      <rect x="50" y="16.5" width="4" height="4.4" rx="1"/>
      <rect x="50" y="24.5" width="4" height="4.4" rx="1"/>
      <rect x="50" y="32.5" width="4" height="4.4" rx="1"/>
      <rect x="50" y="40.5" width="4" height="4.4" rx="1"/>
    </g>
    <!-- Subtle inner screen bezel -->
    <rect x="17.5" y="15.5" width="29" height="33" rx="2.5" fill="#15141f" stroke="#443e59" stroke-width="0.8"/>
    <line x1="19" y1="50.5" x2="45" y2="50.5" stroke="url(#vidBottomBar)" stroke-width="1.6" stroke-linecap="round"/>
    <!-- Luminous brushed-gold play emblem -->
    <circle cx="32" cy="32" r="10.2" fill="#1b1926" stroke="#e3bf6a" stroke-width="1.45"/>
    <polygon points="29.3,27.1 29.3,36.9 37.4,32" fill="#f3d88c"/>
  </g>
</svg>
"""


def badge_body(label, color, font_size=12.5, sub_lines=True):
    lines = ""
    if sub_lines:
        lines = """
  <g stroke="#50586d" stroke-width="1.5" stroke-linecap="round" opacity="0.55">
    <line x1="19" y1="19" x2="34" y2="19"/>
    <line x1="19" y1="24" x2="42" y2="24"/>
  </g>"""
    return f"""{lines}
  <rect x="17.5" y="31" width="29" height="16.5" rx="4" fill="{color}" fill-opacity="0.14" stroke="{color}" stroke-opacity="0.52" stroke-width="1"/>
  <text x="32" y="43.2" text-anchor="middle" font-family="Ubuntu, DejaVu Sans, sans-serif" font-weight="700" font-size="{font_size}" fill="{color}" letter-spacing="0.4">{label}</text>"""


# Canonical MIME definitions: name -> (accent_hex, svg_body_or_None_for_custom)
MIME_SPECS = {
    # 1. Plain text & generic documents (warm soft silver lines + gold corner)
    "text-plain": ("#c9a65a", """
  <g stroke="#aeb4c2" stroke-width="1.8" stroke-linecap="round" opacity="0.82">
    <line x1="19.5" y1="22" x2="36" y2="22"/>
    <line x1="19.5" y1="28" x2="44.5" y2="28"/>
    <line x1="19.5" y1="34" x2="44.5" y2="34"/>
    <line x1="19.5" y1="40" x2="41" y2="40"/>
    <line x1="19.5" y1="46" x2="33" y2="46"/>
  </g>"""),

    # 2. Log files (muted sage pulse waveform)
    "text-x-log": ("#83b393", """
  <g fill="none" stroke="#8ec29f" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" opacity="0.92">
    <polyline points="18.5,35 24,35 27,25 31.5,43 35.5,30 38.5,35 45.5,35"/>
  </g>
  <g stroke="#556075" stroke-width="1.4" stroke-linecap="round" opacity="0.65">
    <line x1="19.5" y1="47.5" x2="42" y2="47.5"/>
  </g>"""),

    # 3. Binary / Raw data / Executables (muted slate-silver 01 matrix)
    "application-octet-stream": ("#8c9bb3", """
  <g font-family="Ubuntu Mono, DejaVu Sans Mono, monospace" font-weight="700" font-size="9.5" fill="#9ca9be" text-anchor="middle" opacity="0.88">
    <text x="32" y="28">0100</text>
    <text x="32" y="38.5">1010</text>
    <text x="32" y="49">0110</text>
  </g>"""),

    # 4. Shell scripts (brushed champagne-gold >_ terminal glyph)
    "application-x-shellscript": ("#e0bc66", """
  <g fill="none" stroke="#e8c673" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
    <polyline points="20.5,27 28.5,33.5 20.5,40"/>
    <line x1="31.5" y1="41" x2="43.5" y2="41"/>
  </g>"""),

    # 5. JSON / Config / YAML / XML (warm burnished amber-gold { } braces)
    "application-json": ("#d9a854", """
  <text x="32" y="41.5" text-anchor="middle" font-family="Ubuntu Mono, DejaVu Sans Mono, monospace" font-weight="700" font-size="22" fill="#e2b462">{ }</text>"""),

    # 6. Python (authentic interlocking dual-snake Python emblem in muted steel-blue + brushed gold)
    "text-x-python": ("#7aa7d6", """
  <g transform="translate(18.5, 20.5) scale(0.245)">
    <!-- Upper blue python -->
    <path fill="#7caad9" d="M54.9 0 C26.8 0 28.5 12.2 28.5 12.2 L28.5 24.8 H55.4 V28.6 H17.9 C17.9 28.6 0 26.6 0 54.9 C0 83.2 15.6 82.2 15.6 82.2 H25 V69 C25 69 24.5 53.4 40.4 53.4 H67 C67 53.4 81.9 53.6 81.9 38.9 V14.6 C81.9 14.6 84.2 0 54.9 0 Z M40.1 8.4 A4.8 4.8 0 1 1 35.3 13.2 A4.8 4.8 0 0 1 40.1 8.4 Z"/>
    <!-- Lower brushed-gold python -->
    <path fill="#e3be68" d="M55.6 110.5 C83.7 110.5 82 98.3 82 98.3 L82 85.7 H55.1 V81.9 H92.6 C92.6 81.9 110.5 83.9 110.5 55.6 C110.5 27.3 94.9 28.3 94.9 28.3 H85.5 V41.5 C85.5 41.5 86 57.1 70.1 57.1 H43.5 C43.5 57.1 28.6 56.9 28.6 71.6 V95.9 C28.6 95.9 26.3 110.5 55.6 110.5 Z M70.4 102.1 A4.8 4.8 0 1 1 75.2 97.3 A4.8 4.8 0 0 1 70.4 102.1 Z"/>
  </g>"""),

    # 7. C source / header (muted steel-blue C)
    "text-x-csrc": ("#7aa6d4", badge_body("C", "#8ab6e3", font_size=14)),
    "text-x-chdr": ("#8f9ed6", badge_body("H", "#9eade3", font_size=14)),
    "text-x-c++src": ("#7aa6d4", badge_body("C++", "#8ab6e3", font_size=11)),

    # 8. JS / TS / HTML / CSS / Markdown
    "application-javascript": ("#d8b85c", badge_body("JS", "#e3c368", font_size=13)),
    "application-typescript": ("#75a2d1", badge_body("TS", "#86b3e0", font_size=13)),
    "text-html": ("#cc8668", badge_body("&lt;/&gt;", "#d99679", font_size=11)),
    "text-css": ("#73a8b8", badge_body("CSS", "#84bac9", font_size=10.5)),
    "text-markdown": ("#b0b7c6", badge_body("MD", "#c4cbd9", font_size=12)),

    # 9. Java / Go / SQL / Makefile
    "text-x-java": ("#c9896b", badge_body("JAVA", "#d6997c", font_size=9.5)),
    "text-x-go": ("#72b0bd", badge_body("GO", "#85c2cf", font_size=12.5)),
    "text-x-sql": ("#b89b6a", badge_body("SQL", "#cfb27e", font_size=10.5)),

    # 10. Archives (.tar.gz, .zip, .7z, .rar, .deb) — brushed gold zipper stitch
    "application-x-archive": ("#cfa54c", """
  <g fill="none" stroke="#d9b25c" stroke-width="1.6" stroke-linecap="round">
    <line x1="32" y1="12" x2="32" y2="33" stroke-dasharray="2.4 2.4"/>
    <rect x="27.5" y="33.5" width="9" height="11.5" rx="2.2" fill="#cfa54c" fill-opacity="0.18" stroke="#e2bd69" stroke-width="1.4"/>
    <circle cx="32" cy="40.5" r="1.5" fill="#ecd084" stroke="none"/>
  </g>"""),

    # 11. PDF (muted terracotta-crimson PDF ribbon)
    "application-pdf": ("#c46c64", badge_body("PDF", "#d67d75", font_size=11)),

    # 12. Video (matching vertical obsidian card + minimal cinema frame & play triangle)
    "video-x-generic": ("#a98cc4", """
  <g fill="none" stroke="#b69ad1" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round">
    <rect x="19" y="23.5" width="26" height="20" rx="2.8" fill="#12141c" fill-opacity="0.55"/>
    <!-- Subtle top & bottom filmstrip notches -->
    <line x1="23" y1="26.5" x2="25.2" y2="26.5" stroke="#b69ad1" stroke-width="1.5" opacity="0.72"/>
    <line x1="30.9" y1="26.5" x2="33.1" y2="26.5" stroke="#b69ad1" stroke-width="1.5" opacity="0.72"/>
    <line x1="38.8" y1="26.5" x2="41" y2="26.5" stroke="#b69ad1" stroke-width="1.5" opacity="0.72"/>
    <line x1="23" y1="40.5" x2="25.2" y2="40.5" stroke="#b69ad1" stroke-width="1.5" opacity="0.72"/>
    <line x1="30.9" y1="40.5" x2="33.1" y2="40.5" stroke="#b69ad1" stroke-width="1.5" opacity="0.72"/>
    <line x1="38.8" y1="40.5" x2="41" y2="40.5" stroke="#b69ad1" stroke-width="1.5" opacity="0.72"/>
  </g>
  <polygon points="29.4,29.6 29.4,37.4 36.2,33.5" fill="#e6c472"/>"""),

    # 13. Audio (muted sage-teal music note)
    "audio-x-generic": ("#74b0a2", """
  <g fill="none" stroke="#86c2b4" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">
    <path d="M28 43 V26 L40 23.5 V40.5"/>
    <circle cx="25.5" cy="43.5" r="3" fill="#86c2b4" stroke="none"/>
    <circle cx="37.5" cy="41" r="3" fill="#86c2b4" stroke="none"/>
  </g>"""),

    # 13. Images (muted sage landscape frame)
    "image-x-generic": ("#89b595", """
  <g fill="none" stroke="#99c4a5" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">
    <rect x="20" y="23" width="24" height="20" rx="2.5"/>
    <circle cx="26.5" cy="29" r="1.8" fill="#e2c06e" stroke="none"/>
    <polyline points="21.5,41 28.5,33.5 33.5,38 37.5,34.5 42.5,40.5"/>
  </g>"""),

    # 14. Office Docs / Sheets / Slides
    "application-vnd.openxmlformats-officedocument.wordprocessingml.document": ("#779ec9", badge_body("DOC", "#8ab0db", font_size=10.5)),
    "application-vnd.openxmlformats-officedocument.spreadsheetml.sheet": ("#7cb08b", badge_body("XLS", "#8ec29d", font_size=10.5)),
    "application-vnd.openxmlformats-officedocument.presentationml.presentation": ("#cf9665", badge_body("PPT", "#dea676", font_size=10.5)),
}

MIME_ALIASES = {
    # Generic / plain text
    "text-x-generic.svg": "text-plain.svg",
    "text-x-plain.svg": "text-plain.svg",
    "text-x-readme.svg": "text-plain.svg",
    "text-x-copying.svg": "text-plain.svg",
    "text-x-authors.svg": "text-plain.svg",
    "text-x-install.svg": "text-plain.svg",
    "text-x-patch.svg": "text-plain.svg",
    "unknown.svg": "text-plain.svg",
    "empty.svg": "text-plain.svg",
    "application-x-zerosize.svg": "text-plain.svg",
    # Binary / executables
    "application-x-executable.svg": "application-octet-stream.svg",
    "application-x-sharedlib.svg": "application-octet-stream.svg",
    "application-x-firmware.svg": "application-octet-stream.svg",
    "application-x-raw-disk-image.svg": "application-octet-stream.svg",
    # Shell scripts
    "text-x-script.svg": "application-x-shellscript.svg",
    "text-x-makefile.svg": "application-x-shellscript.svg",
    "text-x-cmake.svg": "application-x-shellscript.svg",
    "gnome-mime-text-x-makefile.svg": "application-x-shellscript.svg",
    # JSON / YAML / XML / Config
    "text-x-json.svg": "application-json.svg",
    "application-geo+json.svg": "application-json.svg",
    "application-x-ipynb+json.svg": "application-json.svg",
    "application-x-yaml.svg": "application-json.svg",
    "application-xml.svg": "application-json.svg",
    "text-xml.svg": "application-json.svg",
    "application-x-wine-extension-ini.svg": "application-json.svg",
    "text-x-systemd-unit.svg": "application-json.svg",
    # Python
    "text-x-python3.svg": "text-x-python.svg",
    "application-x-python-bytecode.svg": "text-x-python.svg",
    # C / C++
    "text-x-c.svg": "text-x-csrc.svg",
    "text-x-c++.svg": "text-x-c++src.svg",
    "text-x-cpp.svg": "text-x-c++src.svg",
    "text-x-cppsrc.svg": "text-x-c++src.svg",
    "text-x-c++hdr.svg": "text-x-chdr.svg",
    # JS / TS / HTML / CSS
    "text-x-javascript.svg": "application-javascript.svg",
    "application-x-javascript.svg": "application-javascript.svg",
    "text-x-typescript.svg": "application-typescript.svg",
    "application-x-typescript.svg": "application-typescript.svg",
    "html.svg": "text-html.svg",
    "text-x-scss.svg": "text-css.svg",
    "text-x-sass.svg": "text-css.svg",
    # Java / SQL
    "text-x-java-source.svg": "text-x-java.svg",
    "application-java.svg": "text-x-java.svg",
    "application-x-java.svg": "text-x-java.svg",
    "application-x-sqlite3.svg": "text-x-sql.svg",
    # Archives
    "application-x-compressed-tar.svg": "application-x-archive.svg",
    "application-gzip.svg": "application-x-archive.svg",
    "application-x-gzip.svg": "application-x-archive.svg",
    "application-x-tar.svg": "application-x-archive.svg",
    "application-x-xz.svg": "application-x-archive.svg",
    "application-x-bzip.svg": "application-x-archive.svg",
    "application-x-bzip2.svg": "application-x-archive.svg",
    "application-zip.svg": "application-x-archive.svg",
    "application-x-zip.svg": "application-x-archive.svg",
    "application-archive-zip.svg": "application-x-archive.svg",
    "application-x-compress.svg": "application-x-archive.svg",
    "application-x-7z-compressed.svg": "application-x-archive.svg",
    "application-rar.svg": "application-x-archive.svg",
    "application-x-rar.svg": "application-x-archive.svg",
    "application-vnd.rar.svg": "application-x-archive.svg",
    "application-x-java-archive.svg": "application-x-archive.svg",
    "application-vnd.debian.binary-package.svg": "application-x-archive.svg",
    "application-x-cd-image.svg": "application-x-archive.svg",
    "package-x-generic.svg": "application-x-archive.svg",
    "gnome-mime-application-x-compress.svg": "application-x-archive.svg",
    "gnome-mime-application-x-rar.svg": "application-x-archive.svg",
    # PDF
    "application-x-pdf.svg": "application-pdf.svg",
    "application-x-bzpdf.svg": "application-pdf.svg",
    "application-x-gzpdf.svg": "application-pdf.svg",
    # Video
    "video-mp4.svg": "video-x-generic.svg",
    "video-x-matroska.svg": "video-x-generic.svg",
    "video-webm.svg": "video-x-generic.svg",
    # Audio
    "audio-mpeg.svg": "audio-x-generic.svg",
    "audio-flac.svg": "audio-x-generic.svg",
    "audio-x-flac.svg": "audio-x-generic.svg",
    "audio-x-wav.svg": "audio-x-generic.svg",
    "audio-x-vorbis+ogg.svg": "audio-x-generic.svg",
    "audio-x-mpeg.svg": "audio-x-generic.svg",
    # Images
    "image-svg+xml.svg": "image-x-generic.svg",
    "image-png.svg": "image-x-generic.svg",
    "image-jpeg.svg": "image-x-generic.svg",
}


def main():
    os.makedirs(PLACES_DIR, exist_ok=True)
    os.makedirs(MIME_DIR, exist_ok=True)

    with open(os.path.join(ICON_ROOT, "index.theme"), "w", encoding="utf-8") as f:
        f.write(INDEX_THEME)

    # 1. Generate Folder Icons
    for name, emblem in FOLDER_EMBLEMS.items():
        with open(os.path.join(PLACES_DIR, f"{name}.svg"), "w", encoding="utf-8") as f:
            f.write(FOLDER_SVG.format(emblem=emblem))

    folder_aliases = {
        "inode-directory.svg": "folder.svg",
        "folder-open.svg": "folder.svg",
        "folder-visiting.svg": "folder.svg",
        "folder-drag-accept.svg": "folder.svg",
        "folder-downloads.svg": "folder-download.svg",
    }
    for link_name, target in folder_aliases.items():
        lp = os.path.join(PLACES_DIR, link_name)
        if os.path.lexists(lp):
            os.remove(lp)
        os.symlink(target, lp)

    # 2. Generate MIME / Document Icons
    for name, (accent, body) in MIME_SPECS.items():
        with open(os.path.join(MIME_DIR, f"{name}.svg"), "w", encoding="utf-8") as f:
            f.write(DOC_SVG.format(accent=accent, body=body))

    for link_name, target in MIME_ALIASES.items():
        lp = os.path.join(MIME_DIR, link_name)
        if os.path.lexists(lp):
            os.remove(lp)
        os.symlink(target, lp)

    print(
        f"Generated {len(FOLDER_EMBLEMS)} folder icons + {len(MIME_SPECS) + 1} MIME icons "
        f"(+{len(MIME_ALIASES)} MIME aliases) in {ICON_ROOT}"
    )


if __name__ == "__main__":
    main()
