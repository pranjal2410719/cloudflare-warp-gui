#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Pranjal Yadav <2k24.cs1l.2410719@gmail.com>
"""
Cloudflare WARP GUI - Modern Minimalist Linux Desktop Utility
Featuring Hyperiux-style Arrow-Fill Toggle Button & zero-clutter main view.
Built with GTK 4 and Libadwaita for Ubuntu/GNOME.

Author: Pranjal Yadav <2k24.cs1l.2410719@gmail.com>
Canonical Repository: https://github.com/pranjal2410719/cloudflare-warp-gui
Version: 1.0.1
License: MIT
"""

__author__ = "Pranjal Yadav"
__email__ = "2k24.cs1l.2410719@gmail.com"
__version__ = "1.0.1"
__copyright__ = "Copyright (c) 2026 Pranjal Yadav"
__license__ = "MIT"
__url__ = "https://github.com/pranjal2410719/cloudflare-warp-gui"

import json
import math
import os
import subprocess
import threading
import time
from pathlib import Path

import gi

gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')
gi.require_version('Gio', '2.0')
gi.require_version('Gdk', '4.0')
from gi.repository import Adw, Gdk, Gio, GLib, Gtk, Pango, PangoCairo
import cairo

# Asset search paths
APP_DIR = Path(__file__).resolve().parent
ICON_SEARCH_DIRS = [
    APP_DIR / "assets" / "icons",
    APP_DIR.parent / "assets" / "icons",
    Path("/usr/share/warp-gui/assets/icons"),
    Path("/usr/share/icons/hicolor/scalable/apps"),
    Path.home() / ".local/share/warp-gui/assets/icons",
]

def find_icon(name):
    for d in ICON_SEARCH_DIRS:
        p = d / name
        if p.is_file():
            return str(p)
    return ""

ICON_CONNECTED = find_icon("zero-trust-connected.svg") or "/usr/share/icons/hicolor/scalable/apps/zero-trust-connected.svg"
ICON_DISCONNECTED = find_icon("zero-trust-disconnected.svg") or "/usr/share/icons/hicolor/scalable/apps/zero-trust-disconnected.svg"
ICON_ORANGE = find_icon("zero-trust-orange.svg") or "/usr/share/icons/hicolor/scalable/apps/zero-trust-orange.svg"

MODE_MAP = {
    0: ("warp", "Full VPN Tunnel (DNS and Data)"),
    1: ("doh", "DNS over HTTPS Only (1.1.1.1)"),
    2: ("warp+doh", "Tunnel with DoH DNS"),
    3: ("proxy", "Local SOCKS5 Proxy (Port 40000)"),
}
MODE_REVERSE_MAP = {k: idx for idx, (k, _) in MODE_MAP.items()}

COLO_NAMES = {
    "DEL": "DEL (Delhi, India)",
    "BOM": "BOM (Mumbai, India)",
    "MAA": "MAA (Chennai, India)",
    "BLR": "BLR (Bengaluru, India)",
    "HYD": "HYD (Hyderabad, India)",
    "CCU": "CCU (Kolkata, India)",
    "SIN": "SIN (Singapore)",
    "LHR": "LHR (London, UK)",
    "FRA": "FRA (Frankfurt, Germany)",
    "IAD": "IAD (Ashburn / DC, USA)",
    "SJC": "SJC (San Jose / Silicon Valley, USA)",
}


def run_cmd(args, timeout=10):
    try:
        res = subprocess.run(args, capture_output=True, text=True, timeout=timeout)
        return res.returncode, res.stdout.strip(), res.stderr.strip()
    except Exception as e:
        return -1, "", str(e)


def format_bytes(num_bytes):
    if not num_bytes or num_bytes <= 0:
        return "0 B"
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if abs(num_bytes) < 1024.0:
            return f"{num_bytes:3.1f} {unit}"
        num_bytes /= 1024.0
    return f"{num_bytes:.1f} PB"


