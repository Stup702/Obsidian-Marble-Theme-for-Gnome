#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC_GRES="$SCRIPT_DIR/Obsidian-Gold/gdm/obsidian-gold-gdm.gresource"
DEST_DIR="/usr/local/share/gnome-shell/theme"
DEST_GRES="$DEST_DIR/obsidian-gold-gdm.gresource"

if [ ! -f "$SRC_GRES" ]; then
  echo "Error: $SRC_GRES not found. Run scripts/build_gdm.py first."
  exit 1
fi

if [ "$(id -u)" -ne 0 ]; then
  echo "This script needs sudo to register the GDM/Lock Screen alternative."
  exec sudo "$0" "$@"
fi

echo "==> Installing Obsidian-Gold 16:10 Lock & Login (GDM) theme via update-alternatives..."
mkdir -p "$DEST_DIR"
cp "$SRC_GRES" "$DEST_GRES"
chmod 644 "$DEST_GRES"

update-alternatives --install \
  /usr/share/gnome-shell/gdm-theme.gresource \
  gdm-theme.gresource \
  "$DEST_GRES" \
  200

update-alternatives --set gdm-theme.gresource "$DEST_GRES"

echo "==> Done! Lock your screen (Super+L) or log out / reboot to see the Obsidian-Gold 16:10 Lock & Login screen."
echo "    To revert cleanly anytime, run: sudo \"$SCRIPT_DIR/uninstall-gdm.sh\""
