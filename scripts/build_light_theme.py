#!/usr/bin/env python3
"""
Build the complete Obsidian-Gold-Light (Italian Calacatta Gold Marble) GNOME 46 theme:
  - GNOME Shell 46 (Calacatta Gold Top Bar + Quick Settings with dark obsidian-gold active toggles)
  - GTK4 / Libadwaita (warm alabaster canvas + Calacatta headerbar/sidebar + exact 4-quadrant + origin)
  - GTK3 (full extracted Yaru light base + gresource + clean alabaster :backdrop lock)
  - 16:10 GDM Login Screen gresource (Calacatta Gold marble + dark obsidian clock & antique-gold date)
  - Uses the existing dark Obsidian-Gold-Icons (high-contrast black-and-gold icons on warm alabaster!)
"""

import os
import shutil
import tempfile
import subprocess
from PIL import Image, ImageDraw, ImageFont

ROOT = "/home/stup/Themes for gnome"
LIGHT_ROOT = os.path.join(ROOT, "Obsidian-Gold-Light")
YARU_SHELL_LIGHT = "/usr/share/gnome-shell/theme/Yaru"
YARU_GTK4_LIGHT = "/usr/share/themes/Yaru/gtk-4.0"
YARU_GTK3_LIGHT = "/usr/share/themes/Yaru/gtk-3.0"
YARU_META_LIGHT = "/usr/share/themes/Yaru/metacity-1"
YARU_GRES = "/usr/share/gnome-shell/theme/Yaru/gnome-shell-theme.gresource"

INDEX_THEME = """[Desktop Entry]
Type=X-GNOME-Metatheme
Name=Obsidian-Gold-Light
Comment=Subdued warm Italian Calacatta Gold white marble theme paired with Obsidian-Gold dark icons
Encoding=UTF-8

[X-GNOME-Metatheme]
GtkTheme=Obsidian-Gold-Light
MetacityTheme=Obsidian-Gold-Light
IconTheme=Obsidian-Gold-Icons
CursorTheme=Yaru
ButtonLayout=close,minimize,maximize:appmenu
"""

# Recolor Yaru orange hex + rgba accents -> rich antique Calacatta gold
YARU_LIGHT_COLOR_MAP = {
    "#E95420": "#a67f3c",
    "#e95420": "#a67f3c",
    "#d34615": "#946f32",
    "#d14515": "#946f32",
    "#c54113": "#826029",
    "#e54c17": "#a67f3c",
    "#e64c17": "#ad8541",
    "#ea5d2c": "#b68e48",
    "#ec6b3e": "#bf9750",
    "#e95c2a": "#b38b46",
    "#ef8661": "#c49c58",
    "#ef845f": "#be9652",
    "#f1916f": "#cca664",
    "#f4a88d": "#d8b678",
    "#481807": "#2b2112",
    "rgba(239, 134, 97,": "rgba(166, 127, 60,",
    "rgba(233, 84, 32,": "rgba(156, 118, 52,",
    "rgba(211, 70, 21,": "rgba(140, 104, 44,",
    "rgba(226, 156, 131,": "rgba(176, 138, 70,",
    "-st-accent-color": "#b6924e",
    "-st-accent-fg-color": "#faf4e6",
}

