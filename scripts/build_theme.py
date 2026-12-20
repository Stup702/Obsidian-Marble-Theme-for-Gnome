#!/usr/bin/env python3
"""
Build the complete Obsidian-Gold GNOME 46 theme (GNOME Shell + GTK4/libadwaita + GTK3)
from Ubuntu 24.04's Yaru-dark base with Obsidian-Gold styling and marble assets.
"""

import os
import shutil
import subprocess

ROOT = "/home/stup/Themes for gnome/Obsidian-Gold"
YARU_SHELL_SRC = "/usr/share/gnome-shell/theme/Yaru-dark"
YARU_GTK4_DIR = "/usr/share/themes/Yaru-dark/gtk-4.0"
YARU_GTK3_DIR = "/usr/share/themes/Yaru-dark/gtk-3.0"
YARU_META_DIR = "/usr/share/themes/Yaru-dark/metacity-1"

INDEX_THEME = """[Desktop Entry]
Type=X-GNOME-Metatheme
Name=Obsidian-Gold
Comment=Subdued deep obsidian black theme with delicate shiny gold marbling
Encoding=UTF-8

[X-GNOME-Metatheme]
GtkTheme=Obsidian-Gold
MetacityTheme=Obsidian-Gold
IconTheme=Obsidian-Gold-Icons
CursorTheme=Yaru
ButtonLayout=close,minimize,maximize:appmenu
"""

# Replace Yaru orange accents in the base GNOME Shell CSS & SVGs with burnished champagne gold
YARU_COLOR_MAP = {
    "#E95420": "#bc965b",
    "#e95420": "#bc965b",
    "#d34615": "#a3804c",
    "#d14515": "#a3804c",
    "#c54113": "#876a3e",
    "#e54c17": "#bc965b",
    "#e64c17": "#c29c60",
    "#ea5d2c": "#cca66b",
    "#ec6b3e": "#d6b37a",
    "#e95c2a": "#c8a266",
    "#ef8661": "#d9b67e",
    "#ef845f": "#d1ac71",
    "#f1916f": "#e4c590",
    "#f4a88d": "#ebd0a0",
    "#481807": "#21190e",
    "rgba(239, 134, 97,": "rgba(206, 168, 110,",
    "rgba(233, 84, 32,": "rgba(188, 150, 91,",
    "rgba(211, 70, 21,": "rgba(163, 128, 76,",
    "rgba(226, 156, 131,": "rgba(200, 162, 104,",
    "-st-accent-color": "#bc965b",
    "-st-accent-fg-color": "#faf4e6",
}

