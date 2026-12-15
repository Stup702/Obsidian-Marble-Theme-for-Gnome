#!/usr/bin/env bash
set -euo pipefail

DEST_GRES="/usr/local/share/gnome-shell/theme/obsidian-gold-gdm.gresource"

if [ "$(id -u)" -ne 0 ]; then
  exec sudo "$0" "$@"
fi

echo "==> Reverting Lock & Login (GDM) theme back to stock Ubuntu Yaru..."
update-alternatives --remove gdm-theme.gresource "$DEST_GRES" 2>/dev/null || true
update-alternatives --auto gdm-theme.gresource
rm -f "$DEST_GRES"

echo "==> Reverted cleanly to stock Ubuntu GDM/Lock Screen!"
