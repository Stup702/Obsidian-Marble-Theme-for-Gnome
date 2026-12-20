#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ICON_NAME="Obsidian-Gold-Icons"
MODE="real"

while [ $# -gt 0 ]; do
  case "$1" in
    --mode|-m)
      MODE="${2:-}"
      shift 2
      ;;
    --mode=*)
      MODE="${1#*=}"
      shift
      ;;
    real|smoky|light)
      MODE="$1"
      shift
      ;;
    -h|--help)
      echo "Usage: $0 [--mode real|smoky|light]"
      echo "  real   Dark photorealistic Italian Nero Portoro black-and-gold marble (default)"
      echo "  smoky  Dark procedural smoky kintsugi obsidian-and-gold marble"
      echo "  light  Light photorealistic Italian Calacatta Gold white marble + dark icons"
      exit 0
      ;;
    *)
      echo "Unknown option: $1 (use --mode real, --mode smoky, or --mode light)"
      exit 1
      ;;
  esac
done

case "$MODE" in
  real|smoky)
    THEME_NAME="Obsidian-Gold"
    COLOR_SCHEME="prefer-dark"
    TOGGLE_THEME="Yaru-dark"
    VARIANT_DIR="$SCRIPT_DIR/Obsidian-Gold/variants/$MODE"
    ;;
  light)
    THEME_NAME="Obsidian-Gold-Light"
    COLOR_SCHEME="default"
    TOGGLE_THEME="Yaru"
    VARIANT_DIR=""
    ;;
  *)
    echo "Error: Unknown mode '$MODE'. Available modes: real, smoky, light"
    exit 1
    ;;
esac

if [ ! -d "$SCRIPT_DIR/$THEME_NAME" ]; then
  echo "Error: Theme directory $SCRIPT_DIR/$THEME_NAME not found."
  exit 1
fi

THEMES_DIR="$HOME/.local/share/themes"
LEGACY_THEMES_DIR="$HOME/.themes"
ICONS_DIR="$HOME/.local/share/icons"
GTK4_CONFIG="$HOME/.config/gtk-4.0"
BACKUP_DIR="$HOME/.config/obsidian-gold-backup"

echo "==> Installing $THEME_NAME (mode: $MODE) + $ICON_NAME..."

mkdir -p "$THEMES_DIR" "$LEGACY_THEMES_DIR" "$ICONS_DIR" "$GTK4_CONFIG"

# 1. Install BOTH Obsidian-Gold (Dark) and Obsidian-Gold-Light (Calacatta Light)
#    so the Quick Settings "Dark Style" toggle can flip cleanly between both!
rm -rf "$THEMES_DIR/Obsidian-Gold" "$THEMES_DIR/Obsidian-Gold-Light"
cp -r "$SCRIPT_DIR/Obsidian-Gold" "$THEMES_DIR/Obsidian-Gold"
if [ -d "$SCRIPT_DIR/Obsidian-Gold-Light" ]; then
  cp -r "$SCRIPT_DIR/Obsidian-Gold-Light" "$THEMES_DIR/Obsidian-Gold-Light"
  ln -sfn "$THEMES_DIR/Obsidian-Gold-Light" "$LEGACY_THEMES_DIR/Obsidian-Gold-Light"
fi
if [ -n "$VARIANT_DIR" ] && [ -d "$VARIANT_DIR" ]; then
  cp "$VARIANT_DIR/panel-marble.png" "$THEMES_DIR/Obsidian-Gold/gnome-shell/assets/panel-marble.png"
  cp "$VARIANT_DIR/quick-settings-marble.png" "$THEMES_DIR/Obsidian-Gold/gnome-shell/assets/quick-settings-marble.png"
  cp "$VARIANT_DIR/header-marble.png" "$THEMES_DIR/Obsidian-Gold/gtk-4.0/assets/header-marble.png"
  cp "$VARIANT_DIR/sidebar-marble.png" "$THEMES_DIR/Obsidian-Gold/gtk-4.0/assets/sidebar-marble.png"
  cp "$VARIANT_DIR/header-marble.png" "$THEMES_DIR/Obsidian-Gold/gtk-3.0/assets/header-marble.png"
  cp "$VARIANT_DIR/sidebar-marble.png" "$THEMES_DIR/Obsidian-Gold/gtk-3.0/assets/sidebar-marble.png"
fi
ln -sfn "$THEMES_DIR/Obsidian-Gold" "$LEGACY_THEMES_DIR/Obsidian-Gold"

# 2. Install Icons (same dark Obsidian-Gold-Icons used for both dark and light modes!)
rm -rf "$ICONS_DIR/$ICON_NAME"
cp -r "$SCRIPT_DIR/$ICON_NAME" "$ICONS_DIR/$ICON_NAME"
if command -v gtk-update-icon-cache >/dev/null 2>&1; then
  gtk-update-icon-cache -f -t "$ICONS_DIR/$ICON_NAME" 2>/dev/null || true
fi

