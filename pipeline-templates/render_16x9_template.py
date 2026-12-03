"""Render EP_REBRAND03 (Tokyo 300M Yen Heist 1968 — B4++ Neo-Noir) 16:9 Master (1920x1080 @ 30fps).

Locked B4++ Production Standards:
- 100% Native 2K Plates (2752x1536) via cv2.INTER_CUBIC, ZERO grain, ZERO bloom blur
- 4-Beat Cold-Open Sensory Montage on S001 + 8 Non-Repetitive Camera Choreography Profiles
- Impact / Flare Shock explicitly on S024 (smoke flare panic!) and S042 (composite sketch withdrawn stamp!)
- Grounded Tokyo 1968 Neo-Noir Cinema VFX via 1/4-res `fast_glow_blur` (heavy rain, red road flare glow/smoke, police red strobes, desk lamp)
- ZERO burned-in subtitles on 16:9! Strictly ONLY the 7 minimalist archival Editorial Captions (2x supersampled, 0.25s fade, ZERO boxes/pills/HUD)
- CPU-safe 4 workers (-threads 1 each), libx264 -tune animation -crf 22 (~350-440 MB razor-sharp!), embedded cover T1_EP03_FINAL.png (NO -shortest!)
"""
import argparse
import json
import math
import os
import subprocess
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SRC_DIR = Path(r"D:\Video Experiment\RESEARCH\EP_REBRAND03_tokyo_300m_yen_1968")
PROJ_DIR = Path(r"D:\Video Experiment\VIDEO ANIMASI\EP_REBRAND03_tokyo_300m_yen_1968")
THUMB_LOCK = SRC_DIR / "thumbs" / "T1_EP03_FINAL.png"

W, H = 1920, 1080
FPS = 30
OW, OH = 2752, 1536
CNW = getattr(subprocess, "CREATE_NO_WINDOW", 0)

# Strictly ONLY the 7 clean editorial archival captions (dark-corner verified on audit_ep03_overlay_targets.jpg!)
# Format: shot_id -> (text, start_s, hold_s, style, color_rgb, y_pos)
EDITORIAL_CAPTIONS = {
    "S001": ("TOKYO · DECEMBER 10, 1968 · 9:30 AM", 0.55, 2.40, "serif", (242, 240, 234), 932),
    "S005": ("¥294,307,500 · 0 ARRESTS", 0.55, 2.40, "serif_lg", (238, 196, 104), 932),
    "S010": ("DECEMBER 6, 1968", 0.50, 2.30, "serif", (242, 240, 234), 932),
    "S026": ("ELAPSED TIME · ~3 MINUTES", 0.50, 2.40, "sans", (238, 196, 104), 38),
    "S029": ("120+ PIECES OF EVIDENCE", 0.50, 2.40, "sans", (242, 240, 234), 38),
    "S042": ("COMPOSITE SKETCH SIDELINED · 1974", 0.00, 2.50, "serif", (238, 196, 104), 932),  # Triggered right after S042 0.7s silence!
    "S049": ("DECEMBER 10, 1975 · STATUTE EXPIRED", 0.00, 2.60, "serif", (238, 196, 104), 38),  # Clean upper-left dark ceiling clear of workers!
}

