#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
THEME_NAME="Obsidian-Gold"
ICON_NAME="Obsidian-Gold-Icons"

THEMES_DIR="$HOME/.local/share/themes"
LEGACY_THEMES_DIR="$HOME/.themes"
ICONS_DIR="$HOME/.local/share/icons"
GTK4_CONFIG="$HOME/.config/gtk-4.0"
BACKUP_DIR="$HOME/.config/obsidian-gold-backup"

echo "==> Installing $THEME_NAME (GNOME 46 Shell + GTK4 + GTK3) and $ICON_NAME..."

mkdir -p "$THEMES_DIR" "$LEGACY_THEMES_DIR" "$ICONS_DIR" "$GTK4_CONFIG"

# 1. Install Theme
rm -rf "$THEMES_DIR/$THEME_NAME"
cp -r "$SCRIPT_DIR/$THEME_NAME" "$THEMES_DIR/$THEME_NAME"
ln -sfn "$THEMES_DIR/$THEME_NAME" "$LEGACY_THEMES_DIR/$THEME_NAME"

# 2. Install Icons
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
# (Pure non-Libadwaita GTK4 apps like Transmission load full gtk.css from ~/.local/share/themes/Obsidian-Gold/gtk-4.0/)
ln -sfn "$THEMES_DIR/$THEME_NAME/gtk-4.0/override.css" "$GTK4_CONFIG/gtk.css"
ln -sfn "$THEMES_DIR/$THEME_NAME/gtk-4.0/override.css" "$GTK4_CONFIG/gtk-dark.css"
ln -sfn "$THEMES_DIR/$THEME_NAME/gtk-4.0/assets" "$GTK4_CONFIG/assets"

# 4. Apply GTK & Icon settings (toggle gtk-theme so mutter-x11-frames & running GTK apps live-reload!)
gsettings set org.gnome.desktop.interface color-scheme 'prefer-dark'
gsettings set org.gnome.desktop.interface gtk-theme 'Yaru-dark'
gsettings set org.gnome.desktop.interface gtk-theme "$THEME_NAME"
gsettings set org.gnome.desktop.interface icon-theme 'Yaru'
gsettings set org.gnome.desktop.interface icon-theme "$ICON_NAME"

# 5. Apply GNOME Shell theme (Quick Settings & Top Bar) via User Themes extension
USER_THEME_UUID="user-theme@gnome-shell-extensions.gcampax.github.com"
if gnome-extensions list 2>/dev/null | grep -qx "$USER_THEME_UUID"; then
  gnome-extensions enable "$USER_THEME_UUID" 2>/dev/null || true
  # Compile schema lookup path if needed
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
  echo "==> Applied and live-reloaded GNOME Shell theme ($THEME_NAME)!"
else
  echo ""
  echo "NOTE: The 'User Themes' GNOME Shell extension is not installed yet."
  echo "To apply the Obsidian-Gold marble look to Quick Settings & the Top Bar, run:"
  echo "  sudo apt install gnome-shell-extensions"
  echo "Then log out & back in (or enable 'User Themes' in Extensions), and run ./install.sh again."
fi

echo ""
echo "==> Done! Reopen Files (nautilus -q) to see the updated GTK4 + folder icons."