GNOME_SHELL_LIGHT_OVERRIDES = r"""
/* ==========================================================================
   OBSIDIAN-GOLD-LIGHT (CALACATTA GOLD MARBLE) GNOME 46 SHELL OVERRIDES
   Warm matte Italian alabaster + dove-grey & gold veins + obsidian accents
   ========================================================================== */

/* --- Top Panel: Calacatta Gold Marble + Crisp Dark Obsidian Ink --- */
#panel {
  height: 2.35em;
  background-color: #eef0f3;
  background-image: url("assets/panel-marble.png");
  background-repeat: repeat;
  border: 0px;
  box-shadow: none;
  transition-duration: 0ms;
  color: #1a1916;
  font-weight: 600;
}

#panel .panel-button,
#panel .panel-button StLabel,
#panel .panel-button StIcon,
#panel .system-status-icon,
#panel .panel-status-indicators-box StIcon,
#panel .panel-status-menu-box StIcon,
#panel .panel-status-menu-box StLabel {
  color: #16181c !important;
}

#panel .panel-button.screen-recording-indicator,
#panel .panel-button.screen-recording-indicator StLabel,
#panel .panel-button.screen-recording-indicator StIcon,
#panel .panel-button.screen-sharing-indicator,
#panel .panel-button.screen-sharing-indicator StLabel,
#panel .panel-button.screen-sharing-indicator StIcon {
  color: #ffffff !important;
}

#panel .panel-button:hover,
#panel .panel-button:focus {
  box-shadow: inset 0 0 0 100px rgba(156, 118, 52, 0.16);
  color: #100f0d;
}

#panel .panel-button:active,
#panel .panel-button:checked {
  box-shadow: inset 0 0 0 100px rgba(38, 32, 24, 0.18);
  color: #0e0d0b;
}

#panel .panel-button:active:hover,
#panel .panel-button:checked:hover {
  box-shadow: inset 0 0 0 100px rgba(38, 32, 24, 0.24);
}

#panel .panel-button.clock-display {
  color: #1a1916;
}

#panel .panel-button.clock-display:hover .clock,
#panel .panel-button.clock-display:focus .clock {
  box-shadow: inset 0 0 0 100px rgba(156, 118, 52, 0.16);
}

#panel .panel-button.clock-display:active .clock,
#panel .panel-button.clock-display:checked .clock {
  box-shadow: inset 0 0 0 100px rgba(38, 32, 24, 0.18);
}

#panel .panel-button#panelActivities .workspace-dot {
  background-color: #8c6930;
}

/* --- Popovers (clean warm alabaster) & Quick Settings (Calacatta Gold marble) --- */
.popup-menu-content,
.candidate-popup-content {
  background-color: #f1f3f6;
  border-radius: 16px;
  border: 1px solid rgba(152, 118, 62, 0.34);
  box-shadow: 0 2px 6px 0 rgba(20, 18, 14, 0.18);
  color: #1b1a17;
}

.quick-settings {
  padding: 18px;
  border-radius: 16px;
  border: 1px solid rgba(152, 118, 62, 0.44);
  background-color: #eef0f3;
  background-image: url("assets/quick-settings-marble.png");
  background-repeat: repeat;
  box-shadow: none;
}

.quick-settings-grid {
  spacing-rows: 12px;
  spacing-columns: 12px;
}

/* --- Frosted Warm Alabaster Pills (lets Calacatta grey & gold veins peek cleanly in between!) --- */
.quick-menu-toggle,
.quick-toggle-has-menu {
  background-color: transparent;
  border: none;
  box-shadow: none;
}

.quick-toggle,
.quick-menu-toggle .quick-toggle,
.quick-menu-toggle .quick-toggle-arrow,
.quick-toggle-has-menu .quick-toggle,
.quick-toggle-has-menu .quick-toggle-menu-button {
  background-color: rgba(248, 249, 251, 0.86);
  color: #1d1b18;
  box-shadow: none;
}

.quick-toggle {
  border: 1px solid rgba(115, 122, 134, 0.22);
}

.quick-menu-toggle .quick-toggle,
.quick-toggle-has-menu .quick-toggle {
  border: 1px solid rgba(115, 122, 134, 0.22);
  border-right-width: 0px;
}

.quick-menu-toggle .quick-toggle:ltr:last-child,
.quick-menu-toggle .quick-toggle:rtl:last-child,
.quick-toggle-has-menu .quick-toggle:ltr:last-child,
.quick-toggle-has-menu .quick-toggle:rtl:last-child {
  border: 1px solid rgba(115, 122, 134, 0.22);
}

.quick-menu-toggle .quick-toggle-arrow,
.quick-toggle-has-menu .quick-toggle-menu-button {
  border: 1px solid rgba(115, 122, 134, 0.22);
  border-left-color: rgba(115, 122, 134, 0.24);
}

.quick-toggle:hover,
.quick-menu-toggle .quick-toggle:hover,
.quick-menu-toggle .quick-toggle-arrow:hover,
.quick-toggle-has-menu .quick-toggle:hover,
.quick-toggle-has-menu .quick-toggle-menu-button:hover {
  background-color: rgba(255, 255, 255, 0.94);
  border-color: rgba(158, 122, 62, 0.45);
  color: #11100e;
}

/* --- Active Quick Toggles: Smoked Obsidian-Gold (matches your dark icons — Yin-Yang twin!) --- */
.quick-toggle:checked,
.quick-menu-toggle .quick-toggle:checked,
.quick-menu-toggle .quick-toggle-arrow:checked,
.quick-toggle-has-menu .quick-toggle:checked,
.quick-toggle-has-menu .quick-toggle-menu-button:checked {
  background-color: #16171a;
  background-gradient-direction: horizontal;
  background-gradient-start: #141518;
  background-gradient-end: #24262b;
  color: #faf4e6;
  border: 1px solid rgba(182, 144, 82, 0.72);
  box-shadow: none;
}

.quick-menu-toggle .quick-toggle:checked,
.quick-toggle-has-menu .quick-toggle:checked {
  border-right-width: 0px;
}

.quick-menu-toggle .quick-toggle:checked:ltr:last-child,
.quick-menu-toggle .quick-toggle:checked:rtl:last-child,
.quick-toggle-has-menu .quick-toggle:checked:ltr:last-child,
.quick-toggle-has-menu .quick-toggle:checked:rtl:last-child {
  border-right-width: 1px;
}

.quick-toggle:checked .quick-toggle-icon,
.quick-menu-toggle .quick-toggle:checked .quick-toggle-icon,
.quick-toggle-has-menu .quick-toggle:checked .quick-toggle-icon {
  color: #e2c084;
}

.quick-toggle:checked .quick-toggle-subtitle,
.quick-menu-toggle .quick-toggle:checked .quick-toggle-subtitle,
.quick-toggle-has-menu .quick-toggle:checked .quick-toggle-subtitle {
  color: rgba(236, 218, 184, 0.80);
}

.quick-menu-toggle .quick-toggle-arrow:checked,
.quick-toggle-has-menu .quick-toggle-menu-button:checked {
  border: 1px solid rgba(182, 144, 82, 0.72);
  border-left-color: rgba(206, 168, 110, 0.35);
}

.quick-toggle-has-menu .quick-toggle-separator {
  background-color: rgba(182, 144, 82, 0.30);
}

.quick-toggle:checked:hover,
.quick-menu-toggle .quick-toggle:checked:hover,
.quick-menu-toggle .quick-toggle-arrow:checked:hover,
.quick-toggle-has-menu .quick-toggle:checked:hover,
.quick-toggle-has-menu .quick-toggle-menu-button:checked:hover {
  background-color: #1e2024;
  background-gradient-direction: horizontal;
  background-gradient-start: #181a1e;
  background-gradient-end: #2d3036;
  border-color: rgba(204, 166, 102, 0.85);
  color: #fffbf0;
}

.quick-toggle:checked:active,
.quick-menu-toggle .quick-toggle:checked:active,
.quick-menu-toggle .quick-toggle-arrow:checked:active,
.quick-toggle-has-menu .quick-toggle:checked:active,
.quick-toggle-has-menu .quick-toggle-menu-button:checked:active {
  background-color: #101114;
  background-gradient-direction: horizontal;
  background-gradient-start: #0d0e10;
  background-gradient-end: #1e2025;
  color: #f4e6c8;
}

/* --- Quick Settings Header Buttons --- */
.quick-settings .icon-button,
.quick-settings .button {
  background-color: rgba(248, 249, 251, 0.86);
  color: #1c1a17;
  border: 1px solid rgba(115, 122, 134, 0.22);
  box-shadow: none;
}

.quick-settings .icon-button:hover,
.quick-settings .button:hover {
  background-color: rgba(255, 255, 255, 0.96);
  border-color: rgba(158, 122, 62, 0.50);
  color: #100f0d;
}

.quick-settings .icon-button:active,
.quick-settings .button:active {
  background-color: rgba(166, 127, 60, 0.18);
  border-color: rgba(158, 122, 62, 0.65);
}

.quick-settings .background-apps-quick-toggle {
  background-color: rgba(244, 246, 249, 0.78);
  border: 1px solid rgba(115, 122, 134, 0.20);
  box-shadow: none;
  color: #1c1a17;
}

.quick-settings .background-apps-quick-toggle:hover {
  background-color: rgba(255, 255, 255, 0.92);
  border-color: rgba(158, 122, 62, 0.42);
}

/* --- Quick Settings Sub-menus (Wi-Fi, Bluetooth, Power Mode) — ALL states clean alabaster! --- */
.quick-toggle-menu,
.quick-toggle-menu:hover,
.quick-toggle-menu:focus,
.quick-toggle-menu:focus:hover,
.quick-toggle-menu:active,
.quick-toggle-menu:active:hover,
.quick-toggle-menu:active:focus,
.quick-toggle-menu:insensitive {
  background-color: rgba(246, 247, 250, 0.96);
  border: 1px solid rgba(152, 118, 62, 0.34);
  border-radius: 14px;
  box-shadow: none !important;
  color: #1b1a17;
}

.quick-toggle-menu .header .title {
  color: #141311;
}

.quick-toggle-menu .header .icon {
  background-color: rgba(166, 127, 60, 0.15);
  color: #826029;
}

.quick-toggle-menu .header .icon.active {
  background-color: #16171a;
  color: #e6c68a;
}

.quick-toggle-menu .popup-menu-item {
  color: #1d1b18;
  background-color: transparent;
}

.quick-toggle-menu .popup-menu-item:hover,
.quick-toggle-menu .popup-menu-item:focus {
  background-color: rgba(166, 127, 60, 0.16);
  color: #100f0d;
}

.quick-toggle-menu .popup-menu-item:active {
  background-color: rgba(166, 127, 60, 0.26);
  color: #100f0d;
}

/* --- Antique-Gold & Obsidian Sliders --- */
.slider {
  -barlevel-height: 5px;
  -barlevel-background-color: rgba(42, 38, 32, 0.18);
  -barlevel-border-width: 1px;
  -barlevel-border-color: rgba(115, 122, 134, 0.18);
  -barlevel-active-background-color: #a88240;
  -barlevel-active-border-color: rgba(120, 88, 36, 0.35);
  -barlevel-overdrive-color: #b5453a;
  -slider-handle-radius: 0.62em;
  -slider-handle-border-width: 1.5px;
  -slider-handle-border-color: #a88240;
  color: #1f1c17;
}

.quick-slider .slider-bin:focus {
  box-shadow: inset 0 0 0 1.5px rgba(166, 127, 60, 0.55) !important;
  background-color: rgba(166, 127, 60, 0.10);
}

/* --- Popup Menu Items --- */
.popup-menu-item {
  border-radius: 10px;
  color: #1c1a17;
}

.popup-menu-item:hover,
.popup-menu-item:focus {
  background-color: rgba(166, 127, 60, 0.16);
  color: #100f0d;
}

.popup-menu-item:active {
  background-color: rgba(166, 127, 60, 0.26);
}

.popup-separator-menu-item .popup-separator-menu-item-separator {
  background-color: rgba(120, 108, 88, 0.22);
}

/* --- Calendar, Date Menu & Notifications --- */
.calendar,
.datemenu-today-button,
.message,
.events-button,
.world-clocks-button,
.weather-button,
.message:focus,
.events-button:focus,
.world-clocks-button:focus,
.weather-button:focus {
  background-color: rgba(248, 249, 251, 0.92);
  border: 1px solid rgba(152, 118, 62, 0.24);
  border-radius: 12px;
  box-shadow: none;
  color: #1c1a17;
}

.datemenu-today-button:hover,
.message:hover,
.events-button:hover,
.world-clocks-button:hover,
.weather-button:hover,
.message:active,
.events-button:active,
.world-clocks-button:active,
.weather-button:active {
  background-color: rgba(255, 255, 255, 0.98);
  border-color: rgba(158, 122, 62, 0.45);
  box-shadow: none;
}

.calendar .calendar-day.calendar-today {
  background-color: #16171a;
  color: #f6e7c6;
  font-weight: bold;
}

.calendar .calendar-day.calendar-today:hover {
  background-color: #24262b;
  color: #fff8e6;
}

/* --- Local Gold-Tinted Light Switches & Checkboxes --- */
.toggle-switch {
  background-image: url("toggle-off-light.svg");
}

.toggle-switch:checked {
  background-image: url("toggle-on-light.svg");
}

.check-box StBin {
  background-image: url("checkbox-off-light.svg");
}

.check-box:focus StBin {
  background-image: url("checkbox-off-focused-light.svg");
}

.check-box:checked StBin {
  background-image: url("checkbox-light.svg");
}

.check-box:focus:checked StBin {
  background-image: url("checkbox-focused-light.svg");
}

/* --- Overview Search & Dash --- */
.search-entry {
  background-color: rgba(248, 249, 251, 0.92);
  border: 1px solid rgba(152, 118, 62, 0.32);
  color: #191815;
}

.search-entry:focus {
  border-color: rgba(166, 127, 60, 0.72);
  box-shadow: inset 0 0 0 1px rgba(166, 127, 60, 0.45);
}

#dash .dash-background {
  background-color: rgba(238, 240, 244, 0.88);
  border: 1px solid rgba(152, 118, 62, 0.28);
}

.osd-window,
.switcher-list,
.resize-popup {
  background-color: rgba(246, 247, 250, 0.95);
  border: 1px solid rgba(152, 118, 62, 0.34);
  border-radius: 16px;
  color: #1b1a17;
}
"""

