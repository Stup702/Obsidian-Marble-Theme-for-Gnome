#!/usr/bin/env bash
set -euo pipefail

THEME_NAME="Obsidian-Gold"
ICON_NAME="Obsidian-Gold-Icons"
GTK4_CONFIG="$HOME/.config/gtk-4.0"
BACKUP_DIR="$HOME/.config/obsidian-gold-backup"

echo "==> Reverting $THEME_NAME and restoring previous settings..."

# Remove GTK4 symlinks
for item in gtk.css gtk-dark.css assets; do
  if [ -L "$GTK4_CONFIG/$item" ]; then
    rm -f "$GTK4_CONFIG/$item"
  fi
done

# Restore backup if available
if [ -d "$BACKUP_DIR" ]; then
  for item in gtk.css gtk-dark.css assets; do
    if [ -e "$BACKUP_DIR/$item" ]; then
      cp -a "$BACKUP_DIR/$item" "$GTK4_CONFIG/"
    fi
  done
  if [ -f "$BACKUP_DIR/prev-gtk-theme.txt" ]; then
    gsettings set org.gnome.desktop.interface gtk-theme "$(tr -d "'" < "$BACKUP_DIR/prev-gtk-theme.txt")" || true
  else
    gsettings set org.gnome.desktop.interface gtk-theme 'Yaru-dark' || true
  fi
  if [ -f "$BACKUP_DIR/prev-icon-theme.txt" ]; then
    gsettings set org.gnome.desktop.interface icon-theme "$(tr -d "'" < "$BACKUP_DIR/prev-icon-theme.txt")" || true
  else
    gsettings set org.gnome.desktop.interface icon-theme 'Yaru' || true
  fi
  if [ -f "$BACKUP_DIR/prev-shell-theme.txt" ]; then
    gsettings set org.gnome.shell.extensions.user-theme name "$(tr -d "'" < "$BACKUP_DIR/prev-shell-theme.txt")" 2>/dev/null || true
  else
    gsettings set org.gnome.shell.extensions.user-theme name '' 2>/dev/null || true
  fi
  rm -rf "$BACKUP_DIR"
else
  gsettings set org.gnome.desktop.interface gtk-theme 'Yaru-dark' || true
  gsettings set org.gnome.desktop.interface icon-theme 'Yaru' || true
  gsettings set org.gnome.shell.extensions.user-theme name '' 2>/dev/null || true
fi

# Disable & remove Quick Settings live theme sync service if present
if command -v systemctl >/dev/null 2>&1; then
  systemctl --user disable --now obsidian-gold-theme-sync.service 2>/dev/null || true
fi
rm -f "$HOME/.config/systemd/user/obsidian-gold-theme-sync.service" "$HOME/.local/bin/obsidian-gold-sync.sh"
if command -v systemctl >/dev/null 2>&1; then
  systemctl --user daemon-reload 2>/dev/null || true
fi

rm -rf "$HOME/.local/share/themes/$THEME_NAME" "$HOME/.themes/$THEME_NAME" \
       "$HOME/.local/share/themes/Obsidian-Gold-Light" "$HOME/.themes/Obsidian-Gold-Light" \
       "$HOME/.local/share/icons/$ICON_NAME"
echo "==> Reverted cleanly! Reopen Files (nautilus -q) to refresh."
