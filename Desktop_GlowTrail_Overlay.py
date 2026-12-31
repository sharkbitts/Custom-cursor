"""
Aether Prism Glass — Optional Windows 11 Desktop Glow Trail & Click Ripple Overlay
Requires ONLY Python 3 standard library on Windows (no pip install needed).
Run: python Desktop_GlowTrail_Overlay.py
Exit: Press Ctrl+C in the terminal window (or close it).
"""
import ctypes
import ctypes.wintypes as wt
import math
import random
import sys
import time
import tkinter as tk

if sys.platform != "win32":
    raise SystemExit("This desktop overlay is designed for Windows 10/11.")

# DPI awareness so trail & clicks align 1:1 on 125% / 150% scaled laptop displays
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
except Exception:
    try:
        ctypes.windll.user32.SetProcessDPIAware()
    except Exception:
        pass

user32 = ctypes.windll.user32
GWL_EXSTYLE = -20
WS_EX_LAYERED = 0x00080000
WS_EX_TRANSPARENT = 0x00000020
WS_EX_TOOLWINDOW = 0x00000080
WS_EX_NOACTIVATE = 0x08000000

# Full virtual screen geometry (supports single or multi-monitor setups)
SM_XVIRTUALSCREEN = 76
SM_YVIRTUALSCREEN = 77
SM_CXVIRTUALSCREEN = 78
SM_CYVIRTUALSCREEN = 79
VX = user32.GetSystemMetrics(SM_XVIRTUALSCREEN)
VY = user32.GetSystemMetrics(SM_YVIRTUALSCREEN)
VW = user32.GetSystemMetrics(SM_CXVIRTUALSCREEN)
VH = user32.GetSystemMetrics(SM_CYVIRTUALSCREEN)

COLORKEY = "#010101"
PALETTE = [
    (41, 245, 255),   # Ice Cyan
    (71, 158, 255),   # Glacial Sapphire
    (166, 97, 255),   # Prism Violet
    (235, 112, 245),  # Aurora Orchid
]

def lerp_color(t):
    t = t % 1.0
    n = len(PALETTE)
    p = t * n
    i0 = int(p) % n
    i1 = (i0 + 1) % n
    f = p - int(p)
    r = int(PALETTE[i0][0] * (1 - f) + PALETTE[i1][0] * f)
    g = int(PALETTE[i0][1] * (1 - f) + PALETTE[i1][1] * f)
    b = int(PALETTE[i0][2] * (1 - f) + PALETTE[i1][2] * f)
    return r, g, b

def hex_col(r, g, b):
    # Avoid colliding with transparent color key (#010101)
    r = max(2, min(255, int(r)))
    g = max(2, min(255, int(g)))
    b = max(2, min(255, int(b)))
    return f"#{r:02x}{g:02x}{b:02x}"

def get_cursor_pos():
    pt = wt.POINT()
    user32.GetCursorPos(ctypes.byref(pt))
    return pt.x - VX, pt.y - VY

root = tk.Tk()
root.overrideredirect(True)
root.geometry(f"{VW}x{VH}+{VX}+{VY}")
root.wm_attributes("-topmost", True)
root.wm_attributes("-transparentcolor", COLORKEY)
root.configure(bg=COLORKEY)

canvas = tk.Canvas(root, width=VW, height=VH, bg=COLORKEY, highlightthickness=0, bd=0)
canvas.pack(fill="both", expand=True)
root.update_idletasks()

# Make overlay 100% click-through & non-focus-stealing
hwnd = ctypes.windll.user32.GetParent(root.winfo_id()) or root.winfo_id()
ex_style = user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
user32.SetWindowLongW(
    hwnd, GWL_EXSTYLE,
    ex_style | WS_EX_LAYERED | WS_EX_TRANSPARENT | WS_EX_TOOLWINDOW | WS_EX_NOACTIVATE
)

trail = []      # [x, y, birth_time, hue]
ripples = []    # [x, y, birth_time, hue]
sparks = []     # [x, y, vx, vy, birth_time, hue, size]
prev_left = False
prev_right = False
last_x, last_y = get_cursor_pos()
t0 = time.perf_counter()

print("Aether Prism Glass Glow Trail & Click Ripple overlay running.")
print("Press Ctrl+C in this window to stop.")