GTK4_LIGHT_CSS = r"""/* ==========================================================================
   OBSIDIAN-GOLD-LIGHT (CALACATTA GOLD MARBLE) GTK4 / LIBADWAITA THEME
   Warm matte Italian alabaster (#eef0f3 / #ebedf1) + antique gold + black icons
   ========================================================================== */

/* --- Core Libadwaita / GTK4 Light Palette (color-picked from Calacatta Gold stone) --- */
@define-color accent_bg_color #16171a;
@define-color accent_fg_color #faf4e6;
@define-color accent_color #967032;

@define-color window_bg_color #eef0f3;
@define-color window_fg_color #1a1916;

@define-color view_bg_color #f4f5f7;
@define-color view_fg_color #181715;

@define-color headerbar_bg_color #ebedf1;
@define-color headerbar_fg_color #191815;
@define-color headerbar_border_color rgba(152, 118, 62, 0.26);
@define-color headerbar_backdrop_color #e6e9ee;
@define-color headerbar_shade_color rgba(24, 22, 18, 0.08);

@define-color sidebar_bg_color #ebedf1;
@define-color sidebar_fg_color #1c1a17;
@define-color sidebar_backdrop_color #e5e8ed;
@define-color sidebar_shade_color rgba(24, 22, 18, 0.06);
@define-color sidebar_border_color rgba(152, 118, 62, 0.26);

@define-color secondary_sidebar_bg_color #e6e9ee;
@define-color secondary_sidebar_fg_color #1c1a17;

@define-color card_bg_color #f8f9fb;
@define-color card_fg_color #191815;
@define-color card_shade_color rgba(24, 22, 18, 0.06);

@define-color dialog_bg_color #f1f3f6;
@define-color dialog_fg_color #191815;

@define-color popover_bg_color #f6f7fa;
@define-color popover_fg_color #191815;
@define-color popover_shade_color rgba(24, 22, 18, 0.10);

@define-color shade_color rgba(24, 22, 18, 0.08);
@define-color scrollbar_outline_color rgba(255, 255, 255, 0.5);

/* --- Solid Warm Alabaster Surfaces (pure GTK4 apps like Transmission + clean :backdrop) --- */
window.background,
dialog.background {
  background-color: #eef0f3;
  color: #1a1916;
}

window.background:backdrop,
dialog.background:backdrop,
.background:backdrop {
  background-color: #e6e9ee;
  color: rgba(26, 25, 22, 0.72);
}

.view,
treeview.view,
listview,
gridview {
  background-color: #f4f5f7;
  color: #181715;
}

/* --- Window & Subtle Antique-Gold Rim --- */
window.csd {
  box-shadow: 0 8px 26px rgba(24, 20, 14, 0.20), 0 0 0 1px rgba(152, 118, 62, 0.28);
}

window.csd:backdrop {
  box-shadow: 0 4px 14px rgba(24, 20, 14, 0.12), 0 0 0 1px rgba(152, 118, 62, 0.16);
}

window.csd.maximized,
window.csd.tiled,
window.csd.fullscreen {
  box-shadow: none;
  border-radius: 0;
}

window.csd.maximized headerbar,
window.csd.tiled headerbar {
  box-shadow: inset 0 -1px 0 rgba(152, 118, 62, 0.24);
  border-radius: 0;
}

/* --- Headerbar with Statuario Marble (pixel-exact + origin across split panes!) --- */
headerbar {
  min-height: 46px;
  background-color: #ebedf1;
  background-image: url("assets/header-marble.png");
  background-repeat: repeat-x;
  background-position: top right;
  border: none;
  box-shadow: inset 0 -1px 0 rgba(152, 118, 62, 0.26);
  color: #16181c;
}

headerbar label,
headerbar image,
headerbar button,
headerbar .title,
headerbar viewswitcher button {
  color: #16181c;
}

headerbar:backdrop {
  background-color: #e5e8ed;
  background-image: none;
  border: none;
  box-shadow: inset 0 -1px 0 rgba(152, 118, 62, 0.16);
  color: rgba(25, 24, 21, 0.65);
}

toolbarview > .top-bar {
  border: none;
  box-shadow: none;
  padding: 0;
  margin: 0;
}

toolbarview > .top-bar box.collapse-spacing,
toolbarview > .top-bar box.collapse-spacing > headerbar {
  margin-top: 0;
  margin-bottom: 0;
  padding-top: 0;
  padding-bottom: 0;
}

/* --- Continuous Calacatta Gold Sidebar Marble (400px wide, exact + origin!) --- */
.sidebar-pane,
overlay-split-view > .sidebar-pane,
navigation-split-view > .sidebar-pane {
  background-color: #ebedf1;
  background-image: url("assets/sidebar-marble.png");
  background-repeat: repeat-y;
  background-position: top left;
  border: none;
}

.sidebar-pane headerbar {
  min-height: 46px;
  background-color: transparent;
  background-image: none;
  border: none;
  box-shadow: inset 0 -1px 0 rgba(152, 118, 62, 0.26);
}

.sidebar-pane headerbar:backdrop {
  background-color: rgba(226, 222, 213, 0.72);
  background-image: none;
  border: none;
  box-shadow: inset 0 -1px 0 rgba(152, 118, 62, 0.16);
}

.navigation-sidebar,
placessidebar {
  background-color: transparent;
  background-image: none;
}

.navigation-sidebar row,
placessidebar row {
  border-radius: 9px;
  margin: 1px 6px;
  color: #1d1b18;
}

.navigation-sidebar row:hover,
placessidebar row:hover {
  background-color: rgba(166, 127, 60, 0.12);
}

.navigation-sidebar row:selected,
placessidebar row:selected {
  background-color: rgba(38, 32, 24, 0.12);
  box-shadow: inset 0 0 0 1px rgba(158, 122, 62, 0.45);
  color: #0d0e10;
}

.navigation-sidebar row:selected image,
placessidebar row:selected image {
  color: #8f6b2e;
}

/* Single native split-view vertical separator */
leaflet > separator,
flap > separator,
paned > separator,
navigation-split-view > separator,
overlay-split-view > separator {
  background-color: rgba(152, 118, 62, 0.26);
}

/* --- Nautilus / Files Path Bar & Selection Polish --- */
.nautilus-window .path-bar-box,
#NautilusPathBar {
  background-color: rgba(248, 249, 251, 0.88);
  border: 1px solid rgba(152, 118, 62, 0.28);
  border-radius: 9px;
}

.nautilus-window gridview > child,
.nautilus-window listview > row,
flowboxchild {
  border-radius: 10px;
}

.nautilus-window gridview > child:hover,
.nautilus-window listview > row:hover {
  background-color: rgba(166, 127, 60, 0.11);
  box-shadow: inset 0 0 0 1px rgba(166, 127, 60, 0.24);
}

.nautilus-window gridview > child:selected,
.nautilus-window listview > row:selected,
flowboxchild:selected {
  background-color: rgba(176, 138, 70, 0.18);
  box-shadow: inset 0 0 0 1px rgba(156, 118, 52, 0.56);
  color: #0d0e10;
}

/* --- Popovers, Menus, Cards & Switches --- */
popover.background > contents {
  background-color: #f6f7fa;
  border: 1px solid rgba(152, 118, 62, 0.32);
  box-shadow: 0 8px 22px rgba(24, 20, 14, 0.16);
  border-radius: 13px;
}

popover.menu modelbutton:hover {
  background-color: rgba(166, 127, 60, 0.16);
  color: #12110e;
}

.card,
list.boxed-list {
  background-color: #f8f9fb;
  border: 1px solid rgba(152, 118, 62, 0.20);
}

switch:checked {
  background-color: #16171a;
  background-image: linear-gradient(90deg, #1d1914, #3b3021);
}

switch:checked > slider {
  background-color: #f5e6c4;
}

button.suggested-action {
  background-image: linear-gradient(135deg, #241e16, #3d3122);
  color: #faf3e2;
  border: 1px solid rgba(182, 144, 82, 0.65);
  font-weight: 600;
}

button.suggested-action:hover {
  background-image: linear-gradient(135deg, #30281d, #4c3d2a);
}

entry:focus-within {
  outline-color: rgba(166, 127, 60, 0.58);
}

/* --- Mutter X11/SSD Frames (Terminator, Transmission via mutter-x11-frames GTK4) --- */
headerbar.default-decoration,
.default-decoration.titlebar:not(headerbar) {
  min-height: 36px;
  padding: 4px 8px;
}

window:not(.maximized):not(.tiled):not(.fullscreen) headerbar.default-decoration,
window:not(.maximized):not(.tiled):not(.fullscreen) .default-decoration.titlebar:not(headerbar),
window:not(.maximized):not(.tiled):not(.fullscreen) {
  border-radius: 12px 12px 0 0;
}

window.csd:not(.maximized):not(.tiled):not(.fullscreen) {
  border-radius: 12px;
}

window.maximized headerbar.default-decoration,
window.tiled headerbar.default-decoration,
window.fullscreen headerbar.default-decoration,
window.maximized .default-decoration.titlebar:not(headerbar),
window.tiled .default-decoration.titlebar:not(headerbar),
window.fullscreen .default-decoration.titlebar:not(headerbar),
window.maximized,
window.tiled,
window.fullscreen {
  border-radius: 0;
}

/* --- Window Controls: Alabaster Medallions with Antique-Gold & Muted Crimson Hover --- */
windowcontrols > button,
windowcontrols button,
headerbar.default-decoration windowcontrols button,
.default-decoration.titlebar:not(headerbar) windowcontrols button {
  background: transparent;
  background-color: transparent;
  background-image: none;
  border: none;
  box-shadow: none;
  min-width: 26px;
  min-height: 26px;
  padding: 1px;
  margin: 0 3px;
}

windowcontrols > button:hover,
windowcontrols button:hover,
windowcontrols > button:active,
windowcontrols button:active,
headerbar.default-decoration windowcontrols button:hover,
headerbar.default-decoration windowcontrols button:active {
  background: transparent;
  background-color: transparent;
  background-image: none;
  border: none;
  box-shadow: none;
}

windowcontrols > button > image,
windowcontrols button > image,
headerbar.default-decoration windowcontrols button > image,
.default-decoration.titlebar:not(headerbar) windowcontrols button > image {
  min-width: 24px;
  min-height: 24px;
  padding: 0;
  border-radius: 9999px;
  background-color: rgba(248, 249, 251, 0.88);
  background-image: none;
  border: 1px solid rgba(108, 98, 82, 0.26);
  color: #1f1d19;
  box-shadow: none;
}

windowcontrols > button:hover > image,
windowcontrols button:hover > image,
headerbar.default-decoration windowcontrols button:hover > image {
  background-color: rgba(38, 32, 24, 0.90);
  border-color: rgba(182, 144, 82, 0.82);
  color: #f6e7c6;
}

windowcontrols > button:active > image,
windowcontrols button:active > image,
headerbar.default-decoration windowcontrols button:active > image {
  background-color: rgba(24, 20, 15, 0.96);
  border-color: rgba(204, 166, 102, 0.92);
  color: #fffaf0;
}

windowcontrols > button.close:hover > image,
windowcontrols button.close:hover > image,
headerbar.default-decoration windowcontrols button.close:hover > image {
  background-color: rgba(164, 64, 58, 0.92);
  border-color: rgba(132, 42, 38, 0.85);
  color: #fff6f5;
}

windowcontrols > button.close:active > image,
windowcontrols button.close:active > image,
headerbar.default-decoration windowcontrols button.close:active > image {
  background-color: rgba(134, 48, 44, 0.96);
  border-color: rgba(108, 32, 28, 0.92);
  color: #ffffff;
}

windowcontrols > button:backdrop > image,
windowcontrols button:backdrop > image,
headerbar.default-decoration windowcontrols button:backdrop > image {
  background-color: rgba(236, 233, 225, 0.65);
  border-color: rgba(108, 98, 82, 0.14);
  color: rgba(31, 29, 25, 0.48);
}

/* --- Scrollbars --- */
scrollbar slider {
  background-color: rgba(138, 108, 56, 0.32);
}

scrollbar slider:hover {
  background-color: rgba(138, 108, 56, 0.56);
}

scrollbar slider:active {
  background-color: rgba(38, 32, 24, 0.72);
}
"""

