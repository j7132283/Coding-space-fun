# ==============================================================================
# THE LAST HOUR — EVENT HORIZON EDITION (v8 · CUTSCENE + HARD MODE)
# Pure Python Standard Library (tkinter) • Zero External Dependencies
# Run:  python escape_room_animated_version_7.py
# Test: python escape_room_animated_version_7.py --selftest
# ==============================================================================
#
# WHAT'S NEW OVER v6 (OMEGA):
#   FX ENGINE
#   1. Procedural lightning bolts (recursive midpoint displacement) with
#      multi-pass neon glow — arcs strike the reactor core dynamically.
#   2. Spark trails (motion-blur streaks), smoke puffs, shockwave rings and
#      per-particle gravity/drag — embers now RISE in the reactor chamber.
#   3. Glitch engine: RGB-split streaks + screen jitter on errors.
#   4. CRT ambience: sweeping refresh band, corner vignette, mouse torch-glow.
#   5. Chromatic holographic popups with corner brackets & shimmering borders.
#
#   ATMOSPHERE (every room has a signature living scene)
#   6. Reception: orbital viewport window (ringed planet, moons, twinkling
#      stars, shooting stars) + typing CRT terminal + pendulum trail ghosts.
#   7. Laboratory: rotating DNA-helix hologram, sweeping containment lasers,
#      flasks with liquid sine-waves, rotor blur-arcs + vibration on the
#      centrifuge, animated current pulses through routed wires.
#   8. Security: falling matrix-rain glyph wall, radar sweep with fading
#      afterglow wedge + random blips, thermal-camera palette cycling,
#      roaming auto-scan reticle, safe dial animation.
#   9. Control: triple counter-rotating reactor rings with tick marks,
#      pulsing plasma core, orbiting energy motes, lightning arcs, live
#      facility schematic with traveling data pulse, red-alert strobe mode.
#
#   GAME SYSTEMS
#  10. ECHO-9 holographic AI companion: floating holo-core with rotating
#      scan arcs + orbiters, typewriter speech bubble with voice chirps,
#      context-aware dialogue (intros, room briefings, solves, countdown).
#  11. Achievement toasts + end-game stats: time bonus, wrong attempts,
#      hints used, S/A/B/C rank with score count-up and victory rays.
#  12. Pause [P], mute [M], keyboard fast-travel [1-4], keypad key-press
#      feedback, animated hint system.
#  13. Warp-drive hyperspace intro (3D starfield), red-alert klaxon mode,
#      detonation white-flash on game over.
#  14. --selftest harness: scripted full playthrough (all puzzles, all rooms,
#      win + game-over paths) that verifies every code path headlessly.
# ==============================================================================

import tkinter as tk
from tkinter import font as tkfont
import math
import random
import time
import threading
import queue
import os
import sys

try:
    import winsound
    HAS_WINSOUND = True
except ImportError:
    HAS_WINSOUND = False


# ==============================================================================
# 1. CONFIGURATION, PALETTE & DATA
# ==============================================================================

WIDTH = 1200
HEIGHT = 750
FRAME_MS = 16  # ~60 FPS target

BLACK = "#05070c"
DARK = "#0a0e16"
PANEL_BG = "#0f1722"
WHITE = "#ebf0f5"
GRAY = "#788291"
RED = "#dc3741"
DARK_RED = "#6e191e"
GREEN = "#2dd278"
BLUE = "#3c91f0"
CYAN = "#2dd7e1"
YELLOW = "#f5c83c"
ORANGE = "#f0822d"
PURPLE = "#af55eb"
MAGENTA = "#ff3d81"
LIME = "#7dff5a"
ICE = "#9fd8ff"
GOLD = "#ffd35c"
VIOLET = "#7b5cff"

GAME_TIME = 3 * 60 + 30
GLYPHS = "01<>{}#*+=/|ΔΣΨΞΩ"
CRT_TEXT = ("NOVACORE-OS v9.7 :: RESTRICTED NODE // CONTAINMENT PROTOCOL "
            "ACTIVE // DO NOT POWER CYCLE // SYNC WITH SECTOR-NET...")

ROOM_NAMES = {
    "reception": "SECTOR 01 · RECEPTION LOBBY",
    "laboratory": "SECTOR 02 · BIO-RESEARCH LAB",
    "security": "SECTOR 03 · SECURITY OPERATIONS",
    "control": "SECTOR 04 · REACTOR CONTROL CORE",
}
ROOM_SHORT = {
    "reception": "RECEPTION",
    "laboratory": "BIOLAB",
    "security": "SECURITY",
    "control": "CONTROL",
}
ROOM_ORDER = ["reception", "laboratory", "security", "control"]

ROOM_ECHO = {
    "reception": "RECEPTION LOBBY. THE DESK TERMINAL STILL HAS POWER.",
    "laboratory": "BIO-LAB. CAREFUL — THOSE FLASKS ARE VOLATILE.",
    "security": "SECURITY OPS. THE CAMERAS SAW SOMETHING...",
    "control": "REACTOR CORE. WE ARE OUT OF TIME, OPERATIVE.",
}

PRAISE = [
    "NICE WORK, OPERATIVE.",
    "SYSTEMS BREACHED. KEEP MOVING.",
    "UPDATING FACILITY SCHEMATIC...",
    "THAT WAS ALMOST ELEGANT.",
    "ECHO-9 IS IMPRESSED. MOSTLY.",
]

WARN_LINES = {
    180: "THREE MINUTES TO DETONATION.",
    120: "WARNING: TWO MINUTES TO DETONATION.",
    60: "ONE MINUTE, OPERATIVE. MOVE!",
    30: "THIRTY SECONDS! THE CORE IS CRITICAL!",
    10: "TEN SECONDS — THE FINAL CODE. NOW!",
}

ITEM_DETAILS = {
    "Drawer Key": {
        "desc": "Precision-milled brass key labeled 'RECEPTION DESK & LAB CABINET'.",
        "clue": "Unlocks both the Reception desk drawer and the Lab chemical cabinet.",
        "icon": "key",
        "color": YELLOW,
    },
    "Clock Note": {
        "desc": "Singed logbook page hidden inside the reception desk drawer.",
        "clue": "Handwritten note: '86?5 — the 3rd digit matches the Centrifuge RPM.'",
        "icon": "note",
        "color": ORANGE,
    },
    "Color Card": {
        "desc": "Translucent optical keycard etched with four chromatic bands.",
        "clue": "Bands read R -> B -> G -> Y... but arrows point RIGHT to LEFT.",
        "icon": "card",
        "color": PURPLE,
    },
    "Centrifuge Log": {
        "desc": "Diagnostic printout ejected from the calibrated bio-centrifuge.",
        "clue": "Stabilized Rotor Harmonic locked at 3,000 RPM (Missing Digit: 3).",
        "icon": "note",
        "color": CYAN,
    },
    "Security Pass": {
        "desc": "Level-3 cryptographic clearance badge from the chromatic lock.",
        "clue": "Grants physical access through the Security Operations bulkhead.",
        "icon": "pass",
        "color": GREEN,
    },
    "CCTV Code": {
        "desc": "Timestamped surveillance anomaly log captured on Camera 03.",
        "clue": "PIN first half: 82· ·",
        "icon": "note",
        "color": BLUE,
    },
    "CCTV Code B": {
        "desc": "Radar ping log captured on Camera 07's overlay feed.",
        "clue": "PIN second half: · ·64",
        "icon": "note",
        "color": BLUE,
    },
    "Master Key": {
        "desc": "High-output magnetic core key retrieved from the security safe.",
        "clue": "Unlocks the Reactor Control Core blast door.",
        "icon": "key",
        "color": RED,
    },
}

ITEM_STORY = {
    "Drawer Key": "NOW YOU FOUND A KEY — IT OPENS THE DESK DRAWER AND THE LAB CABINET. USE IT SOON.",
    "Clock Note": "NOW YOU FOUND A NOTE — 86?5. THE CLOCK SHADOW FILLS THE BLANK. IT WILL BE USED SOON.",
    "Color Card": "NOW YOU FOUND A COLOR CARD — R B G Y. SOMETHING WILL ASK FOR IT IN REVERSE SOON.",
    "Centrifuge Log": "NOW YOU FOUND A CENTRIFUGE LOG — MISSING DIGIT: 3. FULL REACTOR CODE: 8635. SAVE IT.",
    "Security Pass": "NOW YOU FOUND A SECURITY PASS. IT OPENS THE SECURITY BULKHEAD. HEAD THERE SOON.",
    "CCTV Code": "NOW YOU FOUND HALF A PIN — 82. THE OTHER HALF IS ON ANOTHER CAMERA FEED.",
    "CCTV Code B": "NOW YOU FOUND THE OTHER HALF — 64. COMBINED PIN: 8264. THE SAFE WILL WANT IT SOON.",
    "Master Key": "NOW YOU FOUND THE MASTER KEY — IT OPENS THE REACTOR CORE DOOR. GO. NOW.",
}

CUT_BEATS = [
    # (duration, title, [narration lines])
    (7.0, "NOVACORE STATION · SECTOR 7", [
        "DEEP SPACE. NOTHING MOVES OUT HERE.",
        "EXCEPT THE THING THEY LOCKED BELOW DECK.",
    ]),
    (6.0, "03:00 SHIP TIME", [
        "THE REACTOR CLOCK RAN BACKWARD AT 03:00.",
        "EVERY DOOR IN THE STATION SEALED ITSELF.",
    ]),
    (9.0, "RECOVERED DATA-SLATE", [
        "TO WHOEVER SURVIVES THE NIGHT SHIFT,",
        "I FROZE THE OVERRIDE ACROSS THE STATION:",
        "THE CLOCK REMEMBERS WHAT WE FORGOT.",
        "TRUST THE MACHINE THAT HUMS.",
        "— DR. E. VANCE, CHIEF ENGINEER",
    ]),
    (6.0, "ECHO-9 EMERGENCY PROTOCOL", [
        "LIFE SIGN DETECTED. OPERATIVE, WAKE UP.",
        "YOU HAVE 3 MINUTES 30 SECONDS BEFORE MELTDOWN.",
    ]),
]
VALVE_PATTERN = [1, 0, 2, 1]
VALVE_COLS = [CYAN, GOLD, MAGENTA]
VALVE_NAMES = ["VALVE-A", "VALVE-B", "VALVE-C"]
DRAWER_COMBO = "731"

CUBE_V = [
    (-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1),
    (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1),
]
CUBE_E = [
    (0, 1), (1, 2), (2, 3), (3, 0),
    (4, 5), (5, 6), (6, 7), (7, 4),
    (0, 4), (1, 5), (2, 6), (3, 7),
]


# ==============================================================================
# 2. MATH, COLOR LUTS, EASING & FX GENERATORS
# ==============================================================================

_HEX_CACHE = {}
_BLEND_CACHE = {}


def clamp01(t):
    return 0.0 if t < 0.0 else (1.0 if t > 1.0 else t)


def hex_rgb(c):
    if c not in _HEX_CACHE:
        _HEX_CACHE[c] = (int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16))
    return _HEX_CACHE[c]


def blend(c1, c2, t):
    t = clamp01(t)
    qt = round(t * 40) / 40.0  # quantize for LUT hit rate
    key = (c1, c2, qt)
    if key not in _BLEND_CACHE:
        a, b = hex_rgb(c1), hex_rgb(c2)
        _BLEND_CACHE[key] = "#%02x%02x%02x" % (
            int(a[0] + (b[0] - a[0]) * qt),
            int(a[1] + (b[1] - a[1]) * qt),
            int(a[2] + (b[2] - a[2]) * qt),
        )
    return _BLEND_CACHE[key]


def dim(c, t=0.5):
    return blend(c, BLACK, t)


def ease_out_cubic(t):
    t = clamp01(t)
    return 1.0 - pow(1.0 - t, 3)


def ease_in_out_cubic(t):
    t = clamp01(t)
    return 4 * t * t * t if t < 0.5 else 1 - pow(-2 * t + 2, 3) / 2


def ease_out_back(t):
    t = clamp01(t)
    c1 = 1.70158
    c3 = c1 + 1.0
    return 1.0 + c3 * pow(t - 1.0, 3) + c1 * pow(t - 1.0, 2)


def ease_out_elastic(t):
    t = clamp01(t)
    if t <= 0.0 or t >= 1.0:
        return t
    c4 = (2.0 * math.pi) / 3.0
    return pow(2, -10 * t) * math.sin((t * 10 - 0.75) * c4) + 1.0


def bolt_points(x1, y1, x2, y2, disp, depth=5):
    """Recursive midpoint-displacement lightning polyline."""
    pts = [(x1, y1), (x2, y2)]
    for _ in range(depth):
        nxt = []
        for i in range(len(pts) - 1):
            ax, ay = pts[i]
            bx, by = pts[i + 1]
            mx, my = (ax + bx) / 2.0, (ay + by) / 2.0
            dx, dy = bx - ax, by - ay
            ln = math.hypot(dx, dy) or 1.0
            off = random.uniform(-disp, disp)
            nxt.append((ax, ay))
            nxt.append((mx - dy / ln * off, my + dx / ln * off))
        nxt.append(pts[-1])
        pts = nxt
        disp *= 0.55
    return pts


def project3(vx, vy, vz, ay, ax, scale, cx, cy):
    ca, sa = math.cos(ay), math.sin(ay)
    x = vx * ca - vz * sa
    z = vx * sa + vz * ca
    cb, sb = math.cos(ax), math.sin(ax)
    y = vy * cb - z * sb
    z = vy * sb + z * cb
    f = 4.0 / (4.0 + z * 0.32)
    return cx + x * scale * f, cy + y * scale * f


# ==============================================================================
# 3. NON-BLOCKING THREADED SOUND ENGINE
# ==============================================================================

class AsyncSoundEngine:
    """winsound.Beep on a daemon worker — never stalls the 60 FPS loop."""

    def __init__(self):
        self.enabled = True
        self.q = queue.Queue(maxsize=48)
        if HAS_WINSOUND:
            t = threading.Thread(target=self._worker, daemon=True)
            t.start()

    def _worker(self):
        while True:
            freq, ms = self.q.get()
            if self.enabled and HAS_WINSOUND:
                try:
                    winsound.Beep(max(37, min(32767, int(freq))), int(ms))
                except Exception:
                    pass

    def play(self, freq, ms):
        if not self.enabled or not HAS_WINSOUND:
            return
        try:
            self.q.put_nowait((freq, ms))
        except queue.Full:
            pass

    def chord(self, notes):
        for f, ms in notes:
            self.play(f, ms)


SOUND = AsyncSoundEngine()

J_UNLOCK = [(523, 45), (659, 45), (784, 45), (1046, 110)]
J_ITEM = [(740, 45), (987, 55), (1318, 95)]
J_ERROR = [(180, 110), (120, 155)]
J_RIGHT = [(587, 50), (880, 60), (1174, 110)]
J_WIN = [(523, 70), (659, 70), (784, 80), (1046, 120), (1318, 230)]
J_WARP = [(260, 40), (360, 40), (480, 45), (620, 70)]
J_POW = [(180, 90), (240, 80), (320, 140)]


def beep(freq, ms):
    SOUND.play(freq, ms)


# ==============================================================================
# 4. MAIN GAME ENGINE
# ==============================================================================

