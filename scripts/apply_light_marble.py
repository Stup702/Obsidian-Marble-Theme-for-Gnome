#!/usr/bin/env python3
"""
Slice and gently calibrate the photorealistic Italian Calacatta Gold white marble slab
for the Obsidian-Gold-Light GNOME 46 theme (preserving 100% real stone grain & warm alabaster tone).
"""

import os
import shutil
import numpy as np
from PIL import Image, ImageEnhance

ROOT = "/home/stup/Themes for gnome"
SRC_ARTIFACT = "/home/stup/.gemini/antigravity-cli/brain/4f7c642a-88ce-40a5-afc5-0132b75f156f/calacatta_gold_marble_1797743968776.jpg"
SRC_LOCAL = os.path.join(ROOT, "assets_src", "calacatta-gold-real.jpg")


def crop_to_aspect(img, target_w, target_h):
    sw, sh = img.size
    tr, sr = target_w / float(target_h), sw / float(sh)
    if sr > tr:
        nw = int(round(sh * tr))
        x0 = (sw - nw) // 2
        c = img.crop((x0, 0, x0 + nw, sh))
    else:
        nh = int(round(sw / tr))
        y0 = (sh - nh) // 2
        c = img.crop((0, y0, sw, y0 + nh))
    return c.resize((target_w, target_h), Image.Resampling.LANCZOS)


def calibrate_calacatta(pil_img, gold_boost=1.35, contrast=1.08, brightness=1.0):
    """
    Crisp Statuario / Gallery Pearl-White grading:
    Neutralize warm beige/cream cast into cool pearl-white (#f4f5f7) with charcoal-silver
    mineral veins and clean metallic champagne gold threads (zero ceramic/beige tint).
    """
    arr = np.asarray(pil_img.convert("RGB"), dtype=np.float32) / 255.0
    r, g, b = arr[..., 0], arr[..., 1], arr[..., 2]
    lum = 0.299 * r + 0.587 * g + 0.114 * b

    # Separate distinct gold mineral veins from neutral/warm stone field
    warmth = np.clip((r - b) - 0.04, 0.0, 1.0)
    gold_mask = np.clip((warmth - 0.045) * 10.0, 0.0, 1.0)

    # Cool pearl-white & silver-charcoal stone base
    cool_r = lum * 0.992
    cool_g = lum * 0.998
    cool_b = np.clip(lum * 1.012, 0.0, 1.0)

    # Clean champagne gold veins (boosted clarity without muddy brown shift)
    g_lift = 0.04 * (gold_boost - 1.0)
    gold_r = np.clip(lum * 1.06 + 0.04 + g_lift, 0.0, 1.0)
    gold_g = np.clip(lum * 0.94 + g_lift * 0.4, 0.0, 1.0)
    gold_b = np.clip(lum * 0.72 - g_lift * 0.6, 0.0, 1.0)

    out_r = cool_r * (1.0 - gold_mask) + gold_r * gold_mask
    out_g = cool_g * (1.0 - gold_mask) + gold_g * gold_mask
    out_b = cool_b * (1.0 - gold_mask) + gold_b * gold_mask

    res = np.stack([out_r, out_g, out_b], axis=-1)
    res = np.clip((res - 0.02) / 0.96, 0.0, 1.0)
    out = Image.fromarray((res * 255.0).astype(np.uint8), mode="RGB")
    if contrast != 1.0:
        out = ImageEnhance.Contrast(out).enhance(contrast)
    if brightness != 1.0:
        out = ImageEnhance.Brightness(out).enhance(brightness)
    return out


def main():
    os.makedirs(os.path.dirname(SRC_LOCAL), exist_ok=True)
    if os.path.exists(SRC_ARTIFACT) and not os.path.exists(SRC_LOCAL):
        shutil.copy2(SRC_ARTIFACT, SRC_LOCAL)

    raw = Image.open(SRC_LOCAL).convert("RGB")
    sw, sh = raw.size
    print(f"Loaded photoreal Calacatta Gold slab: {sw}x{sh}")

    light_root = os.path.join(ROOT, "Obsidian-Gold-Light")
    gdm_dir = os.path.join(light_root, "gdm")
    shell_assets = os.path.join(light_root, "gnome-shell", "assets")
    gtk4_assets = os.path.join(light_root, "gtk-4.0", "assets")
    gtk3_assets = os.path.join(light_root, "gtk-3.0", "assets")
    for d in (gdm_dir, shell_assets, gtk4_assets, gtk3_assets):
        os.makedirs(d, exist_ok=True)

    # 1. 16:10 GDM Login / Lock Screen backdrop (1920x1200)
    lock_bg = calibrate_calacatta(crop_to_aspect(raw, 1920, 1200), gold_boost=1.45, contrast=1.06, brightness=0.99)
    lock_path = os.path.join(gdm_dir, "lockscreen-marble-16x10.png")
    lock_bg.save(lock_path, optimize=True)
    print(f"Saved 16:10 Calacatta lockscreen: {lock_path} ({os.path.getsize(lock_path) // 1024} KB)")

    # 2. Quick Settings portrait slab (540x960 — rotated so rich dove-grey + gold veins frame the pills!)
    rot = raw.transpose(Image.Transpose.ROTATE_90)
    qs_slab = calibrate_calacatta(crop_to_aspect(rot, 540, 960), gold_boost=1.55, contrast=1.07, brightness=0.99)
    qs_path = os.path.join(shell_assets, "quick-settings-marble.png")
    qs_slab.save(qs_path, optimize=True)
    print(f"Saved Quick Settings Calacatta slab: {qs_path} ({os.path.getsize(qs_path) // 1024} KB)")

    # 3. Full-width 1920x48 Top Bar strip (calm alabaster + subtle veins so dark ink text pops crisply)
    band_h = max(48, int(sh * 0.085))
    panel_crop = raw.crop((0, int(sh * 0.05), sw, int(sh * 0.05) + band_h)).resize((1920, 48), Image.Resampling.LANCZOS)
    panel_img = calibrate_calacatta(panel_crop, gold_boost=1.30, contrast=1.02, brightness=1.02)
    panel_path = os.path.join(shell_assets, "panel-marble.png")
    panel_img.save(panel_path, optimize=True)
    print(f"Saved Top Bar Calacatta strip: {panel_path} ({os.path.getsize(panel_path) // 1024} KB)")

    # 4. GTK4 & GTK3 Headerbar (1920x72)
    hdr_h = max(72, int(sh * 0.11))
    hdr_crop = raw.crop((0, int(sh * 0.12), sw, int(sh * 0.12) + hdr_h)).resize((1920, 72), Image.Resampling.LANCZOS)
    hdr_img = calibrate_calacatta(hdr_crop, gold_boost=1.35, contrast=1.03, brightness=1.01)
    hdr_img.save(os.path.join(gtk4_assets, "header-marble.png"), optimize=True)
    hdr_img.save(os.path.join(gtk3_assets, "header-marble.png"), optimize=True)

    # 5. GTK4 & GTK3 400px Sidebar slab (400x1344 — full 1:1 native height of rotated slab, zero repeat seam on 16:10!)
    sb_slab = calibrate_calacatta(
        rot.crop((50, 0, 450, rot.size[1])),
        gold_boost=1.38,
        contrast=1.04,
        brightness=1.00,
    )
    sb_slab.save(os.path.join(gtk4_assets, "sidebar-marble.png"), optimize=True)
    sb_slab.save(os.path.join(gtk3_assets, "sidebar-marble.png"), optimize=True)
    print("Saved GTK4/GTK3 Calacatta headerbar & 400x1344 sidebar assets.")


if __name__ == "__main__":
    main()
