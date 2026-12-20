*Clair Obscur — Vena d'Oro*

# Obsidian Gold Marble

A subdued Italian marble and antique-gold theme suite for **GNOME 46–50 / Ubuntu 24.04–26.04 LTS**.

Started out trying to replace Ubuntu's dusty grey with something darker and calmer, got a little carried away with real stone textures, and ended up with a light–dark pair:

- **Obsidian-Gold (Dark):**  Nero Portoro black-and-gold marble, volcanic obsidian surfaces (`#080909`), and antique bronze-gold accents.
- **Obsidian-Gold-Light (Light):**  Crisp Statuario pearl-white marble (`#f4f5f7`), charcoal-silver & champagne-gold veining, and jet-obsidian active controls (keeping the dark icons for contrast).
- **Smoky Kintsugi (`--mode smoky`):** Procedural smoky gold-veined dark variant, kept as an alternate mode.
- **Obsidian-Gold-Icons:** Matte-obsidian folders with brushed-gold rims and 26 vertical dark MIME/file icons.

### Compatibility

- **Desktops:** Built and verified on **Ubuntu 24.04 (GNOME 46)** and **Ubuntu 26.04 (GNOME 50.1)** (shell, Quick Settings, GDM login screen, and auto-sync are GNOME-only). The **GTK3 / GTK4 / Libadwaita** app themes work on other GTK desktops/WMs (XFCE, Cinnamon, MATE, Sway/Hyprland), and **Obsidian-Gold-Icons** works on any Linux desktop (no KDE/Qt theme included).
- **Cross-version GNOME notes:** Icons and GTK3 work indefinitely, and GTK4/Libadwaita & GNOME Shell carry over cleanly when rebuilt on your target release via [`build_theme.py`](scripts/build_theme.py) / [`build_light_theme.py`](scripts/build_light_theme.py). **Do not** carry a prebuilt GDM `.gresource` across major GNOME versions — rebuild it on the target system with [`build_gdm.py`](scripts/build_gdm.py) / [`build_light_theme.py`](scripts/build_light_theme.py) (`libglib2.0-dev-bin` required) before running `install-gdm.sh`.

---

## Screenshots

### Quick Settings

No heavy blurred shadows (stays smooth on open/close) and no stray GNOME Shell shadow box around the edges.

|                     Dark — Nero Portoro                     |                    Light — Calacatta Gold                     |
| :---------------------------------------------------------: | :-----------------------------------------------------------: |
| ![Quick Settings Dark](screenshots/quick-settings-dark.png) | ![Quick Settings Light](screenshots/quick-settings-light.png) |

<details>
<summary>Alternate dark variant: Smoky Kintsugi (<code>--mode smoky</code>)</summary>
<p><img src="screenshots/quick-settings-smoky.png" alt="Quick Settings Smoky Kintsugi" /></p>
</details>

---

### Files & Apps (GTK4 / Libadwaita / GTK3)

Continuous marble headerbars, `400×1344` sidebars (tall enough for 16:10 displays without repeating at the bottom), smoked-obsidian window buttons, `12px` rounded corners, and full styling for non-Libadwaita apps like Transmission and Terminator.

#### Dark — Nero Portoro
![Files Dark Mode](screenshots/files-dark.png)

#### Light — Calacatta Gold
![Files Light Mode](screenshots/files-light.png)

<details>
<summary>Alternate dark variant: Smoky Kintsugi (<code>--mode smoky</code>)</summary>
<p><img src="screenshots/files-smoky.png" alt="Files Smoky Kintsugi" /></p>
</details>

---

### Custom Icons (`Obsidian-Gold-Icons`)

Dark matte-obsidian folders and vertical file icons designed to read cleanly on both dark obsidian and light alabaster.

![Obsidian Gold Icons](screenshots/icons-showcase.png)

---

### 16:10 Login Screen (GDM)

Optional boot login screen installed via Ubuntu's `update-alternatives` (leaves system packages untouched).

#### Dark — Nero Portoro
![GDM Login Dark](screenshots/gdm-dark.png)

#### Light — Calacatta Gold
![GDM Login Light](screenshots/gdm-light.png)

<details>
<summary>Alternate dark variant: Smoky Kintsugi (<code>--mode smoky</code>)</summary>
<p><img src="screenshots/gdm-smoky.png" alt="GDM Login Smoky Kintsugi" /></p>
</details>

---

## Install

Requires **Ubuntu 24.04 LTS / GNOME Shell 46** with the **User Themes** extension enabled.

### Desktop theme, icons & Quick Settings switcher

```bash
# Installs both Dark (Nero Portoro) and Light (Calacatta Gold) + icons
./install.sh

# Start directly in Light Mode
./install.sh --mode light

# Use the Smoky Kintsugi variant for Dark Mode
./install.sh --mode smoky
```

The installer also enables a small `gsettings monitor` user service (`obsidian-gold-theme-sync.service`, 0% CPU while idle). Toggling **Dark Style** in Quick Settings switches:
- **Live right away:** Top Bar, Quick Settings, GTK3 apps/dialogs, Transmission, and X11 window frames (`mutter-x11-frames`).
- **Files (`nautilus`):** Swaps `~/.config/gtk-4.0/` and runs `nautilus -q` automatically so Files doesn't stay stuck on its cached old CSS. *(If a Files window is open when you toggle, it will close so the next one opens in the new theme.)*

### Optional GDM login screen

Not modified by `./install.sh` or the Quick Settings toggle (kept separate since `update-alternatives` requires `sudo`). Install or switch it manually anytime:

```bash
sudo ./install-gdm.sh                # Dark Nero Portoro
sudo ./install-gdm.sh --mode light   # Light Calacatta Gold
sudo ./install-gdm.sh --mode smoky   # Smoky Kintsugi
```

---

## Uninstall

Restores Ubuntu's default `Yaru` themes and removes the sync service:

```bash
./uninstall.sh
sudo ./uninstall-gdm.sh   # if you installed the GDM theme
```

---

## Scripts

Everything is built from the scripts in [`scripts/`](scripts/):

- [`apply_real_marble.py`](scripts/apply_real_marble.py) & [`apply_light_marble.py`](scripts/apply_light_marble.py) — slice and calibrate the Nero Portoro & Calacatta Gold marble assets
- [`generate_marble.py`](scripts/generate_marble.py) — procedural Smoky Kintsugi textures
- [`generate_icons.py`](scripts/generate_icons.py) — generates all SVGs in `Obsidian-Gold-Icons`
- [`build_theme.py`](scripts/build_theme.py) & [`build_light_theme.py`](scripts/build_light_theme.py) — generates GNOME Shell, GTK4/Libadwaita, GTK3, and Metacity themes
- [`build_gdm.py`](scripts/build_gdm.py) — compiles the Dark 16:10 GDM `.gresource`
- [`obsidian-gold-sync.sh`](scripts/obsidian-gold-sync.sh) — Quick Settings Dark/Light auto-sync watcher