GNOME_SHELL_OVERRIDES = r"""
/* ==========================================================================
   OBSIDIAN-GOLD GNOME 46 SHELL OVERRIDES
   Subdued deep obsidian black with sparse shiny gold marbling
   ========================================================================== */

/* --- Top Panel (GPU-fast, seamless full-width repeat, zero transition lag) --- */
#panel {
  height: 2.35em;
  background-color: #080909;
  background-image: url("assets/panel-marble.png");
  background-repeat: repeat;
  border: 0px;
  box-shadow: none;
  transition-duration: 0ms;
  color: #f0eee9;
  font-weight: 600;
}

#panel .panel-button {
  color: #eceae4;
}

#panel .panel-button:hover,
#panel .panel-button:focus {
  box-shadow: inset 0 0 0 100px rgba(190, 153, 96, 0.14);
  color: #faf4e4;
}

#panel .panel-button:active,
#panel .panel-button:checked {
  box-shadow: inset 0 0 0 100px rgba(190, 153, 96, 0.24);
  color: #ebd0a0;
}

#panel .panel-button:active:hover,
#panel .panel-button:checked:hover {
  box-shadow: inset 0 0 0 100px rgba(190, 153, 96, 0.30);
}

#panel .panel-button.clock-display:hover .clock,
#panel .panel-button.clock-display:focus .clock {
  box-shadow: inset 0 0 0 100px rgba(190, 153, 96, 0.14);
}

#panel .panel-button.clock-display:active .clock,
#panel .panel-button.clock-display:checked .clock {
  box-shadow: inset 0 0 0 100px rgba(190, 153, 96, 0.24);
}

#panel .panel-button#panelActivities .workspace-dot {
  background-color: #d1ac71;
}

/* --- Popovers (clean fast solid obsidian) & Quick Settings (1:1 marble, zero CPU blur) --- */
.popup-menu-content,
.candidate-popup-content {
  background-color: #0b0c0c;
  border-radius: 16px;
  border: 1px solid rgba(190, 154, 98, 0.28);
  box-shadow: 0 2px 4px 0 rgba(0, 0, 0, 0.25);
  color: #f2f0ea;
}

.quick-settings {
  padding: 18px;
  border-radius: 16px;
  border: 1px solid rgba(190, 154, 98, 0.34);
  background-color: #090a0a;
  background-image: url("assets/quick-settings-marble.png");
  background-repeat: repeat;
  box-shadow: none;
}

.quick-settings-grid {
  spacing-rows: 12px;
  spacing-columns: 12px;
}

/* --- Smoked Obsidian Pills (zero box-shadow blur -> silky 60/120fps animations!) --- */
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
  background-color: rgba(12, 12, 13, 0.86);
  color: #e9e7e2;
  box-shadow: none;
}

.quick-toggle {
  border: 1px solid rgba(255, 255, 255, 0.08);
}

.quick-menu-toggle .quick-toggle,
.quick-toggle-has-menu .quick-toggle {
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-right-width: 0px;
}

.quick-menu-toggle .quick-toggle:ltr:last-child,
.quick-menu-toggle .quick-toggle:rtl:last-child,
.quick-toggle-has-menu .quick-toggle:ltr:last-child,
.quick-toggle-has-menu .quick-toggle:rtl:last-child {
  border: 1px solid rgba(255, 255, 255, 0.08);
}

.quick-menu-toggle .quick-toggle-arrow,
.quick-toggle-has-menu .quick-toggle-menu-button {
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-left-color: rgba(255, 255, 255, 0.12);
}

.quick-toggle:hover,
.quick-menu-toggle .quick-toggle:hover,
.quick-menu-toggle .quick-toggle-arrow:hover,
.quick-toggle-has-menu .quick-toggle:hover,
.quick-toggle-has-menu .quick-toggle-menu-button:hover {
  background-color: rgba(23, 23, 24, 0.92);
  border-color: rgba(190, 154, 98, 0.28);
  color: #faf6eb;
}

/* --- Active Quick Toggles: Subdued Smoked Antique-Gold with Crisp Gold Rim --- */
.quick-toggle:checked,
.quick-menu-toggle .quick-toggle:checked,
.quick-menu-toggle .quick-toggle-arrow:checked,
.quick-toggle-has-menu .quick-toggle:checked,
.quick-toggle-has-menu .quick-toggle-menu-button:checked {
  background-color: #382b19;
  background-gradient-direction: horizontal;
  background-gradient-start: #292014;
  background-gradient-end: #473720;
  color: #fbf3de;
  border: 1px solid rgba(200, 162, 104, 0.58);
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
  color: #e0be86;
}

.quick-toggle:checked .quick-toggle-subtitle,
.quick-menu-toggle .quick-toggle:checked .quick-toggle-subtitle,
.quick-toggle-has-menu .quick-toggle:checked .quick-toggle-subtitle {
  color: rgba(244, 224, 174, 0.78);
}

.quick-menu-toggle .quick-toggle-arrow:checked,
.quick-toggle-has-menu .quick-toggle-menu-button:checked {
  border: 1px solid rgba(200, 162, 104, 0.58);
  border-left-color: rgba(200, 162, 104, 0.34);
}

.quick-toggle-has-menu .quick-toggle-separator {
  background-color: rgba(200, 162, 104, 0.24);
}

.quick-toggle:checked:hover,
.quick-menu-toggle .quick-toggle:checked:hover,
.quick-menu-toggle .quick-toggle-arrow:checked:hover,
.quick-toggle-has-menu .quick-toggle:checked:hover,
.quick-toggle-has-menu .quick-toggle-menu-button:checked:hover {
  background-color: #493820;
  background-gradient-direction: horizontal;
  background-gradient-start: #362918;
  background-gradient-end: #574326;
  border-color: rgba(210, 172, 114, 0.72);
  color: #fff9e8;
}

.quick-toggle:checked:active,
.quick-menu-toggle .quick-toggle:checked:active,
.quick-menu-toggle .quick-toggle-arrow:checked:active,
.quick-toggle-has-menu .quick-toggle:checked:active,
.quick-toggle-has-menu .quick-toggle-menu-button:checked:active {
  background-color: #292014;
  background-gradient-direction: horizontal;
  background-gradient-start: #1f180e;
  background-gradient-end: #3a2c19;
  color: #f6e7c2;
}

/* --- Quick Settings Header Action Buttons (zero box-shadow blur) --- */
.quick-settings .icon-button,
.quick-settings .button {
  background-color: rgba(13, 13, 14, 0.84);
  color: #eceae4;
  border: 1px solid rgba(255, 255, 255, 0.08);
  box-shadow: none;
}

.quick-settings .icon-button:hover,
.quick-settings .button:hover {
  background-color: rgba(26, 26, 27, 0.92);
  border-color: rgba(200, 162, 104, 0.36);
  color: #faf3df;
}

.quick-settings .icon-button:active,
.quick-settings .button:active {
  background-color: rgba(186, 149, 92, 0.20);
  border-color: rgba(208, 170, 112, 0.50);
}

.quick-settings .background-apps-quick-toggle {
  background-color: rgba(12, 12, 13, 0.72);
  border: 1px solid rgba(255, 255, 255, 0.07);
  box-shadow: none;
}

.quick-settings .background-apps-quick-toggle:hover {
  background-color: rgba(25, 25, 26, 0.86);
  border-color: rgba(190, 154, 98, 0.26);
}

/* --- Sub-menus inside Quick Settings (Wi-Fi, Bluetooth, Power Mode) — ALL states obsidian! --- */
.quick-toggle-menu,
.quick-toggle-menu:hover,
.quick-toggle-menu:focus,
.quick-toggle-menu:focus:hover,
.quick-toggle-menu:active,
.quick-toggle-menu:active:hover,
.quick-toggle-menu:active:focus,
.quick-toggle-menu:insensitive {
  background-color: rgba(10, 10, 11, 0.96);
  border: 1px solid rgba(190, 154, 98, 0.28);
  border-radius: 14px;
  box-shadow: none !important;
  color: #f2efe8;
}

.quick-toggle-menu .header .title {
  color: #faf4e4;
}

.quick-toggle-menu .header .icon {
  background-color: rgba(190, 154, 98, 0.16);
  color: #dfbe88;
}

.quick-toggle-menu .header .icon.active {
  background-color: #b89257;
  color: #0b0c0c;
}

.quick-toggle-menu .popup-menu-item {
  color: #eceae3;
  background-color: transparent;
}

.quick-toggle-menu .popup-menu-item:hover,
.quick-toggle-menu .popup-menu-item:focus {
  background-color: rgba(190, 153, 96, 0.16);
  color: #fff8e6;
}

.quick-toggle-menu .popup-menu-item:active {
  background-color: rgba(190, 153, 96, 0.26);
  color: #fff8e6;
}

/* --- Metallic Champagne-Gold Sliders (Volume & Brightness) --- */
.slider {
  -barlevel-height: 5px;
  -barlevel-background-color: rgba(235, 224, 196, 0.16);
  -barlevel-border-width: 1px;
  -barlevel-border-color: rgba(190, 154, 98, 0.15);
  -barlevel-active-background-color: #c49e62;
  -barlevel-active-border-color: rgba(255, 240, 192, 0.35);
  -barlevel-overdrive-color: #c95842;
  -slider-handle-radius: 0.62em;
  -slider-handle-border-width: 1.5px;
  -slider-handle-border-color: rgba(12, 12, 13, 0.85);
  color: #ecd4a8;
}

.quick-slider .slider-bin:focus {
  box-shadow: inset 0 0 0 1.5px rgba(208, 170, 112, 0.55) !important;
  background-color: rgba(190, 153, 96, 0.10);
}

/* --- Popup Menu Items --- */
.popup-menu-item {
  border-radius: 10px;
}

.popup-menu-item:hover,
.popup-menu-item:focus {
  background-color: rgba(190, 153, 96, 0.15);
  color: #faf4e4;
}

.popup-menu-item:active {
  background-color: rgba(190, 153, 96, 0.24);
}

.popup-separator-menu-item .popup-separator-menu-item-separator {
  background-color: rgba(190, 154, 98, 0.16);
}

/* --- Calendar, Date Menu & Notifications (lock all states to obsidian) --- */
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
  background-color: rgba(12, 12, 13, 0.88);
  border: 1px solid rgba(190, 154, 98, 0.16);
  border-radius: 12px;
  box-shadow: none;
  color: #efede8;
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
  background-color: rgba(23, 23, 24, 0.92);
  border-color: rgba(190, 154, 98, 0.30);
  box-shadow: none;
}

.calendar .calendar-day.calendar-today {
  background-color: #b89257;
  color: #0b0c0c;
  font-weight: bold;
}

.calendar .calendar-day.calendar-today:hover {
  background-color: #cca66b;
  color: #0b0c0c;
}

/* --- Local Gold-Tinted Switches & Checkboxes --- */
.toggle-switch {
  background-image: url("toggle-off-dark.svg");
}

.toggle-switch:checked {
  background-image: url("toggle-on-dark.svg");
}

.check-box StBin {
  background-image: url("checkbox-off-dark.svg");
}

.check-box:focus StBin {
  background-image: url("checkbox-off-focused-dark.svg");
}

.check-box:checked StBin {
  background-image: url("checkbox-dark.svg");
}

.check-box:focus:checked StBin {
  background-image: url("checkbox-focused-dark.svg");
}

/* --- Overview Search & Dash Polish --- */
.search-entry {
  background-color: rgba(13, 13, 14, 0.88);
  border: 1px solid rgba(190, 154, 98, 0.22);
  color: #f2f0ea;
}

.search-entry:focus {
  border-color: rgba(208, 170, 112, 0.65);
  box-shadow: inset 0 0 0 1px rgba(208, 170, 112, 0.45);
}

#dash .dash-background {
  background-color: rgba(11, 11, 12, 0.86);
  border: 1px solid rgba(190, 154, 98, 0.20);
}

.osd-window,
.switcher-list,
.resize-popup {
  background-color: rgba(10, 10, 11, 0.94);
  border: 1px solid rgba(190, 154, 98, 0.28);
  border-radius: 16px;
}
"""