# 3. Backup existing ~/.config/gtk-4.0 once before applying libadwaita/GTK4 links
if [ ! -d "$BACKUP_DIR" ]; then
  mkdir -p "$BACKUP_DIR"
  for item in gtk.css gtk-dark.css assets; do
    if [ -e "$GTK4_CONFIG/$item" ] && [ ! -L "$GTK4_CONFIG/$item" ]; then
      cp -a "$GTK4_CONFIG/$item" "$BACKUP_DIR/"
    fi
  done
  gsettings get org.gnome.desktop.interface gtk-theme > "$BACKUP_DIR/prev-gtk-theme.txt" 2>/dev/null || true
  gsettings get org.gnome.desktop.interface icon-theme > "$BACKUP_DIR/prev-icon-theme.txt" 2>/dev/null || true
  gsettings get org.gnome.shell.extensions.user-theme name > "$BACKUP_DIR/prev-shell-theme.txt" 2>/dev/null || true
fi

# Link lightweight override.css into ~/.config/gtk-4.0 for Libadwaita apps
ln -sfn "$THEMES_DIR/$THEME_NAME/gtk-4.0/override.css" "$GTK4_CONFIG/gtk.css"
ln -sfn "$THEMES_DIR/$THEME_NAME/gtk-4.0/override.css" "$GTK4_CONFIG/gtk-dark.css"
ln -sfn "$THEMES_DIR/$THEME_NAME/gtk-4.0/assets" "$GTK4_CONFIG/assets"

# 4. Apply GTK, Color Scheme & Icon settings (toggle so mutter-x11-frames & running GTK apps live-reload!)
gsettings set org.gnome.desktop.interface color-scheme "$COLOR_SCHEME"
gsettings set org.gnome.desktop.interface gtk-theme "$TOGGLE_THEME"
gsettings set org.gnome.desktop.interface gtk-theme "$THEME_NAME"
gsettings set org.gnome.desktop.interface icon-theme 'Yaru'
gsettings set org.gnome.desktop.interface icon-theme "$ICON_NAME"

# 5. Apply GNOME Shell theme (Quick Settings & Top Bar) via User Themes extension
USER_THEME_UUID="user-theme@gnome-shell-extensions.gcampax.github.com"
if gnome-extensions list 2>/dev/null | grep -qx "$USER_THEME_UUID"; then
  gnome-extensions enable "$USER_THEME_UUID" 2>/dev/null || true
  SCHEMA_DIR=""
  for candidate in \
    "$HOME/.local/share/gnome-shell/extensions/$USER_THEME_UUID/schemas" \
    "/usr/share/gnome-shell/extensions/$USER_THEME_UUID/schemas" \
    "/usr/share/glib-2.0/schemas"; do
    if [ -f "$candidate/gschemas.compiled" ] && grep -q "user-theme" "$candidate/gschemas.compiled" 2>/dev/null; then
      SCHEMA_DIR="$candidate"
      break
    fi
  done
  if [ -n "$SCHEMA_DIR" ]; then
    gsettings --schemadir "$SCHEMA_DIR" set org.gnome.shell.extensions.user-theme name '' 2>/dev/null || true
    gsettings --schemadir "$SCHEMA_DIR" set org.gnome.shell.extensions.user-theme name "$THEME_NAME"
  else
    gsettings set org.gnome.shell.extensions.user-theme name '' 2>/dev/null || true
    gsettings set org.gnome.shell.extensions.user-theme name "$THEME_NAME" 2>/dev/null || true
  fi
  echo "==> Applied and live-reloaded GNOME Shell theme ($THEME_NAME — mode: $MODE)!"
else
  echo ""
  echo "NOTE: The 'User Themes' GNOME Shell extension is not installed yet."
  echo "Run: sudo apt install gnome-shell-extensions, log out & back in, then re-run ./install.sh --mode $MODE."
fi

# 6. Install & enable zero-CPU Quick Settings "Dark Style" live auto-sync service
SYNC_BIN_DIR="$HOME/.local/bin"
SYSTEMD_USER_DIR="$HOME/.config/systemd/user"
mkdir -p "$SYNC_BIN_DIR" "$SYSTEMD_USER_DIR"
cp "$SCRIPT_DIR/scripts/obsidian-gold-sync.sh" "$SYNC_BIN_DIR/obsidian-gold-sync.sh"
chmod +x "$SYNC_BIN_DIR/obsidian-gold-sync.sh"

cat > "$SYSTEMD_USER_DIR/obsidian-gold-theme-sync.service" <<EOF
[Unit]
Description=Obsidian-Gold Dark/Light Quick Settings Theme Sync
After=graphical-session.target

[Service]
ExecStart=$SYNC_BIN_DIR/obsidian-gold-sync.sh
Restart=on-failure
RestartSec=2

[Install]
WantedBy=graphical-session.target
EOF

if command -v systemctl >/dev/null 2>&1; then
  systemctl --user daemon-reload 2>/dev/null || true
  systemctl --user enable --now obsidian-gold-theme-sync.service 2>/dev/null || true
  systemctl --user restart obsidian-gold-theme-sync.service 2>/dev/null || true
  echo "==> Enabled live Quick Settings 'Dark Style' toggle sync (Nero Portoro <-> Calacatta Gold)!"
fi

echo ""
echo "==> Done! Mode '$MODE' active ($THEME_NAME + $ICON_NAME). Reopen Files (nautilus -q) to refresh GTK4."
