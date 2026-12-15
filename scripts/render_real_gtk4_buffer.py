#!/usr/bin/env python3
"""
Render a REAL OS GTK 4.14 + Libadwaita window buffer using gtk4-broadwayd + GSK CairoRenderer
with the actual Obsidian-Gold gtk-4.0 CSS and Obsidian-Gold-Icons SVG folder icons.
"""

import os
import sys
import time
import shutil
import tempfile
import subprocess

ROOT = "/home/stup/Themes for gnome"
OUT_PNG = os.path.join(ROOT, "preview-real-gtk4-window.png")


def run_child():
    import gi
    gi.require_version("Gtk", "4.0")
    gi.require_version("Adw", "1")
    gi.require_version("Gdk", "4.0")
    gi.require_version("Gsk", "4.0")
    gi.require_version("Graphene", "1.0")
    from gi.repository import Gtk, Adw, Gdk, Gsk, GLib, Gio, Graphene

    css_errors = []

    def on_css_error(provider, section, error):
        css_errors.append(f"{section.to_string()}: {error.message}")

    Adw.init()
    loop = GLib.MainLoop()

    # Force dark color scheme like Ubuntu Dark Style
    sm = Adw.StyleManager.get_default()
    sm.set_color_scheme(Adw.ColorScheme.FORCE_DARK)

    # Explicitly load our real Obsidian-Gold gtk-4.0/override.css (what Libadwaita loads via ~/.config/gtk-4.0/gtk.css)
    css_path = os.path.join(ROOT, "Obsidian-Gold", "gtk-4.0", "override.css")
    provider = Gtk.CssProvider()
    provider.connect("parsing-error", on_css_error)
    provider.load_from_path(css_path)
    display = Gdk.Display.get_default()
    Gtk.StyleContext.add_provider_for_display(
        display, provider, Gtk.STYLE_PROVIDER_PRIORITY_USER
    )

    # Register our custom icon theme search path via Gtk.Settings
    icon_theme = Gtk.IconTheme.get_for_display(display)
    icon_theme.add_search_path(ROOT)
    Gtk.Settings.get_default().set_property("gtk-icon-theme-name", "Obsidian-Gold-Icons")

    win = Adw.Window()
    win.set_default_size(1060, 680)
    win.set_title("Files — Obsidian-Gold Real GTK4 Render")
    win.add_css_class("nautilus-window")

    split = Adw.OverlaySplitView()
    split.set_min_sidebar_width(220)
    split.set_max_sidebar_width(240)

    # --- Left Sidebar (Files Places) ---
    sidebar_toolbar = Adw.ToolbarView()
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
        lbl = Gtk.Label(label=label, xalign=0)
        box.append(lbl)
        row.set_child(box)
        sidebar_list.append(row)
        if label == "Home":
            home_row = row
    sidebar_list.select_row(home_row)

    sb_scroll = Gtk.ScrolledWindow()
    sb_scroll.set_child(sidebar_list)
    sidebar_toolbar.set_content(sb_scroll)
    split.set_sidebar(sidebar_toolbar)

    # --- Main Content (Headerbar + Folder Grid + Sample Controls Card) ---
    content_toolbar = Adw.ToolbarView()
    main_hb = Adw.HeaderBar()

    # Path bar pill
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
    path_box.set_size_request(340, -1)
    main_hb.set_title_widget(path_box)

    back_btn = Gtk.Button.new_from_icon_name("go-previous-symbolic")
    fwd_btn = Gtk.Button.new_from_icon_name("go-next-symbolic")
    main_hb.pack_start(back_btn)
    main_hb.pack_start(fwd_btn)

    search_btn = Gtk.Button.new_from_icon_name("system-search-symbolic")
    view_btn = Gtk.Button.new_from_icon_name("view-grid-symbolic")
    main_hb.pack_end(view_btn)
    main_hb.pack_end(search_btn)
    content_toolbar.add_top_bar(main_hb)

    # Main vertical box inside view
    main_vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=18)
    main_vbox.add_css_class("view")
    main_vbox.set_margin_top(20)
    main_vbox.set_margin_bottom(20)
    main_vbox.set_margin_start(22)
    main_vbox.set_margin_end(22)

    flow = Gtk.FlowBox()
    flow.set_valign(Gtk.Align.START)
    flow.set_max_children_per_line(6)
    flow.set_min_children_per_line(5)
    flow.set_column_spacing(14)
    flow.set_row_spacing(16)
    flow.set_selection_mode(Gtk.SelectionMode.SINGLE)

    places_dir = os.path.join(ROOT, "Obsidian-Gold-Icons", "scalable", "places")
    mime_dir = os.path.join(ROOT, "Obsidian-Gold-Icons", "scalable", "mimetypes")
    items = [
        ("Desktop", places_dir, "user-desktop.svg", True),
        ("Documents", places_dir, "folder-documents.svg", False),
        ("Downloads", places_dir, "folder-download.svg", False),
        ("auto_power.sh", mime_dir, "application-x-shellscript.svg", False),
        ("charge.py", mime_dir, "text-x-python.svg", False),
        ("gpu_bench.json", mime_dir, "application-json.svg", False),
        ("cpu_bench.txt", mime_dir, "text-plain.svg", False),
        ("install.log", mime_dir, "text-x-log.svg", False),
        ("tmp.c", mime_dir, "text-x-csrc.svg", False),
        ("sphotik.tar.gz", mime_dir, "application-x-archive.svg", False),
        ("cat_bounce.mp4", mime_dir, "video-x-generic.svg", False),
        ("photorec.se2", mime_dir, "application-octet-stream.svg", False),
        ("notes.pdf", mime_dir, "application-pdf.svg", False),
        ("track.mp3", mime_dir, "audio-x-generic.svg", False),
        ("README.md", mime_dir, "text-markdown.svg", False),
        ("index.html", mime_dir, "text-html.svg", False),
        ("Music", places_dir, "folder-music.svg", False),
        ("Pictures", places_dir, "folder-pictures.svg", False),
    ]
    selected_child = None
    for name, base_dir, svg_file, is_sel in items:
        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        vbox.set_margin_top(10)
        vbox.set_margin_bottom(10)
        vbox.set_margin_start(12)
        vbox.set_margin_end(12)
        vbox.set_halign(Gtk.Align.CENTER)

        svg_path = os.path.join(base_dir, svg_file)
        img = Gtk.Image.new_from_file(svg_path)
        img.set_pixel_size(64)
        vbox.append(img)

        lbl = Gtk.Label(label=name)
        lbl.set_ellipsize(3)
        vbox.append(lbl)

        flow.append(vbox)
        if is_sel:
            selected_child = vbox.get_parent()

    if selected_child is not None:
        flow.select_child(selected_child)

    main_vbox.append(flow)

    # Bottom Preferences card to verify switches, cards, suggested buttons in GTK4
    card_box = Gtk.ListBox()
    card_box.add_css_class("boxed-list")
    card_box.set_selection_mode(Gtk.SelectionMode.NONE)

    row1 = Adw.SwitchRow(title="Obsidian-Gold Theme", subtitle="Subdued deep obsidian surfaces with brushed-gold accents")
    row1.set_active(True)
    card_box.append(row1)

    row2 = Adw.ActionRow(title="Quick Settings Marbling", subtitle="Sparse shiny gold veining peeking between dark pills")
    apply_btn = Gtk.Button(label="Apply")
    apply_btn.add_css_class("suggested-action")
    apply_btn.set_valign(Gtk.Align.CENTER)
    row2.add_suffix(apply_btn)
    card_box.append(row2)

    main_vbox.append(card_box)

    scroll = Gtk.ScrolledWindow()
    scroll.set_child(main_vbox)
    content_toolbar.set_content(scroll)
    split.set_content(content_toolbar)
    win.set_content(split)

    paintable = Gtk.WidgetPaintable.new(win)
    win.present()

    def snapshot_window():
        w = win.get_width()
        h = win.get_height()
        if w <= 0 or h <= 0:
            return True

        snap = Gtk.Snapshot.new()
        paintable.snapshot(snap, float(w), float(h))
        node = snap.to_node()
        if node is None:
            # Force a snapshot via the root content widget if paintable hasn't cached yet
            content = win.get_content()
            win.snapshot_child(content, snap)
            node = snap.to_node()
        if node is None:
            return True

        renderer = Gsk.CairoRenderer.new()
        renderer.realize(None)
        rect = Graphene.Rect()
        rect.init(0, 0, float(w), float(h))
        texture = renderer.render_texture(node, rect)
        texture.save_to_png(OUT_PNG)
        renderer.unrealize()

        print(f"REAL GTK4 BUFFER SAVED: {OUT_PNG} ({w}x{h})")
        if css_errors:
            print("CSS PARSE ERRORS:")
            for e in css_errors:
                print("  -", e)
        else:
            print("CSS VALIDATION: 0 errors, 0 warnings!")
        loop.quit()
        return False

    GLib.timeout_add(300, snapshot_window)
    loop.run()


