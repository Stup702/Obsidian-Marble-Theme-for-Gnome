#!/usr/bin/env python3
"""
True mathematically seamless (periodic X/Y) Nero Portoro Obsidian & Shiny Gold Marbling
texture generator for the Obsidian-Gold GNOME 46 theme.

Because textures tile seamlessly with ZERO hard edges at any width or height,
GNOME Shell can use `background-repeat: repeat` without `background-size: cover`
(zero CPU rescaling, zero cut-off edges even when dropdowns expand!).
"""

import os
import numpy as np
from PIL import Image, ImageFilter


def smoothstep(t):
    return t * t * t * (t * (t * 6.0 - 15.0) + 10.0)


def periodic_noise_2d(x, y, px, py, seed=0):
    """2D value noise that wraps seamlessly with integer period (px, py)."""
    rng = np.random.default_rng(seed)
    grid = rng.uniform(0.0, 1.0, size=(py, px)).astype(np.float32)

    xi = np.floor(x).astype(np.int32)
    yi = np.floor(y).astype(np.int32)
    xf = x - xi
    yf = y - yi

    x0 = np.mod(xi, px)
    x1 = np.mod(xi + 1, px)
    y0 = np.mod(yi, py)
    y1 = np.mod(yi + 1, py)

    u = smoothstep(xf)
    v = smoothstep(yf)

    n00 = grid[y0, x0]
    n10 = grid[y0, x1]
    n01 = grid[y1, x0]
    n11 = grid[y1, x1]

    nx0 = n00 * (1.0 - u) + n10 * u
    nx1 = n01 * (1.0 - u) + n11 * u
    return nx0 * (1.0 - v) + nx1 * v


def periodic_fbm(u, v, base_px, base_py, octaves=6, gain=0.5, seed=0):
    """Multi-octave periodic fBm over normalized [0, 1) coordinates (u, v)."""
    val = np.zeros_like(u, dtype=np.float32)
    amp = 0.5
    norm = 0.0
    for i in range(octaves):
        mul = 1 << i  # power-of-2 integer frequency keeps strict seamless periodicity
        px = max(2, base_px * mul)
        py = max(2, base_py * mul)
        val += amp * periodic_noise_2d(u * px, v * py, px, py, seed=seed + i * 37)
        norm += amp
        amp *= gain
    return val / norm