GTK3_LIGHT_CSS = r"""/* ==========================================================================
   OBSIDIAN-GOLD-LIGHT (CALACATTA GOLD MARBLE) GTK3 THEME
   Extends full extracted Yaru light base + gresource with warm alabaster
   surfaces, clean :backdrop lock, antique-gold accents & Alabaster Medallions
   ========================================================================== */
@import url("yaru-base.css");

@define-color theme_bg_color #eef0f3;
@define-color theme_fg_color #1a1916;
@define-color theme_base_color #f4f5f7;
@define-color theme_text_color #181715;
@define-color theme_selected_bg_color #16171a;
@define-color theme_selected_fg_color #faf4e6;
@define-color borders rgba(152, 118, 62, 0.26);
@define-color unfocused_borders rgba(152, 118, 62, 0.16);

window,
.background,
dialog,
messagedialog {
  background-color: #eef0f3;
  color: #1a1916;
}

window:backdrop,
.background:backdrop,
dialog:backdrop,
messagedialog:backdrop {
  background-color: #e6e9ee;
  color: rgba(26, 25, 22, 0.72);
}

dialog button:not(.titlebutton):not(.suggested-action):not(.destructive-action),
messagedialog button:not(.titlebutton):not(.suggested-action):not(.destructive-action) {
  background-color: #f8f9fb;
  background-image: none;
  border-color: rgba(152, 118, 62, 0.30);
  color: #1a1916;
  box-shadow: none;
}

dialog button:not(.titlebutton):not(.suggested-action):not(.destructive-action):hover,
messagedialog button:not(.titlebutton):not(.suggested-action):not(.destructive-action):hover {
  background-color: #faf7f0;
  border-color: rgba(158, 122, 62, 0.52);
}

dialog button:not(.titlebutton):not(.suggested-action):not(.destructive-action):backdrop,
messagedialog button:not(.titlebutton):not(.suggested-action):not(.destructive-action):backdrop {
  background-color: #eef0f3;
  background-image: none;
  border-color: rgba(152, 118, 62, 0.18);
  color: rgba(26, 25, 22, 0.65);
}

dialog button:focus,
messagedialog button:focus {
  border-color: rgba(156, 118, 52, 0.75);
  outline-color: rgba(156, 118, 52, 0.55);
}

check,
radio {
  background-color: #f8f9fb;
  background-image: none;
  border-color: rgba(138, 108, 56, 0.42);
}

check:backdrop,
radio:backdrop {
  background-color: #f1f3f6;
  background-image: none;
  border-color: rgba(138, 108, 56, 0.24);
}

headerbar,
.titlebar,
.titlebar:not(headerbar),
.ssd .titlebar {
  min-height: 40px;
  padding: 0 8px;
  background-color: #ebedf1;
  background-image: url("assets/header-marble.png");
  background-repeat: repeat-x;
  background-position: top right;
  border-top: 0px solid transparent;
  border-bottom: 1px solid rgba(152, 118, 62, 0.26);
  box-shadow: none;
  color: #191815;
}

headerbar:backdrop,
.titlebar:backdrop,
.titlebar:backdrop:not(headerbar),
.ssd .titlebar:backdrop {
  background-color: #e5e8ed;
  background-image: none;
  border-top: 0px solid transparent;
  border-bottom: 1px solid rgba(152, 118, 62, 0.16);
  box-shadow: none;
  color: rgba(25, 24, 21, 0.62);
}

.ssd:not(.maximized):not(.tiled) decoration,
.ssd:not(.maximized):not(.tiled) .titlebar,
window.csd:not(.maximized):not(.tiled) > headerbar,
window.csd:not(.maximized):not(.tiled) > .titlebar {
  border-radius: 12px 12px 0 0;
}

window.maximized decoration,
window.maximized decoration:backdrop,
.ssd.maximized decoration,
.ssd.maximized decoration:backdrop,
window.tiled decoration,
.ssd.tiled decoration {
  margin: 0;
  border: 0;
  border-radius: 0;
  box-shadow: none;
}

window.maximized headerbar,
window.maximized .titlebar,
.ssd.maximized .titlebar,
window.tiled headerbar,
window.tiled .titlebar {
  border-top: 0;
  border-radius: 0;
  box-shadow: none;
}

notebook > header {
  background-color: #e5e8ed;
  border-color: rgba(152, 118, 62, 0.24);
}

notebook > header.top > tabs > tab {
  background-color: #e8e5dc;
  color: rgba(26, 25, 22, 0.72);
  border-color: rgba(152, 118, 62, 0.18);
  padding: 6px 14px;
}

notebook > header.top > tabs > tab:hover {
  background-color: #f1eee7;
  color: #141310;
}

notebook > header.top > tabs > tab:checked {
  background-color: #f8f9fb;
  color: #141310;
  box-shadow: inset 0 -2px 0 #9e7838;
}

.sidebar,
placessidebar,
stacksidebar {
  background-color: #ebedf1;
  border-right: 1px solid rgba(152, 118, 62, 0.22);
}

.view,
iconview,
treeview.view {
  background-color: #f4f5f7;
  color: #181715;
}

.view:selected,
iconview:selected,
treeview.view:selected,
row:selected {
  background-color: rgba(176, 138, 70, 0.22);
  color: #0d0e10;
}

menu,
.menu,
popover.background {
  background-color: #f6f7fa;
  border: 1px solid rgba(152, 118, 62, 0.30);
  color: #191815;
}

menuitem:hover {
  background-color: rgba(166, 127, 60, 0.16);
  color: #100f0d;
}

switch:checked {
  background-color: #16171a;
  border-color: #9e7838;
}

button.suggested-action {
  background-image: linear-gradient(135deg, #241e16, #3d3122);
  border-color: #9e7838;
  color: #faf4e6;
}

entry:focus {
  border-color: #a67f3c;
  box-shadow: inset 0 0 0 1px rgba(166, 127, 60, 0.45);
}

/* --- Window Controls: Alabaster Medallions (GTK3 CSD & SSD) --- */
headerbar button.titlebutton:not(.appmenu).minimize,
headerbar button.titlebutton:not(.appmenu).maximize,
headerbar button.titlebutton:not(.appmenu).close,
.titlebar button.titlebutton:not(.appmenu).minimize,
.titlebar button.titlebutton:not(.appmenu).maximize,
.titlebar button.titlebutton:not(.appmenu).close,
.ssd .titlebar button.titlebutton.minimize,
.ssd .titlebar button.titlebutton.maximize,
.ssd .titlebar button.titlebutton.close,
button.titlebutton:not(.appmenu).minimize,
button.titlebutton:not(.appmenu).maximize,
button.titlebutton:not(.appmenu).close {
  min-width: 24px;
  min-height: 24px;
  padding: 0;
  margin: 0 3px;
  border-radius: 9999px;
  background-color: rgba(248, 249, 251, 0.88);
  background-image: none;
  border: 1px solid rgba(108, 98, 82, 0.26);
  color: #1f1d19;
  box-shadow: none;
  -gtk-icon-shadow: none;
}

headerbar button.titlebutton:not(.appmenu).minimize:hover,
headerbar button.titlebutton:not(.appmenu).maximize:hover,
.titlebar button.titlebutton:not(.appmenu).minimize:hover,
.titlebar button.titlebutton:not(.appmenu).maximize:hover,
.ssd .titlebar button.titlebutton.minimize:hover,
.ssd .titlebar button.titlebutton.maximize:hover,
button.titlebutton:not(.appmenu).minimize:hover,
button.titlebutton:not(.appmenu).maximize:hover {
  background-color: rgba(38, 32, 24, 0.90);
  background-image: none;
  border-color: rgba(182, 144, 82, 0.82);
  color: #f6e7c6;
}

headerbar button.titlebutton:not(.appmenu).close:hover,
.titlebar button.titlebutton:not(.appmenu).close:hover,
.ssd .titlebar button.titlebutton.close:hover,
button.titlebutton:not(.appmenu).close:hover {
  background-color: rgba(164, 64, 58, 0.92);
  background-image: none;
  border-color: rgba(132, 42, 38, 0.85);
  color: #fff6f5;
}

headerbar button.titlebutton:not(.appmenu).minimize:backdrop,
headerbar button.titlebutton:not(.appmenu).maximize:backdrop,
headerbar button.titlebutton:not(.appmenu).close:backdrop,
.titlebar button.titlebutton:not(.appmenu).minimize:backdrop,
.titlebar button.titlebutton:not(.appmenu).maximize:backdrop,
.titlebar button.titlebutton:not(.appmenu).close:backdrop,
.ssd .titlebar button.titlebutton.minimize:backdrop,
.ssd .titlebar button.titlebutton.maximize:backdrop,
.ssd .titlebar button.titlebutton.close:backdrop,
button.titlebutton:not(.appmenu).minimize:backdrop,
button.titlebutton:not(.appmenu).maximize:backdrop,
button.titlebutton:not(.appmenu).close:backdrop {
  background-color: rgba(236, 233, 225, 0.65);
  background-image: none;
  border-color: rgba(108, 98, 82, 0.14);
  color: rgba(31, 29, 25, 0.48);
}

scrollbar slider {
  background-color: rgba(138, 108, 56, 0.32);
}

scrollbar slider:hover {
  background-color: rgba(138, 108, 56, 0.56);
}
"""