GTK4_CSS = r"""/* ==========================================================================
   OBSIDIAN-GOLD GTK4 / LIBADWAITA THEME (GNOME 46)
   Replaces muddy dark charcoal with pure deep obsidian + brushed gold accents
   ========================================================================== */

/* --- Core Libadwaita / GTK4 Named Palette --- */
@define-color accent_bg_color #ad8850;
@define-color accent_fg_color #0b0c0c;
@define-color accent_color #d4b076;

@define-color window_bg_color #0b0c0c;
@define-color window_fg_color #eeece7;

@define-color view_bg_color #080909;
@define-color view_fg_color #f1efe9;

@define-color headerbar_bg_color #0e0f0f;
@define-color headerbar_fg_color #f0ede6;
@define-color headerbar_border_color rgba(190, 154, 98, 0.20);
@define-color headerbar_backdrop_color #0b0c0c;
@define-color headerbar_shade_color rgba(0, 0, 0, 0.55);

@define-color sidebar_bg_color #0d0e0e;
@define-color sidebar_fg_color #e8e5de;
@define-color sidebar_backdrop_color #0b0c0c;
@define-color sidebar_shade_color rgba(0, 0, 0, 0.45);
@define-color sidebar_border_color rgba(190, 154, 98, 0.20);

@define-color secondary_sidebar_bg_color #111112;
@define-color secondary_sidebar_fg_color #e6e3dc;

@define-color card_bg_color #131314;
@define-color card_fg_color #f0ede6;
@define-color card_shade_color rgba(0, 0, 0, 0.45);

@define-color dialog_bg_color #0e0f0f;
@define-color dialog_fg_color #f0ede6;

@define-color popover_bg_color #0f1010;
@define-color popover_fg_color #f0ede6;
@define-color popover_shade_color rgba(0, 0, 0, 0.55);

@define-color shade_color rgba(0, 0, 0, 0.45);
@define-color scrollbar_outline_color rgba(0, 0, 0, 0.6);

/* --- Core Solid Obsidian Surfaces (prevents transparency in pure non-Libadwaita GTK4 apps like Transmission) --- */
window.background,
dialog.background {
  background-color: #0b0c0c;
  color: #eeece7;
}

window.background:backdrop,
dialog.background:backdrop,
.background:backdrop {
  background-color: #0e0f0f;
  color: rgba(238, 236, 231, 0.72);
}

.view,
treeview.view,
listview,
gridview {
  background-color: #080909;
  color: #f1efe9;
}

/* --- Window & Crisp Subtle Gold Rim --- */
window.csd {
  box-shadow: 0 8px 28px rgba(0, 0, 0, 0.68), 0 0 0 1px rgba(190, 154, 98, 0.16);
}

window.csd:backdrop {
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.50), 0 0 0 1px rgba(190, 154, 98, 0.08);
}

window.csd.maximized,
window.csd.tiled,
window.csd.fullscreen {
  box-shadow: none;
  border-radius: 0;
}

window.csd.maximized headerbar,
window.csd.tiled headerbar {
  box-shadow: none;
  border-radius: 0;
}

/* --- Headerbar with Whisper-Subtle Obsidian Gold Marbling (pixel-exact + origin across split panes!) --- */
headerbar {
  min-height: 46px;
  background-color: #0d0e0e;
  background-image: url("assets/header-marble.png");
  background-repeat: repeat-x;
  background-position: top right;
  border: none;
  box-shadow: inset 0 -1px 0 rgba(190, 154, 98, 0.20);
}

headerbar:backdrop {
  background-color: #0b0c0c;
  background-image: none;
  border: none;
  box-shadow: inset 0 -1px 0 rgba(190, 154, 98, 0.10);
}

/* Remove extra top-bar shadow & collapse-spacing 3px vertical offset so 4-quadrant + intersection is pixel-exact! */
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

/* --- Continuous Sidebar Marble (uses Libadwaita's single native @sidebar_border_color -> exact + origin!) --- */
.sidebar-pane,
overlay-split-view > .sidebar-pane,
navigation-split-view > .sidebar-pane {
  background-color: #0d0e0e;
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
  box-shadow: inset 0 -1px 0 rgba(190, 154, 98, 0.20);
}

.sidebar-pane headerbar:backdrop {
  background-color: rgba(11, 11, 12, 0.72);
  background-image: none;
  border: none;
  box-shadow: inset 0 -1px 0 rgba(190, 154, 98, 0.10);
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
}

.navigation-sidebar row:hover,
placessidebar row:hover {
  background-color: rgba(190, 154, 98, 0.10);
}

.navigation-sidebar row:selected,
placessidebar row:selected {
  background-color: rgba(186, 149, 92, 0.18);
  box-shadow: inset 0 0 0 1px rgba(200, 162, 104, 0.34);
  color: #faf2dc;
}

.navigation-sidebar row:selected image,
placessidebar row:selected image {
  color: #d6b37a;
}

/* Use Libadwaita's single native separator (no duplicate border on .sidebar-pane!) */
leaflet > separator,
flap > separator,
paned > separator,
navigation-split-view > separator,
overlay-split-view > separator {
  background-color: rgba(190, 154, 98, 0.20);
}

/* --- Nautilus / Files Path Bar & Selection Polish --- */
.nautilus-window .path-bar-box,
#NautilusPathBar {
  background-color: rgba(14, 14, 15, 0.84);
  border: 1px solid rgba(190, 154, 98, 0.18);
  border-radius: 9px;
}

.nautilus-window gridview > child,
.nautilus-window listview > row,
flowboxchild {
  border-radius: 10px;
}

.nautilus-window gridview > child:hover,
.nautilus-window listview > row:hover {
  background-color: rgba(190, 154, 98, 0.09);
  box-shadow: inset 0 0 0 1px rgba(190, 154, 98, 0.16);
}

.nautilus-window gridview > child:selected,
.nautilus-window listview > row:selected,
flowboxchild:selected {
  background-color: rgba(186, 149, 92, 0.19);
  box-shadow: inset 0 0 0 1px rgba(206, 168, 110, 0.48);
  color: #fcf5e3;
}

/* --- Popovers, Menus, Cards & Switches --- */
popover.background > contents {
  background-color: #0e0f0f;
  border: 1px solid rgba(190, 154, 98, 0.24);
  box-shadow: 0 10px 28px rgba(0, 0, 0, 0.72);
  border-radius: 13px;
}

popover.menu modelbutton:hover {
  background-color: rgba(190, 153, 96, 0.16);
  color: #faf4e4;
}

.card,
list.boxed-list {
  background-color: #121213;
  border: 1px solid rgba(190, 154, 98, 0.12);
}

switch:checked {
  background-color: #b38d53;
  background-image: linear-gradient(90deg, #927242, #c29c60);
}

switch:checked > slider {
  background-color: #fff8e6;
}

button.suggested-action {
  background-image: linear-gradient(135deg, #9e7c49, #c49e62);
  color: #0b0c0c;
  font-weight: 600;
}

button.suggested-action:hover {
  background-image: linear-gradient(135deg, #b58f55, #d1ac71);
}

entry:focus-within {
  outline-color: rgba(200, 162, 104, 0.55);
}

/* --- Mutter X11/SSD Frames (Terminator, Transmission, XWayland apps via mutter-x11-frames GTK4) --- */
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

/* --- Window Controls: Option 1 Smoked Obsidian Medallions (Libadwaita, GTK4 & mutter-x11-frames) --- */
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
  background-color: rgba(15, 15, 16, 0.86);
  background-image: none;
  border: 1px solid rgba(255, 255, 255, 0.14);
  color: #e4e1d9;
  box-shadow: none;
}

windowcontrols > button:hover > image,
windowcontrols button:hover > image,
headerbar.default-decoration windowcontrols button:hover > image {
  background-color: rgba(56, 44, 26, 0.94);
  border-color: rgba(206, 168, 110, 0.78);
  color: #fcf2d4;
}

windowcontrols > button:active > image,
windowcontrols button:active > image,
headerbar.default-decoration windowcontrols button:active > image {
  background-color: rgba(40, 31, 18, 0.96);
  border-color: rgba(218, 182, 126, 0.90);
  color: #fff8e4;
}

windowcontrols > button.close:hover > image,
windowcontrols button.close:hover > image,
headerbar.default-decoration windowcontrols button.close:hover > image {
  background-color: rgba(94, 36, 34, 0.94);
  border-color: rgba(224, 128, 120, 0.80);
  color: #ffecea;
}

windowcontrols > button.close:active > image,
windowcontrols button.close:active > image,
headerbar.default-decoration windowcontrols button.close:active > image {
  background-color: rgba(74, 26, 25, 0.96);
  border-color: rgba(236, 146, 138, 0.90);
  color: #ffffff;
}

windowcontrols > button:backdrop > image,
windowcontrols button:backdrop > image,
headerbar.default-decoration windowcontrols button:backdrop > image {
  background-color: rgba(13, 13, 14, 0.58);
  border-color: rgba(255, 255, 255, 0.06);
  color: rgba(224, 221, 214, 0.52);
}

/* --- Scrollbars --- */
scrollbar slider {
  background-color: rgba(190, 154, 98, 0.24);
}

scrollbar slider:hover {
  background-color: rgba(200, 162, 104, 0.48);
}

scrollbar slider:active {
  background-color: rgba(212, 176, 118, 0.72);
}
"""

