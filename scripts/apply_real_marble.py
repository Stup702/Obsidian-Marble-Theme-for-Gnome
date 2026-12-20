#!/usr/bin/env python3
"""
Slice, calibrate, and seamlessly tile the photorealistic Italian Nero Portoro
black-and-gold marble slab across the entire Obsidian-Gold theme:
  - 16:10 (1920x1200) Lock / GDM Login screen backdrop
  - Seamless 512x512 Quick Settings marble tile
  - Full-width 1920x48 Top Bar marble strip
  - GTK4/GTK3 Headerbar (1920x72) & seamless Sidebar (256x512) marble tiles
"""

import os
import sys
import shutil
import numpy as np
from PIL import Image, ImageEnhance

ROOT = "/home/stup/Themes for gnome"
SRC_ARTIFACT = "/home/stup/.gemini/antigravity-cli/brain/4f7c642a-88ce-40a5-afc5-0132b75f156f/nero_portoro_real_1797367908555.jpg"
SRC_LOCAL = os.path.join(ROOT, "assets_src", "nero-portoro-real.jpg")


def calibrate_obsidian(img, black_lift=0.0, gamma=1.18, sat=1.12, contrast=1.14, brightness=0.92):
    """Deepen the stone blacks slightly so UI text stays crisp while gold veins stay gleaming."""
    arr = np.asarray(img.convert("RGB"), dtype=np.float32) / 255.0
    # Slight S-curve / gamma darken on shadows while preserving bright gold specular veins
    arr = np.clip((arr - black_lift) / max(1e-4, 1.0 - black_lift), 0.0, 1.0)
    arr = np.power(arr, gamma)
    out = Image.fromarray(np.clip(arr * 255.0, 0, 255).astype(np.uint8), mode="RGB")
    out = ImageEnhance.Contrast(out).enhance(contrast)
    out = ImageEnhance.Color(out).enhance(sat)
    out = ImageEnhance.Brightness(out).enhance(brightness)
    return out