def main():
    if "--child" in sys.argv:
        run_child()
        return

    rt_dir = tempfile.mkdtemp(prefix="gtk4-obs-")
    sock_path = os.path.join(rt_dir, "broadway.sock")
    env = os.environ.copy()
    env["XDG_RUNTIME_DIR"] = rt_dir
    env["XDG_CACHE_HOME"] = rt_dir
    env["XDG_CONFIG_HOME"] = rt_dir
    env["GDK_BACKEND"] = "broadway"
    env["BROADWAY_DISPLAY"] = ":7"
    env["GSK_RENDERER"] = "cairo"
    env["GTK_A11Y"] = "none"
    env["GTK_USE_PORTAL"] = "0"
    env.pop("DBUS_SESSION_BUS_ADDRESS", None)
    env["GSETTINGS_BACKEND"] = "memory"

    bw = subprocess.Popen(
        ["gtk4-broadwayd", "-u", sock_path, ":7"],
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    try:
        # Wait briefly for broadway socket
        for _ in range(30):
            if os.path.exists(sock_path) or bw.poll() is not None:
                break
            time.sleep(0.1)

        proc = subprocess.run(
            [sys.executable, "-u", __file__, "--child"],
            env=env,
            capture_output=True,
            text=True,
            timeout=10,
        )
        print(proc.stdout)
        if proc.stderr:
            print("STDERR:", proc.stderr)
        if proc.returncode != 0:
            sys.exit(proc.returncode)
    finally:
        bw.terminate()
        try:
            bw.wait(timeout=3)
        except Exception:
            bw.kill()
        shutil.rmtree(rt_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