GDM_LIGHT_OVERRIDES = r"""
/* ==========================================================================
   OBSIDIAN-GOLD-LIGHT (CALACATTA GOLD 16:10) GDM LOGIN SCREEN OVERRIDES
   ========================================================================== */

#lockDialogGroup {
  background-color: #eef0f3;
  background-image: url("resource:///org/gnome/shell/theme/lockscreen-marble.png");
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
}

.login-dialog {
  background-color: transparent;
  color: #191815;
}

.unlock-dialog {
  background-color: rgba(235, 231, 222, 0.84);
  background-image: url("resource:///org/gnome/shell/theme/lockscreen-marble.png");
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
}

.unlock-dialog-clock {
  color: #181715;
  spacing: 1.4em;
}

.unlock-dialog-clock .unlock-dialog-clock-time {
  font-size: 6.8em;
  font-weight: 200;
  color: #181714;
  text-shadow: 0 2px 12px rgba(255, 255, 255, 0.65);
}

.unlock-dialog-clock .unlock-dialog-clock-date {
  font-size: 1.55em;
  font-weight: 500;
  color: #8f6b2e;
  text-shadow: 0 1px 6px rgba(255, 255, 255, 0.65);
}

.unlock-dialog-clock .unlock-dialog-clock-hint {
  margin-top: 2em;
  padding: 7px 20px;
  border-radius: 999px;
  background-color: rgba(248, 249, 251, 0.85);
  border: 1px solid rgba(152, 118, 62, 0.36);
  color: #3a3122;
  font-weight: 600;
}

#panel.login-screen,
#panel.unlock-screen {
  background-color: rgba(238, 235, 226, 0.78);
  border-bottom: 1px solid rgba(152, 118, 62, 0.22);
  color: #191815;
}

#panel.login-screen .panel-button,
#panel.unlock-screen .panel-button {
  color: #191815;
}

.login-dialog .user-widget .user-widget-label,
.unlock-dialog .user-widget .user-widget-label {
  color: #181714;
  text-shadow: 0 1px 6px rgba(255, 255, 255, 0.6);
}

.login-dialog .user-widget .user-icon,
.unlock-dialog .user-widget .user-icon {
  background-color: rgba(38, 32, 24, 0.90);
  border: 2px solid rgba(166, 127, 60, 0.65);
  color: #ecd092;
}

.login-dialog .login-dialog-prompt-entry,
.unlock-dialog .login-dialog-prompt-entry {
  background-color: rgba(248, 249, 251, 0.90);
  border: 1px solid rgba(152, 118, 62, 0.42);
  border-radius: 999px;
  color: #191815;
  padding: 8px 16px;
}

.login-dialog .login-dialog-prompt-entry:focus,
.unlock-dialog .login-dialog-prompt-entry:focus {
  background-color: rgba(255, 255, 255, 0.98);
  border: 1.5px solid rgba(156, 118, 52, 0.85);
  box-shadow: none !important;
  color: #12110e;
}

.login-dialog-user-list-view .login-dialog-user-list .login-dialog-user-list-item,
.login-dialog-not-listed-button,
.unlock-dialog .button,
.unlock-dialog .icon-button,
.login-dialog-button.cancel-button,
.login-dialog-button.switch-user-button,
.login-dialog-button.login-dialog-auth-menu-button,
.login-dialog-button.login-dialog-session-list-button {
  background-color: rgba(248, 249, 251, 0.88);
  border: 1px solid rgba(152, 118, 62, 0.34);
  color: #1c1a17;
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
  background-color: rgba(38, 32, 24, 0.90);
  border-color: rgba(182, 144, 82, 0.78);
  box-shadow: none !important;
  color: #faf4e6;
}
"""