def make_seamless_tile(crop_img, size, blend_frac=0.22):
    """
    Create a seamless tileable texture from a real stone photo using offset-and-crossfade
    along both axes (preserves real stone grain & fractures with zero hard seam).
    """
    w, h = size
    # Resize with margin so we can offset & smoothly crossfade the wrapped borders
    im = crop_img.resize((w, h), Image.Resampling.LANCZOS).convert("RGB")
    a = np.asarray(im, dtype=np.float32)

    # Half-shifted version puts original seams in the center where we blend over them
    b = np.roll(np.roll(a, h // 2, axis=0), w // 2, axis=1)

    # Smooth diamond/cosine weight: 1 near center of `a`, 0 near edges of `a` (so edges match seamlessly!)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    wx = np.sin(np.pi * xx / float(w))
    wy = np.sin(np.pi * yy / float(h))
    # Sharpen transition so the middle keeps 100% crisp unblended stone fractures
    m = np.clip(np.power(wx * wy, 0.55) * 1.35, 0.0, 1.0)[..., None]

    blended = a * m + b * (1.0 - m)
    return Image.fromarray(np.clip(blended, 0, 255).astype(np.uint8), mode="RGB")


def crop_to_aspect(img, target_w, target_h):
    sw, sh = img.size
    target_ratio = target_w / float(target_h)
    src_ratio = sw / float(sh)
    if src_ratio > target_ratio:
        # Source is wider (16:9 -> 16:10): center-crop horizontally
        new_w = int(round(sh * target_ratio))
        x0 = (sw - new_w) // 2
        cropped = img.crop((x0, 0, x0 + new_w, sh))
    else:
        new_h = int(round(sw / target_ratio))
        y0 = (sh - new_h) // 2
        cropped = img.crop((0, y0, sw, y0 + new_h))
    return cropped.resize((target_w, target_h), Image.Resampling.LANCZOS)


def main():
    os.makedirs(os.path.dirname(SRC_LOCAL), exist_ok=True)
    if os.path.exists(SRC_ARTIFACT):
        shutil.copy2(SRC_ARTIFACT, SRC_LOCAL)

    raw = Image.open(SRC_LOCAL).convert("RGB")
    sw, sh = raw.size
    print(f"Loaded real Nero Portoro slab: {sw}x{sh}")

    # 1. 16:10 Lock / GDM Login Backdrop (1920x1200)
    gdm_dir = os.path.join(ROOT, "Obsidian-Gold", "gdm")
    os.makedirs(gdm_dir, exist_ok=True)
    lock_bg = crop_to_aspect(raw, 1920, 1200)
    lock_bg = calibrate_obsidian(lock_bg, black_lift=0.015, gamma=1.18, sat=1.15, contrast=1.12, brightness=0.92)
    lock_path = os.path.join(gdm_dir, "lockscreen-marble-16x10.png")
    lock_bg.save(lock_path, optimize=True)
    print(f"Saved 16:10 real marble lockscreen: {lock_path} ({os.path.getsize(lock_path) // 1024} KB)")

    # 2. Quick Settings pure un-blended real stone slab (540x960 — covers full width & expanded dropdowns with ZERO seam!)
    shell_assets = os.path.join(ROOT, "Obsidian-Gold", "gnome-shell", "assets")
    gtk4_assets = os.path.join(ROOT, "Obsidian-Gold", "gtk-4.0", "assets")
    gtk3_assets = os.path.join(ROOT, "Obsidian-Gold", "gtk-3.0", "assets")
    for d in (shell_assets, gtk4_assets, gtk3_assets):
        os.makedirs(d, exist_ok=True)

    # Rotate the dramatic high-res Nero Portoro slab 90 degrees so the natural diagonal gold veins
    # sweep cleanly from top to bottom across the tall 540x960 Quick Settings panel (100% un-blended real stone!)
    rot = raw.transpose(Image.Transpose.ROTATE_90)  # 756 x 1344 portrait real marble!
    qs_slab = crop_to_aspect(rot, 540, 960)
    qs_slab = calibrate_obsidian(qs_slab, black_lift=0.02, gamma=1.22, sat=1.18, contrast=1.14, brightness=0.90)
    qs_path = os.path.join(shell_assets, "quick-settings-marble.png")
    qs_slab.save(qs_path, optimize=True)
    print(f"Saved Quick Settings pure real marble slab: {qs_path} ({os.path.getsize(qs_path) // 1024} KB)")

    # 3. Full-width 1920x48 Top Bar strip (upper subtle veined band, darkened slightly so white text pops)
    band_h = max(48, int(sh * 0.085))
    panel_crop = raw.crop((0, int(sh * 0.04), sw, int(sh * 0.04) + band_h)).resize((1920, 48), Image.Resampling.LANCZOS)
    panel_img = calibrate_obsidian(panel_crop, black_lift=0.025, gamma=1.32, sat=1.08, contrast=1.10, brightness=0.76)
    panel_path = os.path.join(shell_assets, "panel-marble.png")
    panel_img.save(panel_path, optimize=True)
    print(f"Saved Top Bar real marble strip: {panel_path} ({os.path.getsize(panel_path) // 1024} KB)")

    # 4. GTK4 & GTK3 Headerbar (1920x72)
    hdr_h = max(72, int(sh * 0.11))
    hdr_crop = raw.crop((0, int(sh * 0.12), sw, int(sh * 0.12) + hdr_h)).resize((1920, 72), Image.Resampling.LANCZOS)
    hdr_img = calibrate_obsidian(hdr_crop, black_lift=0.02, gamma=1.28, sat=1.08, contrast=1.10, brightness=0.78)
    hdr_img.save(os.path.join(gtk4_assets, "header-marble.png"), optimize=True)
    hdr_img.save(os.path.join(gtk3_assets, "header-marble.png"), optimize=True)

    # 5. GTK4 & GTK3 Sidebar pure real marble strip (400x1344 — full 1:1 native height of rotated slab, zero repeat seam on 16:10!)
    sb_slab = rot.crop((50, 0, 450, rot.size[1]))
    sb_slab = calibrate_obsidian(sb_slab, black_lift=0.025, gamma=1.30, sat=1.08, contrast=1.10, brightness=0.76)
    sb_slab.save(os.path.join(gtk4_assets, "sidebar-marble.png"), optimize=True)
    sb_slab.save(os.path.join(gtk3_assets, "sidebar-marble.png"), optimize=True)
    real_variant_dir = os.path.join(ROOT, "Obsidian-Gold", "variants", "real")
    if os.path.isdir(real_variant_dir):
        sb_slab.save(os.path.join(real_variant_dir, "sidebar-marble.png"), optimize=True)
    print("Saved GTK4/GTK3 real marble headerbar & 400x1344 sidebar assets.")

    # Render updated 16:10 Lock Screen preview
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    import build_gdm
    build_gdm.render_lockscreen_preview(lock_bg)


if __name__ == "__main__":
    main()
