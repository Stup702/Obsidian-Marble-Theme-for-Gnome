#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MODE="real"
ORIG_ARGS=("$@")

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
      echo "Usage: sudo $0 [--mode real|smoky|light]"
      echo "  real   Dark photorealistic Italian Nero Portoro marble (default)"
      echo "  smoky  Dark procedural smoky kintsugi obsidian marble"
      echo "  light  Light photorealistic Italian Calacatta Gold white marble"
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
    SRC_GRES="$SCRIPT_DIR/Obsidian-Gold/variants/$MODE/obsidian-gold-gdm.gresource"
    ;;
  light)
    SRC_GRES="$SCRIPT_DIR/Obsidian-Gold-Light/gdm/obsidian-gold-light-gdm.gresource"
    ;;
  *)
    echo "Error: Unknown mode '$MODE' (valid: real, smoky, light)."
    exit 1
    ;;
esac

DEST_DIR="/usr/local/share/gnome-shell/theme"
DEST_GRES="$DEST_DIR/obsidian-gold-gdm.gresource"

if [ ! -f "$SRC_GRES" ]; then
  echo "Error: $SRC_GRES not found."
  exit 1
fi

if [ "$(id -u)" -ne 0 ]; then
  echo "This script needs sudo to register the GDM/Login Screen alternative."
  exec sudo "$0" "${ORIG_ARGS[@]}"
fi

echo "==> Installing Obsidian-Gold 16:10 Login (GDM) theme (mode: $MODE) via update-alternatives..."
mkdir -p "$DEST_DIR"
cp "$SRC_GRES" "$DEST_GRES"
chmod 644 "$DEST_GRES"

update-alternatives --install \
  /usr/share/gnome-shell/gdm-theme.gresource \
  gdm-theme.gresource \
  "$DEST_GRES" \
  200

update-alternatives --set gdm-theme.gresource "$DEST_GRES"

echo "==> Done! Mode '$MODE' active for GDM Login Screen (log out or reboot to see it)."
echo "    Switch modes: sudo \"$SCRIPT_DIR/install-gdm.sh\" --mode real|smoky|light"
echo "    Revert to stock Ubuntu: sudo \"$SCRIPT_DIR/uninstall-gdm.sh\""