def recolor_text(text):
    for old, new in YARU_LIGHT_COLOR_MAP.items():
        text = text.replace(old, new)
    return text


def build_shell():
    shell_dir = os.path.join(LIGHT_ROOT, "gnome-shell")
    os.makedirs(shell_dir, exist_ok=True)
    for fname in os.listdir(YARU_SHELL_LIGHT):
        if fname in ("gnome-shell.css", "gnome-shell-theme.gresource", "gnome-shell-icons.gresource"):
            continue
        src = os.path.join(YARU_SHELL_LIGHT, fname)
        dst = os.path.join(shell_dir, fname)
        if fname.endswith(".svg") or fname.endswith(".css"):
            with open(src, "r", encoding="utf-8") as f:
                data = recolor_text(f.read())
            if fname == "calendar-today-light.svg":
                data = data.replace("#3d3d3d", "#8f6b2e")
            with open(dst, "w", encoding="utf-8") as f:
                f.write(data)
        elif os.path.isfile(src):
            shutil.copy2(src, dst)

    with open(os.path.join(YARU_SHELL_LIGHT, "gnome-shell.css"), "r", encoding="utf-8") as f:
        base_css = recolor_text(f.read())

    with open(os.path.join(shell_dir, "gnome-shell.css"), "w", encoding="utf-8") as f:
        f.write(base_css + "\n" + GNOME_SHELL_LIGHT_OVERRIDES)
    print(f"Built GNOME Shell Light theme in {shell_dir}")