def spawn_click_burst(x, y, hue, is_right=False):
    now = time.perf_counter()
    ripples.append([x, y, now, hue, 1.0 if not is_right else 0.72])
    count = 10 if not is_right else 7
    for i in range(count):
        ang = (2.0 * math.pi * i / count) + random.uniform(-0.22, 0.22)
        spd = random.uniform(75.0, 175.0)
        sparks.append([x, y, math.cos(ang) * spd, math.sin(ang) * spd, now, (hue + random.uniform(0, 0.25)) % 1.0, random.uniform(2.5, 4.5)])

def tick():
    global prev_left, prev_right, last_x, last_y
    now = time.perf_counter()
    dt = 0.016
    elapsed = now - t0
    hue = (elapsed * 0.28) % 1.0

    cx, cy = get_cursor_pos()
    if math.hypot(cx - last_x, cy - last_y) > 2.5:
        trail.append([cx, cy, now, hue])
        if len(trail) > 26:
            trail.pop(0)
        last_x, last_y = cx, cy

    left_down = (user32.GetAsyncKeyState(0x01) & 0x8000) != 0
    right_down = (user32.GetAsyncKeyState(0x02) & 0x8000) != 0
    if left_down and not prev_left:
        spawn_click_burst(cx, cy, hue, is_right=False)
    if right_down and not prev_right:
        spawn_click_burst(cx, cy, (hue + 0.35) % 1.0, is_right=True)
    prev_left = left_down
    prev_right = right_down

    # Prune old effects
    trail[:] = [p for p in trail if (now - p[2]) < 0.32]
    ripples[:] = [r for r in ripples if (now - r[2]) < 0.48]
    sparks[:] = [s for s in sparks if (now - s[4]) < 0.42]

    canvas.delete("all")

    # 1. Glass ribbon trail
    for i in range(1, len(trail)):
        x0, y0, _, h0 = trail[i - 1]
        x1, y1, b1, h1 = trail[i]
        life = max(0.0, 1.0 - (now - b1) / 0.32)
        cr, cg, cb = lerp_color(h1)
        w = 1.5 + life * 6.5
        canvas.create_line(x0, y0, x1, y1, fill=hex_col(cr * life, cg * life, cb * life), width=w, capstyle=tk.ROUND)
        if life > 0.45:
            canvas.create_line(x0, y0, x1, y1, fill=hex_col(220 * life, 248 * life, 255 * life), width=max(1.0, w * 0.32), capstyle=tk.ROUND)

    # 2. Expanding prism click ripples
    for rx, ry, rb, rh, scale in ripples:
        p = (now - rb) / 0.48
        ease = 1.0 - (1.0 - p) ** 2.6
        rad1 = (8.0 + ease * 48.0) * scale
        rad2 = max(1.0, rad1 * 0.62)
        fade = (1.0 - p) ** 1.35
        cr, cg, cb = lerp_color(rh + p * 0.25)
        canvas.create_oval(rx - rad1, ry - rad1, rx + rad1, ry + rad1,
                           outline=hex_col(cr * fade, cg * fade, cb * fade),
                           width=max(1.0, 3.4 * fade))
        canvas.create_oval(rx - rad2, ry - rad2, rx + rad2, ry + rad2,
                           outline=hex_col(210 * fade, 245 * fade, 255 * fade),
                           width=max(1.0, 1.6 * fade))

    # 3. Floating diamond sparkles on click
    for s in sparks:
        s[0] += s[2] * dt
        s[1] += s[3] * dt
        s[2] *= 0.92
        s[3] *= 0.92
        p = (now - s[4]) / 0.42
        fade = (1.0 - p) ** 1.2
        r = max(1.0, s[6] * fade)
        cr, cg, cb = lerp_color(s[5])
        x, y = s[0], s[1]
        canvas.create_polygon(x, y - r, x + r * 0.85, y, x, y + r, x - r * 0.85, y,
                              fill=hex_col(cr * fade + 60 * fade, cg * fade + 60 * fade, cb * fade + 60 * fade),
                              outline="")

    root.after(16, tick)

try:
    tick()
    root.mainloop()
except KeyboardInterrupt:
    pass
