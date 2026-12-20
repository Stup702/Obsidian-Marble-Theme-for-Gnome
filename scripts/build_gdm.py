#!/usr/bin/env python3
"""
Build the 16:10 Obsidian-Gold Lock Screen & GDM Login Screen gresource bundle
for Ubuntu 24.04 (GNOME Shell 46) using Ubuntu's official gdm-theme.gresource structure.
"""

import os
import sys
import shutil
import tempfile
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = "/home/stup/Themes for gnome"
GDM_OUT_DIR = os.path.join(ROOT, "Obsidian-Gold", "gdm")
YARU_GRES = "/usr/share/gnome-shell/theme/Yaru/gnome-shell-theme.gresource"
PREVIEW_OUT = os.path.join(ROOT, "preview-lockscreen-16x10.png")

sys.path.insert(0, os.path.join(ROOT, "scripts"))
from generate_marble import periodic_fbm


def generate_lockscreen_marble_16x10(width=1920, height=1200, seed=515):
    """
    Generate a refined 16:10 (1920x1200) Nero Portoro obsidian-and-gold marble backdrop
    with delicate shiny gold veining framing the edges/diagonals while keeping the center
    serene and velvety dark so the centered clock & password box remain ultra-legible.
    """
    yy, xx = np.mgrid[0:height, 0:width].astype(np.float32)
    u = xx / float(width)
    v = yy / float(height)

    # 16:10 isotropic cell grid: 1920/8 = 240px, 1200/5 = 240px -> exact 1:1 square cells!
    base_px, base_py = 8, 5

    # Double domain warp for fluid geological marble folding
    w1x = periodic_fbm(u, v, base_px // 2, max(2, base_py // 2), octaves=5, seed=seed + 10)
    w1y = periodic_fbm(u, v, base_px // 2, max(2, base_py // 2), octaves=5, seed=seed + 20)

    wx = (u + (w1x - 0.5) * 0.28) % 1.0
    wy = (v + (w1y - 0.5) * 0.36) % 1.0

    w2x = periodic_fbm(wx, wy, base_px, base_py, octaves=5, seed=seed + 30)
    w2y = periodic_fbm(wx, wy, base_px, base_py, octaves=5, seed=seed + 40)

    fx = (wx + (w2x - 0.5) * 0.14) % 1.0
    fy = (wy + (w2y - 0.5) * 0.18) % 1.0

    # Deep pure volcanic obsidian base (neutral black, zero blue cast)
    dark_floor = (6.0, 6.0, 7.0)
    stone_hi = (16.0, 16.0, 17.0)
    stone_grain = periodic_fbm(fx, fy, base_px, base_py, octaves=5, seed=seed + 50)
    smoke = np.clip((stone_grain - 0.43) * 1.75, 0.0, 1.0)

    base = np.zeros((height, width, 3), dtype=np.float32)
    for c in range(3):
        base[..., c] = dark_floor[c] + smoke * (stone_hi[c] - dark_floor[c])

    # Subtle neutral charcoal mineral depth
    slate_ridge = 1.0 - np.abs(2.0 * periodic_fbm(fx, fy, base_px, base_py, octaves=5, seed=seed + 70) - 1.0)
    slate_vein = np.power(np.clip(slate_ridge, 0.0, 1.0), 16.0) * 0.16
    base[..., 0] += slate_vein * 32.0
    base[..., 1] += slate_vein * 32.0
    base[..., 2] += slate_vein * 33.0

    # Soft radial calm-zone mask: keeps the center 35% quieter so the clock & prompt shine,
    # while letting luminous gold marble veins sweep gracefully around the frame & diagonals!
    cx = (u - 0.5) * 1.6
    cy = (v - 0.48) * 1.0
    dist_center = np.sqrt(cx * cx + cy * cy)
    center_calm = np.clip(0.32 + 0.85 * np.power(np.clip(dist_center / 0.85, 0.0, 1.25), 1.35), 0.30, 1.15)

    # Sparse, crisp shiny gold veins
    field1 = periodic_fbm(fx, fy, base_px // 2, max(2, base_py // 2), octaves=6, seed=seed + 100)
    pinch1_m = periodic_fbm(u, v, base_px // 2, max(2, base_py // 2), octaves=4, seed=seed + 110)
    pinch1 = np.clip((pinch1_m - 0.48) * 3.5, 0.0, 1.0) * center_calm

    dist1 = np.abs(field1 - 0.50) * 2.0
    v1_rib = np.exp(-np.power(dist1 * 27.0, 1.55)) * pinch1
    v1_core = np.exp(-np.power(dist1 * 62.0, 1.65)) * pinch1
    v1_glow = np.exp(-np.power(dist1 * 11.5, 1.35)) * pinch1 * 0.22

    # Delicate secondary hairline gold threads
    field2 = periodic_fbm(fx, fy, base_px, base_py, octaves=6, seed=seed + 130)
    pinch2_m = periodic_fbm(u, v, base_px, base_py, octaves=4, seed=seed + 140)
    pinch2 = np.clip((pinch2_m - 0.54) * 3.9, 0.0, 1.0) * center_calm
    dist2 = np.abs(field2 - 0.505) * 2.0
    v2_rib = np.exp(-np.power(dist2 * 40.0, 1.55)) * pinch2 * 0.78
    v2_core = np.exp(-np.power(dist2 * 78.0, 1.65)) * pinch2 * 0.86
    v2_glow = np.exp(-np.power(dist2 * 14.0, 1.35)) * pinch2 * 0.14

    vein_rib = np.clip(v1_rib + v2_rib, 0.0, 1.0)
    vein_core = np.clip(v1_core + v2_core, 0.0, 1.0)
    vein_glow = np.clip(v1_glow + v2_glow, 0.0, 1.0)

    # Metallic 24k specular highlight
    micro = periodic_fbm(u, v, base_px * 8, base_py * 8, octaves=3, seed=seed + 200)
    hf = vein_rib * 0.6 + vein_core * 1.0 + micro * 0.16 * vein_rib
    gx = 0.5 * (np.roll(hf, -1, axis=1) - np.roll(hf, 1, axis=1))
    gy = 0.5 * (np.roll(hf, -1, axis=0) - np.roll(hf, 1, axis=0))
    spec = np.clip((-gx * 0.78 - gy * 0.62) * 6.0 + 0.42, 0.0, 1.0)
    shimmer = 0.5 + 0.5 * np.sin(2.0 * np.pi * (u * 2.0 + v * 1.5 + w1x * 1.1))
    glint = np.power(np.clip(spec * 0.65 + shimmer * 0.35 + micro * 0.22, 0.0, 1.0), 1.35)

    deep_gold = np.array([136.0, 96.0, 32.0], dtype=np.float32)
    satin_gold = np.array([222.0, 178.0, 78.0], dtype=np.float32)
    bright_gold = np.array([255.0, 243.0, 196.0], dtype=np.float32)

    glow_a = np.clip(vein_glow * 0.44, 0.0, 0.60)[..., None]
    img = base * (1.0 - glow_a) + deep_gold * glow_a

    rib_mix = np.clip(glint * 0.85, 0.0, 1.0)[..., None]
    rib_rgb = deep_gold * (1.0 - rib_mix) + satin_gold * rib_mix
    rib_a = np.clip(vein_rib * 0.88, 0.0, 0.94)[..., None]
    img = img * (1.0 - rib_a) + rib_rgb * rib_a

    hi_mix = np.clip((glint - 0.32) * 1.6, 0.0, 1.0)[..., None]
    core_rgb = satin_gold * (1.0 - hi_mix) + bright_gold * hi_mix
    core_a = np.clip(vein_core * 0.96, 0.0, 1.0)[..., None]
    img = img * (1.0 - core_a) + core_rgb * core_a

    # Subtle gold-leaf dust flecks near veins
    rng = np.random.default_rng(seed + 777)
    near_vein = np.clip(vein_glow * 3.5 + vein_rib * 1.4 + 0.015, 0.0, 1.0)
    rand_grid = rng.uniform(0.0, 1.0, size=(height, width)).astype(np.float32)
    specks = (rand_grid > (1.0 - 0.00055 * near_vein)).astype(np.float32)
    if np.any(specks > 0):
        s_img = Image.fromarray((specks * 255).astype(np.uint8), mode="L")
        s_blur = np.array(s_img.filter(ImageFilter.GaussianBlur(radius=0.8)), dtype=np.float32) / 255.0
        s_bright = np.clip(specks * 0.92 + s_blur * 1.3, 0.0, 1.0)[..., None]
        img = np.clip(img + np.array([255.0, 234.0, 158.0], dtype=np.float32) * s_bright * 0.72, 0.0, 255.0)

    # Gentle outer vignette
    vx = (u - 0.5) * 2.0
    vy = (v - 0.5) * 2.0
    vig = 1.0 - 0.16 * np.clip(vx * vx + vy * vy, 0.0, 1.3)
    img = np.clip(img * vig[..., None], 0.0, 255.0)

    return Image.fromarray(img.astype(np.uint8), mode="RGB")


GDM_CSS_OVERRIDES = r"""
/* ==========================================================================
   OBSIDIAN-GOLD LOCK SCREEN & GDM LOGIN SCREEN OVERRIDES (16:10)
   ========================================================================== */

#lockDialogGroup {
  background-color: #070808;
  background-image: url("resource:///org/gnome/shell/theme/lockscreen-marble.png");
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
}

.login-dialog {
  background-color: transparent;
}

.unlock-dialog {
  background-color: rgba(8, 9, 9, 0.78);
  background-image: url("resource:///org/gnome/shell/theme/lockscreen-marble.png");
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
}

.screen-shield-background {
  background-color: #070808;
}

/* --- Centered Lock Screen Clock & Date (Champagne Ivory + Brushed Gold) --- */
.unlock-dialog-clock {
  color: #f8f1dd;
  spacing: 1.4em;
}

.unlock-dialog-clock .unlock-dialog-clock-time {
  font-size: 6.8em;
  font-weight: 200;
  color: #faf3e0;
  text-shadow: 0 4px 20px rgba(0, 0, 0, 0.85);
}

.unlock-dialog-clock .unlock-dialog-clock-date {
  font-size: 1.55em;
  font-weight: 500;
  color: #d4b076;
  text-shadow: 0 2px 12px rgba(0, 0, 0, 0.80);
}

.unlock-dialog-clock .unlock-dialog-clock-hint {
  margin-top: 2em;
  padding: 7px 20px;
  border-radius: 999px;
  background-color: rgba(12, 12, 13, 0.76);
  border: 1px solid rgba(190, 154, 98, 0.28);
  color: #e9d7a8;
  font-weight: 600;
}

/* --- Top Bar on Login & Lock Screens --- */
#panel.login-screen,
#panel.unlock-screen {
  background-color: rgba(8, 9, 9, 0.65);
  border-bottom: 1px solid rgba(190, 154, 98, 0.14);
}

/* --- User Avatar, Label & Smoked Obsidian Password Prompt --- */
.login-dialog .user-widget .user-widget-label,
.unlock-dialog .user-widget .user-widget-label {
  color: #f7f1e1;
  text-shadow: 0 2px 10px rgba(0, 0, 0, 0.75);
}

.login-dialog .user-widget .user-icon,
.unlock-dialog .user-widget .user-icon {
  background-color: rgba(15, 15, 16, 0.82);
  border: 2px solid rgba(190, 154, 98, 0.45);
  color: #d9b67e;
}

.login-dialog .login-dialog-prompt-entry,
.unlock-dialog .login-dialog-prompt-entry {
  background-color: rgba(11, 12, 12, 0.84);
  border: 1px solid rgba(190, 154, 98, 0.30);
  border-radius: 999px;
  color: #f6f0e2;
  padding: 8px 16px;
}

.login-dialog .login-dialog-prompt-entry:hover,
.unlock-dialog .login-dialog-prompt-entry:hover {
  background-color: rgba(18, 18, 19, 0.90);
  border-color: rgba(200, 162, 104, 0.50);
  color: #ffffff;
}

.login-dialog .login-dialog-prompt-entry:focus,
.unlock-dialog .login-dialog-prompt-entry:focus {
  background-color: rgba(15, 15, 16, 0.94);
  border: 1.5px solid rgba(206, 168, 110, 0.78);
  box-shadow: none !important;
  color: #fffaf0;
}

/* --- Login & Unlock Buttons + User List Items --- */
.login-dialog-user-list-view .login-dialog-user-list .login-dialog-user-list-item,
.login-dialog-not-listed-button,
.unlock-dialog .button,
.unlock-dialog .icon-button,
.login-dialog-button.cancel-button,
.login-dialog-button.switch-user-button,
.login-dialog-button.login-dialog-auth-menu-button,
.login-dialog-button.login-dialog-session-list-button {
  background-color: rgba(13, 13, 14, 0.82);
  border: 1px solid rgba(190, 154, 98, 0.22);
  color: #efeae0;
  border-radius: 12px;
}

.login-dialog-user-list-view .login-dialog-user-list .login-dialog-user-list-item:hover,
.login-dialog-user-list-view .login-dialog-user-list .login-dialog-user-list-item:focus,
.login-dialog-not-listed-button:hover,
.unlock-dialog .button:hover,
.unlock-dialog .icon-button:hover,
.login-dialog-button.cancel-button:hover,
.login-dialog-button.switch-user-button:hover,
.login-dialog-button.login-dialog-auth-menu-button:hover,
.login-dialog-button.login-dialog-session-list-button:hover {
  background-color: rgba(48, 37, 22, 0.88);
  border-color: rgba(206, 168, 110, 0.62);
  box-shadow: none !important;
  color: #fbf3de;
}

.unlock-dialog-notifications-container .notification,
.unlock-dialog-notifications-container .unlock-dialog-notification-source {
  background-color: rgba(12, 12, 13, 0.84);
  border: 1px solid rgba(190, 154, 98, 0.22);
  border-radius: 12px;
  color: #f0ede6;
}
"""


def render_lockscreen_preview(bg_img):
    """Render a realistic 16:10 (960x600) preview of the Lock Screen with centered gold clock."""
    W, H = 960, 600
    canvas = bg_img.resize((W, H), Image.Resampling.LANCZOS).convert("RGBA")

    def load_font(size, light=False, bold=False):
        candidates = []
        if light:
            candidates.append("/usr/share/fonts/truetype/ubuntu/Ubuntu-L.ttf")
        if bold:
            candidates.append("/usr/share/fonts/truetype/ubuntu/Ubuntu-B.ttf")
        candidates += [
            "/usr/share/fonts/truetype/ubuntu/Ubuntu-R.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        ]
        for p in candidates:
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
        return ImageFont.load_default()

    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)

    # Subtle top bar
    od.rectangle([0, 0, W, 24], fill=(8, 9, 12, 175))
    od.line([(0, 24), (W, 24)], fill=(218, 180, 96, 40), width=1)
    f_bar = load_font(12, bold=True)
    od.text((W - 92, 5), "en   Wi-Fi  80%", font=f_bar, fill=(235, 232, 224, 220))

    # Centered big clock & champagne-gold date
    f_time = load_font(96, light=True)
    f_date = load_font(22, bold=False)
    f_hint = load_font(13, bold=True)

    time_txt = "02:34"
    tb = od.textbbox((0, 0), time_txt, font=f_time)
    tw = tb[2] - tb[0]
    od.text(((W - tw) // 2 + 2, 162), time_txt, font=f_time, fill=(0, 0, 0, 170))
    od.text(((W - tw) // 2, 160), time_txt, font=f_time, fill=(250, 243, 224, 255))

    date_txt = "Wednesday, December 16"
    db = od.textbbox((0, 0), date_txt, font=f_date)
    dw = db[2] - db[0]
    od.text(((W - dw) // 2 + 1, 276), date_txt, font=f_date, fill=(0, 0, 0, 160))
    od.text(((W - dw) // 2, 275), date_txt, font=f_date, fill=(227, 193, 109, 255))

    # Smoked obsidian password box preview below
    pw_w, pw_h = 260, 38
    px0, py0 = (W - pw_w) // 2, 344
    od.rounded_rectangle([px0, py0, px0 + pw_w, py0 + pw_h], radius=19, fill=(12, 14, 20, 225), outline=(232, 196, 110, 185), width=1)
    od.text((px0 + 18, py0 + 11), "••••••••••••", font=f_hint, fill=(242, 236, 220, 220))

    # Subtle unlock hint pill
    hint_txt = "Click or press a key to unlock"
    hb = od.textbbox((0, 0), hint_txt, font=f_hint)
    hw = hb[2] - hb[0]
    hx0, hy0 = (W - hw - 34) // 2, 430
    od.rounded_rectangle([hx0, hy0, hx0 + hw + 34, hy0 + 30], radius=15, fill=(12, 14, 20, 198), outline=(218, 180, 96, 75), width=1)
    od.text((hx0 + 17, hy0 + 8), hint_txt, font=f_hint, fill=(233, 215, 168, 230))

    out = Image.alpha_composite(canvas, ov).convert("RGB")
    out.save(PREVIEW_OUT, optimize=True)
    print(f"Saved 16:10 Lock Screen preview to {PREVIEW_OUT}")


def build_gdm_gresource():
    os.makedirs(GDM_OUT_DIR, exist_ok=True)
    marble_path = os.path.join(GDM_OUT_DIR, "lockscreen-marble-16x10.png")

    if "--reuse-bg" in sys.argv and os.path.exists(marble_path):
        print("Reusing existing 16:10 marble backdrop...")
    else:
        print("Generating 16:10 (1920x1200) Obsidian-Gold lock/login marble backdrop...")
        bg_img = generate_lockscreen_marble_16x10(1920, 1200, seed=515)
        bg_img.save(marble_path, optimize=True)
        render_lockscreen_preview(bg_img)

    # Extract full Ubuntu Yaru gresource, inject marble + CSS overrides, recompile cleanly
    tmp = tempfile.mkdtemp(prefix="obsidian-gdm-")
    try:
        res_list = subprocess.check_output(["gresource", "list", YARU_GRES], text=True).splitlines()
        prefix = "/org/gnome/shell/theme/"
        files_xml = []

        for rpath in res_list:
            rel = rpath[len(prefix):] if rpath.startswith(prefix) else rpath.lstrip("/")
            out_file = os.path.join(tmp, rel)
            os.makedirs(os.path.dirname(out_file), exist_ok=True)
            data = subprocess.check_output(["gresource", "extract", YARU_GRES, rpath])
            if rel.endswith(".css") and not rel.endswith("pad-osd.css"):
                text = data.decode("utf-8")
                text = text.replace("#E95420", "#bc965b").replace("#e95420", "#bc965b").replace("#ef8661", "#d9b67e")
                text = text + "\n" + GDM_CSS_OVERRIDES
                with open(out_file, "w", encoding="utf-8") as f:
                    f.write(text)
            else:
                with open(out_file, "wb") as f:
                    f.write(data)
            if rel.endswith(".css") or rel.endswith(".svg"):
                files_xml.append(f'    <file compressed="true">{rel}</file>')
            else:
                files_xml.append(f"    <file>{rel}</file>")

        # Inject our 16:10 marble backdrop directly at /org/gnome/shell/theme/lockscreen-marble.png
        marble_rel = "lockscreen-marble.png"
        shutil.copy2(marble_path, os.path.join(tmp, marble_rel))
        files_xml.append(f"    <file>{marble_rel}</file>")

        xml_path = os.path.join(tmp, "obsidian-gold-gdm.gresource.xml")
        xml_content = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            "<gresources>\n"
            f'  <gresource prefix="{prefix}">\n'
            + "\n".join(files_xml)
            + "\n  </gresource>\n"
            "</gresources>\n"
        )
        with open(xml_path, "w", encoding="utf-8") as f:
            f.write(xml_content)

        out_gres = os.path.join(GDM_OUT_DIR, "obsidian-gold-gdm.gresource")
        subprocess.check_call([
            "glib-compile-resources",
            f"--sourcedir={tmp}",
            f"--target={out_gres}",
            xml_path,
        ])
        print(f"Compiled {out_gres} ({os.path.getsize(out_gres) // 1024} KB, {len(files_xml)} resources)")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    build_gdm_gresource()
