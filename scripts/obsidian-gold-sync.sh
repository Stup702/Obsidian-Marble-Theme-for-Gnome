#!/usr/bin/env bash
# Automatically syncs Obsidian-Gold (Dark Nero Portoro) <-> Obsidian-Gold-Light (Calacatta Gold)
# whenever the native GNOME Quick Settings "Dark Style" toggle is clicked.
set -uo pipefail

THEMES_DIR="$HOME/.local/share/themes"
GTK4_CONFIG="$HOME/.config/gtk-4.0"
USER_THEME_UUID="user-theme@gnome-shell-extensions.gcampax.github.com"

find_schema_dir() {
  for candidate in \
    "$HOME/.local/share/gnome-shell/extensions/$USER_THEME_UUID/schemas" \
    "/usr/share/gnome-shell/extensions/$USER_THEME_UUID/schemas" \
    "/usr/share/glib-2.0/schemas"; do
    if [ -f "$candidate/gschemas.compiled" ] && grep -q "user-theme" "$candidate/gschemas.compiled" 2>/dev/null; then
      echo "$candidate"
      return 0
    fi
  done
  return 1
}

LAST_THEME=""
INITIAL=1

apply_for_scheme() {
  local raw="$1"
  local theme=""
  if [[ "$raw" == *"prefer-dark"* ]]; then
    theme="Obsidian-Gold"
  else
    theme="Obsidian-Gold-Light"
  fi

  [ -d "$THEMES_DIR/$theme" ] || return 0
  if [ "$INITIAL" -eq 0 ] && [ "$theme" = "$LAST_THEME" ]; then
    return 0
  fi

  # 1. Swap ~/.config/gtk-4.0 symlinks for Libadwaita apps
  mkdir -p "$GTK4_CONFIG"
  ln -sfn "$THEMES_DIR/$theme/gtk-4.0/override.css" "$GTK4_CONFIG/gtk.css"
  ln -sfn "$THEMES_DIR/$theme/gtk-4.0/override.css" "$GTK4_CONFIG/gtk-dark.css"
  ln -sfn "$THEMES_DIR/$theme/gtk-4.0/assets" "$GTK4_CONFIG/assets"

  # 2. Switch GTK theme (live-reloads GTK3 apps, Transmission & mutter-x11-frames!)
  local cur_gtk
  cur_gtk="$(gsettings get org.gnome.desktop.interface gtk-theme 2>/dev/null || true)"
  if [ "$cur_gtk" != "'$theme'" ]; then
    gsettings set org.gnome.desktop.interface gtk-theme "$theme" 2>/dev/null || true
  fi

  # 3. Switch GNOME Shell theme (live-reloads Top Bar & Quick Settings marble!)
  local schema_dir=""
  schema_dir="$(find_schema_dir || true)"
  if [ -n "$schema_dir" ]; then
    local cur_shell
    cur_shell="$(gsettings --schemadir "$schema_dir" get org.gnome.shell.extensions.user-theme name 2>/dev/null || true)"
    if [ "$cur_shell" != "'$theme'" ]; then
      gsettings --schemadir "$schema_dir" set org.gnome.shell.extensions.user-theme name "$theme" 2>/dev/null || true
    fi
  else
    gsettings set org.gnome.shell.extensions.user-theme name "$theme" 2>/dev/null || true
  fi

  # 4. On actual user toggle (not initial boot), flush Nautilus's persistent background
  #    service so Files picks up the swapped ~/.config/gtk-4.0/gtk.css immediately next launch.
  if [ "$INITIAL" -eq 0 ] && command -v nautilus >/dev/null 2>&1; then
    if pgrep -u "$USER" -x nautilus >/dev/null 2>&1; then
      nautilus -q >/dev/null 2>&1 || true
    fi
  fi

  LAST_THEME="$theme"
  INITIAL=0
}

# Sync once on startup, then watch event-driven (0% CPU while idle)
apply_for_scheme "$(gsettings get org.gnome.desktop.interface color-scheme 2>/dev/null || echo 'prefer-dark')"

exec gsettings monitor org.gnome.desktop.interface color-scheme | while IFS= read -r line; do
  apply_for_scheme "$line"
done