class Game:
    def __init__(self, autostart=True):
        self.root = tk.Tk()
        self.root.title("THE LAST HOUR — EVENT HORIZON EDITION")
        self.root.resizable(False, False)
        self.root.configure(bg=BLACK)

        self.canvas = tk.Canvas(
            self.root, width=WIDTH, height=HEIGHT,
            bg=BLACK, highlightthickness=0
        )
        self.canvas.pack()

        f = self.root
        self.F_MICRO = tkfont.Font(root=f, family="Consolas", size=10)
        self.F_TINY = tkfont.Font(root=f, family="Consolas", size=12)
        self.F_SMALL = tkfont.Font(root=f, family="Consolas", size=14)
        self.F = tkfont.Font(root=f, family="Consolas", size=17)
        self.F_BIG = tkfont.Font(root=f, family="Consolas", size=25, weight="bold")
        self.F_TITLE = tkfont.Font(root=f, family="Consolas", size=44, weight="bold")
        self._fcache = {}

        self.init_particles()
        self.reset_state(first_boot=True)
        self._cursor = None

        self.canvas.bind("<Motion>", self.on_motion)
        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<Leave>", lambda e: self.set_mouse(-100, -100))
        self.root.bind("<Key>", self.on_key)

        self.last = time.perf_counter()
        self.fps = 60.0
        if autostart:
            self.loop()

    def dyn_font(self, size):
        size = max(8, min(72, int(size)))
        if size not in self._fcache:
            self._fcache[size] = tkfont.Font(
                root=self.root, family="Consolas", size=size, weight="bold"
            )
        return self._fcache[size]

    # --------------------------------------------------------------------------
    # 4.1 PARTICLES & STATE
    # --------------------------------------------------------------------------

    def init_particles(self):
        self.mx, self.my = WIDTH // 2, HEIGHT // 2
        self.dust = [
            {
                "x": random.uniform(0, WIDTH),
                "y": random.uniform(85, HEIGHT - 90),
                "vx": random.uniform(-10, 10),
                "vy": random.uniform(-16, -4),
                "s": random.uniform(1.0, 2.8),
                "b": random.uniform(0.25, 0.8),
                "phase": random.uniform(0, math.tau),
            }
            for _ in range(55)
        ]
        self.stars3d = [
            {
                "x": random.uniform(-600, 600),
                "y": random.uniform(-360, 360),
                "z": random.uniform(40, 900),
                "v": random.uniform(60, 160),
                "c": random.choice([ICE, WHITE, CYAN, VIOLET]),
            }
            for _ in range(130)
        ]
        self.vp_stars = [
            {
                "x": random.uniform(80, 300),
                "y": random.uniform(130, 260),
                "ph": random.uniform(0, math.tau),
                "s": random.uniform(1.0, 2.2),
            }
            for _ in range(26)
        ]
        self.vp_shoot = None
        self.blips = []
        self.rain = []
        self._rain_room = None
        self.shooting = None
        self.sparks = []
        self.shockwaves = []
        self.floats = []
        self.debris = []
        self.bubbles = []
        self.bolts = []
        self.smoke = []

    def reset_state(self, first_boot=False):
        self.t = 0.0
        self.state = "cutscene" if first_boot else "playing"
        self.cut_t = 0.0
        self.cut_beat = 0
        self.room = "reception"
        self.game_start = time.time()
        self.intro_start = time.time()
        self.score = 0
        self.combo = 1.0
        self.last_solve_t = -99.0
        self.inventory = []
        self.selected_item = None
        self.newest_item_t = -99.0
        self.hints_left = 4
        self.hints_used = 0
        self.puzzles_solved = 0
        self.wrong_count = 0

        self.computer_unlocked = False
        self.drawer_unlocked = False
        self.drawer_note_taken = False
        self.drawer_combo_input = ""
        self.drawer_combo_unlocked = False
        self.cabinet_unlocked = False
        self.centrifuge_solved = False
        self.rpm_value = 1200
        self.color_solved = False
        self.security_unlocked = False
        self.stabilized = False
        self.valve_progress = 0
        self.valve_press_t = -99.0
        self.visited = {"reception"}
        self.room_title_t = -99.0

        self.popup = None
        self.popup_t = 0.0
        self.inventory_open = False
        self.computer_input = ""
        self.keypad_input = ""
        self.color_sequence = []
        self.color_times = [0.0, 0.0, 0.0, 0.0]
        self.correct_colors = ["YELLOW", "GREEN", "BLUE", "RED"]
        self.key_press = None

        self.wire_left_sel = None
        self.wire_pairs = {}
        self.wire_fails = 0
        self.wire_colors = [RED, CYAN, YELLOW]
        self.wire_labels = ["PHASE-A (120V)", "NEUTRAL-B (0V)", "ROTOR-C (3000RPM)"]

        self.shake = 0.0
        self.ox = 0.0
        self.oy = 0.0
        self.fade = 1.0
        self.error_flash = 0.0
        self.success_flash = 0.0
        self.flicker = 0.0
        self.win_shown = 0.0
        self.glitch = 0.0
        self.boom_flash = 0.0
        self.alert = False
        self.last_alert_beep = -99.0
        self.last_klaxon = -99.0

        self.drawer_anim = 0.0
        self.drawer_note_t = -99.0
        self.cabinet_anim = 0.0
        self.centrifuge_rpm = 0.0
        self.item_pop = 0.0
        self.transition = 0.0
        self.transition_target = None

        self.msg = ""
        self.msg_color = WHITE
        self.msg_t = -99.0
        self.msg_dur = 3.2

        self.echo_q = []
        self.echo_msg = ""
        self.echo_msg_t = -99.0
        self._echo_last = 0
        self._praise_i = 0

        self.toasts = []
        self.flags = set()
        self.fired_warn = set()
        self.paused = False
        self.pause_t0 = 0.0
        self._frozen_rem = GAME_TIME
        self.final_rem = 0
        self.final_wrong = 0
        self.final_hints = 0

        self.sparks.clear()
        self.shockwaves.clear()
        self.floats.clear()
        self.debris.clear()
        self.bolts.clear()
        self.smoke.clear()
        self.blips.clear()
        self.init_bubbles()

        if not first_boot:
            self.show_message("LOCKDOWN INITIATED. ESCAPE WITHIN 3 MINUTES 30 SECONDS.", CYAN)
            self.echo_say("ECHO-9 ONLINE. VAULT LOCKDOWN DETECTED.", prio=True)
            self.echo_say("FIRST OBJECTIVE: READ THE BRASS TAG, UNLOCK THE DESK TERMINAL.")
            SOUND.chord([(440, 60), (660, 90)])

    def init_bubbles(self):
        self.bubbles = []
        colors = [BLUE, GREEN, RED, PURPLE, YELLOW]
        for i, col in enumerate(colors):
            cx = 92 + i * 62 + 18
            for _ in range(5):
                self.bubbles.append({
                    "x": cx,
                    "y": random.uniform(368, 415),
                    "v": random.uniform(16, 36),
                    "top": 365,
                    "bottom": 415,
                    "cx": cx,
                    "color": col,
                    "phase": random.uniform(0, math.tau),
                })

    def init_rain(self):
        self.rain = []
        for i in range(18):
            self.rain.append({
                "x": 24 + i * 66 + random.uniform(-12, 12),
                "y": random.uniform(-300, 660),
                "v": random.uniform(150, 330),
                "n": random.randint(6, 10),
                "chars": [random.choice(GLYPHS) for _ in range(10)],
            })
        self._rain_room = "security"

    # --------------------------------------------------------------------------
    # 4.2 DRAWING PRIMITIVES
    # --------------------------------------------------------------------------

    def rect(self, x, y, w, h, fill=None, outline=None, width=1):
        return self.canvas.create_rectangle(
            x + self.ox, y + self.oy, x + w + self.ox, y + h + self.oy,
            fill=fill or "", outline=outline or "", width=width
        )

    def line(self, x1, y1, x2, y2, fill=WHITE, width=1, dash=None):
        kw = {"fill": fill, "width": width}
        if dash:
            kw["dash"] = dash
        return self.canvas.create_line(
            x1 + self.ox, y1 + self.oy, x2 + self.ox, y2 + self.oy, **kw
        )

    def oval(self, x, y, w, h, fill=None, outline=None, width=1):
        return self.canvas.create_oval(
            x + self.ox, y + self.oy, x + w + self.ox, y + h + self.oy,
            fill=fill or "", outline=outline or "", width=width
        )

    @staticmethod
    def rr_pts(x, y, w, h, r):
        r = min(r, w / 2, h / 2)
        pts = []
        for cx, cy, a0, a1 in (
            (x + r, y + r, 180, 270),
            (x + w - r, y + r, 270, 360),
            (x + w - r, y + h - r, 0, 90),
            (x + r, y + h - r, 90, 180),
        ):
            for i in range(5):
                a = math.radians(a0 + (a1 - a0) * i / 4)
                pts.append(cx + r * math.cos(a))
                pts.append(cy + r * math.sin(a))
        return pts

    def rrect(self, x, y, w, h, r=8, fill=None, outline=None, width=1):
        pts = self.rr_pts(x, y, w, h, r)
        shifted = [v + (self.ox if i % 2 == 0 else self.oy) for i, v in enumerate(pts)]
        return self.canvas.create_polygon(
            shifted, smooth=True,
            fill=fill or "", outline=outline or "", width=width
        )

    def glow(self, x, y, w, h, r=10, color=CYAN, intensity=1.0):
        intensity = clamp01(intensity)
        if intensity <= 0.04:
            return
        for k in (3, 2, 1):
            pad = k * 3.2 * intensity
            self.rrect(
                x - pad, y - pad, w + pad * 2, h + pad * 2, r + pad,
                outline=blend(color, BLACK, 0.52 + 0.14 * k), width=1
            )

    def text(self, x, y, s, font, fill=WHITE, anchor="center"):
        return self.canvas.create_text(
            x + self.ox, y + self.oy, text=s, font=font,
            fill=fill, anchor=anchor
        )

    def poly(self, pts, fill=None, outline=None, width=1, smooth=False):
        shifted = [v + (self.ox if i % 2 == 0 else self.oy) for i, v in enumerate(pts)]
        return self.canvas.create_polygon(
            shifted, fill=fill or "", outline=outline or "",
            width=width, smooth=smooth
        )

    def stipple_rect(self, x, y, w, h, color, stipple):
        return self.canvas.create_rectangle(
            x + self.ox, y + self.oy, x + w + self.ox, y + h + self.oy,
            fill=color, outline="", stipple=stipple
        )

    def neon_line(self, x1, y1, x2, y2, color, width=2):
        self.canvas.create_line(
            x1 + self.ox, y1 + self.oy, x2 + self.ox, y2 + self.oy,
            fill=blend(color, BLACK, 0.6), width=width + 3, capstyle="round"
        )
        self.canvas.create_line(
            x1 + self.ox, y1 + self.oy, x2 + self.ox, y2 + self.oy,
            fill=color, width=width, capstyle="round"
        )

    def draw_bolt(self, pts, color, width=2):
        coords = []
        for (x, y) in pts:
            coords.append(x + self.ox)
            coords.append(y + self.oy)
        self.canvas.create_line(
            *coords, fill=blend(color, BLACK, 0.55), width=width + 3,
            capstyle="round", joinstyle="round"
        )
        self.canvas.create_line(
            *coords, fill=blend(color, WHITE, 0.25), width=width,
            capstyle="round", joinstyle="round"
        )

    def chevrons(self, cx, y, color, phase_speed=34):
        for k in range(3):
            yy = y - ((self.t * phase_speed + k * 14) % 42)
            a = 1.0 - clamp01((y - yy) / 42.0)
            col = blend(color, BLACK, 0.78 - 0.5 * a)
            self.poly([cx - 9, yy + 6, cx + 9, yy + 6, cx, yy - 6], outline=col, width=2)

    def point_in(self, x, y, box):
        bx, by, bw, bh = box
        return bx <= x <= bx + bw and by <= y <= by + bh

    # --------------------------------------------------------------------------
    # 4.3 FEEDBACK, TOASTS, ECHO-9 & COMBO SCORING
    # --------------------------------------------------------------------------

    def show_message(self, text, color=WHITE, duration=3.4):
        self.msg = text
        self.msg_color = color
        self.msg_t = self.t
        self.msg_dur = duration

    def toast(self, text, color=GOLD):
        self.toasts.append({"text": text, "color": color, "t0": self.t})
        if len(self.toasts) > 3:
            self.toasts.pop(0)

    def achieve(self, key, text, pts=40):
        if key in self.flags:
            return
        self.flags.add(key)
        self.score += pts
        self.toast(f"★ {text}  (+{pts})", GOLD)
        SOUND.chord([(784, 40), (1046, 40), (1318, 90)])

    def echo_say(self, text, prio=False):
        if prio:
            self.echo_q.clear()
            self.echo_msg = ""
        self.echo_q.append(text)

    def add_float(self, x, y, text, color=YELLOW):
        self.floats.append({
            "x": x, "y": y, "text": text, "color": color,
            "life": 1.6, "max": 1.6
        })

    def burst(self, x, y, color, n=32, speed=210, gravity=290.0, drag=0.8):
        self.shockwaves.append({
            "x": x, "y": y, "r": 6.0, "max_r": 135.0,
            "life": 0.55, "max": 0.55, "color": color
        })
        for _ in range(n):
            a = random.uniform(0, math.tau)
            v = random.uniform(0.25, 1.0) * speed
            self.sparks.append({
                "x": x, "y": y, "px": x, "py": y,
                "vx": math.cos(a) * v,
                "vy": math.sin(a) * v - 40,
                "life": random.uniform(0.45, 1.05),
                "color": random.choice([color, WHITE, YELLOW]),
                "s": random.uniform(1.8, 4.2),
                "g": gravity, "dr": drag,
            })

    def spawn_smoke(self, x, y, n=6, color=GRAY):
        for _ in range(n):
            self.smoke.append({
                "x": x + random.uniform(-14, 14),
                "y": y + random.uniform(-10, 10),
                "r": random.uniform(8, 18),
                "vr": random.uniform(28, 55),
                "vy": random.uniform(-45, -15),
                "life": random.uniform(0.9, 1.7),
                "max": 1.7,
                "c": color,
            })

    def award_points(self, base_pts, x, y, label=""):
        if self.t - self.last_solve_t < 45.0:
            self.combo = min(3.0, round(self.combo + 0.5, 1))
        else:
            self.combo = 1.0
        self.last_solve_t = self.t
        pts = int(base_pts * self.combo)
        self.score += pts
        tag = f"+{pts}" + (f" ({self.combo:.1f}x)" if self.combo > 1.0 else "")
        self.add_float(x, y, tag, GREEN if self.combo == 1.0 else YELLOW)

    def add_item(self, item, x=None, y=None):
        if item not in self.inventory:
            self.inventory.append(item)
            self.selected_item = item
            self.newest_item_t = self.t
            self.item_pop = 1.0
            px = x if x is not None else WIDTH // 2
            py = y if y is not None else 360
            self.award_points(35, px, py)
            self.burst(px, py, CYAN, 28, 180)
            self.show_message(f"ACQUIRED: {item.upper()} (Press I to Inspect)", GREEN)
            story = ITEM_STORY.get(item)
            if story:
                self.echo_say(story)
            SOUND.chord(J_ITEM)

    def has_item(self, item):
        return item in self.inventory

    def wrong(self, text="ACCESS DENIED — INVALID INPUT"):
        self.combo = 1.0
        self.wrong_count += 1
        self.show_message(text, RED)
        self.shake = 12.0
        self.error_flash = 1.0
        self.glitch = 1.0
        SOUND.chord(J_ERROR)

    def right(self, text, x=WIDTH // 2, y=330):
        self.show_message(text, GREEN)
        self.success_flash = 1.0
        self.burst(x, y, GREEN, 40, 230)
        self.echo_say(PRAISE[self._praise_i % len(PRAISE)])
        self._praise_i += 1
        SOUND.chord(J_RIGHT)

    # --------------------------------------------------------------------------
    # 4.4 PHYSICS & ANIMATION UPDATE
    # --------------------------------------------------------------------------

    def remaining_time(self):
        if self.state in ("intro", "cutscene"):
            return GAME_TIME
        if self.paused:
            return max(0, int(self._frozen_rem))
        return max(0, int(GAME_TIME - (time.time() - self.game_start)))

    def toggle_pause(self):
        if self.state != "playing":
            return
        if not self.paused:
            self.paused = True
            self.pause_t0 = time.time()
            self._frozen_rem = GAME_TIME - (time.time() - self.game_start)
            self.show_message("SYSTEM SUSPENDED — PRESS [P] OR CLICK TO RESUME", CYAN, 99.0)
            beep(420, 60)
        else:
            self.game_start += time.time() - self.pause_t0
            self.paused = False
            self.msg = ""
            beep(640, 60)

    def toggle_mute(self):
        SOUND.enabled = not SOUND.enabled
        self.toast("AUDIO ENABLED" if SOUND.enabled else "AUDIO MUTED [M]",
                   CYAN if SOUND.enabled else GRAY)
        if SOUND.enabled:
            beep(660, 50)

    def update(self, dt):
        self.t += dt

        if self.state == "cutscene":
            self.cut_t += dt
            beat_dur = CUT_BEATS[self.cut_beat][0]
            if self.cut_t >= beat_dur and self.cut_beat < len(CUT_BEATS) - 1:
                self.cut_t = 0.0
                self.cut_beat += 1
            if self.cut_beat == 0:
                if random.random() < dt * 0.4:
                    beep(75, 260)
                for s in self.stars3d:
                    s["x"] -= 55.0 * dt
                    if s["x"] < -640:
                        s["x"] = 640
                        s["y"] = random.uniform(-360, 360)
            elif self.cut_beat == 1:
                if self.t - self.last_klaxon > 1.25:
                    self.last_klaxon = self.t
                    beep(150, 240)
                    self.shake = max(self.shake, 5.0)
                if random.random() < dt * 6.0:
                    self.sparks.append({
                        "x": random.uniform(200, 1000), "y": random.uniform(150, 560),
                        "px": 0, "py": 0,
                        "vx": random.uniform(-30, 30),
                        "vy": random.uniform(-40, 40),
                        "life": random.uniform(0.15, 0.4),
                        "color": random.choice([RED, ORANGE]),
                        "s": random.uniform(1.0, 2.4),
                        "g": 0.0, "dr": 0.4,
                    })
            elif self.cut_beat == 2:
                pass
            elif self.cut_beat == 3:
                if self.cut_t < dt * 2:
                    SOUND.chord([(392, 70), (523, 90), (659, 130)])
            self.glitch = max(0.0, self.glitch - dt * 2.2)
            if random.random() < dt * 1.2:
                self.glitch = max(self.glitch, random.uniform(0.1, 0.3))
            if self.shake > 0:
                self.shake = max(0.0, self.shake - dt * 28.0)
                self.ox = math.sin(self.t * 65.0) * self.shake * 0.8
                self.oy = math.cos(self.t * 52.0) * self.shake * 0.8
            else:
                self.ox = 0.0
                self.oy = 0.0
            for p in self.sparks:
                p["life"] -= dt
                p["px"], p["py"] = p["x"], p["y"]
                p["x"] += p["vx"] * dt
                p["y"] += p["vy"] * dt
            self.sparks = [p for p in self.sparks if p["life"] > 0]
            return

        if self.shake > 0:
            self.shake = max(0.0, self.shake - dt * 28.0)
            s = self.shake
            self.ox = math.sin(self.t * 65.0) * s * 0.8
            self.oy = math.cos(self.t * 52.0) * s * 0.8
        else:
            px = (self.mx - WIDTH / 2) / (WIDTH / 2)
            py = (self.my - HEIGHT / 2) / (HEIGHT / 2)
            self.ox = -px * 4.5
            self.oy = -py * 3.0

        self.fade = max(0.0, self.fade - dt * 1.6)
        self.error_flash = max(0.0, self.error_flash - dt * 2.4)
        self.success_flash = max(0.0, self.success_flash - dt * 1.8)
        self.item_pop = max(0.0, self.item_pop - dt * 2.0)
        self.glitch = max(0.0, self.glitch - dt * 2.2)
        self.boom_flash = max(0.0, self.boom_flash - dt * 2.6)

        if self.transition > 0:
            prev = self.transition
            self.transition = max(0.0, self.transition - dt * 1.9)
            if prev > 0.5 >= self.transition and self.transition_target:
                self.room = self.transition_target
                self.visited.add(self.room)
                self.transition_target = None
                self.room_title_t = self.t
                self.echo_say(ROOM_ECHO[self.room])

        drawer_target = 1.0 if self.drawer_unlocked else 0.0
        self.drawer_anim += (drawer_target - self.drawer_anim) * min(1.0, dt * 7.0)

        cab_target = 1.0 if self.cabinet_unlocked else 0.0
        self.cabinet_anim += (cab_target - self.cabinet_anim) * min(1.0, dt * 6.0)

        rpm_target = 1.0 if self.centrifuge_solved else 0.15
        self.centrifuge_rpm += (rpm_target - self.centrifuge_rpm) * min(1.0, dt * 3.5)

        if random.random() < dt * 0.7:
            self.flicker = random.uniform(0.05, 0.18)
        self.flicker = max(0.0, self.flicker - dt * 0.6)

        if random.random() < dt * 5.0:
            exs = 1120 + random.uniform(-18, 18)
            eys = 578 + random.uniform(-36, 14)
            self.sparks.append({
                "x": exs, "y": eys, "px": 0, "py": 0,
                "vx": random.uniform(-7, 7), "vy": random.uniform(-16, -5),
                "g": -6.0, "dr": 0.6,
                "life": random.uniform(0.35, 0.8),
                "s": random.uniform(1.0, 2.1),
                "color": ICE,
            })

        for d in self.dust:
            d["x"] += (d["vx"] + math.sin(self.t * 1.5 + d["phase"]) * 6.0) * dt
            d["y"] += d["vy"] * dt
            if d["y"] < 84 or d["x"] < -10 or d["x"] > WIDTH + 10:
                d["x"] = random.uniform(0, WIDTH)
                d["y"] = HEIGHT - 95
                d["vy"] = random.uniform(-16, -4)

        for p in self.sparks:
            p["life"] -= dt
            p["px"], p["py"] = p["x"], p["y"]
            p["x"] += p["vx"] * dt
            p["y"] += p["vy"] * dt
            p["vy"] += p["g"] * dt
            p["vx"] *= (1.0 - p["dr"] * dt)
        self.sparks = [p for p in self.sparks if p["life"] > 0]

        for sw in self.shockwaves:
            sw["life"] -= dt
            progress = 1.0 - (sw["life"] / sw["max"])
            sw["r"] = 8.0 + sw["max_r"] * ease_out_cubic(progress)
        self.shockwaves = [sw for sw in self.shockwaves if sw["life"] > 0]

        for fl in self.floats:
            fl["life"] -= dt
            fl["y"] -= 42.0 * dt
        self.floats = [fl for fl in self.floats if fl["life"] > 0]

        for s in self.smoke:
            s["life"] -= dt
            s["r"] += s["vr"] * dt
            s["y"] += s["vy"] * dt
        self.smoke = [s for s in self.smoke if s["life"] > 0]

        for b in self.bubbles:
            b["y"] -= b["v"] * dt
            b["x"] = b["cx"] + math.sin(self.t * 4.0 + b["phase"]) * 7.0
            if b["y"] < b["top"]:
                b["y"] = b["bottom"]

        for d in self.debris:
            d["y"] += d["vy"] * dt
            d["vy"] += 440.0 * dt

        for b in self.bolts:
            b["life"] -= dt
        self.bolts = [b for b in self.bolts if b["life"] > 0]

        if self.room == "security":
            if random.random() < dt * 0.8:
                self.blips.append({
                    "a": random.uniform(0, math.tau),
                    "r": random.uniform(10, 38),
                    "life": 1.0,
                })
            for b in self.blips:
                b["life"] -= dt * 0.5
            self.blips = [b for b in self.blips if b["life"] > 0]
            if self._rain_room != "security":
                self.init_rain()
            for c in self.rain:
                c["y"] += c["v"] * dt
                if c["y"] - c["n"] * 13 > 660:
                    c["y"] = 82 - random.uniform(0, 260)
                    c["v"] = random.uniform(150, 330)
                    c["n"] = random.randint(6, 10)
                if random.random() < dt * 2.0:
                    c["chars"][random.randrange(len(c["chars"]))] = random.choice(GLYPHS)
        else:
            self._rain_room = self.room

        if self.room == "reception":
            if self.vp_shoot is None and random.random() < dt * 0.3:
                self.vp_shoot = {
                    "x": random.uniform(85, 180),
                    "y": random.uniform(125, 165),
                    "life": 0.7,
                }
            if self.vp_shoot:
                self.vp_shoot["life"] -= dt
                self.vp_shoot["x"] += 240 * dt
                self.vp_shoot["y"] += 110 * dt
                if self.vp_shoot["life"] <= 0:
                    self.vp_shoot = None

        if self.room == "control":
            if random.random() < dt * 1.5:
                a1 = random.uniform(0, math.tau)
                a2 = random.uniform(0, math.tau)
                rcx, rcy = 600, 275
                self.bolts.append({
                    "pts": bolt_points(
                        rcx + math.cos(a1) * 100, rcy + math.sin(a1) * 100,
                        rcx + math.cos(a2) * 100, rcy + math.sin(a2) * 100,
                        random.uniform(18, 34),
                    ),
                    "life": random.uniform(0.12, 0.22),
                    "max": 0.22,
                    "color": random.choice([RED, ORANGE, CYAN]),
                })
            if random.random() < dt * 14.0:
                self.sparks.append({
                    "x": random.uniform(220, 980), "y": 545,
                    "px": 0, "py": 0,
                    "vx": random.uniform(-12, 12),
                    "vy": random.uniform(-95, -40),
                    "life": random.uniform(0.7, 1.6),
                    "color": random.choice([ORANGE, RED, YELLOW]),
                    "s": random.uniform(1.5, 3.2),
                    "g": -14.0, "dr": 0.25,
                })

        if self.state == "intro":
            elapsed = time.time() - self.intro_start
            sp = min(1.6, 0.25 + elapsed * 0.09)
            for s in self.stars3d:
                s["z"] -= s["v"] * sp * dt
                if s["z"] <= 10.0:
                    s["z"] = 900.0
                    s["x"] = random.uniform(-600, 600)
                    s["y"] = random.uniform(-360, 360)

        if self.state == "win":
            self.win_shown += dt
            if random.random() < dt * 2.8:
                self.burst(
                    random.uniform(160, WIDTH - 160),
                    random.uniform(130, 420),
                    random.choice([CYAN, GREEN, YELLOW, PURPLE, ORANGE]),
                    28, 175
                )
            shown = int(min(self.score, self.win_shown * 500))
            if shown < self.score and random.random() < 0.18:
                beep(760 + (shown % 400), 10)

        if self.state == "game_over":
            if self.t - self.last_klaxon > 1.7:
                self.last_klaxon = self.t
                beep(150, 240)
            if len(self.debris) < 95 and random.random() < dt * 12:
                self.debris.append({
                    "x": random.uniform(0, WIDTH),
                    "y": random.uniform(-80, -10),
                    "vy": random.uniform(70, 240),
                    "s": random.uniform(6, 22),
                    "c": random.choice(["#3a1216", "#57181d", "#7a1c24", ORANGE]),
                })
            if random.random() < dt * 3.0:
                self.spawn_smoke(
                    random.uniform(300, 900), random.uniform(200, 450),
                    n=1, color=random.choice([GRAY, ORANGE, RED])
                )

        if not self.echo_msg and self.echo_q:
            self.echo_msg = self.echo_q.pop(0)
            self.echo_msg_t = self.t
            self._echo_last = 0
        if self.echo_msg:
            shown = int((self.t - self.echo_msg_t) * 45.0)
            if shown > self._echo_last:
                if shown - 1 < len(self.echo_msg):
                    ch = self.echo_msg[shown - 1]
                    if ch != " " and random.random() < 0.4:
                        beep(random.uniform(880, 1150), 12)
                self._echo_last = shown
            dur = 1.5 + 0.048 * len(self.echo_msg)
            if (self.t - self.echo_msg_t) > dur:
                self.echo_msg = ""

        self.toasts = [to for to in self.toasts if self.t - to["t0"] < 3.6]

        if self.state == "playing" and not self.paused:
            rem = self.remaining_time()
            self.alert = rem <= 90
            for th, ln in WARN_LINES.items():
                if rem <= th and th not in self.fired_warn:
                    self.fired_warn.add(th)
                    self.echo_say(ln, prio=True)
                    self.show_message(ln, RED, 2.6)
                    self.glitch = 0.7
            if self.alert and self.t - self.last_alert_beep > 1.4:
                self.last_alert_beep = self.t
                beep(880, 80)

        if self.state == "playing" and not self.paused and self.remaining_time() <= 0:
            self.state = "game_over"
            self.final_rem = 0
            self.final_wrong = self.wrong_count
            self.final_hints = self.hints_used
            self.popup = None
            self.inventory_open = False
            self.msg = ""
            self.burst(600, 330, RED, 60, 320)
            self.boom_flash = 1.0
            self.shake = 18.0
            self.echo_say("CRITICAL FAILURE. MELTDOWN IN PROGRESS.", prio=True)
            SOUND.chord(J_ERROR)

    # --------------------------------------------------------------------------
    # 4.5 HUD: TOP BAR, FAST-TRAVEL & DOCK
    # --------------------------------------------------------------------------

    def draw_top_bar(self):
        self.canvas.create_rectangle(0, 0, WIDTH, 82, fill="#080d15", outline="")
        self.canvas.create_line(0, 82, WIDTH, 82, fill=blend(CYAN, BLACK, 0.4), width=2)

        pulse = 0.5 + 0.5 * math.sin(self.t * 2.5)
        self.canvas.create_text(
            26, 28, text="THE LAST HOUR", font=self.F,
            fill=blend(CYAN, WHITE, 0.25 * pulse), anchor="nw"
        )
        self.canvas.create_text(
            26, 54, text=ROOM_NAMES[self.room], font=self.F_MICRO,
            fill=GRAY, anchor="nw"
        )

        rem = self.remaining_time()
        mm, ss = divmod(rem, 60)
        t_col = RED if rem <= 60 else (ORANGE if rem <= 180 else (YELLOW if rem <= 300 else GREEN))
        tfont = self.dyn_font(25 + 4 * math.sin(self.t * 7)) if rem <= 60 else self.F_BIG
        self.canvas.create_text(335, 34, text=f"{mm:02d}:{ss:02d}", font=tfont, fill=t_col)
        frac = rem / float(GAME_TIME)
        self.canvas.create_rectangle(270, 60, 400, 66, fill="#141e2b", outline="")
        self.canvas.create_rectangle(270, 60, 270 + int(130 * frac), 66, fill=t_col, outline="")

        sx = 455
        for idx, r in enumerate(ROOM_ORDER):
            visited = r in self.visited
            active = r == self.room
            box = (sx + idx * 115, 22, 105, 38)
            hovered = visited and self.point_in(self.mx, self.my, box)
            bg = CYAN if active else ("#1a2d3d" if hovered else ("#12202c" if visited else "#0c121a"))
            fg = "#04141a" if active else (WHITE if visited else "#45505e")
            border = WHITE if active else (CYAN if visited else "#1c2633")
            self.canvas.create_rectangle(
                box[0], box[1], box[0] + box[2], box[1] + box[3],
                fill=bg, outline=border, width=2 if active else 1
            )
            self.canvas.create_text(
                box[0] + 52, box[1] + 19,
                text=f"0{idx+1} {ROOM_SHORT[r]}",
                font=self.F_MICRO, fill=fg
            )
            if active:
                sweep = (self.t * 90) % 130
                self.canvas.create_line(
                    box[0] + sweep - 10, box[1] + box[3] + 3,
                    box[0] + sweep + 10, box[1] + box[3] + 3,
                    fill=CYAN, width=2
                )

        self.canvas.create_text(
            WIDTH - 25, 26,
            text=f"SCORE: {self.score:04d}  ({self.combo:.1f}x)",
            font=self.F_SMALL, fill=YELLOW, anchor="ne"
        )
        mute_tag = "  ·  MUTED" if not SOUND.enabled else ""
        self.canvas.create_text(
            WIDTH - 25, 52,
            text=f"SOLVED: {self.puzzles_solved}/5   FPS: {int(self.fps)}{mute_tag}",
            font=self.F_MICRO, fill=GRAY, anchor="ne"
        )

    def inventory_boxes(self):
        boxes = []
        x = 142
        y = 718
        for item in self.inventory:
            w = max(112, len(item) * 9 + 26)
            boxes.append((item, (x, y - 16, w, 36)))
            x += w + 10
        return boxes

    def draw_bottom_dock(self):
        self.canvas.create_rectangle(0, 690, WIDTH, HEIGHT, fill="#080d15", outline="")
        self.canvas.create_line(0, 690, WIDTH, 690, fill="#1b2838", width=2)

        insp_box = (18, 702, 112, 36)
        hov = self.point_in(self.mx, self.my, insp_box)
        self.rrect(
            *insp_box, 6,
            fill="#192c3d" if hov or self.inventory_open else "#101b26",
            outline=CYAN if hov or self.inventory_open else GRAY, width=1
        )
        self.canvas.create_text(74, 720, text="INVENTORY [I]", font=self.F_MICRO, fill=CYAN)

        if not self.inventory:
            self.canvas.create_text(
                150, 720,
                text="No items collected yet — explore highlighted terminals & drawers.",
                font=self.F_TINY, fill=GRAY, anchor="w"
            )
        else:
            for item, box in self.inventory_boxes():
                hovered = self.point_in(self.mx, self.my, box)
                selected = self.selected_item == item
                info = ITEM_DETAILS.get(item, {})
                col = info.get("color", CYAN)
                self.rrect(
                    *box, 6,
                    fill="#1d3244" if (hovered or selected) else "#111d28",
                    outline=col if (hovered or selected) else blend(col, BLACK, 0.45),
                    width=2 if selected else 1
                )
                self.canvas.create_text(
                    box[0] + box[2] // 2, box[1] + 18,
                    text=item, font=self.F_TINY, fill=WHITE
                )

        self.canvas.create_text(
            WIDTH - 190, 654,
            text="P PAUSE · M MUTE · 1-4 TRAVEL",
            font=self.F_MICRO, fill="#3d4a5c", anchor="e"
        )

        hint_box = (WIDTH - 165, 702, 145, 36)
        hhov = self.point_in(self.mx, self.my, hint_box)
        self.rrect(
            *hint_box, 6,
            fill=blend(PURPLE, WHITE, 0.2) if hhov else PURPLE,
            outline=WHITE, width=1
        )
        self.canvas.create_text(
            WIDTH - 92, 720,
            text=f"HINT ({self.hints_left}) [H]",
            font=self.F_TINY, fill=WHITE
        )

    # --------------------------------------------------------------------------
    # 4.6 SHARED ROOM BACKDROP
    # --------------------------------------------------------------------------

    def draw_background_grid(self, accent=CYAN):
        self.canvas.create_rectangle(0, 82, WIDTH, 662, fill="#0b1119", outline="")
        self.rect(0, 565, WIDTH, 97, fill="#070a10")

        for i in range(-6, 18):
            x_top = i * 95
            x_bot = (i - 5) * 145
            self.line(x_top, 565, x_bot, 662, fill="#111924", width=2)
        for y in (585, 610, 640):
            self.line(0, y, WIDTH, y, fill="#0e1520", width=1)

        for x in range(120, WIDTH, 180):
            self.line(x, 82, x, 565, fill="#111a26", width=2)
        self.line(0, 565, WIDTH, 565, fill=blend(accent, BLACK, 0.65), width=2)

        for lx in (220, 600, 980):
            flick = 1.0 - (self.flicker if random.random() < 0.4 else 0.0)
            c = blend(accent, "#182432", 0.72)
            self.rect(lx - 48, 82, 96, 8, fill="#263240")
            self.rect(lx - 36, 84, 72, 4, fill=blend(accent, WHITE, 0.4 * flick))
            for k in range(3, 0, -1):
                self.oval(
                    lx - 22 * k, 84, 44 * k, 24 * k,
                    fill=blend(c, BLACK, 0.78 - 0.06 * k)
                )

        for d in self.dust:
            g = int(75 * d["b"])
            self.oval(d["x"], d["y"], d["s"], d["s"], fill="#%02x%02x%02x" % (g, g + 12, g + 22))

        self.stipple_rect(0, 562, WIDTH, 6, blend(accent, BLACK, 0.35), "gray12")

    # --------------------------------------------------------------------------
    # 4.7 ROOM RENDERERS — RECEPTION
    # --------------------------------------------------------------------------

    def draw_reception(self):
        self.draw_background_grid(CYAN)

        # Orbital viewport window with ringed planet
        vx, vy, vw, vh = 70, 120, 240, 150
        self.rect(vx, vy, vw, vh, fill="#02050c")
        for s in self.vp_stars:
            tw = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(self.t * 3.0 + s["ph"]))
            self.oval(s["x"], s["y"], s["s"], s["s"], fill=blend(ICE, BLACK, 1.0 - tw * 0.85))

        pcx, pcy, pr = 225, 205, 44
        self.oval(pcx - 66, pcy - 14, 132, 28, outline=blend(GOLD, BLACK, 0.4), width=2)
        self.oval(pcx - pr, pcy - pr, pr * 2, pr * 2, fill=blend(VIOLET, BLACK, 0.3))
        self.oval(pcx - pr * 0.6, pcy - pr * 0.6, pr * 1.05, pr * 1.05, fill=blend(VIOLET, BLACK, 0.08))
        for k in (-1, 0, 1):
            self.oval(pcx - pr + 7, pcy + k * 13 - 2, pr * 2 - 14, 5, fill=blend(VIOLET, BLACK, 0.45))
        self.oval(pcx, pcy - pr, pr, pr * 2, fill=blend(BLACK, VIOLET, 0.78))
        self.canvas.create_arc(
            pcx - 66 + self.ox, pcy - 14 + self.oy, pcx + 66 + self.ox, pcy + 14 + self.oy,
            start=0, extent=180, style="arc", outline=blend(GOLD, WHITE, 0.25), width=2
        )
        for ma, mr, mspd in ((0.0, 78, 0.7), (2.6, 95, -0.45)):
            a = self.t * mspd + ma
            mx_ = pcx + math.cos(a) * mr
            my_ = pcy + math.sin(a) * mr * 0.45
            if 0 < mx_ - vx < vw and 0 < my_ - vy < vh:
                self.oval(mx_ - 4, my_ - 4, 8, 8, fill=blend(ICE, BLACK, 0.25))

        if self.vp_shoot:
            sv = self.vp_shoot
            fade = clamp01(sv["life"] / 0.7)
            self.line(sv["x"], sv["y"], sv["x"] - 44, sv["y"] - 20, fill=blend(WHITE, BLACK, 1.0 - fade), width=2)

        sweep_x = vx + ((self.t * 55) % vw)
        self.line(sweep_x, vy + 2, sweep_x, vy + vh - 2, fill=blend(ICE, BLACK, 0.72))
        self.rect(vx, vy, vw, vh, outline=blend(CYAN, BLACK, 0.35), width=2)
        for cx0, cy0, dx, dy in ((vx, vy, 1, 1), (vx + vw, vy, -1, 1), (vx, vy + vh, 1, -1), (vx + vw, vy + vh, -1, -1)):
            self.line(cx0, cy0, cx0 + dx * 12, cy0, fill=CYAN, width=2)
            self.line(cx0, cy0, cx0, cy0 + dy * 12, fill=CYAN, width=2)
        self.text(vx + vw / 2, vy + vh + 16, "ORBITAL FEED · SAT-VII", self.F_MICRO, GRAY)

        # Reception desk
        self.rect(95, 410, 420, 18, fill=blend(CYAN, BLACK, 0.68))
        self.rect(95, 428, 420, 77, fill="#0c1420", outline=blend(CYAN, BLACK, 0.6))
        self.line(95, 428, 515, 428, fill=blend(CYAN, BLACK, 0.35), width=2)
        for i in range(4):
            self.oval(120 + i * 100, 452, 7, 7, fill=blend(CYAN, BLACK, 0.3 + 0.25 * math.sin(self.t * 3 + i)))
        self.text(305, 492, "RECEPTION DESK", self.F_MICRO, GRAY)

        # CRT terminal with live typing buffer
        jx = math.sin(self.t * 31.0) * 2.0 if self.glitch > 0.25 else 0.0
        self.rect(205, 255, 235, 150, fill="#0a121c", outline=blend(CYAN, BLACK, 0.3), width=2)
        self.rect(217, 267, 211, 108, fill="#02120a", outline=blend(GREEN, BLACK, 0.6))
        total_chars = int(self.t * 34) % 160
        body = (CRT_TEXT * 4)[:total_chars]
        lines = [body[i:i + 30] for i in range(0, len(body), 30)][-3:]
        if int(self.t * 2.5) % 2 == 0 and lines:
            lines[-1] += "█"
        for i, ln in enumerate(lines):
            self.text(224 + jx, 285 + i * 26 + jx * 0.4, ln, self.F_MICRO,
                      blend(GREEN, WHITE, 0.12), anchor="w")
        scan_y = 267 + ((self.t * 42) % 108)
        self.line(217, scan_y, 428, scan_y, fill=blend(GREEN, BLACK, 0.8))
        self.rect(295, 405, 60, 6, fill="#101a24")

        # Pendulum wall clock with ghost trails
        self.rect(675, 175, 140, 180, fill="#0d141f", outline=blend(CYAN, BLACK, 0.4), width=2)
        self.oval(715, 185, 60, 60, fill="#0a0f18", outline=blend(CYAN, BLACK, 0.25), width=2)
        for k in range(12):
            ta = k * math.tau / 12
            self.line(745 + math.cos(ta) * 24, 215 + math.sin(ta) * 24,
                      745 + math.cos(ta) * 28, 215 + math.sin(ta) * 28, fill=GRAY)
        ha = self.t * 0.05 - 1.2
        ma_ = self.t * 0.6 - 2.1
        self.line(745, 215, 745 + math.cos(ha) * 15, 215 + math.sin(ha) * 15, fill=WHITE, width=2)
        self.line(745, 215, 745 + math.cos(ma_) * 24, 215 + math.sin(ma_) * 24, fill=CYAN, width=2)
        pivot = (745, 262)
        for gi in (3, 2, 1):
            ga = math.sin((self.t - gi * 0.07) * 2.2) * 0.5
            gx = pivot[0] + math.sin(ga) * 78
            gy = pivot[1] + math.cos(ga) * 78
            gc = blend(CYAN, BLACK, 0.55 + gi * 0.13)
            self.line(pivot[0], pivot[1], gx, gy, fill=gc)
            self.oval(gx - 5, gy - 5, 10, 10, outline=gc)
        ang = math.sin(self.t * 2.2) * 0.5
        bx = pivot[0] + math.sin(ang) * 78
        by = pivot[1] + math.cos(ang) * 78
        self.neon_line(pivot[0], pivot[1], bx, by, CYAN, 2)
        self.oval(bx - 7, by - 7, 14, 14, fill=GOLD)
        self.glow(bx - 11, by - 11, 22, 22, 6, GOLD, 0.5)
        self.text(745, 368, "CHRONOMETER", self.F_MICRO, GRAY)
        self.rect(700, 380, 90, 24, fill="#020a05", outline=blend(RED, BLACK, 0.55))
        self.text(745, 392, "07:31", self.F_SMALL,
                  blend(RED, WHITE, 0.25 + 0.2 * math.sin(self.t * 2.0)))

        # Desk drawer with sliding front & hidden note
        self.rect(535, 420, 235, 92, fill="#05080d", outline=blend(CYAN, BLACK, 0.45), width=2)
        reveal = int(self.drawer_anim * 70)
        if self.drawer_unlocked and self.drawer_anim > 0.45:
            bob = math.sin(self.t * 3) * 3
            pop = max(0.0, 1.0 - (self.t - self.drawer_note_t) / 0.35)
            inf = pop * 6
            self.glow(608 - inf, 438 - inf + bob, 60 + inf * 2, 34 + inf * 2, 6, GOLD,
                      0.45 + 0.3 * math.sin(self.t * 4))
            self.rect(608, 440 + bob - pop * 3, 60, 34, fill=blend(ORANGE, WHITE, 0.22), outline=ORANGE)
            for k in range(3):
                self.line(614, 448 + bob + k * 8, 662, 448 + bob + k * 8, fill=blend(ORANGE, BLACK, 0.4))
        front_h = max(8, 84 - reveal)
        self.rect(543, 424 + reveal, 219, front_h, fill="#122031",
                  outline=blend(CYAN, BLACK, 0.3), width=2)
        self.rrect(613, 424 + reveal + front_h / 2 - 5, 80, 10, 4, fill=blend(CYAN, BLACK, 0.5))
        self.text(652, 522, "DESK DRAWER", self.F_MICRO, GRAY)

        # Bio-lab bulkhead door
        self.draw_bulkhead_door(910, 200, GREEN, "BIO-LAB", True)

    def draw_bulkhead_door(self, x, y, accent, label, unlocked):
        w, h = 185, 365
        self.rect(x, y, w, h, fill="#0a1119", outline=blend(accent, BLACK, 0.4), width=2)
        self.rect(x + 12, y + 12, w - 24, h - 24, fill=blend(accent, BLACK, 0.84))
        self.rect(x + 12, y + 12, w - 24, 14, fill=blend(YELLOW, BLACK, 0.45))
        for sx0 in range(x + 12, x + w - 24, 24):
            self.line(sx0, y + 26, sx0 + 12, y + 12, fill=BLACK, width=5)
        self.rect(x + 58, y + 48, 68, 96, fill="#050b0e", outline=blend(accent, BLACK, 0.5))
        self.rect(x + 58, y + 48, 68, 96, outline=blend(accent, WHITE, 0.1 * math.sin(self.t * 5) + 0.15))
        self.text(x + w / 2, y + 178, label, self.F_SMALL, blend(accent, WHITE, 0.2))
        status = GREEN if unlocked else RED
        self.oval(x + w / 2 - 5, y + 208, 10, 10, fill=status)
        self.glow(x + w / 2 - 9, y + 204, 18, 18, 6, status, 0.5 + 0.25 * math.sin(self.t * 4))
        self.text(x + w / 2, y + 236, "OPEN" if unlocked else "LOCKED", self.F_MICRO,
                  status)
        self.rect(x + 40, y + 280, w - 80, 6, fill="#141d28")
        if unlocked:
            self.chevrons(x + w / 2, y + 348, accent)
        else:
            self.text(x + w / 2, y + 320, "⛔", self.F_SMALL, RED)

    # --------------------------------------------------------------------------
    # 4.7 ROOM RENDERERS — LABORATORY
    # --------------------------------------------------------------------------

    def draw_laboratory(self):
        self.draw_background_grid(GREEN)

        for lx0, lc in ((330, RED), (590, MAGENTA)):
            sway = math.sin(self.t * 6.0 + lx0 * 0.1) * 4.0
            self.neon_line(lx0, 92, lx0 + sway, 560, lc, 2)
            self.rect(lx0 - 10, 84, 20, 10, fill="#20242c", outline=GRAY)
            self.oval(lx0 - 4, 88, 8, 6, fill=lc)
            for k in range(2):
                p = (self.t * 0.55 + k * 0.5 + lx0 * 0.003) % 1.0
                gy = 92 + p * 468
                gx = lx0 + sway * p
                self.oval(gx - 6, gy - 6, 12, 12, outline=blend(lc, BLACK, 0.35))
                self.oval(gx - 3, gy - 3, 6, 6, fill=blend(lc, WHITE, 0.5))

        hx = 389
        pts_a, pts_b = [], []
        for j in range(27):
            yy = 168 + j * 14
            ph = yy * 0.075 + self.t * 2.3
            pts_a.append((hx + math.sin(ph) * 30, yy))
            pts_b.append((hx + math.sin(ph + math.pi) * 30, yy))
        for j in range(0, 27, 3):
            depth = abs(math.sin(pts_a[j][1] * 0.075 + self.t * 2.3))
            self.line(pts_a[j][0], pts_a[j][1], pts_b[j][0], pts_b[j][1],
                      fill=blend(VIOLET, BLACK, 0.72 - 0.4 * depth), width=2)
        for pts, cc in ((pts_a, CYAN), (pts_b, GREEN)):
            coords = []
            for (px_, py_) in pts:
                coords.extend([px_ + self.ox, py_ + self.oy])
            self.canvas.create_line(*coords, fill=cc, width=2, smooth=True)

        flask_cols = [BLUE, GREEN, RED, PURPLE, YELLOW]
        for i in range(5):
            fx = 88 + i * 62
            col = flask_cols[i]
            self.rect(fx + 14, 322, 16, 20, fill="#071018", outline=blend(CYAN, BLACK, 0.3))
            self.rect(fx, 340, 44, 95, fill="#071018", outline=blend(CYAN, BLACK, 0.3), width=2)
            level = 372 + math.sin(self.t * 2.2 + i * 1.1) * 4
            self.rect(fx + 3, level, 38, 432 - level, fill=blend(col, BLACK, 0.3))
            surf = []
            for px_ in range(fx + 3, fx + 42, 5):
                surf.extend([px_ + self.ox, level + math.sin(px_ * 0.35 + self.t * 5) * 2 + self.oy])
            if len(surf) >= 4:
                self.canvas.create_line(*surf, fill=blend(col, WHITE, 0.35), width=2, smooth=True)
            for b in self.bubbles:
                if b["cx"] == fx + 22:
                    self.oval(b["x"] - 2, b["y"] - 2, 4, 4,
                              fill=blend(b["color"], WHITE, 0.4), outline="")
            self.line(fx + 8, 346, fx + 8, 428, fill=blend(WHITE, BLACK, 0.82))
            self.text(fx + 22, 448, f"R-{i + 1}", self.F_MICRO, GRAY)

        cbx, cby, cbw, cbh = 68, 150, 255, 190
        self.rect(cbx, cby, cbw, cbh, fill="#0a121a", outline=blend(GREEN, BLACK, 0.4), width=2)
        self.rect(cbx, cby, cbw, 18, fill=blend(YELLOW, BLACK, 0.5))
        for sx0 in range(cbx, cbx + cbw, 22):
            self.line(sx0, cby + 17, sx0 + 10, cby + 1, fill=BLACK, width=5)
        self.rect(cbx + 8, cby + 26, cbw - 16, cbh - 34, fill="#04070c")
        self.line(cbx + 8, cby + 92, cbx + cbw - 8, cby + 92, fill="#101a26", width=3)
        self.line(cbx + 8, cby + 138, cbx + cbw - 8, cby + 138, fill="#101a26", width=3)
        for si, shelf_y in ((0, cby + 62), (1, cby + 108), (2, cby + 154)):
            for bi, bcol in enumerate((CYAN, GREEN, PURPLE)):
                bxx = cbx + 26 + bi * 62 + math.sin(self.t * 1.8 + si + bi) * 1.5
                self.rect(bxx, shelf_y, 20, 26, fill=blend(bcol, BLACK, 0.35),
                          outline=blend(bcol, BLACK, 0.1))
                self.glow(bxx - 3, shelf_y - 3, 26, 32, 5, bcol, 0.28 + 0.12 * math.sin(self.t * 2.4 + bi))
        if self.cabinet_unlocked:
            self.glow(158, 196, 52, 34, 8, PURPLE, 0.5 + 0.3 * math.sin(self.t * 4.5))
        door_w = int(112 * (1.0 - ease_out_cubic(self.cabinet_anim)))
        if door_w > 2:
            self.rect(cbx + 6, cby + 26, door_w, cbh - 34, fill="#0d1a24",
                      outline=blend(CYAN, BLACK, 0.45), width=2)
            self.rect(cbx + cbw - 6 - door_w, cby + 26, door_w, cbh - 34, fill="#0d1a24",
                      outline=blend(CYAN, BLACK, 0.45), width=2)
            self.stipple_rect(cbx + 6, cby + 26, door_w * 2, cbh - 34, "#0a2030", "gray50")
            self.line(cbx + 6 + door_w - 8, cby + 26, cbx + 6 + door_w - 8, cby + cbh - 16,
                      fill=blend(CYAN, WHITE, 0.3), width=2)
        self.text(cbx + cbw / 2, cby - 10, "CHEMICAL VAULT", self.F_MICRO, GRAY)

        px0, py0, pw, ph = 455, 150, 215, 265
        self.rect(px0, py0, pw, ph, fill="#0b1018",
                  outline=GREEN if self.color_solved else blend(PURPLE, BLACK, 0.3), width=2)
        self.rect(px0 + 14, py0 + 14, pw - 28, 120, fill="#060810", outline=blend(PURPLE, BLACK, 0.5))
        scan_y = py0 + 14 + ((self.t * 40) % 112)
        self.line(px0 + 14, scan_y, px0 + pw - 14, scan_y, fill=blend(PURPLE, BLACK, 0.55))
        for k in range(3):
            wy = py0 + 34 + k * 32
            amp = 8 + k * 3
            coords = []
            for wx in range(px0 + 20, px0 + pw - 20, 7):
                coords.extend([wx + self.ox, wy + math.sin(wx * 0.11 + self.t * (1.4 + k * 0.5)) * amp + self.oy])
            self.canvas.create_line(*coords, fill=blend(PURPLE, BLACK, 0.35 + k * 0.18), width=1, smooth=True)
        cmap = {"RED": RED, "BLUE": BLUE, "GREEN": GREEN, "YELLOW": YELLOW}
        for i in range(4):
            c = self.color_sequence[i] if i < len(self.color_sequence) else None
            self.rrect(px0 + 30 + i * 42, py0 + 152, 34, 22, 4,
                       fill=cmap.get(c, "#101822"), outline=WHITE if c else GRAY)
        self.text(px0 + pw / 2, py0 + 200, "SYNCED" if self.color_solved else "AWAITING SEQUENCE",
                  self.F_MICRO, GREEN if self.color_solved else GRAY)
        for k in range(4):
            self.oval(px0 + 52 + k * 38, py0 + 226, 12, 8,
                      fill=blend(PURPLE, BLACK, 0.35 + 0.3 * math.sin(self.t * 5 + k)))
        self.text(px0 + pw / 2, py0 + ph + 16, "CHROMATIC SEQUENCER", self.F_MICRO, GRAY)

        vib = math.sin(self.t * 70) * 1.4 * self.centrifuge_rpm
        cx, cy = 782 + vib, 315
        self.rrect(cx - 92, cy - 100, 184, 200, 10, fill="#0c141d",
                   outline=blend(CYAN, BLACK, 0.4), width=2)
        self.oval(cx - 70, cy - 90, 140, 34, fill="#0a1219", outline=blend(CYAN, BLACK, 0.5))
        self.oval(cx - 58, cy - 52, 116, 116, fill="#030a0e", outline=blend(CYAN, BLACK, 0.35), width=2)
        extent = min(250, 60 + self.centrifuge_rpm * 190)
        for k in range(3):
            a0 = (self.t * (80 + 820 * self.centrifuge_rpm) + k * 120) % 360
            self.canvas.create_arc(
                cx - 46 + self.ox, cy - 40 + self.oy, cx + 46 + self.ox, cy + 52 + self.oy,
                start=a0, extent=extent, style="pieslice",
                fill=blend(CYAN, BLACK, 0.74), outline=""
            )
        self.oval(cx - 8, cy - 2, 16, 16, fill=blend(CYAN, WHITE, 0.2))
        for k in range(3):
            on = self.centrifuge_solved or int(self.t * 3) % 3 == k
            self.oval(cx - 30 + k * 24, cy + 72, 10, 6, fill=GREEN if on else "#233042")
        self.text(cx, cy + 92, "3,000 RPM" if self.centrifuge_solved else "CALIBRATING…",
                  self.F_MICRO, GREEN if self.centrifuge_solved else ORANGE)
        self.text(cx, cy + 114, "BIO-CENTRIFUGE", self.F_MICRO, GRAY)

        self.draw_bulkhead_door(910, 200, CYAN, "SECURITY", self.security_unlocked)

    # --------------------------------------------------------------------------
    # 4.7 ROOM RENDERERS — SECURITY OPERATIONS
    # --------------------------------------------------------------------------

    def draw_security(self):
        self.draw_background_grid(RED)

        for c in self.rain:
            head = c["chars"][0]
            tail = "\n".join(c["chars"][1:c["n"]])
            self.canvas.create_text(
                c["x"] + self.ox, c["y"] + 14 + self.oy, text=tail,
                font=self.F_MICRO, fill=blend(LIME, BLACK, 0.55), anchor="nw"
            )
            self.canvas.create_text(
                c["x"] + self.ox, c["y"] + self.oy, text=head,
                font=self.F_MICRO, fill=LIME, anchor="nw"
            )

        ret_x = 600 + math.sin(self.t * 0.4) * 380
        self.oval(ret_x - 14, 114, 28, 28, outline=blend(RED, WHITE, 0.2), width=2)
        self.line(ret_x - 20, 128, ret_x - 8, 128, fill=RED, width=2)
        self.line(ret_x + 8, 128, ret_x + 20, 128, fill=RED, width=2)
        self.oval(ret_x - 2, 126, 4, 4, fill=RED)

        for idx in range(6):
            col_i, row_i = idx % 3, idx // 3
            mx0, my0 = 78 + col_i * 242, 140 + row_i * 175
            mw, mh = 222, 155
            border = blend(YELLOW, WHITE, 0.25 + 0.25 * math.sin(self.t * 5)) if idx in (1, 2) \
                else blend(GRAY, BLACK, 0.4)
            self.rect(mx0, my0, mw, mh, fill="#060b12", outline=border,
                      width=2 if idx in (1, 2) else 1)
            self.rect(mx0 + 6, my0 + 18, mw - 12, mh - 24, fill="#030608")
            self.text(mx0 + mw / 2, my0 + 10, f"CAM 0{idx + 1}", self.F_MICRO, GRAY)
            mcx, mcy = mx0 + mw / 2, my0 + 18 + (mh - 24) / 2
            for sl in range(3):
                self.line(mx0 + 8, my0 + 34 + sl * 42, mx0 + mw - 8, my0 + 34 + sl * 42,
                          fill="#0a1119")

            if idx == 0:
                for amp, spd, cc in ((24, 3.1, CYAN), (13, 4.7, MAGENTA)):
                    coords = []
                    for wx in range(mx0 + 12, mx0 + mw - 10, 7):
                        coords.extend(
                            [wx + self.ox, mcy + math.sin(wx * 0.05 * spd * 0.2 + self.t * spd) * amp + self.oy]
                        )
                    self.canvas.create_line(*coords, fill=cc, width=2, smooth=True)
            elif idx == 1:
                rr = 58
                self.oval(mcx - rr, mcy - rr, rr * 2, rr * 2, outline=blend(GREEN, BLACK, 0.5))
                self.oval(mcx - rr * 0.55, mcy - rr * 0.55, rr * 1.1, rr * 1.1,
                          outline=blend(GREEN, BLACK, 0.65))
                self.line(mcx, mcy - rr, mcx, mcy + rr, fill=blend(GREEN, BLACK, 0.7))
                self.line(mcx - rr, mcy, mcx + rr, mcy, fill=blend(GREEN, BLACK, 0.7))
                sweep_deg = (self.t * 120) % 360
                self.canvas.create_arc(
                    mcx - rr + self.ox, mcy - rr + self.oy, mcx + rr + self.ox, mcy + rr + self.oy,
                    start=sweep_deg - 70, extent=70, style="pieslice",
                    fill=blend(GREEN, BLACK, 0.72), outline=""
                )
                la = math.radians(sweep_deg)
                self.line(mcx, mcy, mcx + math.cos(la) * rr, mcy + math.sin(la) * rr,
                          fill=blend(GREEN, WHITE, 0.3), width=2)
                for b in self.blips:
                    bxx = mcx + math.cos(b["a"]) * b["r"] * 1.6
                    byy = mcy + math.sin(b["a"]) * b["r"] * 1.6
                    self.oval(bxx - 3, byy - 3, 6, 6, fill=blend(GREEN, BLACK, 1.0 - b["life"] * 0.8))
                self.text(mcx, mcy - 44, "CAM 07 · PING LOG", self.F_MICRO, LIME)
                self.text(mcx, mcy + 52, "PIN: ··64", self.F_SMALL,
                          blend(YELLOW, WHITE, 0.2 + 0.15 * math.sin(self.t * 4)))
            elif idx == 2:
                self.text(mcx, mcy - 34, "CAM 03 · ANOMALY", self.F_MICRO, LIME)
                self.text(mcx, mcy + 6, "PIN: 82··", self.F_SMALL, YELLOW)
                if random.random() < 0.12:
                    self.text(mcx + random.uniform(-3, 3), mcy + 6, "PIN: 82··",
                              self.F_SMALL, blend(RED, WHITE, 0.3))
                self.text(mcx, mcy + 40, "OVERRIDE LOG — 02:41:07", self.F_MICRO, GRAY)
            else:
                pal = (BLUE, PURPLE, RED, ORANGE, YELLOW, WHITE)
                cc = pal[int(self.t * 0.8 + idx) % 6]
                self.stipple_rect(mx0 + 6, my0 + 18, mw - 12, mh - 24,
                                  blend(cc, BLACK, 0.85), "gray12")
                sh = math.sin(self.t * 3 + idx) * 3
                self.oval(mcx - 11 + sh, mcy - 34, 22, 22, fill=blend(cc, BLACK, 0.25))
                self.oval(mcx - 20 + sh, mcy - 8, 40, 52, fill=blend(cc, BLACK, 0.35),
                          outline=blend(cc, BLACK, 0.15))
                self.text(mcx, my0 + mh - 16, "THERMAL · SIGNATURE", self.F_MICRO,
                          blend(cc, BLACK, 0.3))

        self.rect(825, 420, 195, 145, fill="#10181f", outline=blend(GRAY, BLACK, 0.35), width=2)
        self.rect(845, 436, 110, 34, fill="#0a0f16", outline=blend(GRAY, BLACK, 0.55))
        self.text(900, 453, "SAFE-01", self.F_MICRO, GRAY)
        dx0, dy0 = 922, 515
        self.oval(dx0 - 26, dy0 - 26, 52, 52, fill="#0a0f16", outline=GRAY, width=2)
        for k in range(8):
            ta = k * math.tau / 8
            self.line(dx0 + math.cos(ta) * 21, dy0 + math.sin(ta) * 21,
                      dx0 + math.cos(ta) * 25, dy0 + math.sin(ta) * 25, fill=GRAY)
        da = self.t * 1.2
        self.line(dx0, dy0, dx0 + math.cos(da) * 22, dy0 + math.sin(da) * 22,
                  fill=blend(RED, WHITE, 0.3), width=3)
        self.oval(dx0 - 4, dy0 - 4, 8, 8, fill=blend(RED, WHITE, 0.4))
        opened = self.security_unlocked
        self.oval(995, 440, 10, 10, fill=GREEN if opened else RED)
        self.text(900, 576, "MASTER SAFE", self.F_MICRO, GRAY)

        self.draw_bulkhead_door(1035, 200, RED, "CORE", self.security_unlocked)
        if self.security_unlocked:
            self.chevrons(1100, 548, GREEN)

    # --------------------------------------------------------------------------
    # 4.7 ROOM RENDERERS — CONTROL CORE
    # --------------------------------------------------------------------------

    def draw_control(self):
        self.draw_background_grid(ORANGE)
        rcx, rcy = 600, 275

        for rr, dr, spd, cc in ((105, 1.0, 0.9, PURPLE), (80, -1.0, 1.4, CYAN), (55, 0.7, 2.1, ORANGE)):
            self.oval(rcx - rr, rcy - rr, rr * 2, rr * 2, outline=blend(cc, BLACK, 0.55), width=2)
            for k in range(8):
                a = self.t * spd * dr + k * math.tau / 8
                self.line(rcx + math.cos(a) * (rr - 7), rcy + math.sin(a) * (rr - 7),
                          rcx + math.cos(a) * (rr + 7), rcy + math.sin(a) * (rr + 7),
                          fill=cc, width=2)

        ba = self.t * 3.0
        for k in range(6):
            a = ba + k * math.tau / 6
            self.poly(
                [
                    rcx + math.cos(a) * 24, rcy + math.sin(a) * 24,
                    rcx + math.cos(a - 0.3) * 50, rcy + math.sin(a - 0.3) * 50,
                    rcx + math.cos(a + 0.3) * 50, rcy + math.sin(a + 0.3) * 50,
                ],
                fill=blend(ORANGE, BLACK, 0.4), outline=blend(ORANGE, BLACK, 0.2)
            )

        pulse = 0.5 + 0.5 * math.sin(self.t * 5)
        core_r = 20 + 5 * pulse
        for k in (3, 2, 1):
            self.oval(rcx - core_r - k * 7, rcy - core_r - k * 7,
                      (core_r + k * 7) * 2, (core_r + k * 7) * 2,
                      outline=blend(ORANGE, BLACK, 0.5 + 0.12 * k))
        self.oval(rcx - core_r, rcy - core_r, core_r * 2, core_r * 2,
                  fill=blend(ORANGE, YELLOW, 0.35 + 0.25 * pulse))
        self.oval(rcx - core_r * 0.5, rcy - core_r * 0.5, core_r, core_r, fill=WHITE)

        for k in range(5):
            mr = 125 if k % 2 == 0 else 112
            a = self.t * (0.8 if k % 2 else -1.1) + k * 1.257
            self.oval(rcx + math.cos(a) * mr - 3, rcy + math.sin(a) * mr * 0.92 - 3, 6, 6,
                      fill=ICE if k % 2 else CYAN)

        for b in self.bolts:
            alpha = clamp01(b["life"] / b["max"])
            self.draw_bolt(b["pts"], blend(b["color"], BLACK, 0.75 - 0.6 * alpha), 2)

        if self.state == "playing" and self.remaining_time() <= 60:
            self.text(rcx, rcy + 142, f"MELTDOWN T-{self.remaining_time():02d}",
                      self.dyn_font(20 + 4 * math.sin(self.t * 7)), RED)

        # Reactor holo-table — valve stabilizer (watch the flash order)
        sx0, sy0, sw0, sh0 = 80, 458, 280, 104
        self.poly([sx0, sy0 + 18, sx0 + sw0, sy0, sx0 + sw0, sy0 + sh0 - 18, sx0, sy0 + sh0],
                  fill="#0a1520", outline=blend(CYAN, BLACK, 0.35), width=2)
        centers = [(122, 522), (177, 522), (232, 522)]
        step_i = int(self.t) % len(VALVE_PATTERN)
        flashing = (self.t % 1.0) < 0.35 and not self.stabilized
        for vi, (vx0, vy0) in enumerate(centers):
            vc = VALVE_COLS[vi]
            flash = self.stabilized or (flashing and VALVE_PATTERN[step_i] == vi)
            r = 15 + (3 if flash else 0) + 1.5 * math.sin(self.t * 3 + vi * 2)
            if flash:
                self.glow(vx0 - r - 6, vy0 - r - 6, r * 2 + 12, r * 2 + 12, 8, vc, 0.85)
            self.poly([vx0, vy0 - r, vx0 + r, vy0, vx0, vy0 + r, vx0 - r, vy0],
                      fill=blend(vc, BLACK, 0.15 if flash else 0.72),
                      outline=blend(vc, WHITE, 0.4 if flash else 0.1), width=2)
            self.text(vx0, vy0 + 26, VALVE_NAMES[vi], self.F_MICRO,
                      vc if flash else GRAY)
        for pi in range(len(VALVE_PATTERN)):
            done = pi < self.valve_progress
            self.oval(300 + pi * 12, 476, 8, 8,
                      fill=GOLD if done else "", outline=GOLD if done else blend(GRAY, BLACK, 0.3))
        if self.stabilized:
            self.text(sx0 + sw0 / 2, sy0 + sh0 + 14, "CORE STABILIZED", self.F_MICRO, GREEN)
        else:
            self.text(sx0 + sw0 / 2, sy0 + sh0 + 14, "VALVES — REPEAT THE FLASH ORDER", self.F_MICRO, GRAY)

        # Escape keypad pedestal
        kx0, ky0, kw0, kh0 = 390, 445, 420, 125
        self.poly([kx0, ky0 + 22, kx0 + kw0, ky0, kx0 + kw0, ky0 + kh0, kx0, ky0 + kh0],
                  fill="#0c141d", outline=blend(RED, BLACK, 0.3), width=2)
        self.rect(kx0 + 70, ky0 + 26, 280, 30, fill="#100508", outline=blend(RED, BLACK, 0.45))
        blink = blend(RED, WHITE, 0.3 + 0.3 * math.sin(self.t * 4))
        self.text(kx0 + 210, ky0 + 41, "ENTER FINAL OVERRIDE", self.F_MICRO, blink)
        for r in range(3):
            for c in range(4):
                self.rect(kx0 + 96 + c * 60, ky0 + 68 + r * 16, 42, 10,
                          fill="#111b26", outline="#1d2a3a")
        self.chevrons(600, 556, RED)

    # --------------------------------------------------------------------------
    # 4.8 HOTSPOTS & HOVER RETICLE
    # --------------------------------------------------------------------------

    def hotspots(self):
        return {
            "reception": [
                ((205, 255, 235, 150), "TERMINAL [LAB-731]", self.click_computer),
                ((535, 420, 235, 92), "DESK DRAWER", self.click_drawer),
                ((675, 175, 140, 180), "PENDULUM CLOCK", self.click_clock),
                ((910, 200, 185, 365), "BIO-LAB BULKHEAD", self.click_lab_door),
            ],
            "laboratory": [
                ((68, 150, 255, 190), "CHEMICAL CABINET", self.click_cabinet),
                ((455, 150, 215, 265), "CHROMATIC SEQUENCER", self.click_panel),
                ((700, 210, 165, 205), "BIO-CENTRIFUGE", self.click_centrifuge),
                ((80, 350, 330, 75), "REAGENT FLASKS", self.click_chemicals),
                ((910, 200, 185, 365), "SECURITY BULKHEAD", self.click_sec_door),
            ],
            "security": [
                ((320, 140, 222, 155), "CAM 07 OVERLAY FEED", self.click_cam07),
                ((78, 140, 710, 330), "SURVEILLANCE MATRIX", self.click_cctv),
                ((825, 420, 195, 145), "MASTER SAFE", self.click_sec_cabinet),
                ((1035, 200, 130, 365), "CONTROL CORE DOOR", self.click_control_door),
            ],
            "control": [
                ((105, 505, 34, 34), "VALVE-A", lambda: self.click_valve(0)),
                ((160, 505, 34, 34), "VALVE-B", lambda: self.click_valve(1)),
                ((215, 505, 34, 34), "VALVE-C", lambda: self.click_valve(2)),
                ((80, 458, 280, 104), "REACTOR HOLO-TABLE", self.click_schematic),
                ((210, 125, 780, 290), "REACTOR TELEMETRY", self.click_main_screen),
                ((390, 445, 420, 125), "ESCAPE KEYPAD", self.click_final_keypad),
            ],
        }.get(self.room, [])

    def draw_hotspots_and_hover(self):
        if self.popup or self.inventory_open:
            return
        hovered_target = None
        for box, label, action in self.hotspots():
            if self.point_in(self.mx, self.my, box):
                hovered_target = (box, label)
                continue
            bx, by, bw, bh = box
            cx, cy = bx + bw / 2, by + 12
            p = 0.4 + 0.35 * math.sin(self.t * 4.5 + bx * 0.02)
            self.oval(cx - 5, cy - 5, 10, 10, fill=CYAN)
            self.glow(cx - 8, cy - 8, 16, 16, 6, CYAN, p * 0.45)

        want_cursor = "hand2" if hovered_target else "arrow"
        if want_cursor != getattr(self, "_cursor", None):
            self._cursor = want_cursor
            self.canvas.config(cursor=want_cursor)

        if not hovered_target:
            return
        box, label = hovered_target
        bx, by, bw, bh = box
        self.glow(*box, 10, CYAN, 0.75 + 0.25 * math.sin(self.t * 6))
        wob = math.sin(self.t * 3) * 4
        for i, (cx0, cy0, dx, dy) in enumerate(
            ((bx, by, 1, 1), (bx + bw, by, -1, 1), (bx, by + bh, 1, -1), (bx + bw, by + bh, -1, -1))
        ):
            L = 16 + (wob if i % 2 == 0 else -wob)
            self.line(cx0, cy0, cx0 + dx * L, cy0, fill=CYAN, width=2)
            self.line(cx0, cy0, cx0, cy0 + dy * L, fill=CYAN, width=2)
        lw = len(label) * 9 + 28
        lx = min(WIDTH - lw - 10, max(10, self.mx + 16))
        ly = max(90, self.my - 36)
        self.rrect(lx, ly, lw, 26, 6, fill="#0b1520", outline=CYAN, width=1)
        self.text(lx + lw // 2, ly + 13, label, self.F_MICRO, CYAN)

    # --------------------------------------------------------------------------
    # 4.9 ECHO-9 HOLOGRAM & ACHIEVEMENT TOASTS
    # --------------------------------------------------------------------------

    def draw_echo(self):
        ex, ey = 1120, 578
        bob = math.sin(self.t * 2.1) * 6
        ccy = ey + bob * 0.3

        self.poly([ex - 34, 662, ex + 34, 662, ex + 22, ey + 44, ex - 22, ey + 44],
                  fill="#0e1c26", outline=blend(CYAN, BLACK, 0.45))
        for k in range(4):
            yy = ey + 34 - k * 12
            self.line(ex - 12 + k, yy, ex + 12 - k, yy,
                      fill=blend(CYAN, BLACK, 0.55 + k * 0.1))

        self.glow(ex - 40, ccy - 40, 80, 80, 20, CYAN, 0.5 + 0.2 * math.sin(self.t * 2.6))
        self.oval(ex - 34, ccy - 34, 68, 68, outline=blend(CYAN, BLACK, 0.25), width=2)
        self.oval(ex - 26, ccy - 26, 52, 52, fill=blend(CYAN, BLACK, 0.55))
        self.oval(ex - 10, ccy - 10, 20, 20, fill=blend(CYAN, WHITE, 0.55))
        a0 = (self.t * 90) % 360
        for off, cc in ((0, CYAN), (180, blend(CYAN, BLACK, 0.5))):
            self.canvas.create_arc(
                ex - 46 + self.ox, ccy - 46 + self.oy, ex + 46 + self.ox, ccy + 46 + self.oy,
                start=a0 + off, extent=120, style="arc", outline=cc, width=2
            )
        for k in range(3):
            oa = self.t * 2.0 + k * 2.094
            self.oval(ex + math.cos(oa) * 30 - 3, ccy + math.sin(oa) * 30 - 3, 6, 6, fill=ICE)

        if self.echo_msg:
            bx0, by0, bw0, bh0 = ex - 326, ey - 96 + bob * 0.4, 300, 74
            self.rrect(bx0, by0, bw0, bh0, 10, fill="#0b1a24", outline=CYAN, width=2)
            self.poly([bx0 + bw0 - 26, by0 + bh0 - 1, bx0 + bw0 - 4, by0 + bh0 - 1,
                       bx0 + bw0 - 12, by0 + bh0 + 11], fill="#0b1a24", outline=CYAN)
            shown = self.echo_msg[:max(0, int((self.t - self.echo_msg_t) * 45.0))]
            lines, cur = [], ""
            for w in shown.split(" "):
                if cur and len(cur) + len(w) + 1 > 36:
                    lines.append(cur)
                    cur = w
                else:
                    cur = (cur + " " + w).strip()
            if cur:
                lines.append(cur)
            for i, ln in enumerate(lines[-3:]):
                self.text(bx0 + 14, by0 + 18 + i * 19, ln, self.F_TINY, ICE, anchor="w")
        self.text(ex, ey + 58, "ECHO-9", self.F_MICRO, CYAN)

    def draw_toasts(self):
        ty = 96
        for to in self.toasts:
            age = self.t - to["t0"]
            slide = ease_out_back(clamp01(age * 3.2))
            fade = clamp01((3.6 - age) / 0.8)
            x1 = WIDTH - 16 + (1.0 - slide) * 340
            x0 = x1 - 300
            col = blend(to["color"], BLACK, 1.0 - fade)
            self.rrect(x0, ty, 300, 30, 6, fill=blend(to["color"], BLACK, 0.82), outline=col, width=2)
            self.oval(x0 + 10, ty + 10, 10, 10, fill=col)
            self.text(x0 + 158, ty + 15, to["text"][:44], self.F_MICRO,
                      WHITE if fade > 0.5 else blend(WHITE, BLACK, 0.5))
            ty += 38

    # --------------------------------------------------------------------------
    # 4.10 POPUP WINDOWS
    # --------------------------------------------------------------------------

    KEYPAD_LAYOUT = {
        "1": (445, 255), "2": (555, 255), "3": (665, 255),
        "4": (445, 330), "5": (555, 330), "6": (665, 330),
        "7": (445, 405), "8": (555, 405), "9": (665, 405),
        "0": (555, 480),
    }

    def open_popup(self, name):
        self.popup = name
        self.popup_t = self.t
        self.inventory_open = False
        self.keypad_input = ""
        if name == "colors":
            self.color_sequence = []
            self.color_times = [0.0, 0.0, 0.0, 0.0]
        if name == "drawerlock":
            self.drawer_combo_input = ""
        beep(520, 40)

    def close_popup(self):
        self.popup = None
        beep(300, 40)

    def draw_popup_frame(self, box, color, title):
        self.stipple_rect(0, 82, WIDTH, 580, "#050a12", "gray50")
        age = min(1.0, (self.t - self.popup_t) * 5.0)
        s = ease_out_back(age)
        x, y, w, h = box
        cx, cy = x + w / 2, y + h / 2
        sw, sh = w * s, h * s
        sx, sy = cx - sw / 2, cy - sh / 2

        self.glow(sx, sy, sw, sh, 14, color, 0.65)
        border = RED if self.error_flash > 0 else (GREEN if self.success_flash > 0 else color)
        shimmer = blend(border, WHITE, 0.15 + 0.15 * math.sin(self.t * 3))
        self.rrect(sx, sy, sw, sh, 14, fill="#0d1620", outline=shimmer, width=3)
        self.text(cx, sy + 42, title, self.F_BIG, color)
        uw = (sw - 120) * clamp01((self.t - self.popup_t) * 2.2)
        self.line(cx - uw / 2, sy + 66, cx + uw / 2, sy + 66, fill=blend(color, BLACK, 0.4), width=2)
        L = 18
        for cx0, cy0, dx, dy in (
            (sx, sy, 1, 1), (sx + sw, sy, -1, 1), (sx, sy + sh, 1, -1), (sx + sw, sy + sh, -1, -1)
        ):
            self.line(cx0, cy0, cx0 + dx * L, cy0, fill=color, width=3)
            self.line(cx0, cy0, cx0, cy0 + dy * L, fill=color, width=3)

    def draw_button(self, box, label, color):
        x, y, w, h = box
        hov = self.point_in(self.mx, self.my, box)
        fill = blend(color, WHITE, 0.22) if hov else color
        if hov:
            self.glow(x, y, w, h, 8, color, 0.7)
        self.rrect(x, y, w, h, 8, fill=fill, outline=WHITE, width=1)
        self.text(x + w // 2, y + h // 2, label, self.F_SMALL, WHITE)

    def draw_centrifuge_popup(self):
        self.draw_popup_frame((250, 110, 700, 490), CYAN, "CENTRIFUGE HARMONIC ROUTING")
        self.text(600, 190, "Connect each left power bus to its matching color terminal on the right.",
                  self.F_TINY, GRAY)
        if self.wire_fails:
            self.text(600, 585, f"PHASE FAULTS: {self.wire_fails}", self.F_MICRO, RED)
        for i in range(3):
            ly = 245 + i * 75
            lbox = (300, ly, 210, 48)
            rbox = (690, ly, 210, 48)
            col = self.wire_colors[i]
            sel = self.wire_left_sel == i
            if sel:
                self.glow(*lbox, 8, col, 0.6 + 0.3 * math.sin(self.t * 6))
            self.rrect(*lbox, 8, fill=blend(col, BLACK, 0.45), outline=WHITE if sel else col,
                       width=3 if sel else 2)
            self.text(405, ly + 24, self.wire_labels[i], self.F_MICRO, WHITE)
            connected = self.wire_pairs.get(i) == i
            self.rrect(*rbox, 8, fill=blend(col, BLACK, 0.35 if connected else 0.65),
                       outline=col, width=2)
            self.text(795, ly + 24, "LOCKED" if connected else "CONNECT TERMINAL",
                      self.F_MICRO, GREEN if connected else WHITE)
            if connected:
                self.neon_line(510, ly + 24, 690, ly + 24, col, 3)
                for k in range(2):
                    p = (self.t * 0.9 + i * 0.37 + k * 0.5) % 1.0
                    px = 510 + p * 180
                    self.oval(px - 3, ly + 21, 6, 6, fill=blend(col, WHITE, 0.5))
        rpm_ok = self.rpm_value == 3000
        self.text(600, 462, "ROTOR RPM — MATCH THE STABILIZED HARMONIC, THEN ENGAGE", self.F_MICRO, GRAY)
        self.rrect(490, 468, 220, 44, 8, fill="#02120a",
                   outline=GREEN if rpm_ok else CYAN, width=2)
        self.text(600, 490, f"{self.rpm_value:,}", self.F_BIG,
                  GREEN if rpm_ok else blend(CYAN, WHITE, 0.15))
        self.draw_button((380, 468, 100, 44), "-100", ORANGE)
        self.draw_button((720, 468, 100, 44), "+100", ORANGE)
        ready = len(self.wire_pairs) == 3 and rpm_ok
        self.draw_button((720, 520, 130, 44), "ENGAGE", GREEN if ready else blend(GREEN, BLACK, 0.55))
        if self.centrifuge_solved:
            self.text(525, 542, "ROTOR STABILIZED", self.F_MICRO, GREEN, anchor="w")
        self.draw_button((525, 520, 150, 44), "CLOSE", RED)

    def draw_computer_popup(self):
        self.draw_popup_frame((300, 150, 600, 420), CYAN, "RECEPTION TERMINAL")
        self.text(600, 235, "ENTER STATION IDENTIFIER TAG", self.F_SMALL, GRAY)
        self.text(600, 270, "Clue: Check the brass ID plate mounted below the monitor.", self.F_TINY, WHITE)
        box = (410, 310, 380, 56)
        self.rrect(*box, 8, fill="#041017", outline=GREEN, width=2)
        caret = "_" if int(self.t * 2.5) % 2 == 0 else " "
        self.text(600, 338, self.computer_input + caret, self.F_BIG, GREEN)
        sy_ = 310 + ((self.t * 46) % 56)
        self.line(412, sy_, 788, sy_, fill=blend(GREEN, BLACK, 0.78))
        if self.computer_unlocked:
            self.text(600, 395, "ACCESS GRANTED — BULKHEAD RELEASED", self.F_MICRO, GREEN)
        self.draw_button((430, 415, 150, 50), "UNLOCK", GREEN)
        self.draw_button((620, 415, 150, 50), "CLOSE", RED)

    def draw_color_popup(self):
        self.draw_popup_frame((260, 110, 680, 490), PURPLE, "CHROMATIC SEQUENCER")
        self.text(600, 190, "ENTER THE BANDS IN THE ORDER THE ARROWS SHOW.", self.F_SMALL, WHITE)
        seq = [("R", RED), ("B", BLUE), ("G", GREEN), ("Y", YELLOW)]
        for i, (ch0, cc) in enumerate(seq):
            bx = 520 + i * 62
            self.rrect(bx, 204, 40, 26, 5, fill=blend(cc, BLACK, 0.35), outline=cc, width=2)
            self.text(bx + 20, 217, ch0, self.F_MICRO, WHITE)
            if i < 3:
                acol = blend(GOLD, WHITE, 0.25 + 0.2 * math.sin(self.t * 4 + i * 1.3))
                axr = bx + 58
                self.line(axr, 217, axr - 14, 217, fill=acol, width=2)
                self.line(axr - 14, 217, axr - 8, 212, fill=acol, width=2)
                self.line(axr - 14, 217, axr - 8, 222, fill=acol, width=2)
        btns = [
            ((335, 240, 220, 75), "RED", RED),
            ((645, 240, 220, 75), "BLUE", BLUE),
            ((335, 345, 220, 75), "GREEN", GREEN),
            ((645, 345, 220, 75), "YELLOW", YELLOW),
        ]
        for bi, (box0, lbl, col) in enumerate(btns):
            pop = 0.0
            if bi < len(self.color_times) and self.color_times[bi] > 0:
                age = self.t - self.color_times[bi]
                if age < 0.25:
                    pop = 1.0 - age / 0.25
            inf = pop * 5
            box = (box0[0] - inf, box0[1] - inf, box0[2] + inf * 2, box0[3] + inf * 2)
            if pop > 0:
                self.glow(*box, 8, col, pop * 0.8)
            self.draw_button(box, lbl, col)
        cmap = {"RED": RED, "BLUE": BLUE, "GREEN": GREEN, "YELLOW": YELLOW}
        for i in range(4):
            c = self.color_sequence[i] if i < len(self.color_sequence) else None
            self.rrect(475 + i * 65, 455, 50, 26, 6, fill=cmap.get(c, "#101822"),
                       outline=WHITE if c else GRAY)
        if self.color_solved:
            self.text(600, 425, "SEQUENCE ACCEPTED — CARD DATA DECRYPTED", self.F_MICRO, GREEN)
        self.draw_button((525, 520, 150, 44), "CLOSE", RED)

    def draw_keypad_popup(self, is_final=False):
        col = RED if is_final else GREEN
        title = "REACTOR ESCAPE KEYPAD" if is_final else "SECURITY SAFE KEYPAD"
        self.draw_popup_frame((330, 95, 540, 530), col, title)
        self.rrect(440, 165, 320, 62, 8, fill="#05110c", outline=col, width=2)
        shown = self.keypad_input + ("_" if len(self.keypad_input) < 4 and int(self.t * 2.5) % 2 == 0 else "")
        self.text(600, 196, shown, self.F_BIG, col)
        kp_hot = None
        if self.key_press and self.t - self.key_press["t"] < 0.15:
            kp_hot = self.key_press["key"]
        for d, (kx, ky) in self.KEYPAD_LAYOUT.items():
            base = DARK_RED if is_final else BLUE
            if d == kp_hot:
                base = WHITE
            self.draw_button((kx, ky, 85, 56), d, base)
        self.draw_button((445, 480, 85, 56), "CLR", ORANGE)
        self.draw_button((665, 480, 85, 56), "OK", GREEN)
        self.draw_button((535, 555, 130, 38), "CLOSE", RED)

    def draw_drawerlock_popup(self):
        col = GOLD
        self.draw_popup_frame((330, 95, 540, 530), col, "DESK DRAWER COMBO LOCK")
        self.rrect(440, 165, 320, 62, 8, fill="#131005", outline=col, width=2)
        shown = self.drawer_combo_input + ("_" if len(self.drawer_combo_input) < 3 and int(self.t * 2.5) % 2 == 0 else "")
        self.text(600, 196, shown, self.F_BIG, col)
        self.text(600, 148, "3-DIGIT MECHANICAL COMBINATION", self.F_MICRO, GRAY)
        kp_hot = None
        if self.key_press and self.t - self.key_press["t"] < 0.15:
            kp_hot = self.key_press["key"]
        for d, (kx, ky) in self.KEYPAD_LAYOUT.items():
            base = blend(GOLD, BLACK, 0.7)
            if d == kp_hot:
                base = WHITE
            self.draw_button((kx, ky, 85, 56), d, base)
        self.draw_button((445, 480, 85, 56), "CLR", ORANGE)
        self.draw_button((665, 480, 85, 56), "OK", GREEN)
        self.draw_button((535, 555, 130, 38), "CLOSE", RED)
        hint = "THE CLOCK FROZE AT 07:31" if self.hints_used > 0 else "SOMETHING IN THIS ROOM KNOWS THE TIME."
        self.text(600, 535, hint, self.F_MICRO, blend(GRAY, WHITE, 0.2 + 0.15 * math.sin(self.t * 3)))

    def draw_inventory_popup(self):
        self.draw_popup_frame((200, 100, 800, 520), CYAN, "3D ARTIFACT INSPECTOR")
        self.draw_button((850, 125, 110, 38), "CLOSE", RED)
        if not self.inventory:
            self.text(600, 340, "INVENTORY EMPTY", self.F, GRAY)
            return
        ly = 185
        for item in self.inventory:
            sel = item == self.selected_item
            box = (235, ly, 230, 44)
            self.rrect(*box, 8, fill="#1d3244" if sel else "#111c26",
                       outline=CYAN if sel else GRAY, width=2 if sel else 1)
            self.text(350, ly + 22, item, self.F_SMALL, WHITE if sel else GRAY)
            ly += 54
        if self.selected_item not in self.inventory:
            return
        info = ITEM_DETAILS[self.selected_item]
        ccx, ccy = 720, 275
        ay = self.t * 0.8
        ax = 0.42 + math.sin(self.t * 0.6) * 0.1
        proj = [project3(vx, vy, vz, ay, ax, 52, ccx, ccy) for (vx, vy, vz) in CUBE_V]
        base_col = info.get("color", CYAN)
        for a, b in CUBE_E:
            self.neon_line(proj[a][0], proj[a][1], proj[b][0], proj[b][1],
                           blend(base_col, BLACK, 0.25), 2)
        for px, py in proj:
            self.oval(px - 3, py - 3, 6, 6, fill=blend(base_col, WHITE, 0.3))
        self.oval(ccx - 42, ccy + 62, 84, 16, outline=blend(base_col, BLACK, 0.5))
        for k, (orr, spd) in enumerate(((76, 0.9), (30, 2.2))):
            oa = self.t * spd + k * 2.4
            self.oval(ccx + math.cos(oa) * orr - 3, ccy + math.sin(oa) * orr * 0.42 - 3, 6, 6, fill=GOLD)
        self.text(ccx, 430, info["desc"], self.F_TINY, WHITE)
        self.text(ccx, 470, info["clue"], self.F_SMALL, YELLOW)


    # --------------------------------------------------------------------------
    # 5.1 INPUT: MOTION & INTERACTION HANDLERS
    # --------------------------------------------------------------------------

    def set_mouse(self, x, y):
        self.mx = x
        self.my = y

    def on_motion(self, e):
        self.set_mouse(e.x, e.y)

    def click_computer(self):
        if self.computer_unlocked:
            self.show_message("TERMINAL ALREADY UNLOCKED.", GRAY)
            return
        self.computer_input = ""
        self.open_popup("computer")

    def click_drawer(self):
        if not self.drawer_combo_unlocked:
            self.open_popup("drawerlock")
            return
        if not self.drawer_note_taken:
            self.drawer_note_taken = True
            self.drawer_note_t = self.t
            self.add_item("Clock Note", 650, 460)
            self.puzzles_solved += 1
            self.award_points(80, 650, 460, "+80")
            self.right("A NOTE WAS HIDDEN UNDER THE TRAY!", 650, 460)
        else:
            self.show_message("JUST AN EMPTY TRAY NOW.", GRAY)

    def click_clock(self):
        self.achieve("timekeeper", "TIMEKEEPER — studied the pendulum")
        self.echo_say("THE PENDULUM SHADOW RESTS ON THE 3. NOTE READS 86?5.", prio=True)
        self.show_message("THE CLOCK'S SHADOW FALLS ON THE III.", YELLOW, 3.0)

    def click_lab_door(self):
        if self.transition > 0:
            return
        if not self.computer_unlocked:
            self.wrong("BIO-LAB SEALED — TERMINAL AUTH REQUIRED.")
            return
        self.start_transition("laboratory")

    def click_cabinet(self):
        if self.cabinet_unlocked:
            self.show_message("CABINET ALREADY OPEN.", GRAY)
            return
        if not self.has_item("Drawer Key"):
            self.wrong("ELECTRONIC LOCK — NEEDS A SMALL KEY.")
            return
        self.cabinet_unlocked = True
        self.puzzles_solved += 1
        self.award_points(90, 195, 245, "+90")
        self.add_item("Color Card", 195, 245)
        self.right("THE CABINET SLIDES OPEN — A COLOR CARD INSIDE!", 195, 245)

    def click_panel(self):
        if self.color_solved:
            self.show_message("SEQUENCER SYNCED.", GREEN)
        self.open_popup("colors")

    def click_centrifuge(self):
        if self.centrifuge_solved:
            self.show_message("CENTRIFUGE AT 3,000 RPM — STABLE.", GREEN)
        self.open_popup("centrifuge")

    def click_chemicals(self):
        self.achieve("nose", "STEADY HANDS — didn't spill a drop")
        self.show_message("VOLATILE REAGENTS. BEST NOT TO TOUCH.", YELLOW)

    def click_sec_door(self):
        if self.transition > 0:
            return
        if not self.color_solved:
            self.wrong("CHROMATIC AUTHORIZATION MISSING.")
            return
        self.start_transition("security")

    def click_cctv(self):
        if "CCTV Code" not in self.inventory:
            self.add_item("CCTV Code", 200, 215)
            self.puzzles_solved += 1
            self.award_points(70, 200, 215, "+70")
            self.right("CAM 03 ANOMALY: PIN BEGINS WITH 82...", 200, 215)
        else:
            self.show_message("FEED LOOPED. NOTHING NEW.", GRAY)

    def click_cam07(self):
        if "CCTV Code B" not in self.inventory:
            self.add_item("CCTV Code B", 430, 215)
            self.puzzles_solved += 1
            self.award_points(70, 430, 215, "+70")
            self.right("CAM 07 OVERLAY: ...PIN ENDS IN 64.", 430, 215)
        else:
            self.show_message("FEED LOOPED. NOTHING NEW.", GRAY)

    def click_valve(self, idx):
        if self.stabilized:
            self.show_message("CORE ALREADY STABILIZED.", GREEN)
            return
        if VALVE_PATTERN[self.valve_progress] == idx:
            self.valve_progress += 1
            self.valve_press_t = self.t
            beep(560 + idx * 130, 70)
            if self.valve_progress >= len(VALVE_PATTERN):
                self.stabilized = True
                self.puzzles_solved += 1
                self.award_points(200, 180, 505, "+200")
                self.right("CORE STABILIZED — OVERRIDE CHANNEL OPEN!", 180, 505)
                self.echo_say("CORE STABILIZED. THE FINAL KEYPAD IS LIVE — ENTER THE NOTE'S CODE.")
        else:
            self.valve_progress = 0
            self.valve_press_t = self.t
            self.wrong("SEQUENCE BROKEN — REWATCH THE FLASH ORDER.")
            self.shake = max(self.shake, 5.0)

    def click_sec_cabinet(self):
        if self.security_unlocked:
            self.show_message("SAFE ALREADY OPEN.", GRAY)
            return
        self.open_popup("keypad")

    def click_control_door(self):
        if self.transition > 0:
            return
        if not self.security_unlocked:
            self.wrong("CORE DOOR NEEDS THE MASTER KEY.")
            return
        self.start_transition("control")

    def click_main_screen(self):
        self.achieve("observer", "REACTOR WATCHER — read every gauge")

    def click_schematic(self):
        self.echo_say("FACILITY NET: ALL SECTORS RELAYED TO THE REACTOR CORE.", prio=True)
        self.show_message("SCHEMATIC: CORE OVERRIDE IS KEYPAD-GATED.", CYAN, 3.0)

    def click_final_keypad(self):
        self.open_popup("final_keypad")

    def start_transition(self, target):
        if target == self.room or self.transition > 0:
            return
        self.transition_target = target
        self.transition = 1.0
        self.popup = None
        self.inventory_open = False
        self.shake = max(self.shake, 4.0)
        SOUND.chord(J_WARP)

    def use_hint(self):
        if self.hints_left <= 0:
            self.wrong("ECHO-9 IS OUT OF HINT BATTERIES.")
            return
        if self.room == "reception":
            if not self.computer_unlocked:
                hint = "TYPE THE BRASS PLATE TAG INTO THE DESK TERMINAL: LAB-731."
            elif not self.drawer_combo_unlocked:
                hint = "THE DRAWER WANTS 3 DIGITS. THE CLOCK FROZE AT 07:31."
            else:
                hint = "TAKE THE NOTE FROM THE DRAWER. THE CLOCK SHADOW GIVES THE ? ."
        elif self.room == "laboratory":
            if not self.cabinet_unlocked:
                hint = "THE CHEMICAL CABINET WANTS THE SMALL KEY FROM RECEPTION."
            elif not self.centrifuge_solved:
                hint = "MATCH ALL 3 WIRE PAIRS, DIAL EXACTLY 3000 RPM, THEN ENGAGE."
            else:
                hint = "THE CARD READS R-B-G-Y LEFT TO RIGHT — SO ENTER IT MIRRORED."
        elif self.room == "security":
            hint = "TWO CAMS SPLIT THE PIN: CAM 03 HAS 82, CAM 07 HAS 64."
        else:
            if not self.stabilized:
                hint = "REPLAY THE VALVE FLASH PATTERN ON THE HOLO-TABLE."
            else:
                hint = "CLOCK SHADOW = 3. THE NOTE 86?5 BECOMES 8635."
        self.hints_left -= 1
        self.hints_used += 1
        self.echo_say(hint, prio=True)
        self.toast("HINT DEPLOYED", VIOLET)
        beep(700, 60)

    # --------------------------------------------------------------------------
    # 5.2 PUZZLE SUBMISSIONS
    # --------------------------------------------------------------------------

    def submit_computer(self):
        if self.computer_unlocked:
            self.close_popup()
            return
        if self.computer_input.strip().upper() == "LAB-731":
            self.computer_unlocked = True
            self.puzzles_solved += 1
            self.award_points(100, 600, 330, "+100")
            self.add_item("Drawer Key", 600, 330)
            self.right("TERMINAL UNLOCKED — BULKHEAD RELEASED. KEY DISPENSED.", 600, 330)
            if self.puzzles_solved == 1:
                self.achieve("first", "FIRST BLOOD — broke the lockdown")
        else:
            self.wrong("UNKNOWN TAG. CHECK THE BRASS PLATE.")

    def submit_drawer_combo(self):
        if self.drawer_combo_input == DRAWER_COMBO:
            self.drawer_combo_unlocked = True
            self.drawer_unlocked = True
            self.close_popup()
            self.puzzles_solved += 1
            self.award_points(90, 652, 466, "+90")
            self.right("THE DRAWER POPS OPEN — SOMETHING GLINTS INSIDE.", 652, 466)
            self.echo_say("THE DRAWER IS OPEN. TAKE WHAT'S INSIDE — IT WILL BE USED SOON.")
        else:
            self.wrong("THE LOCK REJECTS THAT COMBINATION.")

    def beep_rpm(self):
        beep(200 + self.rpm_value // 10, 40)

    def engage_rotor(self):
        if self.centrifuge_solved:
            return
        if len(self.wire_pairs) < 3:
            self.wrong("ROUTE ALL THREE PHASES FIRST.")
            return
        if self.rpm_value != 3000:
            self.wrong("ROTOR MUST SPIN AT EXACTLY 3,000 RPM.")
            self.shake = max(self.shake, 4.0)
            return
        self.centrifuge_solved = True
        self.puzzles_solved += 1
        self.award_points(180, 600, 492, "+180")
        self.right("ROTOR STABILIZED AT 3,000 RPM — CENTRIFUGE UNLOCKED!", 600, 492)
        if not self.has_item("Centrifuge Log"):
            self.add_item("Centrifuge Log", 600, 440)

    def submit_keypad(self, is_final=False):
        code = self.keypad_input
        if is_final:
            if not self.stabilized:
                self.wrong("CORE UNSTABLE — STABILIZE THE REACTOR FIRST.")
                return
            if code == "8635":
                self.close_popup()
                self.puzzles_solved += 1
                self.award_points(300, 600, 330, "+300")
                self.final_rem = self.remaining_time()
                self.final_wrong = self.wrong_count
                self.final_hints = self.hints_used
                bonus = self.final_rem * 5
                if bonus > 0:
                    self.score += bonus
                    self.add_float(600, 380, f"+{bonus} TIME BONUS", GOLD)
                if self.wrong_count == 0:
                    self.achieve("flawless", "FLAWLESS — zero wrong inputs", pts=80)
                if self.final_rem > 60:
                    self.achieve("speedrun", "SPEEDRUN — over a minute left", pts=60)
                if self.hints_used == 0:
                    self.achieve("unassisted", "UNASSISTED — no hints used", pts=60)
                self.state = "win"
                self.win_shown = 0.0
                self.msg = ""
                self.echo_say("CONTAINMENT LIFTED. WELL PLAYED, OPERATIVE.", prio=True)
                SOUND.chord(J_WIN)
                self.burst(600, 330, GOLD, 60, 320)
            else:
                self.wrong("OVERRIDE REJECTED.")
        else:
            if code == "8264":
                self.close_popup()
                self.security_unlocked = True
                self.puzzles_solved += 1
                self.award_points(200, 600, 330, "+200")
                self.add_item("Master Key", 600, 330)
                self.right("SAFE OPEN — THE MASTER KEY IS YOURS!", 600, 330)
            else:
                self.wrong("SAFE KEYPAD: INVALID PIN.")

    # --------------------------------------------------------------------------
    # 5.3 GLOBAL EVENT DISPATCH
    # --------------------------------------------------------------------------

    def cut_advance(self):
        if self.cut_beat >= len(CUT_BEATS) - 1:
            self.state = "intro"
            self.intro_start = time.time()
            self.cut_t = 0.0
            self.cut_beat = 0
            SOUND.chord(J_WARP)
        else:
            self.cut_beat += 1
            self.cut_t = 0.0
            beep(520, 40)

    def on_click(self, e):
        self.set_mouse(e.x, e.y)
        x, y = e.x, e.y

        if self.state == "cutscene":
            self.cut_advance()
            return
        if self.state == "intro":
            self.state = "playing"
            self.game_start = time.time()
            self.show_message("LOCKDOWN INITIATED. ESCAPE WITHIN 3 MINUTES 30 SECONDS.", CYAN)
            self.echo_say("ECHO-9 ONLINE. VAULT LOCKDOWN DETECTED.", prio=True)
            self.echo_say("FIRST OBJECTIVE: READ THE BRASS TAG, UNLOCK THE DESK TERMINAL.")
            SOUND.chord([(440, 60), (660, 90)])
            return
        if self.state in ("win", "game_over"):
            return

        if self.paused:
            self.toggle_pause()
            return
        if self.transition > 0:
            return

        for idx, r in enumerate(ROOM_ORDER):
            if self.point_in(x, y, (455 + idx * 115, 22, 105, 38)):
                if r in self.visited:
                    self.start_transition(r)
                else:
                    self.wrong("SECTOR NOT YET ACCESSED.")
                return

        if self.point_in(x, y, (18, 702, 112, 36)):
            self.inventory_open = not self.inventory_open
            self.popup = None
            beep(480, 40)
            return
        if self.point_in(x, y, (WIDTH - 165, 702, 145, 36)):
            self.use_hint()
            return

        if self.popup:
            if self.popup == "computer":
                if self.point_in(x, y, (430, 415, 150, 50)):
                    self.submit_computer()
                    return
                if self.point_in(x, y, (620, 415, 150, 50)):
                    self.close_popup()
                    return
            elif self.popup == "centrifuge":
                for i in range(3):
                    ly = 245 + i * 75
                    if self.point_in(x, y, (300, ly, 210, 48)):
                        self.wire_left_sel = i
                        beep(400 + i * 90, 45)
                        return
                    if self.point_in(x, y, (690, ly, 210, 48)):
                        if self.wire_left_sel is None:
                            self.show_message("PICK A LEFT BUS FIRST.", YELLOW)
                        elif self.wire_left_sel == i:
                            if i not in self.wire_pairs:
                                self.wire_pairs[i] = i
                                self.award_points(60, 600, ly + 24, "+60")
                                beep(620 + i * 110, 70)
                                if len(self.wire_pairs) == 3:
                                    self.show_message("ALL PHASES LOCKED — SET 3,000 RPM AND ENGAGE.", GREEN, 2.2)
                                    self.echo_say("ALL PHASES LOCKED. NOW DIAL EXACTLY 3,000 RPM, THEN HIT ENGAGE.")
                                else:
                                    self.show_message(f"BUS LOCKED ({len(self.wire_pairs)}/3).", GREEN, 1.6)
                        else:
                            self.wire_fails += 1
                            self.wrong("PHASE MISMATCH — BREAKER TRIPPED.")
                            self.shake = max(self.shake, 6.0)
                        self.wire_left_sel = None
                        return
                if self.point_in(x, y, (380, 468, 100, 44)):
                    if not self.centrifuge_solved:
                        self.rpm_value = max(0, self.rpm_value - 100)
                        self.beep_rpm()
                    return
                if self.point_in(x, y, (720, 468, 100, 44)):
                    if not self.centrifuge_solved:
                        self.rpm_value = min(4000, self.rpm_value + 100)
                        self.beep_rpm()
                    return
                if self.point_in(x, y, (720, 520, 130, 44)):
                    self.engage_rotor()
                    return
                if self.point_in(x, y, (525, 520, 150, 44)):
                    self.close_popup()
                    return
            elif self.popup == "colors":
                pads = [
                    ((335, 240, 220, 75), "RED"),
                    ((645, 240, 220, 75), "BLUE"),
                    ((335, 345, 220, 75), "GREEN"),
                    ((645, 345, 220, 75), "YELLOW"),
                ]
                for bi, (box0, lbl) in enumerate(pads):
                    if self.point_in(x, y, box0):
                        if self.color_solved:
                            return
                        self.color_times[bi] = self.t
                        if self.correct_colors[len(self.color_sequence)] == lbl:
                            self.color_sequence.append(lbl)
                            beep(420 + bi * 120, 70)
                            if len(self.color_sequence) == 4:
                                self.color_solved = True
                                self.puzzles_solved += 1
                                self.award_points(150, 600, 440, "+150")
                                self.add_item("Security Pass", 600, 440)
                                self.right("SEQUENCE ACCEPTED — SECURITY PASS PRINTED!", 600, 440)
                        else:
                            self.color_sequence = []
                            self.wrong("SEQUENCE RESET — WRONG BAND.")
                        return
                if self.point_in(x, y, (525, 520, 150, 44)):
                    self.close_popup()
                    return
            elif self.popup in ("keypad", "final_keypad"):
                is_final = self.popup == "final_keypad"
                for d, (kx, ky) in self.KEYPAD_LAYOUT.items():
                    if self.point_in(x, y, (kx, ky, 85, 56)):
                        if len(self.keypad_input) < 4:
                            self.keypad_input += d
                            self.key_press = {"key": d, "t": self.t}
                            beep(500 + int(d) * 30, 45)
                        return
                if self.point_in(x, y, (445, 480, 85, 56)):
                    self.keypad_input = ""
                    self.key_press = {"key": "CLR", "t": self.t}
                    beep(300, 50)
                    return
                if self.point_in(x, y, (665, 480, 85, 56)):
                    self.key_press = {"key": "OK", "t": self.t}
                    self.submit_keypad(is_final)
                    return
                if self.point_in(x, y, (535, 555, 130, 38)):
                    self.close_popup()
                    return
            elif self.popup == "drawerlock":
                for d, (kx, ky) in self.KEYPAD_LAYOUT.items():
                    if self.point_in(x, y, (kx, ky, 85, 56)):
                        if len(self.drawer_combo_input) < 3:
                            self.drawer_combo_input += d
                            self.key_press = {"key": d, "t": self.t}
                            beep(500 + int(d) * 30, 45)
                        return
                if self.point_in(x, y, (445, 480, 85, 56)):
                    self.drawer_combo_input = ""
                    self.key_press = {"key": "CLR", "t": self.t}
                    beep(300, 50)
                    return
                if self.point_in(x, y, (665, 480, 85, 56)):
                    self.key_press = {"key": "OK", "t": self.t}
                    self.submit_drawer_combo()
                    return
                if self.point_in(x, y, (535, 555, 130, 38)):
                    self.close_popup()
                    return
            elif self.popup == "inventory":
                if self.point_in(x, y, (850, 125, 110, 38)):
                    self.close_popup()
                    return
                ly = 185
                for item in self.inventory:
                    if self.point_in(x, y, (235, ly, 230, 44)):
                        self.selected_item = item
                        beep(560, 40)
                        return
                    ly += 54
            return

        if self.inventory_open:
            if self.point_in(x, y, (850, 125, 110, 38)):
                self.inventory_open = False
                beep(300, 40)
                return
            ly = 185
            for item in self.inventory:
                if self.point_in(x, y, (235, ly, 230, 44)):
                    self.selected_item = item
                    beep(560, 40)
                    return
                ly += 54

        for box, _label, action in self.hotspots():
            if self.point_in(x, y, box):
                action()
                return

    def on_key(self, e):
        ch = getattr(e, "char", "")

        if self.state == "cutscene":
            if ch == "\x1b":
                self.cut_beat = len(CUT_BEATS) - 1
            self.cut_advance()
            return
        if self.state == "intro":
            if ch in ("\r", "\n", " "):
                self.state = "playing"
                self.game_start = time.time()
                self.show_message("LOCKDOWN INITIATED. ESCAPE WITHIN 3 MINUTES 30 SECONDS.", CYAN)
                self.echo_say("ECHO-9 ONLINE. VAULT LOCKDOWN DETECTED.", prio=True)
                self.echo_say("FIRST OBJECTIVE: READ THE BRASS TAG, UNLOCK THE DESK TERMINAL.")
                SOUND.chord([(440, 60), (660, 90)])
            return
        if self.state in ("win", "game_over"):
            if ch in ("\r", "\n", " ", "r", "R"):
                self.reset_state(True)
                self.state = "intro"
                self.intro_start = time.time()
            return

        if ch == "\x1b":
            if self.popup:
                self.close_popup()
            elif self.inventory_open:
                self.inventory_open = False
            else:
                self.toggle_pause()
            return

        if self.popup == "computer":
            if ch in ("\r", "\n"):
                self.submit_computer()
            elif ch == "\x08":
                self.computer_input = self.computer_input[:-1]
                beep(280, 30)
            elif ch and ch.isprintable() and len(self.computer_input) < 12:
                self.computer_input += ch
                beep(520, 25)
            return
        if self.popup in ("keypad", "final_keypad"):
            if ch in ("\r", "\n"):
                self.submit_keypad(self.popup == "final_keypad")
            elif ch == "\x08":
                self.keypad_input = self.keypad_input[:-1]
                beep(280, 30)
            elif ch.isdigit() and len(self.keypad_input) < 4:
                self.keypad_input += ch
                self.key_press = {"key": ch, "t": self.t}
                beep(500 + int(ch) * 30, 45)
            return
        if self.popup == "drawerlock":
            if ch in ("\r", "\n"):
                self.submit_drawer_combo()
            elif ch == "\x08":
                self.drawer_combo_input = self.drawer_combo_input[:-1]
                beep(280, 30)
            elif ch.isdigit() and len(self.drawer_combo_input) < 3:
                self.drawer_combo_input += ch
                self.key_press = {"key": ch, "t": self.t}
                beep(500 + int(ch) * 30, 45)
            return

        if ch in ("i", "I"):
            self.inventory_open = not self.inventory_open
            self.popup = None
            beep(480, 40)
            return
        if ch in ("h", "H"):
            self.use_hint()
            return
        if ch in ("p", "P"):
            self.toggle_pause()
            return
        if ch in ("m", "M"):
            self.toggle_mute()
            return
        if ch in "1234":
            r = ROOM_ORDER[int(ch) - 1]
            if r in self.visited:
                self.start_transition(r)
            else:
                self.wrong("SECTOR NOT YET ACCESSED.")
            return

    # --------------------------------------------------------------------------
    # 5.4 OVERLAYS: BANNER, FX, CRT, AIRLOCK, PAUSE
    # --------------------------------------------------------------------------

    def draw_message_banner(self):
        if not self.msg:
            return
        age = self.t - self.msg_t
        if age > self.msg_dur:
            return
        slide = ease_out_cubic(clamp01(age / 0.3))
        fade = clamp01((self.msg_dur - age) / 0.5)
        col = blend(self.msg_color, BLACK, 1.0 - fade)
        y = 602 + (1.0 - slide) * 24
        w = min(760, len(self.msg) * 11 + 90)
        self.rrect(WIDTH // 2 - w // 2, y, w, 40, 8,
                   fill=blend(self.msg_color, BLACK, 0.85), outline=col, width=2)
        self.text(WIDTH // 2, y + 20, self.msg, self.F_SMALL,
                  WHITE if fade > 0.5 else blend(WHITE, BLACK, 0.5))

    def current_objective(self):
        if not self.computer_unlocked:
            return "READ THE BRASS TAG AND UNLOCK THE DESK TERMINAL"
        if not self.drawer_combo_unlocked:
            return "THE FROZEN CLOCK HOLDS 07:31 — OPEN THE DESK DRAWER"
        if not self.drawer_note_taken:
            return "TAKE THE NOTE FROM THE OPEN DRAWER — YOU WILL NEED IT SOON"
        if not self.cabinet_unlocked:
            return "USE THE DRAWER KEY ON THE LAB CHEMICAL CABINET"
        if not self.centrifuge_solved:
            return "ROUTE THE 3 PHASES, SET 3,000 RPM, ENGAGE THE CENTRIFUGE"
        if not self.color_solved:
            return "ENTER THE COLOR CARD'S BANDS IN REVERSE AT THE SEQUENCER"
        if not self.security_unlocked:
            return "COMBINE THE TWO CAMERA FEEDS INTO THE SAFE PIN"
        if not self.stabilized:
            return "REPLAY THE VALVE FLASH PATTERN ON THE HOLO-TABLE"
        return "ENTER THE OVERRIDE CODE ON THE FINAL KEYPAD. MOVE!"

    def draw_objective(self):
        if self.state != "playing":
            return
        label = "OBJECTIVE ▸ "
        body = self.current_objective()
        pulse = 0.5 + 0.5 * math.sin(self.t * 2.2)
        self.canvas.create_rectangle(0, 662, WIDTH, 690, fill="#060b13", outline="")
        self.canvas.create_line(0, 662, WIDTH, 662, fill="#1b2838", width=2)
        lw = self.F_SMALL.measure(label)
        bw = self.F_SMALL.measure(body)
        w = min(1060, lw + bw + 70)
        self.rrect(WIDTH // 2 - w // 2, 665, w, 22, 6,
                   fill=blend("#0d2438", BLACK, 0.2 - 0.12 * pulse),
                   outline=blend(CYAN, WHITE, 0.35 * pulse), width=2)
        x0 = WIDTH // 2 - (lw + bw) // 2
        self.text(x0 + lw // 2, 676, label, self.F_SMALL, blend(CYAN, WHITE, 0.35 * pulse))
        self.text(x0 + lw + bw // 2, 676, body, self.F_SMALL,
                  blend(ICE, WHITE, 0.2 * pulse))

    def draw_room_title(self):
        age = self.t - self.room_title_t
        if age < 0 or age > 2.4:
            return
        name = ROOM_SHORT.get(self.room, "")
        slide = ease_out_cubic(clamp01(age / 0.5))
        fade = clamp01((2.4 - age) / 0.6)
        a = slide * fade
        y = 140 + (1.0 - slide) * 26
        col = blend(WHITE, BLACK, 1.0 - a)
        self.text(WIDTH // 2, y, name, self.dyn_font(46), col)
        half = len(name) * 12 + 26
        rcol = blend(CYAN, BLACK, 1.0 - a)
        self.line(WIDTH // 2 - half - 46, y, WIDTH // 2 - half - 12, y, fill=rcol, width=2)
        self.line(WIDTH // 2 + half + 12, y, WIDTH // 2 + half + 46, y, fill=rcol, width=2)
        self.text(WIDTH // 2, y + 36, f"SECTOR {ROOM_ORDER.index(self.room) + 1} // 4",
                  self.F_MICRO, blend(GRAY, BLACK, 1.0 - a))

    def draw_fx(self):
        for s in self.smoke:
            a = clamp01(s["life"] / s["max"])
            r = s["r"]
            self.oval(s["x"] - r, s["y"] - r, r * 2, r * 2,
                      fill=blend(s["c"], BLACK, 0.35 + 0.5 * (1.0 - a)), outline="")

        for p in self.sparks:
            a = clamp01(p["life"] / 0.9)
            col = blend(p["color"], WHITE, 0.25 * a)
            if p["px"] or p["py"]:
                self.line(p["px"], p["py"], p["x"], p["y"], fill=blend(col, BLACK, 1.0 - a), width=2)
            s = p["s"] * (0.5 + 0.5 * a)
            self.oval(p["x"] - s, p["y"] - s, s * 2, s * 2, fill=col, outline="")

        for sw in self.shockwaves:
            a = clamp01(sw["life"] / sw["max"])
            col = blend(sw["color"], BLACK, 1.0 - a)
            self.oval(sw["x"] - sw["r"], sw["y"] - sw["r"], sw["r"] * 2, sw["r"] * 2,
                      outline=col, width=max(1, int(4 * a)))
            if sw["r"] > 14:
                rr = sw["r"] * 0.72
                self.oval(sw["x"] - rr, sw["y"] - rr, rr * 2, rr * 2,
                          outline=blend(col, BLACK, 0.5), width=1)

        for d in self.debris:
            self.rect(d["x"], d["y"], d["s"], d["s"] * 0.7, fill=d["c"], outline="")

        for fl in self.floats:
            a = clamp01(fl["life"] / fl["max"])
            self.text(fl["x"], fl["y"], fl["text"], self.F_SMALL,
                      blend(fl["color"], BLACK, 1.0 - a))

    def draw_crt(self):
        yb = (self.t * 140.0) % (HEIGHT + 120) - 60
        self.stipple_rect(0, yb, WIDTH, 80, WHITE, "gray12")

        self.stipple_rect(0, 82, WIDTH, 14, "#000000", "gray50")
        self.stipple_rect(0, HEIGHT - 74, WIDTH, 74, "#000000", "gray25")
        self.stipple_rect(0, 82, 22, HEIGHT - 82, "#000000", "gray50")
        self.stipple_rect(WIDTH - 22, 82, 22, HEIGHT - 82, "#000000", "gray50")

        if self.glitch > 0:
            for k in range(3):
                gy = random.uniform(84, HEIGHT - 30)
                gh = random.uniform(3, 10)
                gx = random.uniform(-60, WIDTH - 40)
                gw = random.uniform(180, 420)
                col = random.choice([MAGENTA, CYAN, LIME])
                self.rect(gx, gy, gw, gh,
                          fill=blend(col, BLACK, 1.0 - self.glitch * 0.8), outline="")
        if self.alert and self.state == "playing":
            pulse = 0.5 + 0.5 * math.sin(self.t * 7.0)
            col = blend(RED, BLACK, 0.72 - 0.35 * pulse)
            for bx0, by0, bw0, bh0 in (
                (0, 82, WIDTH, 6), (0, HEIGHT - 6, WIDTH, 6),
                (0, 82, 6, HEIGHT - 82), (WIDTH - 6, 82, 6, HEIGHT - 82),
            ):
                self.rect(bx0, by0, bw0, bh0, fill=col, outline="")

    def draw_airlock(self):
        if self.transition <= 0:
            return
        cov = 1.0 - abs(self.transition - 0.5) * 2.0
        half = WIDTH / 2 * cov
        self.rect(0, 0, half, HEIGHT, fill="#04070d", outline="")
        self.rect(WIDTH - half, 0, half, HEIGHT, fill="#04070d", outline="")
        if cov > 0.2:
            self.line(half - 3, 0, half - 3, HEIGHT, fill=CYAN, width=2)
            self.line(WIDTH - half + 3, 0, WIDTH - half + 3, HEIGHT, fill=CYAN, width=2)
        if cov > 0.65 and int(self.t * 4) % 2 == 0:
            self.text(WIDTH // 2, HEIGHT // 2, "◉ AIRLOCK CYCLING ◉",
                      self.F_BIG, CYAN)
            prog = clamp01((self.transition - 0.5) * 2.0) if self.transition < 0.5 \
                else clamp01((1.0 - self.transition) * 2.0)
            self.line(WIDTH // 2 - 150, HEIGHT // 2 + 60,
                      WIDTH // 2 - 150 + 300 * prog, HEIGHT // 2 + 60,
                      fill=LIME, width=4)

    def draw_pause(self):
        self.stipple_rect(0, 82, WIDTH, HEIGHT - 82, "#02050a", "gray50")
        pulse = 0.5 + 0.5 * math.sin(self.t * 3.0)
        self.rrect(WIDTH // 2 - 280, 280, 560, 170, 14,
                   fill="#0a141f", outline=blend(CYAN, WHITE, 0.3 * pulse), width=3)
        self.text(WIDTH // 2, 335, "SYSTEM SUSPENDED", self.F_TITLE, CYAN)
        self.text(WIDTH // 2, 405, "PRESS [P] OR CLICK TO RESUME", self.F_SMALL, GRAY)

    # --------------------------------------------------------------------------
    # 5.5 FULL-SCREEN STATES: INTRO, WIN, GAME OVER
    # --------------------------------------------------------------------------

    def draw_cutscene(self):
        self.rect(0, 0, WIDTH, HEIGHT, fill="#02040a", outline="")
        dur, title, lines = CUT_BEATS[self.cut_beat]
        ct = self.cut_t

        def typed(s, cps, start, y, font, col, anchor="center"):
            n = int(max(0.0, ct - start) * cps)
            if n <= 0:
                return
            self.text(600, y, s[:n], font, col, anchor=anchor)

        if self.cut_beat == 0:
            for s in self.stars3d:
                k = 340.0 / max(20.0, s["z"])
                x = 600 + s["x"] * k
                y = 260 + s["y"] * k
                shade = clamp01(1.0 - s["z"] / 900.0)
                self.oval(x - 1, y - 1, 2, 2, fill=blend(WHITE, "#101c30", 1.0 - shade), outline="")

            self.oval(930, 640, 420, 420, fill=blend(PURPLE, BLACK, 0.82), outline=blend(PURPLE, BLACK, 0.6), width=2)
            self.oval(880, 580, 90, 90, fill=blend(PURPLE, BLACK, 0.7), outline="")
            self.stipple_rect(930 - 210, 640 - 210, 420, 420, "#0a0414", "gray50")

            st_y = 470
            self.poly([80, st_y + 90, 220, st_y + 10, 220, st_y + 90], fill="#060b14", outline=blend(CYAN, BLACK, 0.75), width=1)
            self.rect(220, st_y + 34, 300, 56, fill="#060b14", outline=blend(CYAN, BLACK, 0.75), width=1)
            self.oval(470, st_y + 62, 130, 130, outline=blend(CYAN, BLACK, 0.55), width=3)
            self.oval(470, st_y + 62, 60, 60, outline=blend(CYAN, BLACK, 0.55), width=2)
            self.rect(598, st_y + 44, 190, 36, fill="#060b14", outline=blend(CYAN, BLACK, 0.75), width=1)
            self.rect(600, st_y - 18, 12, 64, fill="#060b14", outline=blend(CYAN, BLACK, 0.75), width=1)
            for li in range(6):
                lx = 236 + li * 44
                on = int(self.t * 2.2) % 6 == li
                self.oval(lx, st_y + 46, 4, 4, fill=blend(CYAN, WHITE, 0.7) if on else blend(CYAN, BLACK, 0.5), outline="")

            fade = ease_out_cubic(clamp01(ct / 1.4))
            self.text(600, 150, "NOVACORE STATION", self.dyn_font(54),
                      blend(CYAN, BLACK, 1.0 - fade))
            self.text(600, 208, title, self.F_SMALL, blend(GRAY, BLACK, 1.0 - fade))
            typed(lines[0], 34, 2.6, 268, self.F, blend(WHITE, GRAY, 0.35))
            typed(lines[1], 34, 4.4, 306, self.F, blend(WHITE, GRAY, 0.35))

        elif self.cut_beat == 1:
            alarm = 0.5 + 0.5 * math.sin(self.t * 9.0)
            for ax in (120, WIDTH - 120):
                self.glow(ax - 26, 54, 52, 52, 26, RED, alarm * 0.9)
                self.oval(ax - 9, 72, 18, 18, fill=blend(RED, WHITE, 0.45 * alarm), outline=RED, width=2)
            if alarm > 0.72:
                self.stipple_rect(0, 0, WIDTH, HEIGHT, "#2a0407", "gray12")

            jx = random.uniform(-2.5, 2.5) if self.glitch > 0.15 else 0.0
            self.text(600 + jx, 210, "03:00", self.dyn_font(110), blend(RED, WHITE, 0.2 + 0.15 * alarm))
            self.text(600, 292, "SHIP TIME — FROZEN", self.F_SMALL, blend(RED, GRAY, 0.4))
            self.line(430, 330, 770, 330, fill=blend(RED, BLACK, 0.4), width=2)
            typed(lines[0], 36, 1.2, 396, self.F, blend(WHITE, RED, 0.25))
            typed(lines[1], 36, 2.8, 436, self.F, blend(WHITE, RED, 0.25))

        elif self.cut_beat == 2:
            self.draw_popup_frame((330, 118, 540, 452), GOLD, "RECOVERED DATA-SLATE")
            scan_y = 140 + ((self.t * 46.0) % 400)
            self.stipple_rect(352, 162, 496, 380, "#0a0d04", "gray12")
            self.line(352, scan_y, 848, scan_y, fill=blend(GOLD, BLACK, 0.75), width=1)
            reveal = 30.0
            n = int(ct * reveal)
            y = 208
            for ln in lines:
                take = max(0, min(len(ln), n))
                if take:
                    self.text(372, y, ln[:take], self.F_SMALL, GOLD, anchor="w")
                    n -= len(ln) + 3
                y += 52
            self.text(600, 540, "AUDIO RESTORATION · 84% · SOURCE UNKNOWN", self.F_MICRO, blend(GRAY, BLACK, 0.25))

        else:
            bx, by = 600, 250
            for k, (rr, cc) in enumerate(((110, GREEN), (150, ICE), (190, CYAN))):
                self.canvas.create_arc(
                    bx - rr, by - rr, bx + rr, by + rr,
                    start=(self.t * (40 + k * 18)) % 360, extent=90,
                    style="arc", outline=cc, width=3
                )
            self.oval(bx - 16, by - 16, 32, 32, fill=blend(GREEN, WHITE, 0.3 + 0.2 * math.sin(self.t * 6)), outline="")
            self.text(600, 356, "ECHO-9 // EMERGENCY PROTOCOL", self.dyn_font(34), blend(GREEN, WHITE, 0.25))
            y = 430
            for i, ln in enumerate(lines):
                typed(ln, 38, 0.9 + i * 1.6, y, self.F, blend(WHITE, GREEN, 0.3))
                y += 44

        dots_y = HEIGHT - 96
        for i in range(len(CUT_BEATS)):
            fillc = CYAN if i <= self.cut_beat else blend(GRAY, BLACK, 0.55)
            self.oval(600 - (len(CUT_BEATS) - 1) * 11 + i * 22 - 4, dots_y - 4, 8, 8,
                      fill=fillc if i <= self.cut_beat else "", outline=blend(GRAY, BLACK, 0.4), width=1)

        pulse = 0.5 + 0.5 * math.sin(self.t * 3.2)
        self.text(600, HEIGHT - 52, "ENTER ▸ CONTINUE      ESC ▸ SKIP ALL", self.F_SMALL,
                  blend(GRAY, WHITE, 0.3 + 0.3 * pulse))

    def draw_intro(self):
        self.rect(0, 0, WIDTH, HEIGHT, fill="#02040a", outline="")
        elapsed = time.time() - self.intro_start
        sp = min(1.6, 0.25 + elapsed * 0.09)
        for s in self.stars3d:
            k = 340.0 / max(20.0, s["z"])
            x = 600 + s["x"] * k + self.ox
            y = 250 + s["y"] * k + self.oy
            z2 = min(900.0, s["z"] + 30.0 * sp)
            k2 = 340.0 / z2
            x2 = 600 + s["x"] * k2 + self.ox
            y2 = 250 + s["y"] * k2 + self.oy
            shade = clamp01(1.0 - s["z"] / 900.0)
            col = blend(WHITE, "#101c30", 1.0 - shade)
            self.line(x2, y2, x, y, fill=col, width=2 if shade > 0.6 else 1)

        cx, cy = 600, 250
        for k, (rr, cc) in enumerate(((120, CYAN), (165, PURPLE), (210, ICE))):
            self.canvas.create_arc(
                cx - rr + self.ox, cy - rr + self.oy, cx + rr + self.ox, cy + rr + self.oy,
                start=(self.t * (30 + k * 14)) % 360, extent=95,
                style="arc", outline=cc, width=3
            )

        title = "THE LAST HOUR"
        jx = random.uniform(-3, 3) if random.random() < 0.08 else 0
        self.text(600 + jx, 236, title, self.dyn_font(64), CYAN)
        self.text(602 + jx, 238, title, self.dyn_font(64), blend(MAGENTA, BLACK, 0.5))
        sub = ("PROTOCOL 8635 // VAULT LOCKDOWN")[:max(0, int(elapsed * 38))]
        self.text(600, 300, sub, self.F_SMALL, GRAY)

        pulse = 0.5 + 0.5 * math.sin(self.t * 3.4)
        self.text(600, 560, "PRESS ENTER TO INITIALIZE", self.F_BIG,
                  blend(GREEN, WHITE, 0.35 * pulse))
        self.text(600, 700, "NOVACORE STATION · EVENT HORIZON BUILD v8.0", self.F_MICRO,
                  blend(GRAY, BLACK, 0.4))

    def draw_win(self):
        self.rect(0, 0, WIDTH, HEIGHT, fill="#050a12", outline="")
        for k in range(12):
            ang = self.t * 0.5 + k * math.pi / 6
            col = [CYAN, PURPLE, GOLD, GREEN, ICE][k % 5]
            self.poly([
                600 + math.cos(ang) * 20, 330 + math.sin(ang) * 20,
                600 + math.cos(ang + 0.09) * 760, 330 + math.sin(ang + 0.09) * 760,
                600 + math.cos(ang - 0.09) * 760, 330 + math.sin(ang - 0.09) * 760,
            ], fill=blend(col, BLACK, 0.88), outline="")

        self.glow(400, 240, 400, 140, 24, GOLD, 0.35 + 0.2 * math.sin(self.t * 2.4))
        self.text(600, 180, "CONTAINMENT LIFTED", self.F_TITLE, GOLD)
        shown = int(min(self.score, self.win_shown * 500))
        self.text(600, 262, f"{shown:,}", self.dyn_font(58), WHITE)
        self.text(600, 310, "FINAL SCORE", self.F_MICRO, GRAY)

        mm, ss = divmod(self.final_rem, 60)
        self.rrect(400, 380, 400, 170, 12, fill="#0b1520", outline=blend(GOLD, BLACK, 0.4), width=2)
        rows = [
            (f"TIME REMAINING  {mm:02d}:{ss:02d}", GREEN),
            (f"WRONG ATTEMPTS  {self.final_wrong}", RED if self.final_wrong else GREEN),
            (f"HINTS USED      {self.final_hints}", YELLOW if self.final_hints else GREEN),
            (f"PUZZLES SOLVED  {self.puzzles_solved}/11", CYAN),
        ]
        for i, (txt, cc) in enumerate(rows):
            self.text(600, 410 + i * 34, txt, self.F_SMALL, cc)

        if self.score >= 420:
            rank, rcol = "S", PURPLE
        elif self.score >= 300:
            rank, rcol = "A", GOLD
        elif self.score >= 150:
            rank, rcol = "B", CYAN
        else:
            rank, rcol = "C", GRAY
        self.glow(870, 270, 120, 120, 16, rcol, 0.5)
        self.oval(870, 270, 120, 120, outline=rcol, width=3)
        self.text(930, 330, rank, self.dyn_font(72), rcol)
        self.text(930, 410, "RANK", self.F_MICRO, GRAY)

        pulse = 0.5 + 0.5 * math.sin(self.t * 3.0)
        self.text(600, 620, "PRESS [R] TO REBOOT SIMULATION", self.F,
                  blend(WHITE, GRAY, 0.4 - 0.3 * pulse))
        self.draw_toasts()

    def draw_game_over(self):
        self.stipple_rect(0, 0, WIDTH, HEIGHT, "#1a0508", "gray25")
        pulse = 0.5 + 0.5 * math.sin(self.t * 5.0)
        self.text(600 + random.uniform(-2, 2), 240, "MELTDOWN", self.dyn_font(72),
                  blend(RED, WHITE, 0.25 * pulse))
        self.text(600, 320, "THE VAULT WINS... FOR NOW.", self.F_BIG, RED)
        self.rrect(400, 380, 400, 150, 12, fill="#12060a", outline=RED, width=2)
        rows = [
            f"TIME SURVIVED   {GAME_TIME // 60:02d}:{GAME_TIME % 60:02d}",
            f"PUZZLES SOLVED  {self.puzzles_solved}/11",
            f"SCORE           {self.score}",
        ]
        for i, txt in enumerate(rows):
            self.text(600, 415 + i * 36, txt, self.F_SMALL, WHITE)
        pulse2 = 0.5 + 0.5 * math.sin(self.t * 3.0)
        self.text(600, 600, "PRESS [R] TO RETRY", self.F,
                  blend(WHITE, RED, 0.3 + 0.2 * pulse2))

    # --------------------------------------------------------------------------
    # 5.6 MAIN DRAW & LOOP
    # --------------------------------------------------------------------------

    def draw(self):
        self.canvas.delete("all")
        self.rect(-20, -20, WIDTH + 40, HEIGHT + 40, fill="#04070d", outline="")

        if self.state == "cutscene":
            self.draw_cutscene()
            self.draw_fx()
            self.draw_crt()
            return
        if self.state == "intro":
            self.draw_intro()
            self.draw_crt()
            return
        if self.state == "win":
            self.draw_win()
            self.draw_fx()
            self.draw_crt()
            return

        accents = {"reception": CYAN, "laboratory": GREEN,
                   "security": PURPLE, "control": RED}
        accent = accents[self.room]
        self.draw_background_grid(accent)

        if self.room == "reception":
            self.draw_reception()
        elif self.room == "laboratory":
            self.draw_laboratory()
        elif self.room == "security":
            self.draw_security()
        else:
            self.draw_control()

        tgx = self.mx - 70
        tgy = self.my - 70
        self.glow(tgx, tgy, 140, 140, 34, blend(accent, WHITE, 0.2), 0.10)

        self.draw_hotspots_and_hover()
        self.draw_echo()
        self.draw_toasts()
        self.draw_top_bar()
        self.draw_objective()
        self.draw_bottom_dock()
        self.draw_room_title()
        self.draw_message_banner()

        if self.paused:
            self.draw_pause()

        if self.popup:
            pops = {
                "computer": self.draw_computer_popup,
                "centrifuge": self.draw_centrifuge_popup,
                "colors": self.draw_color_popup,
                "keypad": lambda: self.draw_keypad_popup(False),
                "final_keypad": lambda: self.draw_keypad_popup(True),
                "drawerlock": self.draw_drawerlock_popup,
                "inventory": self.draw_inventory_popup,
            }
            fn = pops.get(self.popup)
            if fn:
                fn()
        elif self.inventory_open:
            self.draw_inventory_popup()

        self.draw_fx()
        self.draw_crt()
        self.draw_airlock()

        if self.state == "game_over":
            self.draw_game_over()
        if self.boom_flash > 0:
            self.stipple_rect(0, 0, WIDTH, HEIGHT, "#ff5040", "gray25")

    def loop(self):
        now = time.perf_counter()
        dt = min(0.05, now - self.last)
        self.last = now
        if dt > 0:
            self.fps = self.fps * 0.9 + (1.0 / dt) * 0.1
        self.update(dt)
        self.draw()
        self.root.after(FRAME_MS, self.loop)


class _FakeEv:
    def __init__(self, x=0, y=0, char=""):
        self.x = x
        self.y = y
        self.char = char


def run_selftest():
    game = Game(autostart=False)
    failures = []

    def spin(n=1):
        for _ in range(n):
            game.update(0.016)
            game.draw()
            game.root.update()

    def check(label, cond):
        if not cond:
            failures.append(label)
            print("FAIL:", label)
        else:
            print("ok:", label)

    def click(x, y):
        game.on_click(_FakeEv(x, y))
        spin(2)

    def type_text(text):
        for c in text:
            game.on_key(_FakeEv(char=c))
        spin(1)

    game.reset_state(False)
    spin(5)

    # --- Cutscene -> intro -> playing ---
    game.reset_state(first_boot=True)
    spin(5)
    check("boot in cutscene", game.state == "cutscene")
    game.on_key(_FakeEv(char="\x1b"))     # skip to intro
    spin(3)
    check("cutscene skip reaches intro", game.state == "intro")
    game.on_key(_FakeEv(char="\r"))
    spin(3)
    check("intro enter starts game", game.state == "playing")

    # --- Reception: terminal -> drawer combo -> drawer note -> clock ---
    click(322, 330)                       # terminal hotspot
    check("computer popup open", game.popup == "computer")
    type_text("LAB-731")
    click(505, 440)                       # UNLOCK
    check("computer unlocked", game.computer_unlocked)
    check("drawer key in inventory", game.has_item("Drawer Key"))
    click(695, 440)                       # CLOSE terminal
    check("terminal popup closed", game.popup is None)
    click(652, 466)                       # drawer hotspot
    check("drawerlock popup open", game.popup == "drawerlock")
    type_text("111")
    click(707, 508)                       # OK with wrong combo
    check("wrong combo rejected", not game.drawer_unlocked)
    click(487, 508)                       # CLR
    check("combo cleared", game.drawer_combo_input == "")
    type_text("731")
    click(707, 508)                       # OK
    check("drawer combo accepted", game.drawer_unlocked)
    check("drawerlock closed", game.popup is None)
    click(652, 466)                       # drawer again
    check("clock note acquired", game.has_item("Clock Note"))
    click(745, 265)                       # clock hotspot
    check("timekeeper achievement", "timekeeper" in game.flags)
    game.on_key(_FakeEv(char="i"))
    spin(2)
    check("inventory opens", game.inventory_open)
    game.on_key(_FakeEv(char="i"))
    spin(2)

    # --- Laboratory: cabinet, wires + RPM engage, color sequencer ---
    game.start_transition("laboratory")
    spin(45)
    check("arrived in laboratory", game.room == "laboratory")
    click(195, 245)                       # chemical cabinet
    check("cabinet unlocked", game.cabinet_unlocked)
    check("color card in inventory", game.has_item("Color Card"))
    click(782, 315)                       # centrifuge hotspot
    check("centrifuge popup", game.popup == "centrifuge")
    click(405, 269)                       # select PHASE-A (left 0)
    click(795, 344)                       # wrong terminal (right 1)
    check("wire fault counted", game.wire_fails == 1)
    for i in range(3):
        click(405, 245 + i * 75 + 24)     # left bus i
        click(795, 245 + i * 75 + 24)     # matching right terminal
    check("all phases locked", len(game.wire_pairs) == 3)
    check("engage gated on rpm", not game.centrifuge_solved)
    click(785, 542)                       # ENGAGE at 1,200 rpm
    check("engage still gated", not game.centrifuge_solved)
    for _ in range(18):
        click(770, 490)                   # +100 rpm x18 -> 3,000
    check("rpm dialed to 3000", game.rpm_value == 3000)
    click(785, 542)                       # ENGAGE
    check("centrifuge solved", game.centrifuge_solved)
    check("centrifuge log found", game.has_item("Centrifuge Log"))
    click(600, 542)                       # CLOSE centrifuge
    check("centrifuge popup closed", game.popup is None)

    click(560, 282)                       # chromatic sequencer hotspot
    check("color popup open", game.popup == "colors")
    click(755, 277)                       # wrong first band (BLUE)
    check("sequence reset after wrong band", len(game.color_sequence) == 0)
    for px, py in ((755, 382), (445, 382), (755, 277), (445, 277)):
        click(px, py)                     # mirrored: Y G B R
    check("mirrored color sequence solved", game.color_solved)
    check("security pass granted", game.has_item("Security Pass"))
    click(600, 542)                       # CLOSE colors
    click(245, 387)                       # flasks (achievement)
    check("nose achievement", "nose" in game.flags)

    # --- Security: both cameras, safe keypad, master key ---
    game.start_transition("security")
    spin(45)
    check("arrived in security", game.room == "security")
    click(430, 215)                       # CAM 07 overlay
    check("cctv code B found", game.has_item("CCTV Code B"))
    click(200, 215)                       # CAM 03 anomaly
    check("cctv code found", game.has_item("CCTV Code"))
    click(922, 490)                       # safe hotspot
    check("keypad popup", game.popup == "keypad")
    type_text("8264")
    click(707, 508)                       # OK
    check("safe unlocked", game.security_unlocked)
    check("master key granted", game.has_item("Master Key"))

    # --- Control: stabilize gate, valves, hint, pause, mute, final code ---
    game.start_transition("control")
    spin(45)
    check("arrived in control", game.room == "control")
    click(600, 505)                       # final keypad hotspot
    check("final keypad popup", game.popup == "final_keypad")
    type_text("1111")
    click(707, 508)                       # wrong code
    check("wrong final code rejected", not game.stabilized or game.popup == "final_keypad")
    click(487, 508)                       # CLR
    type_text("8635")
    click(707, 508)                       # right code but core unstable
    check("unstable core gate holds", game.state == "playing" and game.popup == "final_keypad")
    click(600, 574)                       # CLOSE keypad
    check("final keypad closed", game.popup is None)
    for vx, vy in ((177, 522), (122, 522), (232, 522), (177, 522)):
        click(vx, vy)                     # valve pattern B A C B
    check("core stabilized", game.stabilized)
    click(330, 540)                       # schematic (clear of valve boxes)
    click(600, 270)                       # reactor telemetry
    check("observer achievement", "observer" in game.flags)
    game.on_key(_FakeEv(char="h"))
    check("hint consumed", game.hints_used == 1)
    game.on_key(_FakeEv(char="p"))
    spin(3)
    check("paused", game.paused)
    click(600, 400)                       # click resumes
    check("resumed", not game.paused)
    game.on_key(_FakeEv(char="m"))
    check("muted", not SOUND.enabled)
    game.on_key(_FakeEv(char="m"))
    check("unmuted", SOUND.enabled)
    game.on_key(_FakeEv(char="2"))
    spin(60)
    check("fast travel to laboratory", game.room == "laboratory")

    game.on_key(_FakeEv(char="4"))
    spin(60)
    check("back in control", game.room == "control")
    click(600, 505)                       # final keypad hotspot
    check("final keypad reopens", game.popup == "final_keypad")
    type_text("8635")
    click(707, 508)                       # OK
    check("game won", game.state == "win")
    check("score awarded", game.score > 0)
    spin(30)

    # --- Game over path ---
    game.reset_state(False)
    game.game_start = time.time() - GAME_TIME - 1
    spin(5)
    check("game over triggered", game.state == "game_over")

    if failures:
        print(f"SELFTEST FAILED: {len(failures)} failure(s)")
        game.root.destroy()
        sys.exit(1)
    print("SELFTEST OK")
    game.root.destroy()


if __name__ == "__main__":
    if "--selftest" in sys.argv or os.environ.get("ESCAPE_SELFTEST"):
        run_selftest()
    else:
        Game()
        tk.mainloop()
