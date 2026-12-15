#!/usr/bin/env python3
"""Render an alpha-accurate visual preview of the subdued Obsidian-Gold Quick Settings panel."""

import os
from PIL import Image, ImageDraw, ImageFont

ROOT = "/home/stup/Themes for gnome"
MARBLE_PATH = os.path.join(ROOT, "Obsidian-Gold", "gnome-shell", "assets", "quick-settings-marble.png")
OUT_PATH = os.path.join(ROOT, "preview-quick-settings.png")


def load_font(size, bold=False):
    candidates = [
        "/usr/share/fonts/truetype/ubuntu/Ubuntu-B.ttf" if bold else "/usr/share/fonts/truetype/ubuntu/Ubuntu-R.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for p in candidates:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def alpha_rounded_rect(canvas, box, radius, fill_rgba, outline_rgba=None, width=1):
    overlay = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.rounded_rectangle(box, radius=radius, fill=fill_rgba, outline=outline_rgba, width=width)
    return Image.alpha_composite(canvas, overlay)


def alpha_gradient_pill(canvas, box, radius, start_rgba, end_rgba, outline_rgba=None):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    grad = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    px = grad.load()
    for x in range(w):
        t = x / max(1, w - 1)
        col = tuple(int(start_rgba[i] * (1 - t) + end_rgba[i] * t) for i in range(4))
        for y in range(h):
            px[x, y] = col
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, w - 1, h - 1], radius=radius, fill=255)
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    layer.paste(grad, (x0, y0), mask)
    out = Image.alpha_composite(canvas, layer)
    if outline_rgba:
        out = alpha_rounded_rect(out, box, radius, (0, 0, 0, 0), outline_rgba, width=1)
    return out


def main():
    W, H = 560, 620
    canvas = Image.new("RGBA", (W, H), (11, 12, 16, 255))

    pad = 24
    card = (pad, pad, W - pad, H - pad)
    cw, ch = card[2] - card[0], card[3] - card[1]

    marble = Image.open(MARBLE_PATH).convert("RGBA").resize((cw, ch), Image.Resampling.LANCZOS)
    card_mask = Image.new("L", (cw, ch), 0)
    ImageDraw.Draw(card_mask).rounded_rectangle([0, 0, cw - 1, ch - 1], radius=20, fill=255)
    canvas.paste(marble, (card[0], card[1]), card_mask)

    # Subtle brushed-gold outer rim
    canvas = alpha_rounded_rect(canvas, card, 20, (0, 0, 0, 0), (218, 180, 96, 82), width=1)

    f_bold = load_font(15, bold=True)
    f_reg = load_font(14, bold=False)
    f_sub = load_font(12, bold=False)

    tx, ty = card[0] + 22, card[1] + 22
    canvas = alpha_rounded_rect(canvas, [tx, ty, tx + 96, ty + 38], 19, (14, 16, 22, 214), (255, 255, 255, 22))
    draw = ImageDraw.Draw(canvas)
    draw.text((tx + 26, ty + 10), "68%", font=f_bold, fill=(238, 236, 230, 255))

    for i in range(4):
        bx = card[2] - 22 - (4 - i) * 46 + 8
        canvas = alpha_rounded_rect(canvas, [bx, ty, bx + 38, ty + 38], 19, (14, 16, 22, 214), (255, 255, 255, 22))
        draw = ImageDraw.Draw(canvas)
        draw.ellipse([bx + 14, ty + 14, bx + 24, ty + 24], outline=(232, 228, 218, 215), width=2)

    # Sliders (Volume & Brightness)
    for idx, frac in enumerate([0.62, 0.70]):
        sy = ty + 62 + idx * 44
        sx0, sx1 = tx + 28, card[2] - 46
        canvas = alpha_rounded_rect(canvas, [sx0, sy - 2, sx1, sy + 4], 3, (235, 224, 196, 40))
        fill_x = int(sx0 + (sx1 - sx0) * frac)
        canvas = alpha_rounded_rect(canvas, [sx0, sy - 2, fill_x, sy + 4], 3, (206, 168, 80, 255))
        draw = ImageDraw.Draw(canvas)
        draw.ellipse([tx + 2, sy - 6, tx + 16, sy + 8], outline=(228, 224, 214, 215), width=2)
        draw.ellipse([fill_x - 10, sy - 9, fill_x + 10, sy + 11], fill=(242, 220, 158, 255), outline=(12, 13, 17, 230), width=2)

    toggles = [
        ("Wi-Fi", "ICT", True, True),
        ("Tether", "Brohhhh", False, True),
        ("Bluetooth", "Logitech Pebble", True, True),
        ("Power Mode", "Balanced", False, True),
        ("Night Light", "", False, False),
        ("Dark Style", "", True, False),
        ("Keyboard", "", False, True),
        ("Airplane Mode", "", False, False),
    ]

    gy0 = ty + 148
    gap = 14
    pill_w = (cw - 44 - gap) // 2
    pill_h = 56

    for idx, (title, sub, active, has_arrow) in enumerate(toggles):
        row = idx // 2
        col = idx % 2
        px0 = tx + col * (pill_w + gap)
        py0 = gy0 + row * (pill_h + gap)
        px1 = px0 + pill_w
        py1 = py0 + pill_h

        if active:
            canvas = alpha_gradient_pill(
                canvas,
                [px0, py0, px1, py1],
                28,
                (44, 34, 17, 244),
                (76, 59, 28, 244),
                (226, 188, 102, 150),
            )
            fg = (251, 243, 222, 255)
            icon_fg = (240, 207, 126, 255)
            sub_fg = (244, 224, 174, 198)
            sep_col = (226, 188, 102, 85)
        else:
            canvas = alpha_rounded_rect(canvas, [px0, py0, px1, py1], 28, (13, 15, 20, 216), (255, 255, 255, 20))
            fg = (233, 231, 226, 255)
            icon_fg = (218, 216, 210, 220)
            sub_fg = (182, 180, 174, 190)
            sep_col = (255, 255, 255, 28)

        draw = ImageDraw.Draw(canvas)
        if has_arrow:
            ax = px1 - 40
            draw.line([(ax, py0 + 8), (ax, py1 - 8)], fill=sep_col, width=1)
            draw.text((ax + 14, py0 + 18), ">", font=f_bold, fill=fg)

        draw.ellipse([px0 + 16, py0 + 21, px0 + 30, py0 + 35], outline=icon_fg, width=2)
        if sub:
            draw.text((px0 + 40, py0 + 11), title, font=f_bold, fill=fg)
            draw.text((px0 + 40, py0 + 31), sub, font=f_sub, fill=sub_fg)
        else:
            draw.text((px0 + 40, py0 + 19), title, font=f_bold, fill=fg)

    by0 = gy0 + 4 * (pill_h + gap) + 10
    canvas = alpha_rounded_rect(canvas, [tx, by0, card[2] - 22, by0 + 42], 21, (13, 15, 20, 188), (255, 255, 255, 20))
    draw = ImageDraw.Draw(canvas)
    draw.text((tx + 18, by0 + 12), "1 Background App", font=f_reg, fill=(230, 228, 222, 230))
    draw.text((card[2] - 46, by0 + 11), ">", font=f_bold, fill=(218, 180, 96, 205))

    canvas.convert("RGB").save(OUT_PATH, optimize=True)
    print(f"Saved subdued preview to {OUT_PATH}")


if __name__ == "__main__":
    main()