# =====================================================================
# ARROW FILL TOGGLE BUTTON WIDGET (Hyperiux & Kokonut Inspired)
# =====================================================================
class ArrowFillToggleButton(Gtk.DrawingArea):
    """
    Hyperiux-inspired Arrow Fill Button toggle for Cloudflare WARP.
    Features:
    - Pill container with prominent status action label.
    - Right circular badge with gliding directional arrow.
    - Dynamic ink fill wipe expanding across the button on hover/click/slide.
    - Spinner arc during connection transitions.
    - Supports both single-click toggle and slide-to-confirm dragging.
    """
    def __init__(self, on_confirm=None):
        super().__init__()
        self.set_content_height(56)
        self.set_content_width(320)
        self.set_hexpand(True)
        self.set_halign(Gtk.Align.FILL)
        self.set_valign(Gtk.Align.CENTER)
        self.set_focusable(True)

        self.on_confirm = on_confirm
        self.is_connected = False
        self.phase = "idle"  # "idle", "hover", "dragging", "confirming"

        self.fill_t = 0.0      # 0.0 (no fill) to 1.0 (fully flooded)
        self.slide_offset = 0.0 # user drag offset
        self.drag_start_x = 0.0

        self._anim_id = None
        self._spinner_id = None
        self.spinner_angle = 0.0

        self.set_draw_func(self._draw)

        # 1. Motion / Hover Controller
        motion_ctrl = Gtk.EventControllerMotion.new()
        motion_ctrl.connect("enter", self._on_hover_enter)
        motion_ctrl.connect("leave", self._on_hover_leave)
        self.add_controller(motion_ctrl)

        # 2. Click Controller
        click_ctrl = Gtk.GestureClick.new()
        click_ctrl.set_button(Gdk.BUTTON_PRIMARY)
        click_ctrl.connect("pressed", self._on_click_pressed)
        click_ctrl.connect("released", self._on_click_released)
        self.add_controller(click_ctrl)

        # 3. Drag Gesture Controller (for slide interaction)
        self.drag_gesture = Gtk.GestureDrag.new()
        self.drag_gesture.set_button(Gdk.BUTTON_PRIMARY)
        self.drag_gesture.connect("drag-begin", self._on_drag_begin)
        self.drag_gesture.connect("drag-update", self._on_drag_update)
        self.drag_gesture.connect("drag-end", self._on_drag_end)
        self.add_controller(self.drag_gesture)

        # 4. Keyboard Controller (Enter / Space)
        key_ctrl = Gtk.EventControllerKey.new()
        key_ctrl.connect("key-pressed", self._on_key_pressed)
        self.add_controller(key_ctrl)

    def set_connected_state(self, is_connected):
        if self.phase == "confirming":
            self.stop_spinner()
        self.is_connected = is_connected
        self.phase = "idle"
        self.slide_offset = 0.0
        self._animate_fill_to(0.0, duration_ms=250)

    def _draw(self, area, cr, w, h):
        btn_w = min(w, 340.0)
        btn_h = 54.0
        bx = (w - btn_w) / 2.0
        by = (h - btn_h) / 2.0
        rad = btn_h / 2.0

        def path_pill(x, y, pw, ph):
            r = ph / 2.0
            cr.new_sub_path()
            cr.arc(x + pw - r, y + r, r, -math.pi / 2, 0)
            cr.arc(x + pw - r, y + ph - r, r, 0, math.pi / 2)
            cr.arc(x + r, y + ph - r, r, math.pi / 2, math.pi)
            cr.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
            cr.close_path()

        circle_r = 20.0
        # Normal resting position of the arrow badge
        circle_cx = bx + btn_w - rad - 2.0 + self.slide_offset
        circle_cy = by + rad

        # Color palette depending on state
        if not self.is_connected:
            # Disconnected State: Signature Cloudflare Orange button with white fill on hover
            base_bg = (0.965, 0.51, 0.12)       # #F6821F
            base_border = (1.0, 1.0, 1.0, 0.25)
            base_text_col = (1.0, 1.0, 1.0)
            fill_bg = (1.0, 1.0, 1.0)           # White fill
            fill_text_col = (0.965, 0.51, 0.12) # Orange text over fill
            badge_bg = (1.0, 1.0, 1.0)          # White circle
            badge_arrow = (0.965, 0.51, 0.12)   # Orange arrow pointing right
            label_text = "Connect to WARP" if self.phase != "confirming" else "Connecting to WARP…"
        else:
            # Connected State (screen is already orange): Crisp white button with dark ink fill
            base_bg = (1.0, 1.0, 1.0)           # Pure White button
            base_border = (0.0, 0.0, 0.0, 0.15)
            base_text_col = (0.965, 0.51, 0.12) # Orange text
            fill_bg = (0.16, 0.16, 0.20)         # Dark slate fill
            fill_text_col = (1.0, 1.0, 1.0)     # White text over fill
            badge_bg = (0.965, 0.51, 0.12)      # Orange circle
            badge_arrow = (1.0, 1.0, 1.0)       # White arrow pointing left
            label_text = "Disconnect WARP" if self.phase != "confirming" else "Disconnecting…"

        # 1. Base Pill Background & Drop Shadow
        cr.save()
        # Subtle ambient shadow
        cr.arc(bx + btn_w - rad, by + btn_h - rad + 2.0, rad, 0, 2 * math.pi)
        cr.set_source_rgba(0, 0, 0, 0.18)
        cr.fill()
        
        path_pill(bx, by, btn_w, btn_h)
        cr.set_source_rgb(*base_bg)
        cr.fill_preserve()
        cr.set_source_rgba(*base_border)
        cr.set_line_width(1.5)
        cr.stroke()
        cr.restore()

        # 2. Expanding Ink Fill Circle (Expanding from the badge center across the pill)
        max_fill_r = math.sqrt(btn_w ** 2 + btn_h ** 2)
        current_fill_r = circle_r + (max_fill_r - circle_r) * self.fill_t

        if self.fill_t > 0.005:
            cr.save()
            path_pill(bx, by, btn_w, btn_h)
            cr.clip()
            cr.arc(circle_cx, circle_cy, current_fill_r, 0, 2 * math.pi)
            cr.set_source_rgb(*fill_bg)
            cr.fill()
            cr.restore()

        # 3. Typography Label
        cr.save()
        path_pill(bx, by, btn_w, btn_h)
        cr.clip()

        layout = PangoCairo.create_layout(cr)
        layout.set_text(label_text, -1)
        desc = Pango.FontDescription("Sans Bold 12")
        layout.set_font_description(desc)
        _, logical = layout.get_pixel_extents()

        text_x = bx + 28.0
        text_y = by + (btn_h - logical.height) / 2.0

        # Draw base text
        cr.move_to(text_x, text_y)
        cr.set_source_rgb(*base_text_col)
        PangoCairo.show_layout(cr, layout)

        # If fill is active, clip and draw contrasting inverted text
        if self.fill_t > 0.005:
            cr.save()
            cr.arc(circle_cx, circle_cy, current_fill_r, 0, 2 * math.pi)
            cr.clip()
            cr.move_to(text_x, text_y)
            cr.set_source_rgb(*fill_text_col)
            PangoCairo.show_layout(cr, layout)
            cr.restore()

        cr.restore()

        # 4. Circular Arrow Badge
        cr.save()
        # Drop shadow behind circle
        cr.arc(circle_cx, circle_cy + 1.5, circle_r + 0.6, 0, 2 * math.pi)
        cr.set_source_rgba(0, 0, 0, 0.28)
        cr.fill()

        # Circle body
        cr.arc(circle_cx, circle_cy, circle_r, 0, 2 * math.pi)
        cr.set_source_rgb(*badge_bg)
        cr.fill_preserve()
        cr.set_source_rgba(0, 0, 0, 0.12)
        cr.set_line_width(1.0)
        cr.stroke()

        # Icon inside badge: Spinning Arc or Clean Arrow
        if self.phase == "confirming":
            cr.arc(circle_cx, circle_cy, 9.0, self.spinner_angle, self.spinner_angle + 1.25 * math.pi)
            cr.set_source_rgb(*badge_arrow)
            cr.set_line_width(2.8)
            cr.set_line_cap(cairo.LINE_CAP_ROUND)
            cr.stroke()
        else:
            cr.set_source_rgb(*badge_arrow)
            cr.set_line_width(2.5)
            cr.set_line_cap(cairo.LINE_CAP_ROUND)
            cr.set_line_join(cairo.LINE_JOIN_ROUND)

            dir_sign = 1.0 if not self.is_connected else -1.0
            cr.move_to(circle_cx - 5.0 * dir_sign, circle_cy)
            cr.line_to(circle_cx + 5.0 * dir_sign, circle_cy)
            cr.move_to(circle_cx + 1.0 * dir_sign, circle_cy - 4.5)
            cr.line_to(circle_cx + 5.0 * dir_sign, circle_cy)
            cr.line_to(circle_cx + 1.0 * dir_sign, circle_cy + 4.5)
            cr.stroke()

        cr.restore()

    def _animate_fill_to(self, target_t, duration_ms=250, on_complete=None):
        if self._anim_id:
            GLib.source_remove(self._anim_id)
            self._anim_id = None

        start_t = self.fill_t
        start_time = time.time()
        duration_s = duration_ms / 1000.0

        def step():
            now = time.time()
            elapsed = now - start_time
            progress = min(1.0, elapsed / duration_s)
            # Cubic ease-out
            ease = 1.0 - (1.0 - progress) ** 3
            self.fill_t = start_t + (target_t - start_t) * ease
            self.queue_draw()
            if progress >= 1.0:
                self.fill_t = target_t
                self._anim_id = None
                if on_complete:
                    on_complete()
                return False
            return True

        self._anim_id = GLib.timeout_add(16, step)

    def start_spinner(self):
        if self._spinner_id:
            return
        def spin_tick():
            self.spinner_angle = (self.spinner_angle + 0.22) % (2 * math.pi)
            self.queue_draw()
            return True
        self._spinner_id = GLib.timeout_add(30, spin_tick)

    def stop_spinner(self):
        if self._spinner_id:
            GLib.source_remove(self._spinner_id)
            self._spinner_id = None

    def _commit(self, to_connected):
        self.phase = "confirming"
        self.start_spinner()
        self._animate_fill_to(1.0, duration_ms=200)
        if self.on_confirm:
            self.on_confirm(to_connected)

    def _on_hover_enter(self, controller, x, y):
        if self.phase == "idle":
            self.phase = "hover"
            self._animate_fill_to(0.35, duration_ms=220)

    def _on_hover_leave(self, controller):
        if self.phase == "hover":
            self.phase = "idle"
            self._animate_fill_to(0.0, duration_ms=250)

    def _on_click_pressed(self, gesture, n_press, x, y):
        if self.phase != "confirming":
            self._animate_fill_to(1.0, duration_ms=150)

    def _on_click_released(self, gesture, n_press, x, y):
        if self.phase != "confirming":
            self._commit(to_connected=not self.is_connected)

    def _on_drag_begin(self, gesture, start_x, start_y):
        if self.phase == "confirming":
            return
        self.drag_start_x = start_x
        self.phase = "dragging"

    def _on_drag_update(self, gesture, offset_x, offset_y):
        if self.phase != "dragging":
            return
        # Dragging to slide
        self.slide_offset = max(-180.0, min(10.0, offset_x)) if self.is_connected else max(-10.0, min(180.0, offset_x))
        drag_fraction = abs(self.slide_offset) / 180.0
        self.fill_t = min(1.0, drag_fraction)
        self.queue_draw()

    def _on_drag_end(self, gesture, offset_x, offset_y):
        if self.phase != "dragging":
            return
        self.phase = "idle"
        drag_dist = abs(self.slide_offset)
        self.slide_offset = 0.0
        if drag_dist > 50.0:
            self._commit(to_connected=not self.is_connected)
        else:
            self._animate_fill_to(0.0, duration_ms=200)

    def _on_key_pressed(self, controller, keyval, keycode, state):
        if keyval in (Gdk.KEY_Return, Gdk.KEY_space) and self.phase != "confirming":
            self._commit(to_connected=not self.is_connected)
            return True
        return False