def generate_seamless_obsidian_gold(
    width,
    height,
    seed=112,
    base_px=2,
    base_py=2,
    gold_intensity=1.05,
    vein_sharpness=26.0,
    sparsity=0.48,
    speck_density=1.0,
    dark_floor=(7, 8, 11),
    stone_hi=(17, 19, 25),
):
    """Synthesize a strictly tileable obsidian-and-shiny-gold marble texture."""
    yy, xx = np.mgrid[0:height, 0:width].astype(np.float32)
    u = xx / float(width)
    v = yy / float(height)

    # Diagonal shear using integer periods keeps strict X and Y seamlessness!
    du = (u + v) % 1.0
    dv = (v - u * 0.0 + u) % 1.0  # keep orthogonal basis via shear below
    su = (u + v) % 1.0
    sv = (v - u) % 1.0

    # Double domain warp in periodic space
    w1x = periodic_fbm(su, sv, base_px, base_py, octaves=5, seed=seed + 10)
    w1y = periodic_fbm(su, sv, base_px, base_py, octaves=5, seed=seed + 20)

    wx = (su + (w1x - 0.5) * 0.42) % 1.0
    wy = (sv + (w1y - 0.5) * 0.42) % 1.0

    w2x = periodic_fbm(wx, wy, base_px * 2, base_py * 2, octaves=5, seed=seed + 30)
    w2y = periodic_fbm(wx, wy, base_px * 2, base_py * 2, octaves=5, seed=seed + 40)

    fx = (wx + (w2x - 0.5) * 0.20) % 1.0
    fy = (wy + (w2y - 0.5) * 0.20) % 1.0

    # --- 1. Pure deep obsidian stone base ---
    stone_grain = periodic_fbm(fx, fy, base_px * 2, base_py * 2, octaves=5, seed=seed + 50)
    stone_fine = periodic_fbm(u, v, base_px * 8, base_py * 8, octaves=3, seed=seed + 60)
    smoke = np.clip((stone_grain - 0.44) * 1.7, 0.0, 1.0) * 0.72 + stone_fine * 0.16

    base = np.zeros((height, width, 3), dtype=np.float32)
    for c in range(3):
        base[..., c] = dark_floor[c] + smoke * (stone_hi[c] - dark_floor[c])

    # Subtle cool graphite mineral wisps inside obsidian
    slate_ridge = 1.0 - np.abs(2.0 * periodic_fbm(fx, fy, base_px * 2, base_py * 2, octaves=5, seed=seed + 70) - 1.0)
    slate_vein = np.power(np.clip(slate_ridge, 0.0, 1.0), 16.0) * 0.18
    base[..., 0] += slate_vein * 34.0
    base[..., 1] += slate_vein * 38.0
    base[..., 2] += slate_vein * 48.0

    # --- 2. Sparse, crisp shiny gold veins ---
    field1 = periodic_fbm(fx, fy, base_px, base_py, octaves=6, seed=seed + 100)
    pinch1_m = periodic_fbm(su, sv, base_px * 2, base_py * 2, octaves=4, seed=seed + 110)
    pinch1 = np.clip((pinch1_m - sparsity) * 3.5, 0.0, 1.0)

    dist1 = np.abs(field1 - 0.50) * 2.0
    vein1_rib = np.exp(-np.power(dist1 * vein_sharpness, 1.55)) * pinch1
    vein1_core = np.exp(-np.power(dist1 * (vein_sharpness * 2.3), 1.65)) * pinch1
    vein1_glow = np.exp(-np.power(dist1 * (vein_sharpness * 0.44), 1.35)) * pinch1 * 0.20

    # Secondary delicate branching threads
    field2 = periodic_fbm(fx, fy, base_px * 2, base_py * 2, octaves=6, seed=seed + 130)
    pinch2_m = periodic_fbm(su, sv, base_px * 2, base_py * 2, octaves=4, seed=seed + 140)
    pinch2 = np.clip((pinch2_m - (sparsity + 0.05)) * 3.9, 0.0, 1.0)
    dist2 = np.abs(field2 - 0.505) * 2.0
    vein2_rib = np.exp(-np.power(dist2 * (vein_sharpness * 1.55), 1.55)) * pinch2 * 0.82
    vein2_core = np.exp(-np.power(dist2 * (vein_sharpness * 3.0), 1.65)) * pinch2 * 0.88
    vein2_glow = np.exp(-np.power(dist2 * (vein_sharpness * 0.55), 1.35)) * pinch2 * 0.14

    vein_ribbon = np.clip(vein1_rib + vein2_rib, 0.0, 1.0)
    vein_core = np.clip(vein1_core + vein2_core, 0.0, 1.0)
    vein_glow = np.clip(vein1_glow + vein2_glow, 0.0, 1.0)

    # --- 3. Metallic 24k gold specular catchlight (periodic gradient via np.roll!) ---
    micro_glint = periodic_fbm(u, v, base_px * 16, base_py * 16, octaves=3, seed=seed + 200)
    h_field = vein_ribbon * 0.6 + vein_core * 1.0 + micro_glint * 0.16 * vein_ribbon
    gx = 0.5 * (np.roll(h_field, -1, axis=1) - np.roll(h_field, 1, axis=1))
    gy = 0.5 * (np.roll(h_field, -1, axis=0) - np.roll(h_field, 1, axis=0))

    spec_catch = np.clip((-gx * 0.78 - gy * 0.62) * 6.0 + 0.42, 0.0, 1.0)
    shimmer_wave = 0.5 + 0.5 * np.sin(2.0 * np.pi * (u * 2.0 + v * 2.0 + w1x * 1.2))
    glint_peak = np.power(np.clip(spec_catch * 0.65 + shimmer_wave * 0.35 + micro_glint * 0.22, 0.0, 1.0), 1.35)

    deep_gold = np.array([138.0, 98.0, 32.0], dtype=np.float32)
    satin_gold = np.array([224.0, 180.0, 78.0], dtype=np.float32)
    bright_gold = np.array([255.0, 244.0, 198.0], dtype=np.float32)

    glow_a = np.clip(vein_glow * 0.45 * gold_intensity, 0.0, 0.62)[..., None]
    img = base * (1.0 - glow_a) + deep_gold * glow_a

    rib_mix = np.clip(glint_peak * 0.85, 0.0, 1.0)[..., None]
    rib_rgb = deep_gold * (1.0 - rib_mix) + satin_gold * rib_mix
    rib_a = np.clip(vein_ribbon * 0.90 * gold_intensity, 0.0, 0.95)[..., None]
    img = img * (1.0 - rib_a) + rib_rgb * rib_a

    hi_mix = np.clip((glint_peak - 0.32) * 1.6, 0.0, 1.0)[..., None]
    core_rgb = satin_gold * (1.0 - hi_mix) + bright_gold * hi_mix
    core_a = np.clip(vein_core * 0.98 * gold_intensity, 0.0, 1.0)[..., None]
    img = img * (1.0 - core_a) + core_rgb * core_a

    # --- 4. Sprinkled fine gold-leaf specks clustered near veins ---
    if speck_density > 0:
        rng = np.random.default_rng(seed + 777)
        near_vein = np.clip(vein_glow * 3.8 + vein_ribbon * 1.5 + 0.025, 0.0, 1.0)
        rand_grid = rng.uniform(0.0, 1.0, size=(height, width)).astype(np.float32)
        thresh = 1.0 - (0.0009 * speck_density * near_vein)
        specks = (rand_grid > thresh).astype(np.float32)
        if np.any(specks > 0):
            s_img = Image.fromarray((specks * 255).astype(np.uint8), mode="L")
            s_blur = np.array(s_img.filter(ImageFilter.GaussianBlur(radius=0.75)), dtype=np.float32) / 255.0
            s_bright = np.clip(specks * 0.95 + s_blur * 1.35, 0.0, 1.0)[..., None] * gold_intensity
            fleck_rgb = np.array([255.0, 234.0, 158.0], dtype=np.float32)
            img = np.clip(img + fleck_rgb * s_bright * 0.78, 0.0, 255.0)

    return Image.fromarray(img.astype(np.uint8), mode="RGB")