SHOT_PROFILES = {
    "S001": ("cold_open_s001", (0.72, 0.46), (0.36, 0.58)),
    "S002": ("snap_punch_cut", (0.50, 0.50), (0.50, 0.50)),
    "S003": ("irony_pullout",  (0.50, 0.52), (0.50, 0.50)),
    "S004": ("subcut_3beat",   (0.36, 0.48), (0.64, 0.50)),
    "S005": ("snap_punch_cut", (0.48, 0.50), (0.50, 0.50)),

    "S006": ("track_pan_lr",   (0.34, 0.50), (0.66, 0.50)),
    "S007": ("subcut_3beat",   (0.38, 0.48), (0.64, 0.50)),
    "S008": ("track_pan_rl",   (0.64, 0.52), (0.36, 0.50)),
    "S009": ("track_pan_lr",   (0.30, 0.50), (0.70, 0.50)),
    "S010": ("snap_punch_cut", (0.50, 0.46), (0.50, 0.50)),
    "S011": ("track_pan_rl",   (0.62, 0.50), (0.38, 0.50)),
    "S012": ("snap_punch_cut", (0.50, 0.50), (0.50, 0.50)),
    "S013": ("subcut_3beat",   (0.38, 0.48), (0.64, 0.48)),
    "S014": ("dutch_dread",    (0.50, 0.48), (0.56, 0.52)),

    "S015": ("track_pan_lr",   (0.36, 0.50), (0.64, 0.50)),
    "S016": ("crane_tilt_up",  (0.50, 0.70), (0.50, 0.30)),
    "S017": ("snap_punch_cut", (0.52, 0.48), (0.50, 0.50)),
    "S018": ("dutch_dread",    (0.48, 0.46), (0.56, 0.50)),
    "S019": ("subcut_3beat",   (0.36, 0.48), (0.66, 0.48)),
    "S020": ("track_pan_lr",   (0.30, 0.50), (0.70, 0.50)),
    "S021": ("track_pan_rl",   (0.64, 0.50), (0.36, 0.50)),
    "S022": ("snap_punch_cut", (0.50, 0.56), (0.50, 0.50)),
    "S023": ("drop_s023",      (0.52, 0.52), (0.56, 0.54)),
    "S024": ("flare_shock_s024",(0.50, 0.48),(0.50, 0.50)),
    "S025": ("dutch_dread",    (0.50, 0.48), (0.54, 0.50)),
    "S026": ("irony_pullout",  (0.44, 0.56), (0.50, 0.50)),

    "S027": ("drop_s027",      (0.50, 0.52), (0.50, 0.50)),
    "S028": ("subcut_3beat",   (0.36, 0.50), (0.66, 0.50)),
    "S029": ("track_pan_lr",   (0.30, 0.52), (0.70, 0.52)),
    "S030": ("snap_punch_cut", (0.52, 0.50), (0.50, 0.50)),
    "S031": ("dutch_dread",    (0.50, 0.46), (0.56, 0.52)),
    "S032": ("track_pan_lr",   (0.30, 0.50), (0.70, 0.50)),
    "S033": ("subcut_3beat",   (0.44, 0.48), (0.60, 0.52)),
    "S034": ("snap_punch_cut", (0.50, 0.50), (0.50, 0.50)),
    "S035": ("track_pan_rl",   (0.64, 0.50), (0.36, 0.50)),
    "S036": ("crane_tilt_down",(0.50, 0.30), (0.50, 0.70)),
    "S037": ("dutch_dread",    (0.50, 0.50), (0.54, 0.52)),

    "S038": ("subcut_3beat",   (0.42, 0.48), (0.62, 0.50)),
    "S039": ("crane_tilt_up",  (0.50, 0.72), (0.50, 0.28)),
    "S040": ("track_pan_lr",   (0.34, 0.50), (0.66, 0.50)),
    "S041": ("irony_pullout",  (0.50, 0.50), (0.50, 0.50)),
    "S042": ("drop_stamp_s042",(0.50, 0.48), (0.50, 0.52)),
    "S043": ("snap_punch_cut", (0.50, 0.46), (0.50, 0.50)),
    "S044": ("subcut_3beat",   (0.38, 0.48), (0.64, 0.50)),
    "S045": ("track_pan_lr",   (0.30, 0.50), (0.70, 0.50)),
    "S046": ("crane_tilt_up",  (0.50, 0.70), (0.50, 0.28)),
    "S047": ("dutch_dread",    (0.50, 0.48), (0.50, 0.50)),

    "S048": ("track_pan_rl",   (0.60, 0.50), (0.40, 0.50)),
    "S049": ("drop_s049",      (0.42, 0.48), (0.62, 0.48)),
    "S050": ("subcut_3beat",   (0.46, 0.50), (0.56, 0.50)),
    "S051": ("track_pan_lr",   (0.30, 0.50), (0.70, 0.50)),
    "S052": ("subcut_3beat",   (0.44, 0.48), (0.58, 0.52)),
    "S053": ("irony_pullout",  (0.50, 0.46), (0.50, 0.50)),
    "S054": ("track_pan_rl",   (0.64, 0.50), (0.36, 0.50)),
    "S055": ("snap_punch_cut", (0.50, 0.50), (0.50, 0.50)),
    "S056": ("epilogue_s056",  (0.50, 0.50), (0.50, 0.50)),
}