GTK3_CSS = r"""/* ==========================================================================
   OBSIDIAN-GOLD GTK3 THEME
   Extends full extracted Yaru-dark GTK3 base + gresource with deep obsidian
   surfaces, flush maximized borders, proper titlebar height, and gold accents
   ========================================================================== */
@import url("yaru-base.css");

@define-color theme_bg_color #0c0d0d;
@define-color theme_fg_color #eeece7;
@define-color theme_base_color #080909;
@define-color theme_text_color #f1efe9;
@define-color theme_selected_bg_color #ad8850;
@define-color theme_selected_fg_color #0b0c0c;
@define-color borders rgba(190, 154, 98, 0.18);
@define-color unfocused_borders rgba(190, 154, 98, 0.10);

window,
.background,
dialog,
messagedialog {
  background-color: #0b0c0c;
  color: #eeece7;
}

window:backdrop,
.background:backdrop,
dialog:backdrop,
messagedialog:backdrop {
  background-color: #0e0f0f;
  color: rgba(238, 236, 231, 0.72);
}

/* Smoked obsidian buttons & checkboxes in GTK3 dialogs (focused + unfocused!) */
dialog button:not(.titlebutton):not(.suggested-action):not(.destructive-action),
messagedialog button:not(.titlebutton):not(.suggested-action):not(.destructive-action) {
  background-color: #161617;
  background-image: none;
  border-color: rgba(190, 154, 98, 0.22);
  color: #eeece7;
  box-shadow: none;
}

dialog button:not(.titlebutton):not(.suggested-action):not(.destructive-action):hover,
messagedialog button:not(.titlebutton):not(.suggested-action):not(.destructive-action):hover {
  background-color: #212123;
  border-color: rgba(206, 168, 110, 0.45);
}

dialog button:not(.titlebutton):not(.suggested-action):not(.destructive-action):backdrop,
messagedialog button:not(.titlebutton):not(.suggested-action):not(.destructive-action):backdrop {
  background-color: #131314;
  background-image: none;
  border-color: rgba(190, 154, 98, 0.14);
  color: rgba(238, 236, 231, 0.68);
}

dialog button:focus,
messagedialog button:focus {
  border-color: rgba(206, 168, 110, 0.72);
  outline-color: rgba(206, 168, 110, 0.55);
}

check,
radio {
  background-color: #151516;
  background-image: none;
  border-color: rgba(190, 154, 98, 0.30);
}

check:backdrop,
radio:backdrop {
  background-color: #121213;
  background-image: none;
  border-color: rgba(190, 154, 98, 0.18);
}

/* --- Proper spacious titlebar / headerbar (never squished) & zero top seam --- */
headerbar,
.titlebar,
.titlebar:not(headerbar),
.ssd .titlebar {
  min-height: 40px;
  padding: 0 8px;
  background-color: #0d0e0e;
  background-image: url("assets/header-marble.png");
  background-repeat: repeat-x;
  background-position: top left;
  border-top: 0px solid transparent;
  border-bottom: 1px solid rgba(190, 154, 98, 0.18);
  box-shadow: none;
  color: #f0ede6;
}

headerbar:backdrop,
.titlebar:backdrop,
.titlebar:backdrop:not(headerbar),
.ssd .titlebar:backdrop {
  background-color: #0b0c0c;
  background-image: none;
  border-top: 0px solid transparent;
  border-bottom: 1px solid rgba(190, 154, 98, 0.10);
  box-shadow: none;
  color: rgba(240, 237, 230, 0.65);
}

/* Match Files' 12px rounded top corners on floating GTK3/Mutter SSD windows */
.ssd:not(.maximized):not(.tiled) decoration,
.ssd:not(.maximized):not(.tiled) .titlebar,
window.csd:not(.maximized):not(.tiled) > headerbar,
window.csd:not(.maximized):not(.tiled) > .titlebar {
  border-radius: 12px 12px 0 0;
}

/* Flush maximized / tiled windows directly against the GNOME top bar (no gap!) */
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

/* --- GTK3 Terminal / Notebook Tabs (obsidian + brushed-gold active indicator) --- */
notebook > header {
  background-color: #0b0c0c;
  border-color: rgba(190, 154, 98, 0.16);
}

notebook > header.top > tabs > tab {
  background-color: #0d0e0e;
  color: rgba(235, 232, 224, 0.72);
  border-color: rgba(190, 154, 98, 0.12);
  padding: 6px 14px;
}

notebook > header.top > tabs > tab:hover {
  background-color: #161617;
  color: #f5f1e6;
}

notebook > header.top > tabs > tab:checked {
  background-color: #141415;
  color: #faf3df;
  box-shadow: inset 0 -2px 0 #c29c60;
}

.sidebar,
placessidebar,
stacksidebar {
  background-color: #0d0e0e;
  border-right: 1px solid rgba(190, 154, 98, 0.14);
}

.view,
iconview,
treeview.view {
  background-color: #080909;
  color: #f0eee8;
}

.view:selected,
iconview:selected,
treeview.view:selected,
row:selected {
  background-color: rgba(186, 149, 92, 0.24);
  color: #fcf5e3;
}

menu,
.menu,
popover.background {
  background-color: #0e0f0f;
  border: 1px solid rgba(190, 154, 98, 0.24);
  color: #f0ede6;
}

menuitem:hover {
  background-color: rgba(190, 153, 96, 0.18);
  color: #faf4e4;
}

switch:checked {
  background-color: #b38d53;
  border-color: #c49e62;
}

button.suggested-action {
  background-image: linear-gradient(135deg, #9e7c49, #c49e62);
  border-color: #b89257;
  color: #0b0c0c;
}

entry:focus {
  border-color: #c49e62;
  box-shadow: inset 0 0 0 1px rgba(188, 151, 94, 0.45);
}

/* --- Window Controls: Option 1 Smoked Obsidian Medallions (GTK3 CSD & Mutter SSD) --- */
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
  background-color: rgba(15, 15, 16, 0.84);
  background-image: none;
  border: 1px solid rgba(255, 255, 255, 0.13);
  color: #e4e1d9;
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
  background-color: rgba(56, 44, 26, 0.92);
  background-image: none;
  border-color: rgba(206, 168, 110, 0.76);
  color: #fcf2d4;
}

headerbar button.titlebutton:not(.appmenu).minimize:active,
headerbar button.titlebutton:not(.appmenu).maximize:active,
.titlebar button.titlebutton:not(.appmenu).minimize:active,
.titlebar button.titlebutton:not(.appmenu).maximize:active,
.ssd .titlebar button.titlebutton.minimize:active,
.ssd .titlebar button.titlebutton.maximize:active,
button.titlebutton:not(.appmenu).minimize:active,
button.titlebutton:not(.appmenu).maximize:active {
  background-color: rgba(40, 31, 18, 0.96);
  background-image: none;
  border-color: rgba(218, 182, 126, 0.90);
  color: #fff8e4;
}

headerbar button.titlebutton:not(.appmenu).close:hover,
.titlebar button.titlebutton:not(.appmenu).close:hover,
.ssd .titlebar button.titlebutton.close:hover,
button.titlebutton:not(.appmenu).close:hover {
  background-color: rgba(94, 36, 34, 0.92);
  background-image: none;
  border-color: rgba(224, 128, 120, 0.78);
  color: #ffecea;
}

headerbar button.titlebutton:not(.appmenu).close:active,
.titlebar button.titlebutton:not(.appmenu).close:active,
.ssd .titlebar button.titlebutton.close:active,
button.titlebutton:not(.appmenu).close:active {
  background-color: rgba(74, 26, 25, 0.96);
  background-image: none;
  border-color: rgba(236, 146, 138, 0.90);
  color: #ffffff;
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
  background-color: rgba(13, 13, 14, 0.55);
  background-image: none;
  border-color: rgba(255, 255, 255, 0.06);
  color: rgba(224, 221, 214, 0.52);
}

scrollbar slider {
  background-color: rgba(190, 154, 98, 0.26);
}

scrollbar slider:hover {
  background-color: rgba(200, 162, 104, 0.50);
}
"""