def build_gtk():
    gtk4_dir = os.path.join(LIGHT_ROOT, "gtk-4.0")
    gtk3_dir = os.path.join(LIGHT_ROOT, "gtk-3.0")
    meta_dir = os.path.join(LIGHT_ROOT, "metacity-1")
    os.makedirs(gtk4_dir, exist_ok=True)
    os.makedirs(gtk3_dir, exist_ok=True)

    # GTK4 Yaru light base + override.css
    yaru_g4 = os.path.join(YARU_GTK4_LIGHT, "gtk.gresource")
    shutil.copy2(yaru_g4, os.path.join(gtk4_dir, "gtk.gresource"))
    base4 = recolor_text(subprocess.check_output(["gresource", "extract", yaru_g4, "/com/ubuntu/themes/Yaru/4.0/gtk.css"], text=True))
    with open(os.path.join(gtk4_dir, "yaru-base.css"), "w", encoding="utf-8") as f:
        f.write(base4)
    with open(os.path.join(gtk4_dir, "override.css"), "w", encoding="utf-8") as f:
        f.write(GTK4_LIGHT_CSS)
    wrapper = '@import url("yaru-base.css");\n@import url("override.css");\n'

    # GTK3 Yaru light base
    yaru_g3 = os.path.join(YARU_GTK3_LIGHT, "gtk.gresource")
    shutil.copy2(yaru_g3, os.path.join(gtk3_dir, "gtk.gresource"))
    base3 = recolor_text(subprocess.check_output(["gresource", "extract", yaru_g3, "/com/ubuntu/themes/Yaru/3.0/gtk.css"], text=True))
    with open(os.path.join(gtk3_dir, "yaru-base.css"), "w", encoding="utf-8") as f:
        f.write(base3)

    if os.path.isdir(YARU_META_LIGHT):
        if os.path.exists(meta_dir):
            shutil.rmtree(meta_dir)
        shutil.copytree(YARU_META_LIGHT, meta_dir)

    for fname in ("gtk.css", "gtk-dark.css"):
        with open(os.path.join(gtk4_dir, fname), "w", encoding="utf-8") as f:
            f.write(wrapper)
        with open(os.path.join(gtk3_dir, fname), "w", encoding="utf-8") as f:
            f.write(GTK3_LIGHT_CSS)

    with open(os.path.join(LIGHT_ROOT, "index.theme"), "w", encoding="utf-8") as f:
        f.write(INDEX_THEME)
    print(f"Built GTK4/GTK3 Light theme and index.theme in {LIGHT_ROOT}")


