#!/usr/bin/env python3
"""
Render crisp, separate showcase screenshots for the Obsidian Gold Marble README:
  - screenshots/quick-settings-dark.png    (Nero Portoro Dark Quick Settings)
  - screenshots/quick-settings-light.png   (Calacatta Gold Light Quick Settings)
  - screenshots/quick-settings-smoky.png   (Smoky Kintsugi Alternate Quick Settings)
  - screenshots/files-dark.png             (Real OS GTK4 + Libadwaita Dark Files)
  - screenshots/files-light.png            (Real OS GTK4 + Libadwaita Light Files)
  - screenshots/icons-showcase.png         (Custom Obsidian-Gold-Icons gallery)
  - screenshots/gdm-dark.png               (16:10 Nero Portoro GDM Login Screen)
  - screenshots/gdm-light.png              (16:10 Calacatta Gold GDM Login Screen)
"""

import os
import sys
import time
import shutil
import tempfile
import subprocess
from PIL import Image, ImageDraw, ImageFont

ROOT = "/home/stup/Themes for gnome"
SHOTS = os.path.join(ROOT, "screenshots")


def load_font(size, bold=False, light=False):
    candidates = []
    if light:
        candidates.append("/usr/share/fonts/truetype/ubuntu/Ubuntu-L.ttf")
    if bold:
        candidates.append("/usr/share/fonts/truetype/ubuntu/Ubuntu-B.ttf")
    candidates += [
        "/usr/share/fonts/truetype/ubuntu/Ubuntu-R.ttf",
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


def render_quick_settings(marble_path, out_path, light=False):
    W, H = 560, 628
    bg_col = (232, 229, 222, 255) if light else (8, 9, 9, 255)
    canvas = Image.new("RGBA", (W, H), bg_col)

    pad = 22
    card = (pad, pad, W - pad, H - pad)
    cw, ch = card[2] - card[0], card[3] - card[1]

    # Crop top cw x ch from portrait marble slab (matches GNOME Shell 1:1 no-stretch repeat)
    src = Image.open(marble_path).convert("RGBA")
    if src.size[0] >= cw and src.size[1] >= ch:
        marble = src.crop((0, 0, cw, ch))
    else:
        marble = src.resize((cw, ch), Image.Resampling.LANCZOS)

    card_mask = Image.new("L", (cw, ch), 0)
    ImageDraw.Draw(card_mask).rounded_rectangle([0, 0, cw - 1, ch - 1], radius=18, fill=255)
    canvas.paste(marble, (card[0], card[1]), card_mask)

    rim = (152, 118, 62, 120) if light else (190, 154, 98, 96)
    canvas = alpha_rounded_rect(canvas, card, 18, (0, 0, 0, 0), rim, width=1)

    f_bold = load_font(15, bold=True)
    f_reg = load_font(14, bold=False)
    f_sub = load_font(12, bold=False)

    pill_bg = (246, 243, 236, 222) if light else (12, 12, 13, 222)
    pill_border = (110, 102, 86, 58) if light else (255, 255, 255, 22)
    ink = (28, 26, 23, 255) if light else (235, 233, 227, 255)
    ink_muted = (92, 86, 76, 220) if light else (182, 180, 174, 195)

    tx, ty = card[0] + 22, card[1] + 22
    canvas = alpha_rounded_rect(canvas, [tx, ty, tx + 96, ty + 38], 19, pill_bg, pill_border)
    draw = ImageDraw.Draw(canvas)
    draw.text((tx + 26, ty + 10), "92%", font=f_bold, fill=ink)

    for i in range(4):
        bx = card[2] - 22 - (4 - i) * 46 + 8
        canvas = alpha_rounded_rect(canvas, [bx, ty, bx + 38, ty + 38], 19, pill_bg, pill_border)
        draw = ImageDraw.Draw(canvas)
        draw.ellipse([bx + 14, ty + 14, bx + 24, ty + 24], outline=ink, width=2)

    # Sliders (Volume & Brightness)
    track_bg = (42, 38, 32, 46) if light else (235, 224, 196, 38)
    track_fill = (168, 130, 64, 255) if light else (196, 158, 98, 255)
    knob_fill = (31, 28, 23, 255) if light else (236, 212, 168, 255)
    knob_rim = (168, 130, 64, 255) if light else (10, 10, 11, 230)

    for idx, frac in enumerate([0.62, 0.48]):
        sy = ty + 64 + idx * 44
        sx0, sx1 = tx + 32, card[2] - 46
        canvas = alpha_rounded_rect(canvas, [sx0, sy - 2, sx1, sy + 4], 3, track_bg)
        fill_x = int(sx0 + (sx1 - sx0) * frac)
        canvas = alpha_rounded_rect(canvas, [sx0, sy - 2, fill_x, sy + 4], 3, track_fill)
        draw = ImageDraw.Draw(canvas)
        draw.ellipse([tx + 4, sy - 6, tx + 18, sy + 8], outline=ink, width=2)
        draw.ellipse([fill_x - 10, sy - 9, fill_x + 10, sy + 11], fill=knob_fill, outline=knob_rim, width=2)

    toggles = [
        ("Wi-Fi", "Home 5G", True, True),
        ("Tether", "Off", False, True),
        ("Bluetooth", "Connected", True, True),
        ("Power Mode", "Balanced", True if light else False, True),
        ("Night Light", "", False, False),
        ("Dark Style", "", not light, False),
        ("Keyboard", "", True if light else False, True),
        ("Airplane Mode", "", False, False),
    ]

    gy0 = ty + 150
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
            if light:
                start_c, end_c = (28, 25, 21, 248), (56, 46, 32, 248)
                out_c = (182, 144, 82, 190)
                fg = (250, 244, 230, 255)
                icon_fg = (226, 192, 132, 255)
                sub_fg = (236, 218, 184, 205)
                sep_col = (206, 168, 110, 95)
            else:
                start_c, end_c = (41, 32, 20, 244), (71, 55, 32, 244)
                out_c = (200, 162, 104, 155)
                fg = (250, 242, 226, 255)
                icon_fg = (224, 190, 134, 255)
                sub_fg = (232, 212, 178, 198)
                sep_col = (200, 162, 104, 88)
            canvas = alpha_gradient_pill(canvas, [px0, py0, px1, py1], 28, start_c, end_c, out_c)
        else:
            canvas = alpha_rounded_rect(canvas, [px0, py0, px1, py1], 28, pill_bg, pill_border)
            fg = ink
            icon_fg = ink
            sub_fg = ink_muted
            sep_col = (110, 102, 86, 62) if light else (255, 255, 255, 28)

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

    by0 = gy0 + 4 * (pill_h + gap) + 12
    foot_bg = (245, 242, 235, 204) if light else (13, 15, 20, 195)
    canvas = alpha_rounded_rect(canvas, [tx, by0, card[2] - 22, by0 + 42], 21, foot_bg, pill_border)
    draw = ImageDraw.Draw(canvas)
    draw.text((tx + 18, by0 + 12), "1 Background App", font=f_reg, fill=ink)
    draw.text((card[2] - 46, by0 + 11), ">", font=f_bold, fill=(138, 102, 42, 230) if light else (218, 180, 96, 210))

    canvas.convert("RGB").save(out_path, optimize=True)
    print(f"Saved {out_path}")


def render_gdm_preview(bg_path, out_path, light=False):
    W, H = 960, 600
    canvas = Image.open(bg_path).convert("RGBA").resize((W, H), Image.Resampling.LANCZOS)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)

    f_bar = load_font(12, bold=True)
    f_time = load_font(94, light=True)
    f_date = load_font(21, bold=False)
    f_user = load_font(16, bold=True)
    f_hint = load_font(13, bold=False)

    if light:
        od.rectangle([0, 0, W, 26], fill=(236, 233, 224, 215))
        od.line([(0, 26), (W, 26)], fill=(152, 118, 62, 65), width=1)
        od.text((W - 102, 6), "en   Wi-Fi  92%", font=f_bar, fill=(28, 26, 23, 235))
        time_fill, time_sh = (24, 22, 18, 248), (255, 252, 244, 170)
        date_fill = (128, 94, 38, 255)
        card_fill, card_rim = (246, 243, 236, 235), (152, 118, 62, 125)
        entry_fill, entry_rim = (255, 253, 249, 245), (152, 118, 62, 145)
        user_fill, hint_fill = (24, 22, 18, 255), (110, 102, 88, 220)
        avatar_fill, avatar_rim = (38, 32, 24, 245), (196, 158, 98, 220)
    else:
        od.rectangle([0, 0, W, 26], fill=(8, 9, 10, 190))
        od.line([(0, 26), (W, 26)], fill=(196, 158, 98, 55), width=1)
        od.text((W - 102, 6), "en   Wi-Fi  92%", font=f_bar, fill=(238, 234, 224, 225))
        time_fill, time_sh = (250, 243, 226, 255), (0, 0, 0, 180)
        date_fill = (212, 174, 108, 255)
        card_fill, card_rim = (12, 13, 14, 228), (190, 154, 98, 105)
        entry_fill, entry_rim = (18, 19, 20, 240), (190, 154, 98, 130)
        user_fill, hint_fill = (244, 240, 232, 255), (168, 162, 150, 210)
        avatar_fill, avatar_rim = (28, 24, 18, 245), (196, 158, 98, 195)

    time_txt = "12:08"
    tb = od.textbbox((0, 0), time_txt, font=f_time)
    tw = tb[2] - tb[0]
    od.text(((W - tw) // 2 + 2, 92), time_txt, font=f_time, fill=time_sh)
    od.text(((W - tw) // 2, 90), time_txt, font=f_time, fill=time_fill)

    date_txt = "Sunday, December 20"
    db = od.textbbox((0, 0), date_txt, font=f_date)
    dw = db[2] - db[0]
    od.text(((W - dw) // 2, 202), date_txt, font=f_date, fill=date_fill)

    # Clean centered login card
    cw, ch = 300, 186
    cx0, cy0 = (W - cw) // 2, 268
    od.rounded_rectangle([cx0, cy0, cx0 + cw, cy0 + ch], radius=18, fill=card_fill, outline=card_rim, width=1)

    # Avatar medallion
    ax, ay, ar = W // 2, cy0 + 48, 28
    od.ellipse([ax - ar, ay - ar, ax + ar, ay + ar], fill=avatar_fill, outline=avatar_rim, width=2)
    od.ellipse([ax - 8, ay - 12, ax + 8, ay + 4], fill=(214, 178, 114, 230))
    od.pieslice([ax - 16, ay + 6, ax + 16, ay + 34], 180, 360, fill=(214, 178, 114, 230))

    utxt = "User"
    ub = od.textbbox((0, 0), utxt, font=f_user)
    od.text(((W - (ub[2] - ub[0])) // 2, cy0 + 88), utxt, font=f_user, fill=user_fill)

    # Password entry pill
    ex0, ey0, ex1, ey1 = cx0 + 28, cy0 + 122, cx0 + cw - 28, cy0 + 158
    od.rounded_rectangle([ex0, ey0, ex1, ey1], radius=10, fill=entry_fill, outline=entry_rim, width=1)
    od.text((ex0 + 14, ey0 + 10), "••••••••••••", font=f_hint, fill=hint_fill)

    out = Image.alpha_composite(canvas, ov).convert("RGB")
    out.save(out_path, optimize=True)
    print(f"Saved {out_path}")


def render_gtk4_child(mode, out_path):
    import gi
    gi.require_version("Gtk", "4.0")
    gi.require_version("Adw", "1")
    gi.require_version("Gdk", "4.0")
    gi.require_version("Gsk", "4.0")
    gi.require_version("Graphene", "1.0")
    from gi.repository import Gtk, Adw, Gdk, Gsk, GLib, Graphene

    Adw.init()
    loop = GLib.MainLoop()

    sm = Adw.StyleManager.get_default()
    is_light = (mode == "light")
    sm.set_color_scheme(Adw.ColorScheme.FORCE_LIGHT if is_light else Adw.ColorScheme.FORCE_DARK)

    theme_dir = "Obsidian-Gold-Light" if is_light else "Obsidian-Gold"
    css_path = os.path.join(ROOT, theme_dir, "gtk-4.0", "override.css")
    provider = Gtk.CssProvider()
    errs = []
    provider.connect("parsing-error", lambda p, s, e: errs.append(e.message))
    if mode == "smoky":
        smoky_dir = os.path.join(ROOT, "Obsidian-Gold", "variants", "smoky")
        raw_css = open(css_path, "r", encoding="utf-8").read()
        raw_css = raw_css.replace('url("assets/header-marble.png")', f'url("file://{smoky_dir}/header-marble.png")')
        raw_css = raw_css.replace('url("assets/sidebar-marble.png")', f'url("file://{smoky_dir}/sidebar-marble.png")')
        provider.load_from_string(raw_css)
    else:
        provider.load_from_path(css_path)
    display = Gdk.Display.get_default()
    Gtk.StyleContext.add_provider_for_display(display, provider, Gtk.STYLE_PROVIDER_PRIORITY_USER)

    icon_theme = Gtk.IconTheme.get_for_display(display)
    icon_theme.add_search_path(ROOT)
    Gtk.Settings.get_default().set_property("gtk-icon-theme-name", "Obsidian-Gold-Icons")

    win = Adw.Window()
    win.set_default_size(1160, 650)
    win.add_css_class("nautilus-window")

    split = Adw.OverlaySplitView()
    split.set_min_sidebar_width(215)
    split.set_max_sidebar_width(230)
    split.set_sidebar_width_fraction(0.22)

    sidebar_toolbar = Adw.ToolbarView()
    sidebar_toolbar.set_size_request(215, -1)
    sidebar_hb = Adw.HeaderBar()
    sidebar_hb.set_show_end_title_buttons(False)
    sidebar_hb.set_title_widget(Gtk.Label(label="Files", css_classes=["title"]))
    sidebar_toolbar.add_top_bar(sidebar_hb)

    sidebar_list = Gtk.ListBox()
    sidebar_list.add_css_class("navigation-sidebar")
    sidebar_list.set_selection_mode(Gtk.SelectionMode.SINGLE)
    places = [
        ("document-open-recent-symbolic", "Recent"),
        ("starred-symbolic", "Starred"),
        ("user-home-symbolic", "Home"),
        ("folder-documents-symbolic", "Documents"),
        ("folder-download-symbolic", "Downloads"),
        ("folder-music-symbolic", "Music"),
        ("folder-pictures-symbolic", "Pictures"),
        ("folder-videos-symbolic", "Videos"),
        ("user-trash-symbolic", "Trash"),
    ]
    home_row = None
    for icon_name, label in places:
        row = Gtk.ListBoxRow()
        box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        box.set_margin_top(7)
        box.set_margin_bottom(7)
        box.set_margin_start(8)
        box.set_margin_end(8)
        box.append(Gtk.Image.new_from_icon_name(icon_name))
        box.append(Gtk.Label(label=label, xalign=0))
        row.set_child(box)
        sidebar_list.append(row)
        if label == "Home":
            home_row = row
    sidebar_list.select_row(home_row)

    sb_scroll = Gtk.ScrolledWindow()
    sb_scroll.set_child(sidebar_list)
    sidebar_toolbar.set_content(sb_scroll)
    split.set_sidebar(sidebar_toolbar)

    content_toolbar = Adw.ToolbarView()
    main_hb = Adw.HeaderBar()

    path_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
    path_box.add_css_class("path-bar-box")
    path_box.set_margin_top(4)
    path_box.set_margin_bottom(4)
    path_inner = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
    path_inner.set_margin_start(14)
    path_inner.set_margin_end(14)
    path_inner.set_margin_top(4)
    path_inner.set_margin_bottom(4)
    path_inner.append(Gtk.Image.new_from_icon_name("user-home-symbolic"))
    path_inner.append(Gtk.Label(label="Home"))
    path_box.append(path_inner)
    path_box.set_size_request(320, -1)
    main_hb.set_title_widget(path_box)

    main_hb.pack_start(Gtk.Button.new_from_icon_name("go-previous-symbolic"))
    main_hb.pack_start(Gtk.Button.new_from_icon_name("go-next-symbolic"))
    main_hb.pack_end(Gtk.Button.new_from_icon_name("view-grid-symbolic"))
    main_hb.pack_end(Gtk.Button.new_from_icon_name("system-search-symbolic"))
    content_toolbar.add_top_bar(main_hb)

    main_vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=18)
    main_vbox.add_css_class("view")
    main_vbox.set_margin_top(20)
    main_vbox.set_margin_bottom(20)
    main_vbox.set_margin_start(22)
    main_vbox.set_margin_end(22)

    flow = Gtk.FlowBox()
    flow.set_valign(Gtk.Align.START)
    flow.set_max_children_per_line(6)
    flow.set_min_children_per_line(4)
    flow.set_column_spacing(12)
    flow.set_row_spacing(16)
    flow.set_selection_mode(Gtk.SelectionMode.SINGLE)

    places_dir = os.path.join(ROOT, "Obsidian-Gold-Icons", "scalable", "places")
    mime_dir = os.path.join(ROOT, "Obsidian-Gold-Icons", "scalable", "mimetypes")
    items = [
        ("Desktop", places_dir, "user-desktop.svg", True),
        ("Documents", places_dir, "folder-documents.svg", False),
        ("Downloads", places_dir, "folder-download.svg", False),
        ("Music", places_dir, "folder-music.svg", False),
        ("Pictures", places_dir, "folder-pictures.svg", False),
        ("Videos", places_dir, "folder-videos.svg", False),
        ("build.py", mime_dir, "text-x-python.svg", False),
        ("deploy.sh", mime_dir, "application-x-shellscript.svg", False),
        ("config.json", mime_dir, "application-json.svg", False),
        ("kernel.c", mime_dir, "text-x-csrc.svg", False),
        ("release.tar.gz", mime_dir, "application-x-archive.svg", False),
        ("demo.mp4", mime_dir, "video-x-generic.svg", False),
    ]
    sel = None
    for name, bdir, svg, is_sel in items:
        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        vbox.set_margin_top(10)
        vbox.set_margin_bottom(10)
        vbox.set_margin_start(10)
        vbox.set_margin_end(10)
        vbox.set_halign(Gtk.Align.CENTER)
        img = Gtk.Image.new_from_file(os.path.join(bdir, svg))
        img.set_pixel_size(64)
        vbox.append(img)
        lbl = Gtk.Label(label=name)
        lbl.set_ellipsize(3)
        vbox.append(lbl)
        flow.append(vbox)
        if is_sel:
            sel = vbox.get_parent()
    if sel is not None:
        flow.select_child(sel)
    main_vbox.append(flow)

    card_box = Gtk.ListBox()
    card_box.add_css_class("boxed-list")
    card_box.set_selection_mode(Gtk.SelectionMode.NONE)

    subtitle = (
        "Italian Calacatta Gold marble with smoked obsidian-gold controls"
        if is_light
        else (
            "Procedural smoky kintsugi obsidian-gold alternate variant"
            if mode == "smoky"
            else "Italian Nero Portoro marble with antique bronze-gold accents"
        )
    )
    row1 = Adw.SwitchRow(title="Obsidian Gold Marble", subtitle=subtitle)
    row1.set_active(True)
    card_box.append(row1)

    row2 = Adw.ActionRow(
        title="Quick Settings Auto-Sync",
        subtitle="Flip Dark Style in Quick Settings to switch Nero Portoro ↔ Calacatta Gold",
    )
    btn = Gtk.Button(label="Apply")
    btn.add_css_class("suggested-action")
    btn.set_valign(Gtk.Align.CENTER)
    row2.add_suffix(btn)
    card_box.append(row2)
    main_vbox.append(card_box)

    scroll = Gtk.ScrolledWindow()
    scroll.set_child(main_vbox)
    content_toolbar.set_content(scroll)
    split.set_content(content_toolbar)
    win.set_content(split)

    paintable = Gtk.WidgetPaintable.new(win)
    win.present()

    def snap():
        w, h = win.get_width(), win.get_height()
        if w <= 0 or h <= 0:
            return True
        s = Gtk.Snapshot.new()
        paintable.snapshot(s, float(w), float(h))
        node = s.to_node()
        if node is None:
            win.snapshot_child(win.get_content(), s)
            node = s.to_node()
        if node is None:
            return True
        r = Gsk.CairoRenderer.new()
        r.realize(None)
        rect = Graphene.Rect()
        rect.init(0, 0, float(w), float(h))
        r.render_texture(node, rect).save_to_png(out_path)
        r.unrealize()
        print(f"Saved real GTK4 ({mode}): {out_path} ({w}x{h}), CSS errors: {len(errs)}")
        loop.quit()
        return False

    GLib.timeout_add(300, snap)
    loop.run()


def render_icons_child(out_path):
    """Render a crisp dedicated showcase of custom Obsidian-Gold-Icons using GTK4 SVG rendering."""
    import gi
    gi.require_version("Gtk", "4.0")
    gi.require_version("Adw", "1")
    gi.require_version("Gdk", "4.0")
    gi.require_version("Gsk", "4.0")
    gi.require_version("Graphene", "1.0")
    from gi.repository import Gtk, Adw, Gdk, Gsk, GLib, Graphene

    Adw.init()
    loop = GLib.MainLoop()
    Adw.StyleManager.get_default().set_color_scheme(Adw.ColorScheme.FORCE_DARK)

    css = """
    window.icon-gallery { background-color: #0b0c0c; color: #eceae4; }
    .gallery-section-title { font-size: 13px; font-weight: 700; color: #c49e62; letter-spacing: 0.08em; }
    .icon-cell-label { font-size: 12px; color: #d8d4ca; }
    .gallery-card { background-color: #111213; border: 1px solid rgba(196, 158, 98, 0.22); border-radius: 14px; padding: 16px; }
    """
    p = Gtk.CssProvider()
    p.load_from_string(css)
    Gtk.StyleContext.add_provider_for_display(Gdk.Display.get_default(), p, Gtk.STYLE_PROVIDER_PRIORITY_USER)

    win = Gtk.Window()
    win.set_decorated(False)
    win.add_css_class("icon-gallery")
    win.set_default_size(940, 420)

    root = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=18)
    root.set_margin_top(24)
    root.set_margin_bottom(24)
    root.set_margin_start(28)
    root.set_margin_end(28)

    places_dir = os.path.join(ROOT, "Obsidian-Gold-Icons", "scalable", "places")
    mime_dir = os.path.join(ROOT, "Obsidian-Gold-Icons", "scalable", "mimetypes")

    sections = [
        ("FOLDERS & PLACES", [
            ("Folder", places_dir, "folder.svg"),
            ("Home", places_dir, "user-home.svg"),
            ("Desktop", places_dir, "user-desktop.svg"),
            ("Documents", places_dir, "folder-documents.svg"),
            ("Downloads", places_dir, "folder-download.svg"),
            ("Music", places_dir, "folder-music.svg"),
            ("Pictures", places_dir, "folder-pictures.svg"),
            ("Videos", places_dir, "folder-videos.svg"),
        ]),
        ("DOCUMENTS, CODE & MEDIA", [
            ("Python", mime_dir, "text-x-python.svg"),
            ("Shell", mime_dir, "application-x-shellscript.svg"),
            ("C Source", mime_dir, "text-x-csrc.svg"),
            ("JSON", mime_dir, "application-json.svg"),
            ("Archive", mime_dir, "application-x-archive.svg"),
            ("Video", mime_dir, "video-x-generic.svg"),
            ("PDF", mime_dir, "application-pdf.svg"),
            ("Audio", mime_dir, "audio-x-generic.svg"),
            ("Markdown", mime_dir, "text-markdown.svg"),
            ("HTML", mime_dir, "text-html.svg"),
            ("Log", mime_dir, "text-x-log.svg"),
            ("Binary", mime_dir, "application-octet-stream.svg"),
            ("Plain Text", mime_dir, "text-plain.svg"),
            ("JavaScript", mime_dir, "application-javascript.svg"),
            ("Image", mime_dir, "image-x-generic.svg"),
            ("Package", mime_dir, "application-vnd.debian.binary-package.svg"),
        ]),
    ]

    for title, items in sections:
        card = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        card.add_css_class("gallery-card")
        hdr = Gtk.Label(label=title, xalign=0)
        hdr.add_css_class("gallery-section-title")
        card.append(hdr)

        grid = Gtk.Grid()
        grid.set_column_spacing(18)
        grid.set_row_spacing(14)
        grid.set_column_homogeneous(True)
        for i, (label, bdir, svg) in enumerate(items):
            cell = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
            cell.set_halign(Gtk.Align.CENTER)
            img = Gtk.Image.new_from_file(os.path.join(bdir, svg))
            img.set_pixel_size(56)
            cell.append(img)
            lbl = Gtk.Label(label=label)
            lbl.add_css_class("icon-cell-label")
            cell.append(lbl)
            grid.attach(cell, i % 8, i // 8, 1, 1)
        card.append(grid)
        root.append(card)

    win.set_child(root)
    paintable = Gtk.WidgetPaintable.new(win)
    win.present()

    def snap():
        w, h = win.get_width(), win.get_height()
        if w <= 0 or h <= 0:
            return True
        s = Gtk.Snapshot.new()
        paintable.snapshot(s, float(w), float(h))
        node = s.to_node()
        if node is None:
            return True
        r = Gsk.CairoRenderer.new()
        r.realize(None)
        rect = Graphene.Rect()
        rect.init(0, 0, float(w), float(h))
        r.render_texture(node, rect).save_to_png(out_path)
        r.unrealize()
        print(f"Saved icons gallery: {out_path} ({w}x{h})")
        loop.quit()
        return False

    GLib.timeout_add(300, snap)
    loop.run()


def run_broadway_task(args):
    rt_dir = tempfile.mkdtemp(prefix="gtk4-shots-")
    sock_path = os.path.join(rt_dir, "broadway.sock")
    env = os.environ.copy()
    env["XDG_RUNTIME_DIR"] = rt_dir
    env["XDG_CACHE_HOME"] = rt_dir
    env["XDG_CONFIG_HOME"] = rt_dir
    env["GDK_BACKEND"] = "broadway"
    env["BROADWAY_DISPLAY"] = ":9"
    env["GSK_RENDERER"] = "cairo"
    env["GTK_A11Y"] = "none"
    env["GTK_USE_PORTAL"] = "0"
    env.pop("DBUS_SESSION_BUS_ADDRESS", None)
    env["GSETTINGS_BACKEND"] = "memory"

    bw = subprocess.Popen(["gtk4-broadwayd", "-u", sock_path, ":9"], env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    try:
        for _ in range(30):
            if os.path.exists(sock_path) or bw.poll() is not None:
                break
            time.sleep(0.1)
        proc = subprocess.run([sys.executable, "-u", __file__] + args, env=env, capture_output=True, text=True, timeout=15)
        if proc.stdout:
            print(proc.stdout.strip())
        if proc.returncode != 0:
            print("STDERR:", proc.stderr)
            sys.exit(proc.returncode)
    finally:
        bw.terminate()
        try:
            bw.wait(timeout=3)
        except Exception:
            bw.kill()
        shutil.rmtree(rt_dir, ignore_errors=True)


def main():
    if len(sys.argv) >= 3 and sys.argv[1] == "--gtk4":
        render_gtk4_child(sys.argv[2], sys.argv[3])
        return
    if len(sys.argv) >= 3 and sys.argv[1] == "--icons":
        render_icons_child(sys.argv[2])
        return

    os.makedirs(SHOTS, exist_ok=True)

    # 1. Separate Quick Settings previews (Dark, Light, Smoky)
    render_quick_settings(
        os.path.join(ROOT, "Obsidian-Gold", "variants", "real", "quick-settings-marble.png"),
        os.path.join(SHOTS, "quick-settings-dark.png"),
        light=False,
    )
    render_quick_settings(
        os.path.join(ROOT, "Obsidian-Gold-Light", "gnome-shell", "assets", "quick-settings-marble.png"),
        os.path.join(SHOTS, "quick-settings-light.png"),
        light=True,
    )
    render_quick_settings(
        os.path.join(ROOT, "Obsidian-Gold", "variants", "smoky", "quick-settings-marble.png"),
        os.path.join(SHOTS, "quick-settings-smoky.png"),
        light=False,
    )

    # 2. Separate 16:10 GDM Login Screen previews (Dark & Light)
    render_gdm_preview(
        os.path.join(ROOT, "Obsidian-Gold", "gdm", "lockscreen-marble-16x10.png"),
        os.path.join(SHOTS, "gdm-dark.png"),
        light=False,
    )
    render_gdm_preview(
        os.path.join(ROOT, "Obsidian-Gold-Light", "gdm", "lockscreen-marble-16x10.png"),
        os.path.join(SHOTS, "gdm-light.png"),
        light=True,
    )
    render_gdm_preview(
        os.path.join(ROOT, "Obsidian-Gold", "variants", "smoky", "lockscreen-marble-16x10.png"),
        os.path.join(SHOTS, "gdm-smoky.png"),
        light=False,
    )

    # 3. Real OS GTK4 + Libadwaita Files windows (Dark, Light, Smoky) + Custom Icons Showcase
    run_broadway_task(["--gtk4", "dark", os.path.join(SHOTS, "files-dark.png")])
    run_broadway_task(["--gtk4", "light", os.path.join(SHOTS, "files-light.png")])
    run_broadway_task(["--gtk4", "smoky", os.path.join(SHOTS, "files-smoky.png")])
    run_broadway_task(["--icons", os.path.join(SHOTS, "icons-showcase.png")])
    print("All separate README screenshots generated!")


if __name__ == "__main__":
    main()