def recolor_text(text):
    for old, new in YARU_COLOR_MAP.items():
        text = text.replace(old, new)
    return text


def build_gnome_shell():
    shell_dir = os.path.join(ROOT, "gnome-shell")
    os.makedirs(shell_dir, exist_ok=True)

    # Copy SVGs and pad-osd.css from Yaru-dark, recoloring orange accents to gold
    for fname in os.listdir(YARU_SHELL_SRC):
        src = os.path.join(YARU_SHELL_SRC, fname)
        dst = os.path.join(shell_dir, fname)
        if fname == "gnome-shell.css":
            continue
        if fname.endswith(".svg") or fname.endswith(".css"):
            with open(src, "r", encoding="utf-8") as f:
                data = f.read()
            data = recolor_text(data)
            # Make calendar-today dot brushed gold too
            if fname == "calendar-today.svg":
                data = data.replace("#bbb", "#d1ac71")
            with open(dst, "w", encoding="utf-8") as f:
                f.write(data)
        elif os.path.isfile(src):
            shutil.copy2(src, dst)

    # Build complete gnome-shell.css from Yaru-dark base + Obsidian-Gold overrides
    with open(os.path.join(YARU_SHELL_SRC, "gnome-shell.css"), "r", encoding="utf-8") as f:
        base_css = f.read()

    base_css = recolor_text(base_css)
    full_css = base_css + "\n" + GNOME_SHELL_OVERRIDES
    with open(os.path.join(shell_dir, "gnome-shell.css"), "w", encoding="utf-8") as f:
        f.write(full_css)
    print(f"Built GNOME Shell theme in {shell_dir}")