# =====================================================================
# MAIN APPLICATION WINDOW
# =====================================================================
class WarpWindow(Adw.ApplicationWindow):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.set_title("Cloudflare WARP")
        self.set_default_size(380, 520)
        self.set_size_request(320, 460)
        self.add_css_class("warp-window")

        self.updating_ui_from_backend = False
        self.cached_status_data = {}
        self.cached_stats_data = {}
        self.cached_settings_data = {}
        self.cached_reg_data = {}

        self.cached_device_id = ""
        self.cached_license = ""
        self.current_colo = ""
        self.current_latency = 0
        self.current_mode = "warp"

        self.settings_dialog = None

        self._build_main_ui()
        self._apply_styles()

        # Initial data load and start periodic auto-refresh
        self.refresh_all_async()
        GLib.timeout_add_seconds(3, self._auto_refresh_tick)

    def _apply_styles(self):
        css_provider = Gtk.CssProvider()
        css_provider.load_from_data(b"""
        /* Base Window Styling */
        window.warp-window {
            background-color: @window_bg_color;
            color: @window_fg_color;
        }

        /* Topbar (HeaderBar / Navbar) & Settings Dialog: ALWAYS Desktop Theme (Dark/Light) */
        headerbar {
            background-color: @headerbar_bg_color;
            color: @headerbar_fg_color;
        }
        preferencesdialog,
        .preferences {
            background-color: @window_bg_color;
            color: @window_fg_color;
        }

        /* Hero Body & Container Styling */
        .hero-scroller,
        .hero-scroller viewport,
        .hero-container {
            transition: background-color 300ms cubic-bezier(0.2, 0, 0, 1), color 300ms ease;
        }
        .hero-scroller {
            border-bottom-left-radius: 12px;
            border-bottom-right-radius: 12px;
        }
        .hero-container {
            padding: 32px 24px 28px 24px;
        }
        .logo-box {
            margin-bottom: 12px;
        }

        /* DYNAMIC THEME: ONLY the Hero Canvas Area turns into Cloudflare Signature Orange (#F6821F) when Connected */
        window.warp-window.warp-connected .hero-scroller,
        window.warp-window.warp-connected .hero-scroller viewport,
        window.warp-window.warp-connected .hero-container {
            background-color: #F6821F;
            background: #F6821F;
        }
        window.warp-window.warp-connected .hero-scroller label {
            color: #ffffff;
        }
        window.warp-window.warp-connected .hero-scroller .dim-label {
            color: rgba(255, 255, 255, 0.90);
        }
        """)
        Gtk.StyleContext.add_provider_for_display(
            Gdk.Display.get_default(),
            css_provider,
            Gtk.STYLE_PROVIDER_PRIORITY_USER
        )

    def _build_main_ui(self):
        content_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)

        # 1. HeaderBar with Title, Refresh, and Settings Button (SOLE navigation point)
        header = Adw.HeaderBar()
        self.win_title = Adw.WindowTitle(title="Cloudflare WARP", subtitle="1.1.1.1")
        header.set_title_widget(self.win_title)

        # Left: Refresh button
        self.refresh_btn = Gtk.Button(icon_name="view-refresh-symbolic")
        self.refresh_btn.set_tooltip_text("Refresh Status")
        self.refresh_btn.connect("clicked", lambda _: self.refresh_all_async())
        header.pack_start(self.refresh_btn)

        # Right: Settings & Details button in navbar (exclusive navigation)
        self.settings_btn = Gtk.Button(icon_name="emblem-system-symbolic")
        self.settings_btn.set_tooltip_text("Settings, Telemetry and Diagnostics")
        self.settings_btn.connect("clicked", lambda _: self.open_settings_dialog())
        header.pack_end(self.settings_btn)

        # Right: About button
        self.about_btn = Gtk.Button(icon_name="help-about-symbolic")
        self.about_btn.set_tooltip_text("About Cloudflare WARP")
        self.about_btn.connect("clicked", lambda _: self.open_about_dialog())
        header.pack_end(self.about_btn)

        content_box.append(header)

        # 2. Main Minimalist Screen (Zero Clutter, No duplicate buttons)
        scrolled = Gtk.ScrolledWindow()
        scrolled.add_css_class("hero-scroller")
        scrolled.set_vexpand(True)
        scrolled.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)

        clamp = Adw.Clamp(maximum_size=360, tightening_threshold=300)

        center_vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=24)
        center_vbox.add_css_class("hero-container")
        center_vbox.set_valign(Gtk.Align.CENTER)
        center_vbox.set_vexpand(True)

        # Logo Icon (Clean, no outer circular border)
        icon_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        icon_box.set_halign(Gtk.Align.CENTER)
        icon_box.add_css_class("logo-box")
        self.icon_box = icon_box

        if os.path.exists(ICON_ORANGE):
            self.hero_icon = Gtk.Image.new_from_file(ICON_ORANGE)
        else:
            self.hero_icon = Gtk.Image.new_from_icon_name("network-vpn-symbolic")
        self.hero_icon.set_pixel_size(96)
        icon_box.append(self.hero_icon)
        center_vbox.append(icon_box)

        # Status Title & Subtitle (Prominently placed directly above the toggle button)
        text_vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
        text_vbox.set_halign(Gtk.Align.CENTER)
        text_vbox.set_margin_bottom(6)

        self.status_title = Gtk.Label(label="Checking Status...")
        self.status_title.add_css_class("title-1")
        text_vbox.append(self.status_title)

        self.status_subtitle = Gtk.Label(label="Connecting to Cloudflare daemon...")
        self.status_subtitle.add_css_class("dim-label")
        self.status_subtitle.set_wrap(True)
        self.status_subtitle.set_justify(Gtk.Justification.CENTER)
        text_vbox.append(self.status_subtitle)

        center_vbox.append(text_vbox)

        # 3. HYPERIUX-STYLE ARROW FILL TOGGLE BUTTON
        self.slider = ArrowFillToggleButton(on_confirm=self._on_slide_confirm)
        center_vbox.append(self.slider)

        clamp.set_child(center_vbox)
        scrolled.set_child(clamp)
        content_box.append(scrolled)

        self.set_content(content_box)

    # -------------------------------------------------------------
    # SETTINGS & DIAGNOSTICS DIALOG (PreferencesDialog)
    # -------------------------------------------------------------
    def open_settings_dialog(self):
        diag = Adw.PreferencesDialog()
        diag.set_title("Settings and Telemetry")
        diag.set_search_enabled(True)
        self.settings_dialog = diag

        # --- TAB 1: Live Telemetry & Network ---
        page_telemetry = Adw.PreferencesPage(
            title="Telemetry",
            icon_name="network-transmit-receive-symbolic"
        )

        group_metrics = Adw.PreferencesGroup(
            title="Connection Telemetry",
            description="Real-time performance metrics and edge routing"
        )

        self.diag_lat_row = Adw.ActionRow(title="Latency (Round Trip)", subtitle="-- ms")
        self.diag_lat_row.set_icon_name("network-transmit-receive-symbolic")
        group_metrics.add(self.diag_lat_row)

        self.diag_colo_row = Adw.ActionRow(title="Cloudflare Edge Datacenter", subtitle="--")
        self.diag_colo_row.set_icon_name("network-server-symbolic")
        group_metrics.add(self.diag_colo_row)

        self.diag_traffic_row = Adw.ActionRow(title="Data Transferred", subtitle="0 B ↑  /  0 B ↓")
        self.diag_traffic_row.set_icon_name("network-wired-symbolic")
        group_metrics.add(self.diag_traffic_row)

        self.diag_endpoint_row = Adw.ActionRow(title="Gateway Endpoint", subtitle="--")
        self.diag_endpoint_row.set_icon_name("network-wireless-symbolic")
        group_metrics.add(self.diag_endpoint_row)

        page_telemetry.add(group_metrics)

        group_crypto = Adw.PreferencesGroup(title="Protocol and Encryption")
        self.diag_proto_row = Adw.ActionRow(title="Tunnel Protocol", subtitle="MASQUE (HTTP/2)")
        self.diag_proto_row.set_icon_name("channel-secure-symbolic")
        group_crypto.add(self.diag_proto_row)

        self.diag_pq_row = Adw.ActionRow(title="Post-Quantum Cryptography", subtitle="Enabled (Kyber768)")
        self.diag_pq_row.set_icon_name("security-high-symbolic")
        group_crypto.add(self.diag_pq_row)

        page_telemetry.add(group_crypto)
        diag.add(page_telemetry)

        # --- TAB 2: Operation Mode ---
        page_mode = Adw.PreferencesPage(
            title="Modes",
            icon_name="network-vpn-symbolic"
        )

        group_mode = Adw.PreferencesGroup(
            title="Operating Mode",
            description="Select how Cloudflare intercepts and protects local traffic"
        )

        self.diag_mode_combo = Adw.ComboRow(title="Active Protocol Mode")
        mode_model = Gtk.StringList()
        for idx in range(len(MODE_MAP)):
            _, label = MODE_MAP[idx]
            mode_model.append(label)
        self.diag_mode_combo.set_model(mode_model)
        target_idx = MODE_REVERSE_MAP.get(self.current_mode, 0)
        self.diag_mode_combo.set_selected(target_idx)
        self.diag_mode_combo.connect("notify::selected", self._on_mode_selected)
        group_mode.add(self.diag_mode_combo)

        page_mode.add(group_mode)
        diag.add(page_mode)

        # --- TAB 3: Account & Identity ---
        page_account = Adw.PreferencesPage(
            title="Account",
            icon_name="avatar-default-symbolic"
        )

        group_acc = Adw.PreferencesGroup(title="Account and License")
        self.diag_tier_row = Adw.ActionRow(title="Account Tier", subtitle="Free / Zero Trust")
        self.diag_tier_row.set_icon_name("avatar-default-symbolic")
        group_acc.add(self.diag_tier_row)

        self.diag_dev_row = Adw.ActionRow(title="Device ID", subtitle=self.cached_device_id or "--")
        copy_dev_btn = Gtk.Button(icon_name="edit-copy-symbolic", tooltip_text="Copy Device ID")
        copy_dev_btn.set_valign(Gtk.Align.CENTER)
        copy_dev_btn.connect("clicked", lambda _: self._copy_to_clipboard(self.cached_device_id, "Device ID"))
        self.diag_dev_row.add_suffix(copy_dev_btn)
        group_acc.add(self.diag_dev_row)

        self.diag_lic_row = Adw.ActionRow(title="License Key", subtitle=self.cached_license or "--")
        copy_lic_btn = Gtk.Button(icon_name="edit-copy-symbolic", tooltip_text="Copy License Key")
        copy_lic_btn.set_valign(Gtk.Align.CENTER)
        copy_lic_btn.connect("clicked", lambda _: self._copy_to_clipboard(self.cached_license, "License Key"))
        self.diag_lic_row.add_suffix(copy_lic_btn)
        group_acc.add(self.diag_lic_row)

        page_account.add(group_acc)
        diag.add(page_account)

        # --- TAB 4: Utilities & Diagnostics ---
        page_tools = Adw.PreferencesPage(
            title="Tools",
            icon_name="emblem-system-symbolic"
        )

        group_tools = Adw.PreferencesGroup(title="Tunnel Utilities and Audits")

        reconnect_row = Adw.ActionRow(title="Reset and Reconnect", subtitle="Cycle the tunnel connection")
        reconnect_btn = Gtk.Button(label="Reconnect", css_classes=["suggested-action"])
        reconnect_btn.set_valign(Gtk.Align.CENTER)
        reconnect_btn.connect("clicked", lambda _: self._on_reconnect_clicked())
        reconnect_row.add_suffix(reconnect_btn)
        group_tools.add(reconnect_row)

        rotate_row = Adw.ActionRow(title="Rotate Tunnel Keypair", subtitle="Generate fresh cryptographic keys")
        rotate_btn = Gtk.Button(label="Rotate Keys")
        rotate_btn.set_valign(Gtk.Align.CENTER)
        rotate_btn.connect("clicked", lambda _: self._on_rotate_keys_clicked())
        rotate_row.add_suffix(rotate_btn)
        group_tools.add(rotate_row)

        trace_row = Adw.ActionRow(title="Cloudflare Trace Audit", subtitle="Verify public IP and edge routing in browser")
        trace_btn = Gtk.Button(label="Open Trace", icon_name="web-browser-symbolic")
        trace_btn.set_valign(Gtk.Align.CENTER)
        trace_btn.connect("clicked", lambda _: Gio.AppInfo.launch_default_for_uri("https://cloudflare.com/cdn-cgi/trace", None))
        trace_row.add_suffix(trace_btn)
        group_tools.add(trace_row)

        page_tools.add(group_tools)
        diag.add(page_tools)

        # --- TAB 5: About & Authorship ---
        page_about = Adw.PreferencesPage(
            title="About",
            icon_name="help-about-symbolic"
        )

        group_about = Adw.PreferencesGroup(
            title="Cloudflare WARP GUI",
            description=GLib.markup_escape_text(f"Version {__version__} • Built with GTK 4, Libadwaita & Cairo")
        )

        row_author = Adw.ActionRow(
            title=GLib.markup_escape_text("Author & Maintainer"),
            subtitle=GLib.markup_escape_text(f"{__author__} <{__email__}>")
        )
        row_author.set_icon_name("avatar-default-symbolic")
        group_about.add(row_author)

        row_license = Adw.ActionRow(title="License", subtitle="MIT License • Copyright (c) 2026 Pranjal Yadav")
        row_license.set_icon_name("text-x-generic-symbolic")
        group_about.add(row_license)

        row_github = Adw.ActionRow(title="GitHub Repository", subtitle=__url__)
        row_github.set_icon_name("web-browser-symbolic")
        gh_btn = Gtk.Button(label="Open", icon_name="web-browser-symbolic")
        gh_btn.set_valign(Gtk.Align.CENTER)
        gh_btn.connect("clicked", lambda _: Gio.AppInfo.launch_default_for_uri(__url__, None))
        row_github.add_suffix(gh_btn)
        group_about.add(row_github)

        row_about_win = Adw.ActionRow(title="About Dialog", subtitle="View system credits, provenance, and legal notice")
        row_about_win.set_icon_name("help-about-symbolic")
        open_about_btn = Gtk.Button(label="View About", icon_name="help-about-symbolic")
        open_about_btn.set_valign(Gtk.Align.CENTER)
        open_about_btn.connect("clicked", lambda _: self.open_about_dialog())
        row_about_win.add_suffix(open_about_btn)
        group_about.add(row_about_win)

        page_about.add(group_about)
        diag.add(page_about)

        # Sync current data into dialog widgets
        self._sync_dialog_widgets()
        diag.present(self)

    def open_about_dialog(self):
        """Displays official Adw.AboutWindow asserting author identity & provenance."""
        about = Adw.AboutWindow(
            transient_for=self,
            application_name="Cloudflare WARP GUI",
            application_icon="zero-trust-orange",
            developer_name=__author__,
            version=__version__,
            copyright=__copyright__,
            license_type=Gtk.License.MIT_X11,
            website=__url__,
            developers=[f"{__author__} <{__email__}>"],
        )
        if hasattr(about, "set_issue_url"):
            about.set_issue_url(f"{__url__}/issues")
        about.present()

    def _sync_dialog_widgets(self):
        if not self.settings_dialog:
            return

        stats = self.cached_stats_data
        status_str = self.cached_status_data.get("status", "Unknown")
        is_conn = (status_str.lower() == "connected")

        if hasattr(self, "diag_lat_row") and is_conn and stats:
            lat = stats.get("estimated_latency_ms", 0)
            loss = stats.get("estimated_loss", 0.0)
            loss_str = f" • Loss: {loss*100:.1f}%" if loss > 0 else ""
            self.diag_lat_row.set_subtitle(f"{lat} ms{loss_str}")

            colo = stats.get("edge", {}).get("colo", "Unknown")
            self.diag_colo_row.set_subtitle(COLO_NAMES.get(colo, f"{colo} Edge Datacenter"))

            bs = stats.get("bytes_sent", 0)
            br = stats.get("bytes_received", 0)
            self.diag_traffic_row.set_subtitle(f"{format_bytes(bs)} sent ↑  /  {format_bytes(br)} received ↓")

            ep = stats.get("v4_endpoint", "--")
            self.diag_endpoint_row.set_subtitle(f"{ep} (Anycast Port 2408)")

            proto = stats.get("protocol", "MASQUE")
            self.diag_proto_row.set_subtitle(proto)

            tls_info = stats.get("tls", {})
            pq_enabled = tls_info.get("post_quantum_enabled", False)
            curve = tls_info.get("curve", "P256Kyber768")
            self.diag_pq_row.set_subtitle(f"Enabled ({curve})" if pq_enabled else "Disabled")
        elif hasattr(self, "diag_lat_row"):
            self.diag_lat_row.set_subtitle("Tunnel Disconnected")
            self.diag_colo_row.set_subtitle("None")
            self.diag_traffic_row.set_subtitle("0 B ↑  /  0 B ↓")
            self.diag_endpoint_row.set_subtitle("Direct Connection")
            self.diag_proto_row.set_subtitle("Inactive")
            self.diag_pq_row.set_subtitle("Inactive")

        if hasattr(self, "diag_tier_row") and self.cached_reg_data:
            acc_info = self.cached_reg_data.get("account", {})
            acc_type = acc_info.get("type", "Free / Standard").capitalize()
            self.diag_tier_row.set_subtitle(f"Cloudflare WARP {acc_type}")

        if hasattr(self, "diag_dev_row") and self.cached_device_id:
            self.diag_dev_row.set_subtitle(self.cached_device_id[:18] + "...")

        if hasattr(self, "diag_lic_row") and self.cached_license:
            self.diag_lic_row.set_subtitle(self.cached_license[:14] + "...")

    def _copy_to_clipboard(self, text, item_name):
        if not text:
            return
        clipboard = Gdk.Display.get_default().get_clipboard()
        clipboard.set(text)
        print(f"[WARP GUI] Copied {item_name} to clipboard")

    def _auto_refresh_tick(self):
        self.refresh_all_async(silent=True)
        return True

    def refresh_all_async(self, silent=False):
        def worker():
            _, status_out, _ = run_cmd(["warp-cli", "-j", "status"])
            status_data = {}
            if status_out:
                try:
                    status_data = json.loads(status_out)
                except Exception:
                    pass

            _, stats_out, _ = run_cmd(["warp-cli", "-j", "tunnel", "stats"])
            stats_data = {}
            if stats_out:
                try:
                    stats_data = json.loads(stats_out)
                except Exception:
                    pass

            _, settings_out, _ = run_cmd(["warp-cli", "-j", "settings"])
            settings_data = {}
            if settings_out:
                try:
                    settings_data = json.loads(settings_out)
                except Exception:
                    pass

            _, reg_out, _ = run_cmd(["warp-cli", "-j", "registration", "show"])
            reg_data = {}
            if reg_out:
                try:
                    reg_data = json.loads(reg_out)
                except Exception:
                    pass

            GLib.idle_add(self._apply_data_to_ui, status_data, stats_data, settings_data, reg_data)

        threading.Thread(target=worker, daemon=True).start()

    def _apply_data_to_ui(self, status_data, stats_data, settings_data, reg_data):
        self.updating_ui_from_backend = True
        try:
            self.cached_status_data = status_data
            self.cached_stats_data = stats_data
            self.cached_settings_data = settings_data
            self.cached_reg_data = reg_data

            status_str = status_data.get("status", "Unknown")
            is_connected = (status_str.lower() == "connected")

            # Update Header Subtitle
            self.win_title.set_subtitle(status_str)

            # Update Current Mode & Colo & Latency
            self.current_mode = settings_data.get("settings", {}).get("operation_mode", "warp")
            if is_connected and stats_data:
                self.current_latency = stats_data.get("estimated_latency_ms", 0)
                self.current_colo = stats_data.get("edge", {}).get("colo", "")
            else:
                self.current_latency = 0
                self.current_colo = ""

            # Update Registration Cache
            self.cached_device_id = reg_data.get("device_id", "")
            self.cached_license = reg_data.get("account", {}).get("license", "")

            # Update UI & Dynamic Theme
            status_lower = status_str.lower()
            if is_connected:
                # Add .warp-connected to transition whole window to Cloudflare orange
                if not self.has_css_class("warp-connected"):
                    self.add_css_class("warp-connected")

                self.status_title.set_label("Connected")
                self.status_subtitle.set_label("Your Internet is private and encrypted.")

                if os.path.exists(ICON_CONNECTED):
                    self.hero_icon.set_from_file(ICON_CONNECTED)
                else:
                    self.hero_icon.set_from_icon_name("network-vpn-symbolic")

                self.slider.set_connected_state(True)
            elif "connecting" in status_lower:
                self.status_title.set_label("Connecting…")
                self.status_subtitle.set_label("Establishing secure encrypted tunnel…")
                self.slider.phase = "confirming"
                self.slider.start_spinner()
            else:
                # Revert to system theme
                if self.has_css_class("warp-connected"):
                    self.remove_css_class("warp-connected")

                self.status_title.set_label("Disconnected")
                self.status_subtitle.set_label("Your DNS and traffic are unprotected.")

                if os.path.exists(ICON_ORANGE):
                    self.hero_icon.set_from_file(ICON_ORANGE)
                elif os.path.exists(ICON_DISCONNECTED):
                    self.hero_icon.set_from_file(ICON_DISCONNECTED)
                else:
                    self.hero_icon.set_from_icon_name("network-offline-symbolic")

                self.slider.set_connected_state(False)

            # Sync Settings Dialog if open
            self._sync_dialog_widgets()

        finally:
            self.updating_ui_from_backend = False

    def _on_slide_confirm(self, should_connect):
        if should_connect:
            self.status_title.set_label("Connecting…")
            self.status_subtitle.set_label("Establishing secure encrypted tunnel…")
        else:
            self.status_title.set_label("Disconnecting…")
            self.status_subtitle.set_label("Disconnecting from secure tunnel…")

        target_cmd = ["warp-cli", "connect"] if should_connect else ["warp-cli", "disconnect"]

        def worker():
            run_cmd(target_cmd)
            time.sleep(1.0)
            self.refresh_all_async()

        threading.Thread(target=worker, daemon=True).start()

    def _on_mode_selected(self, combo, param):
        if self.updating_ui_from_backend:
            return

        selected_idx = combo.get_selected()
        mode_key, _ = MODE_MAP.get(selected_idx, ("warp", "WARP"))

        def worker():
            print(f"[WARP GUI] Switching mode to: {mode_key}")
            run_cmd(["warp-cli", "mode", mode_key])
            time.sleep(0.5)
            self.refresh_all_async()

        threading.Thread(target=worker, daemon=True).start()

    def _on_reconnect_clicked(self):
        self.status_title.set_label("Reconnecting...")
        self.slider.phase = "confirming"
        self.slider.start_spinner()

        def worker():
            run_cmd(["warp-cli", "disconnect"])
            time.sleep(0.5)
            run_cmd(["warp-cli", "connect"])
            time.sleep(1.0)
            self.refresh_all_async()

        threading.Thread(target=worker, daemon=True).start()

    def _on_rotate_keys_clicked(self):
        def worker():
            print("[WARP GUI] Rotating tunnel cryptographic keys...")
            run_cmd(["warp-cli", "tunnel", "rotate-keys"])
            time.sleep(0.5)
            self.refresh_all_async()

        threading.Thread(target=worker, daemon=True).start()


class WarpGuiApp(Adw.Application):
    def __init__(self):
        super().__init__(
            application_id="com.cloudflare.warp.gui",
            flags=Gio.ApplicationFlags.NON_UNIQUE
        )
        self.connect("activate", self._on_activate)

    def _on_activate(self, app):
        win = self.props.active_window
        if not win:
            win = WarpWindow(application=self)
        win.present()


def main():
    app = WarpGuiApp()
    return app.run(sys.argv)


if __name__ == "__main__":
    import sys
    sys.exit(main())