def build_gdm():
    gdm_dir = os.path.join(LIGHT_ROOT, "gdm")
    marble_path = os.path.join(gdm_dir, "lockscreen-marble-16x10.png")
    tmp = tempfile.mkdtemp(prefix="calacatta-gdm-")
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
                text = recolor_text(data.decode("utf-8")) + "\n" + GDM_LIGHT_OVERRIDES
                with open(out_file, "w", encoding="utf-8") as f:
                    f.write(text)
            else:
                with open(out_file, "wb") as f:
                    f.write(data)
            if rel.endswith(".css") or rel.endswith(".svg"):
                files_xml.append(f'    <file compressed="true">{rel}</file>')
            else:
                files_xml.append(f"    <file>{rel}</file>")

        shutil.copy2(marble_path, os.path.join(tmp, "lockscreen-marble.png"))
        files_xml.append("    <file>lockscreen-marble.png</file>")

        xml_path = os.path.join(tmp, "calacatta-gdm.gresource.xml")
        xml_content = (
            '<?xml version="1.0" encoding="UTF-8"?>\n<gresources>\n'
            f'  <gresource prefix="{prefix}">\n' + "\n".join(files_xml) + "\n  </gresource>\n</gresources>\n"
        )
        with open(xml_path, "w", encoding="utf-8") as f:
            f.write(xml_content)

        out_gres = os.path.join(gdm_dir, "obsidian-gold-light-gdm.gresource")
        if shutil.which("glib-compile-resources"):
            subprocess.check_call(["glib-compile-resources", f"--sourcedir={tmp}", f"--target={out_gres}", xml_path])
            print(f"Compiled Light GDM gresource: {out_gres} ({os.path.getsize(out_gres) // 1024} KB)")
        else:
            print("NOTE: glib-compile-resources not found (install libglib2.0-dev-bin to recompile Light GDM gresource).")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    build_shell()
    build_gtk()
    build_gdm()


if __name__ == "__main__":
    main()