def build_gtk():
    gtk4_dir = os.path.join(ROOT, "gtk-4.0")
    gtk3_dir = os.path.join(ROOT, "gtk-3.0")
    meta_dir = os.path.join(ROOT, "metacity-1")
    os.makedirs(gtk4_dir, exist_ok=True)
    os.makedirs(gtk3_dir, exist_ok=True)

    # Copy Yaru-dark gtk.gresource & extract base CSS into gtk-4.0 so pure non-Libadwaita GTK4 apps (e.g. Transmission)
    # get full base styling, while ~/.config/gtk-4.0/gtk.css symlinks to override.css for Libadwaita apps!
    yaru_gtk4_gres = os.path.join(YARU_GTK4_DIR, "gtk.gresource")
    shutil.copy2(yaru_gtk4_gres, os.path.join(gtk4_dir, "gtk.gresource"))
    base_gtk4 = subprocess.check_output(
        ["gresource", "extract", yaru_gtk4_gres, "/com/ubuntu/themes/Yaru-dark/4.0/gtk.css"],
        text=True,
    )
    base_gtk4 = recolor_text(base_gtk4)
    with open(os.path.join(gtk4_dir, "yaru-base.css"), "w", encoding="utf-8") as f:
        f.write(base_gtk4)
    with open(os.path.join(gtk4_dir, "override.css"), "w", encoding="utf-8") as f:
        f.write(GTK4_CSS)

    gtk4_full_wrapper = '@import url("yaru-base.css");\n@import url("override.css");\n'

    # Copy Yaru-dark gtk.gresource & extract base CSS into gtk-3.0 so GTK3 widgets/titlebars/tabs never lose styling
    yaru_gres = os.path.join(YARU_GTK3_DIR, "gtk.gresource")
    shutil.copy2(yaru_gres, os.path.join(gtk3_dir, "gtk.gresource"))
    base_gtk3 = subprocess.check_output(
        ["gresource", "extract", yaru_gres, "/com/ubuntu/themes/Yaru-dark/3.0/gtk.css"],
        text=True,
    )
    base_gtk3 = recolor_text(base_gtk3)
    with open(os.path.join(gtk3_dir, "yaru-base.css"), "w", encoding="utf-8") as f:
        f.write(base_gtk3)

    # Copy metacity-1 decorations for legacy SSD apps
    if os.path.isdir(YARU_META_DIR):
        if os.path.exists(meta_dir):
            shutil.rmtree(meta_dir)
        shutil.copytree(YARU_META_DIR, meta_dir)

    for fname in ("gtk.css", "gtk-dark.css"):
        with open(os.path.join(gtk4_dir, fname), "w", encoding="utf-8") as f:
            f.write(gtk4_full_wrapper)
        with open(os.path.join(gtk3_dir, fname), "w", encoding="utf-8") as f:
            f.write(GTK3_CSS)

    with open(os.path.join(ROOT, "index.theme"), "w", encoding="utf-8") as f:
        f.write(INDEX_THEME)
    print(f"Built GTK4 (full Yaru-dark base + override.css) / GTK3 theme and index.theme in {ROOT}")


def main():
    build_gnome_shell()
    build_gtk()


if __name__ == "__main__":
    main()