def main():
    root = "/home/stup/Themes for gnome/Obsidian-Gold"
    shell_assets = os.path.join(root, "gnome-shell", "assets")
    gtk4_assets = os.path.join(root, "gtk-4.0", "assets")
    gtk3_assets = os.path.join(root, "gtk-3.0", "assets")
    for d in (shell_assets, gtk4_assets, gtk3_assets):
        os.makedirs(d, exist_ok=True)

    print("Generating seamless 512x512 Quick Settings obsidian-gold marble tile...")
    qs_img = generate_seamless_obsidian_gold(
        width=512,
        height=512,
        seed=127,
        base_px=2,
        base_py=2,
        gold_intensity=1.02,
        vein_sharpness=25.0,
        sparsity=0.49,
        speck_density=0.95,
        dark_floor=(7, 8, 11),
        stone_hi=(16, 18, 24),
    )
    qs_img.save(os.path.join(shell_assets, "quick-settings-marble.png"), optimize=True)

    print("Generating isotropic seamless 1024x48 Top Bar obsidian-gold marble tile...")
    # Generate at 1024x256 with base_px=4, base_py=1 (exact 256x256 square cells -> zero horizontal stretching!)
    # Then crop a 48px band (taller than the ~32px panel, strictly seamless horizontally across X!)
    panel_full = generate_seamless_obsidian_gold(
        width=1024,
        height=256,
        seed=239,
        base_px=4,
        base_py=1,
        gold_intensity=0.72,
        vein_sharpness=25.0,
        sparsity=0.50,
        speck_density=0.55,
        dark_floor=(7, 8, 11),
        stone_hi=(15, 17, 22),
    )
    panel_img = panel_full.crop((0, 96, 1024, 144))
    panel_img.save(os.path.join(shell_assets, "panel-marble.png"), optimize=True)

    print("Generating isotropic seamless GTK4/GTK3 headerbar & sidebar marble tiles...")
    header_full = generate_seamless_obsidian_gold(
        width=1024,
        height=256,
        seed=337,
        base_px=4,
        base_py=1,
        gold_intensity=0.58,
        vein_sharpness=26.0,
        sparsity=0.52,
        speck_density=0.45,
        dark_floor=(11, 12, 16),
        stone_hi=(19, 21, 27),
    )
    header_img = header_full.crop((0, 88, 1024, 160))
    header_img.save(os.path.join(gtk4_assets, "header-marble.png"), optimize=True)
    header_img.save(os.path.join(gtk3_assets, "header-marble.png"), optimize=True)

    sidebar_img = generate_seamless_obsidian_gold(
        width=256,
        height=512,
        seed=443,
        base_px=1,
        base_py=2,
        gold_intensity=0.48,
        vein_sharpness=26.0,
        sparsity=0.53,
        speck_density=0.4,
        dark_floor=(10, 11, 15),
        stone_hi=(17, 19, 25),
    )
    sidebar_img.save(os.path.join(gtk4_assets, "sidebar-marble.png"), optimize=True)
    sidebar_img.save(os.path.join(gtk3_assets, "sidebar-marble.png"), optimize=True)

    print("Done! All seamless tileable marble assets saved.")


if __name__ == "__main__":
    main()