def load_editorial_font(size: int, style: str = "serif"):
    if "serif" in style:
        cands = [r"C:\Windows\Fonts\georgia.ttf", r"C:\Windows\Fonts\pala.ttf", r"C:\Windows\Fonts\times.ttf"]
    else:
        cands = [r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\bahnschrift.ttf", r"C:\Windows\Fonts\arial.ttf"]
    for c in cands:
        if os.path.exists(c):
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()


def ease_out(u: float) -> float:
    u = max(0.0, min(1.0, u))
    return 1.0 - (1.0 - u) ** 3.4


def ease_io(u: float) -> float:
    u = max(0.0, min(1.0, u))
    return u * u * (3.0 - 2.0 * u)


def unsharp_clean(bgr: np.ndarray, sigma: float = 0.90, amount: float = 0.34) -> np.ndarray:
    blur = cv2.GaussianBlur(bgr, (0, 0), sigmaX=sigma, sigmaY=sigma)
    return cv2.addWeighted(bgr, 1.0 + amount, blur, -amount, 0)


def load_shot_2k(sid: str) -> np.ndarray:
    p = SRC_DIR / "shots" / f"{sid}.jpg"
    bgr = cv2.imread(str(p))
    if bgr is None:
        raise FileNotFoundError(f"Missing plate: {p}")
    h, w = bgr.shape[:2]
    if (w, h) != (OW, OH):
        bgr = cv2.resize(bgr, (OW, OH), interpolation=cv2.INTER_AREA if w > OW else cv2.INTER_LANCZOS4)
    return unsharp_clean(bgr, sigma=0.90, amount=0.34)


def make_vignette_u8(strength: float) -> np.ndarray:
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx, ny = (xx - W * 0.5) / (W * 0.5), (yy - H * 0.5) / (H * 0.5)
    v = 1.0 - strength * np.clip((nx * nx + ny * ny - 0.42) / 1.12, 0.0, 1.0) ** 1.45
    u8 = np.clip(v * 255.0, 0, 255).astype(np.uint8)
    return cv2.merge([u8, u8, u8])


def ss2_down(im_2x: Image.Image) -> np.ndarray:
    return np.array(im_2x.resize((max(2, im_2x.width // 2), max(2, im_2x.height // 2)), resample=Image.LANCZOS))


def prebake_editorial_caption(text: str, style: str, rgb: tuple[int, int, int]) -> np.ndarray:
    sz_2x = 84 if style == "serif_lg" else (70 if style == "serif" else 68)
    f = load_editorial_font(sz_2x, style)
    im = Image.new("RGBA", (W * 2, 220), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((168, 122), text, font=f, fill=(4, 6, 10, 210), anchor="lm")
    sh = sh.filter(ImageFilter.GaussianBlur(radius=11.0))
    im.alpha_composite(sh)
    dr = ImageDraw.Draw(im)
    dr.line([(136, 82), (136, 154)], fill=(rgb[0], rgb[1], rgb[2], 215), width=4)
    dr.text((168, 118), text, font=f, fill=(rgb[0], rgb[1], rgb[2], 252), anchor="lm", stroke_width=2, stroke_fill=(8, 10, 14, 165))
    return ss2_down(im)


def blit_rgba(frame_bgr: np.ndarray, rgba: np.ndarray, x: int, y: int, alpha_mul: float = 1.0):
    if alpha_mul <= 0.005:
        return
    oh, ow = rgba.shape[:2]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + ow), min(H, y + oh)
    if x1 <= x0 or y1 <= y0:
        return
    sub = rgba[y0 - y:y1 - y, x0 - x:x1 - x]
    a = (sub[:, :, 3:4].astype(np.float32) / 255.0) * alpha_mul
    bgr = sub[:, :, [2, 1, 0]].astype(np.float32)
    roi = frame_bgr[y0:y1, x0:x1].astype(np.float32)
    frame_bgr[y0:y1, x0:x1] = np.clip(roi * (1.0 - a) + bgr * a, 0, 255).astype(np.uint8)


def fast_glow_blur(ov: np.ndarray, sx: float, sy: float) -> np.ndarray:
    h, w = ov.shape[:2]
    small = cv2.resize(ov, (w // 4, h // 4), interpolation=cv2.INTER_AREA)
    small = cv2.GaussianBlur(small, (0, 0), sigmaX=sx / 4.0, sigmaY=sy / 4.0)
    return np.clip(cv2.resize(small, (w, h), interpolation=cv2.INTER_CUBIC), 0, 255).astype(np.uint8)


def apply_act_grade(frame: np.ndarray, shot_num: int):
    if shot_num <= 5:
        f = (frame.astype(np.float32) - 120.0) * 1.05 + 116.0
        f[:, :, 0] *= 1.035
        frame[:] = np.clip(f, 0, 255).astype(np.uint8)
    elif 6 <= shot_num <= 14:
        f = frame.astype(np.float32)
        f[:, :, 2] *= 1.03
        frame[:] = np.clip(f, 0, 255).astype(np.uint8)
    elif 15 <= shot_num <= 26:
        f = (frame.astype(np.float32) - 120.0) * 1.07 + 116.0
        f[:, :, 0] *= 1.03
        frame[:] = np.clip(f, 0, 255).astype(np.uint8)
    elif 38 <= shot_num <= 47:
        g = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        bl = cv2.addWeighted(frame, 0.85, cv2.merge([g, g, g]), 0.15, 0).astype(np.float32)
        bl[:, :, 0] *= 1.04
        frame[:] = np.clip(bl, 0, 255).astype(np.uint8)
    elif shot_num >= 48:
        g = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        bl = cv2.addWeighted(frame, 0.82, cv2.merge([g, g, g]), 0.18, 0).astype(np.float32)
        frame[:] = np.clip(bl, 0, 255).astype(np.uint8)


def apply_cinema_vfx(frame: np.ndarray, sid: str, local_t: float, dur: float, sd_map: dict):
    # 1. Tokyo Heavy December Rain Streaks on rainy street scenes
    if sid in ("S001", "S003", "S006", "S011", "S015", "S016", "S017", "S018", "S019", "S021", "S022", "S024", "S025", "S026", "S027", "S028", "S039", "S046", "S054", "S056"):
        rng = np.random.default_rng(int(sid[1:]) * 313)
        n_d = 125 if sid in ("S015", "S017", "S019", "S021", "S024", "S026") else 90
        x0s = rng.uniform(0, W + 240, n_d)
        y0s = rng.uniform(0, H, n_d)
        spds = rng.uniform(820, 1340, n_d)
        lens = rng.uniform(20, 44, n_d)
        ov = frame.copy()
        for i in range(n_d):
            y = (y0s[i] + local_t * spds[i]) % (H + 60) - 30
            x = (x0s[i] - local_t * spds[i] * 0.22) % (W + 240) - 120
            L = lens[i]
            cv2.line(ov, (int(x), int(y)), (int(x - L * 0.22), int(y + L)), (204, 214, 224), 1, cv2.LINE_AA)
        cv2.addWeighted(ov, 0.24, frame, 0.76, 0, frame)

    # 2. Vivid Crimson Road-Flare Flicker Glow (S001, S023 post-drop, S024, S025, S026)
    if sid in ("S001", "S023", "S024", "S025", "S026"):
        active = True
        if sid == "S023" and "S023" in sd_map:
            active = local_t >= sd_map["S023"]["local_end"] - 0.05
        if active:
            fl = 0.55 + 0.45 * math.sin(local_t * 14.0) * math.cos(local_t * 6.3)
            ov = np.zeros_like(frame)
            cx = int(W * 0.80) if sid == "S001" else (int(W * 0.48) if sid == "S026" else int(W * 0.52))
            cy = int(H * 0.68)
            cv2.circle(ov, (cx, cy), 320, (36, 48, 240), -1)
            ov = fast_glow_blur(ov, 88, 88)
            frame[:] = np.clip(frame.astype(np.float32) + ov.astype(np.float32) * (0.18 * fl), 0, 255).astype(np.uint8)

    # 3. Distant Police Red Rotating Beacon Glow (S028, S046)
    if sid in ("S028", "S046"):
        st = 0.5 + 0.5 * math.sin(local_t * 6.8)
        ov = np.zeros_like(frame)
        cv2.circle(ov, (int(W * 0.24), int(H * 0.52)), 280, (35, 42, 230), -1)
        ov = fast_glow_blur(ov, 90, 90)
        frame[:] = np.clip(frame.astype(np.float32) + ov.astype(np.float32) * (0.14 * st), 0, 255).astype(np.uint8)

    # 4. Cool desaturation during mid-shot silence drops (S023, S027, S042, S049)
    if sid in sd_map and sid in ("S023", "S027", "S042", "S049"):
        sd = sd_map[sid]
        if sd["local_start"] <= local_t <= sd["local_end"] + 0.10:
            g = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            frame[:] = cv2.addWeighted(cv2.merge([g, g, g]), 0.36, frame, 0.64, 0)


def compute_camera(sh: dict, local_t: float, sd_map: dict) -> tuple[float, float, float, float, float, float, str | None]:
    sid = sh["id"]
    dur = max(0.5, float(sh["dur"]))
    u = max(0.0, min(1.0, local_t / dur))
    prof, (fx1, fy1), (fx2, fy2) = SHOT_PROFILES.get(sid, ("subcut_3beat", (0.50, 0.50), (0.50, 0.50)))

    breathe_s = 0.004 * math.sin(local_t * 1.15)
    breathe_x = 2.4 * math.sin(local_t * 0.85)
    breathe_y = 1.8 * math.cos(local_t * 1.05)

    scale, dx, dy, rot = 1.0, 0.0, 0.0, 0.0
    fx, fy = fx1, fy1

    # --- 4-BEAT COLD-OPEN SENSORY MONTAGE (S001) ---
    if prof == "cold_open_s001":
        sd1 = sd_map.get("S001", {"local_start": 4.5, "local_end": 5.1})
        t0_d, t1_d = sd1["local_start"], sd1["local_end"]
        if local_t < t0_d * 0.52:
            scale = 1.00 + 0.06 * (local_t / max(0.2, t0_d * 0.52)) + breathe_s
            fx, fy = 0.50, 0.50
        elif local_t < t0_d:
            su = ease_out((local_t - t0_d * 0.52) / 0.24)
            scale = 1.32 + 0.06 * su + breathe_s
            fx, fy = fx1, fy1  # Tight on fake motorcycle cop & glowing red flare!
        elif local_t < t1_d:
            # 0.60s dead silence hold right after "without firing a single bullet."
            scale = 1.38
            fx, fy = fx1, fy1
        elif local_t < t1_d + 0.36:
            return 1.24, 0.0, 0.0, -1.5, 0.52, 0.52, "S023"  # Subliminal flash-cut: red road flare ignition!
        elif local_t < t1_d + 0.72:
            return 1.22, 0.0, 0.0, 1.4, 0.50, 0.48, "S024"   # Subliminal flash-cut: smoke & fleeing clerks!
        else:
            scale = 1.04 + 0.06 * ((local_t - (t1_d + 0.72)) / max(0.3, dur - (t1_d + 0.72))) + breathe_s
            fx, fy = 0.50, 0.52
        return scale, dx, dy, rot, fx, fy, None

    if prof in ("drop_s023", "drop_s027", "drop_stamp_s042", "drop_s049"):
        sd = sd_map.get(sid, {"local_start": dur * 0.50, "local_end": dur * 0.50 + 0.70})
        t0_d, t1_d = sd["local_start"], sd["local_end"]
        if local_t < t0_d:
            scale = 1.02 + 0.08 * (local_t / max(0.2, t0_d))
            fx, fy = fx1, fy1
        elif local_t < t1_d:
            scale = 1.18
            fx, fy = fx1, fy1
        else:
            dt = local_t - t1_d
            su = ease_out(dt / 0.24)
            scale = 1.18 + 0.20 * su + breathe_s
            fx, fy = fx2, fy2
            if dt < 0.28:
                amp = (9.0 if prof == "drop_stamp_s042" else 6.5) * math.exp(-dt * 11.0)
                dx = amp * math.sin(dt * 96.0)
                dy = amp * math.cos(dt * 108.0)
        return scale, dx, dy, rot, fx, fy, None

    if prof == "flare_shock_s024":
        # Impact / Flare Shock explicitly requested on S024!
        t1 = min(2.4, dur * 0.30)
        if local_t < t1:
            su = ease_out(local_t / 0.22)
            scale = 1.04 + 0.26 * su + breathe_s
            fx, fy = 0.50, 0.48
            if local_t < 0.36:
                amp = 8.5 * math.exp(-local_t * 9.0)
                dx = amp * math.sin(local_t * 102.0)
                dy = amp * math.cos(local_t * 114.0)
                rot = 1.0 * math.exp(-local_t * 8.5) * math.sin(local_t * 80.0)
        else:
            scale = 1.04 + 0.08 * ((local_t - t1) / max(0.2, dur - t1)) + breathe_s
            fx, fy = 0.50, 0.50
            dx, dy = breathe_x * 1.3, breathe_y * 1.3
        return scale, dx, dy, rot, fx, fy, None

    if prof == "epilogue_s056":
        return 1.14 - 0.14 * ease_io(u), 0.0, 0.0, 0.0, 0.50, 0.50, None

    if prof == "subcut_3beat":
        t1, t2 = min(2.9, dur * 0.30), min(6.1, dur * 0.66)
        if local_t < t1:
            scale, fx, fy = 1.00 + 0.03 * (local_t / max(0.1, t1)) + breathe_s, 0.50, 0.50
        elif local_t < t2:
            scale, fx, fy = 1.28 + 0.06 * ease_out((local_t - t1) / 0.24) + breathe_s, fx1, fy1
            dx, dy = breathe_x, breathe_y
        else:
            scale, fx, fy = 1.25 + 0.07 * ease_out((local_t - t2) / 0.26) + breathe_s, fx2, fy2
            dx, dy = -breathe_x, breathe_y
    elif prof in ("crane_tilt_up", "crane_tilt_down"):
        t1 = min(4.2, dur * 0.55)
        if local_t < t1:
            p = ease_io(local_t / max(0.1, t1))
            scale, fx, fy = 1.24, fx1 + (fx2 - fx1) * p, fy1 + (fy2 - fy1) * p
        else:
            scale, fx, fy = 1.24 - 0.23 * ease_out((local_t - t1) / 0.50) + breathe_s, 0.50, 0.50
    elif prof in ("track_pan_lr", "track_pan_rl"):
        t1 = min(5.0, dur * 0.62)
        if local_t < t1:
            p = ease_io(local_t / max(0.1, t1))
            scale, fx, fy = 1.24, fx1 + (fx2 - fx1) * p, fy1 + (fy2 - fy1) * p
        else:
            scale, fx, fy = 1.00 + 0.05 * ((local_t - t1) / max(0.2, dur - t1)) + breathe_s, 0.50, 0.50
    elif prof == "irony_pullout":
        t1, t2 = min(1.6, dur * 0.22), min(4.2, dur * 0.65)
        if local_t < t1:
            scale, fx, fy = 1.36 + breathe_s, fx1, fy1
        elif local_t < t2:
            scale, fx, fy = 1.36 - 0.35 * ease_io((local_t - t1) / max(0.2, t2 - t1)), fx1, fy1
        else:
            scale, fx, fy = 1.01 + 0.04 * ((local_t - t2) / max(0.2, dur - t2)) + breathe_s, 0.50, 0.50
    elif prof == "dutch_dread":
        t1 = min(3.6, dur * 0.45)
        if local_t < t1:
            p = local_t / max(0.1, t1)
            scale, rot, fx, fy = 1.02 + 0.14 * p, -2.0 * p, fx1, fy1
        else:
            su = ease_out((local_t - t1) / 0.26)
            scale, rot, fx, fy = 1.28 + 0.08 * su + breathe_s, 1.6 * su, fx2, fy2
            dx, dy = breathe_x * 1.2, breathe_y * 1.2
    else:  # snap_punch_cut
        t1 = min(2.4, dur * 0.35)
        if local_t < t1:
            scale, fx, fy = 1.00 + 0.03 * (local_t / max(0.1, t1)) + breathe_s, 0.50, 0.50
        else:
            scale, fx, fy = 1.03 + 0.30 * ease_out((local_t - t1) / 0.22) + breathe_s, fx1, fy1
            dx, dy = breathe_x, breathe_y

    return scale, dx, dy, rot, fx, fy, None


def warp_2k_to_1080p(plate_2k: np.ndarray, scale: float, dx: float, dy: float, rot_deg: float, fx: float, fy: float) -> np.ndarray:
    eff_s = (W / float(OW)) * scale
    cx_src = OW * (0.5 + (fx - 0.5) * min(1.0, max(0.0, (scale - 1.0) / 0.28)))
    cy_src = OH * (0.5 + (fy - 0.5) * min(1.0, max(0.0, (scale - 1.0) / 0.28)))
    hw, hh = (W * 0.5) / eff_s, (H * 0.5) / eff_s
    cx_src = max(hw + 4.0, min(OW - hw - 4.0, cx_src - dx / eff_s))
    cy_src = max(hh + 4.0, min(OH - hh - 4.0, cy_src - dy / eff_s))
    rad = math.radians(rot_deg)
    ca, sa = math.cos(rad) * eff_s, math.sin(rad) * eff_s
    M = np.array([[ca, -sa, W * 0.5 - (ca * cx_src - sa * cy_src)], [sa, ca, H * 0.5 - (sa * cx_src + ca * cy_src)]], dtype=np.float32)
    return cv2.warpAffine(plate_2k, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101)


def preview_overlays(rt: dict, sd_map: dict):
    tw, th = 480, 270
    grid = np.zeros((th * 2, tw * 4, 3), dtype=np.uint8)
    vig = make_vignette_u8(0.16)
    shots_by_id = {s["id"]: s for s in rt["shots"]}
    for idx, (sid, (txt, st0, hdur, style, rgb, ypos)) in enumerate(EDITORIAL_CAPTIONS.items()):
        sh = shots_by_id[sid]
        plate = load_shot_2k(sid)
        cap = prebake_editorial_caption(txt, style, rgb)
        lt = (sd_map[sid]["local_end"] + 0.5) if sid in ("S042", "S049") and sid in sd_map else (st0 + 0.6)
        sc, dx, dy, rot, fx, fy, _ = compute_camera(sh, lt, sd_map)
        fr = warp_2k_to_1080p(plate, sc, dx, dy, rot, fx, fy)
        apply_act_grade(fr, int(sid[1:]))
        fr = cv2.multiply(fr, vig, scale=1.0 / 255.0)
        blit_rgba(fr, cap, 0, ypos, 1.0)
        r, c = idx // 4, idx % 4
        grid[r * th:(r + 1) * th, c * tw:(c + 1) * tw] = cv2.resize(fr, (tw, th), interpolation=cv2.INTER_AREA)
    out_p = PROJ_DIR / "qa" / "preview_ep03_7_editorial_overlays.jpg"
    cv2.imwrite(str(out_p), grid, [int(cv2.IMWRITE_JPEG_QUALITY), 92])
    print(f"[Preview] Saved {out_p}", flush=True)


def render_chunk(args_tuple):
    chunk_idx, shot_list, sd_map, crf, out_mp4 = args_tuple
    vig_calm, vig_dark = make_vignette_u8(0.11), make_vignette_u8(0.17)
    cap_cache = {}
    for sh in shot_list:
        sid = sh["id"]
        if sid in EDITORIAL_CAPTIONS:
            txt, _, _, style, rgb, _ = EDITORIAL_CAPTIONS[sid]
            cap_cache[sid] = prebake_editorial_caption(txt, style, rgb)

    flash_plates = {}
    if any(sh["id"] == "S001" for sh in shot_list):
        flash_plates["S023"] = load_shot_2k("S023")
        flash_plates["S024"] = load_shot_2k("S024")

    cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-threads", "1",
        "-f", "rawvideo", "-vcodec", "rawvideo", "-pix_fmt", "bgr24",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "pipe:0",
        "-c:v", "libx264", "-preset", "medium", "-tune", "animation", "-crf", str(crf),
        "-pix_fmt", "yuv420p", "-g", "60", str(out_mp4)
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, creationflags=CNW)
    total_frames = 0

    for sh in shot_list:
        sid, snum = sh["id"], int(sh["id"][1:])
        plate_2k = load_shot_2k(sid)
        n_frames = max(1, int(round(sh["end"] * FPS)) - int(round(sh["start"] * FPS)))
        dur = float(sh["dur"])
        vig = vig_dark if (sh["stage"] in ("Stage 3", "Stage 4") or snum <= 5) else vig_calm

        for fi in range(n_frames):
            local_t = fi / float(FPS)
            scale, dx, dy, rot, fx, fy, ov_pid = compute_camera(sh, local_t, sd_map)
            src_plate = flash_plates[ov_pid] if (ov_pid and ov_pid in flash_plates) else plate_2k
            frame = warp_2k_to_1080p(src_plate, scale, dx, dy, rot, fx, fy)
            apply_act_grade(frame, snum)
            apply_cinema_vfx(frame, ov_pid or sid, local_t, dur, sd_map)
            frame = cv2.multiply(frame, vig, scale=1.0 / 255.0)

            if sid in cap_cache and ov_pid is None:
                _, st0, hdur, _, _, ypos = EDITORIAL_CAPTIONS[sid]
                if sid in ("S042", "S049") and sid in sd_map:
                    st0 = sd_map[sid]["local_end"] + 0.05
                dt = local_t - st0
                tot_vis = hdur + 0.50
                if 0.0 <= dt <= tot_vis:
                    a = min(1.0, dt / 0.25) * min(1.0, (tot_vis - dt) / 0.25)
                    blit_rgba(frame, cap_cache[sid], 0, ypos, a)

            if sid == "S056" and local_t > dur - 1.9:
                frame = np.clip(frame.astype(np.float32) * max(0.0, (dur - local_t) / 1.9), 0, 255).astype(np.uint8)

            proc.stdin.write(frame.tobytes())
            total_frames += 1

    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError(f"Chunk {chunk_idx} failed")
    return chunk_idx, total_frames, str(out_mp4)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--crf", type=int, default=22)
    ap.add_argument("--preview-overlays", action="store_true")
    args = ap.parse_args()

    t0 = time.time()
    rt = json.loads((PROJ_DIR / "retime_ep03.json").read_text(encoding="utf-8"))
    shots_by_id = {s["id"]: s for s in rt["shots"]}
    sd_map = {
        sd["shot_id"]: {**sd, "local_start": round(sd["start"] - shots_by_id[sd["shot_id"]]["start"], 3),
                        "local_end": round(sd["end"] - shots_by_id[sd["shot_id"]]["start"], 3)}
        for sd in rt["silence_drops"]
    }

    if args.preview_overlays:
        preview_overlays(rt, sd_map)
        return

    review_dir = PROJ_DIR / "review"
    temp_dir = PROJ_DIR / "work" / "chunks"
    review_dir.mkdir(parents=True, exist_ok=True)
    temp_dir.mkdir(parents=True, exist_ok=True)

    shots = rt["shots"]
    n_w = max(1, min(args.workers, 4))
    chunk_sz = math.ceil(len(shots) / n_w)
    tasks = [(wi, shots[wi * chunk_sz:(wi + 1) * chunk_sz], sd_map, args.crf, str(temp_dir / f"chunk_ep03_{wi}.mp4"))
             for wi in range(n_w) if shots[wi * chunk_sz:(wi + 1) * chunk_sz]]

    print(f"[RENDER 16:9 EP03] Launching {len(tasks)} CPU-safe workers (crf={args.crf}, ZERO burned-in subs)...", flush=True)
    chunk_files = []
    with ProcessPoolExecutor(max_workers=len(tasks)) as ex:
        for wi, nf, mp4_p in ex.map(render_chunk, tasks):
            print(f"  [Chunk {wi}] Done: {nf} frames -> {Path(mp4_p).name}", flush=True)
            chunk_files.append(mp4_p)

    concat_txt = temp_dir / "concat_list_ep03.txt"
    concat_txt.write_text("\n".join(f"file '{p}'" for p in chunk_files), encoding="utf-8")
    video_only = temp_dir / "video_only_ep03_1080p.mp4"
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "warning", "-threads", "4",
                    "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(video_only)],
                   check=True, creationflags=CNW)

    final_mp4 = review_dir / "EP_REBRAND03_tokyo_300m_yen_1968_16x9_1080p_30fps.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning", "-threads", "4",
        "-i", str(video_only), "-i", str(PROJ_DIR / "audio" / "master_ep03_final.wav"), "-i", str(THUMB_LOCK),
        "-map", "0:v:0", "-map", "1:a:0", "-map", "2:v:0",
        "-c:v:0", "copy",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-c:v:1", "png", "-disposition:v:1", "attached_pic",
        "-movflags", "+faststart", str(final_mp4)
    ], check=True, creationflags=CNW)
    print(f"[RENDER 16:9 EP03 DONE] {final_mp4.name} | {final_mp4.stat().st_size / 1048576:.2f} MB | {(time.time() - t0)/60:.1f} min", flush=True)


if __name__ == "__main__":
    main()
