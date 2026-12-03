"""Build ALL 4 Serialized Vertical 9:16 Videos (1080x1920 @ 30fps) for EP_REBRAND03 — V2 VIRAL DISPLAY TYPOGRAPHY.

Locked User Preferences Applied from First Pass:
- Bold stylized display typography: Anton.ttf + ArchivoBlack.ttf (ZERO plain default Windows Segoe UI!)
- ZERO "PART X / 4" spoiler badge anywhere in top header or End-Card!
- ZERO stray floating dots on End-Cards!
- Kinetic ALL-CAPS pop-in burned-in subtitles (thick black stroke, 3D offset shadow, gold/crimson impact keywords,
  elastic pop-in bounce 0.88 -> 1.05 -> 1.00; automatically hidden on End-Card so zero text duplication!)
- Bespoke obsidian End-Cards (giant Anton WAIT FOR PART 2/3/4 / FULL CASE COMPLETE + framed 2K teaser plate +
  crisp red YouTube play icon + bold WATCH FULL VIDEO ON YOUTUBE + bold gold LINK IN BIO button)
- Separate _captions.srt for each Part + ZERO-HORN Tokyo 1968 audio mastered to -14.0 LUFS, Post-AAC TP <= -1.2 dBFS!
"""
import argparse
import json
import math
import os
import re
import subprocess
import sys
import time
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_master_audio_ep03 as aud

SRC_DIR = Path(r"D:\Video Experiment\RESEARCH\EP_REBRAND03_tokyo_300m_yen_1968")
PROJ_DIR = Path(r"D:\Video Experiment\VIDEO ANIMASI\EP_REBRAND03_tokyo_300m_yen_1968")
SHORTS_VO_DIR = PROJ_DIR / "vo_shorts" / "clips_paced"
REVIEW_DIR = PROJ_DIR / "review"

FONT_ANTON = r"%USERPROFILE%\.gemini\config\skills\directing-stickman-videos\assets\fonts\Anton.ttf"
FONT_ARCHIVO = r"D:\Video Experiment\VIDEO ANIMASI\ep017_pay_with_sleep_b6\fonts\ArchivoBlack.ttf"

SW, SH = 1080, 1920
FPS = 30
SR = 48000
CNW = getattr(subprocess, "CREATE_NO_WINDOW", 0)

GOLD_WORDS = {
    "1968", "1975", "TOKYO", "JAPAN", "JAPAN'S", "300", "THREE", "HUNDRED", "MILLION", "YEN",
    "SEVEN", "TOSHIBA", "TOSHIBA'S", "NIPPON", "NISSAN", "YAMAHA", "COROLLA", "FUCHU",
    "120", "170,000", "SEVENTY", "THOUSAND", "TWO", "FIVE-HUNDRED-YEN", "MIDNIGHT", "INSURED",
    "BONUS", "DIRECT", "YOUTUBE", "BIO", "MINUTES", "PART", "FINALE",
}
CRIMSON_WORDS = {
    "FAKE", "COP", "STOLE", "BULLET", "BOMB", "THREAT", "HOAX", "TERRIFIED", "STOLEN",
    "UNSOLVED", "HEIST", "BOMBED", "FLARE", "SMOKE", "BLOW", "SPRINTED", "FOOLED",
    "DEAD", "GHOST", "FLAWED", "EXPIRED", "ARRESTED", "ROBBERY", "CRIMSON",
}

PARTS_CONFIG = [
    {
        "part_num": 1,
        "slug": "EP_REBRAND03_SHORT1_Part1_TheWarning_9x16",
        "h1": "THE FAKE COP WHO STOLE",
        "h2": "300 MILLION YEN IN 3 MINUTES",
        "endcard_title": "WAIT FOR PART 2",
        "endcard_plate": "S023",
        "endcard_sub": "NEXT: THE 3-MINUTE SMOKE FLARE TRICK",
        "bgm_stem": "doc_pulse_cold",
        "beats": [
            {"id": "P1-01", "plates": [("S001", 0.50, "zoom_in"), ("S002", 0.50, "snap")], "sfx": ["sub_impact", "trunk"]},
            {"id": "P1-02", "plates": [("S007", 0.50, "pan_lr"), ("S008", 0.50, "pan_rl")], "sfx": ["paper"]},
            {"id": "P1-03", "plates": [("S010", 0.52, "snap"), ("S012", 0.48, "zoom_out")], "sfx": ["envelope", "book"]},
            {"id": "P1-04", "plates": [("S013", 0.45, "dutch"), ("S014", 0.55, "zoom_in")], "sfx": ["spray"]},
            {"id": "P1-05", "plates": [("S015", 0.45, "pan_lr"), ("S017", 0.55, "snap")], "sfx": ["siren", "riser_short"]},
            {"id": "P1-06", "plates": [("S018", 1.00, "zoom_in")], "sfx": ["sub_drop"]},
        ],
    },
    {
        "part_num": 2,
        "slug": "EP_REBRAND03_SHORT2_Part2_SmokeFlareTrick_9x16",
        "h1": "HOW ONE ROAD FLARE EMPTIED",
        "h2": "A BANK CAR IN 3 MINUTES",
        "endcard_title": "WAIT FOR PART 3",
        "endcard_plate": "S029",
        "endcard_sub": "NEXT: 120 CLUES & 170,000 POLICE",
        "bgm_stem": "doc_dread_creep",
        "beats": [
            {"id": "P2-01", "plates": [("S018", 0.48, "dutch"), ("S019", 0.52, "snap")], "sfx": ["sub_impact"]},
            {"id": "P2-02", "plates": [("S020", 0.50, "pan_lr"), ("S021", 0.50, "pan_rl")], "sfx": ["keys"]},
            {"id": "P2-03", "plates": [("S022", 0.48, "zoom_in"), ("S023", 0.52, "snap")], "sfx": ["flare"]},
            {"id": "P2-04", "plates": [("S024", 1.00, "shake")], "sfx": ["hit_rev", "footsteps"]},
            {"id": "P2-05", "plates": [("S025", 0.50, "snap"), ("S026", 0.50, "zoom_out")], "sfx": ["car_door", "engine"]},
            {"id": "P2-06", "plates": [("S028", 1.00, "zoom_in")], "sfx": ["siren", "sub_drop"]},
        ],
    },
    {
        "part_num": 3,
        "slug": "EP_REBRAND03_SHORT3_Part3_120Clues_9x16",
        "h1": "170,000 POLICE & 120 CLUES",
        "h2": "STILL COULDN'T CATCH HIM",
        "endcard_title": "WAIT FOR PART 4",
        "endcard_plate": "S047",
        "endcard_sub": "FINALE: MIDNIGHT 1975 COUNTDOWN",
        "bgm_stem": "doc_pulse_cold",
        "beats": [
            {"id": "P3-01", "plates": [("S027", 0.48, "zoom_out"), ("S029", 0.52, "pan_lr")], "sfx": ["sub_impact", "slide"]},
            {"id": "P3-02", "plates": [("S030", 0.48, "snap"), ("S032", 0.52, "pan_lr")], "sfx": ["drawer"]},
            {"id": "P3-03", "plates": [("S034", 0.50, "snap"), ("S036", 0.50, "zoom_out")], "sfx": ["paper", "type_keys"]},
            {"id": "P3-04", "plates": [("S038", 0.48, "pan_rl"), ("S040", 0.52, "pan_lr")], "sfx": ["pencil"]},
            {"id": "P3-05", "plates": [("S042", 1.00, "shake")], "sfx": ["stamp", "sub_drop"]},
            {"id": "P3-06", "plates": [("S043", 1.00, "zoom_in")], "sfx": ["sting"]},
        ],
    },
    {
        "part_num": 4,
        "slug": "EP_REBRAND03_SHORT4_Part4_FinaleMidnight_9x16",
        "h1": "WHY NOBODY HATED TOKYO'S",
        "h2": "MOST FAMOUS BANK ROBBER",
        "endcard_title": "FULL CASE COMPLETE",
        "endcard_plate": "S055",
        "endcard_sub": "10-MINUTE DEEP DIVE OUT NOW",
        "bgm_stem": "doc_aftermath",
        "beats": [
            {"id": "P4-01", "plates": [("S043", 0.48, "zoom_in"), ("S046", 0.52, "pan_lr")], "sfx": ["sub_impact"]},
            {"id": "P4-02", "plates": [("S047", 0.50, "snap"), ("S048", 0.50, "zoom_out")], "sfx": ["clock_bell", "book"]},
            {"id": "P4-03", "plates": [("S049", 0.52, "pan_lr"), ("S050", 0.48, "snap")], "sfx": ["stamp"]},
            {"id": "P4-04", "plates": [("S051", 0.52, "pan_lr"), ("S052", 0.48, "zoom_in")], "sfx": ["type_keys"]},
            {"id": "P4-05", "plates": [("S055", 0.50, "snap"), ("S056", 0.50, "zoom_out")], "sfx": ["sub_impact"]},
            {"id": "P4-06", "plates": [("S056", 1.00, "zoom_out")], "sfx": ["book"]},
        ],
    },
]


def load_font(size: int, style: str = "anton"):
    cands = [FONT_ANTON, r"C:\Windows\Fonts\impact.ttf", r"C:\Windows\Fonts\ariblk.ttf"] if style == "anton" else [FONT_ARCHIVO, r"C:\Windows\Fonts\ariblk.ttf"]
    for c in cands:
        if os.path.exists(c):
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()


def ease_out(u: float) -> float:
    u = max(0.0, min(1.0, u))
    return 1.0 - (1.0 - u) ** 3.2


def unsharp_clean(bgr: np.ndarray) -> np.ndarray:
    return cv2.addWeighted(bgr, 1.34, cv2.GaussianBlur(bgr, (0, 0), 0.90), -0.34, 0)


def load_plate(sid: str) -> np.ndarray:
    im = cv2.imread(str(SRC_DIR / "shots" / f"{sid}.jpg"))
    if im is None:
        raise FileNotFoundError(f"Missing plate {sid}")
    return unsharp_clean(im)


def prebake_header_rgba(h1: str, h2: str) -> np.ndarray:
    """Bold centered 2-line Anton display header (ZERO 'PART X / 4' spoiler badge!)."""
    im = Image.new("RGBA", (SW * 2, 470), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    f_h1 = load_font(112, "anton")
    f_h2 = load_font(116, "anton")
    dr.rectangle([0, 0, SW * 2, 456], fill=(9, 11, 16, 245))
    dr.rectangle([0, 452, SW * 2, 460], fill=(238, 186, 72, 230))
    for ox, oy, col in [(6, 8, (0, 0, 0, 215)), (0, 0, (248, 246, 240, 255))]:
        dr.text((SW + ox, 152 + oy), h1, font=f_h1, fill=col, anchor="mm")
    for ox, oy, col in [(6, 8, (0, 0, 0, 215)), (0, 0, (255, 210, 76, 255))]:
        dr.text((SW + ox, 304 + oy), h2, font=f_h2, fill=col, anchor="mm")
    return np.array(im.resize((SW, 235), resample=Image.LANCZOS))


def prebake_custom_endcard(cfg: dict) -> np.ndarray:
    """Bespoke bold Anton + Archivo Black obsidian End-Card (ZERO PART X/4 badge, ZERO stray dots!)."""
    im = Image.new("RGBA", (SW * 2, SH * 2), (9, 11, 16, 255))
    glow = Image.new("RGBA", (SW * 2, SH * 2), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([SW - 950, 980, SW + 950, 2280], fill=(195, 130, 40, 42))
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(radius=140)))
    dr = ImageDraw.Draw(im)

    f_big = load_font(184, "anton")
    f_sub = load_font(54, "archivo")
    f_yt = load_font(62, "archivo")
    f_cta = load_font(86, "anton")

    title = cfg["endcard_title"]
    dr.text((SW + 10, 610 + 12), title, font=f_big, fill=(0, 0, 0, 225), anchor="mm")
    dr.text((SW, 610), title, font=f_big, fill=(255, 212, 74, 255), anchor="mm", stroke_width=6, stroke_fill=(14, 16, 22, 255))

    plate_rgb = cv2.cvtColor(load_plate(cfg["endcard_plate"]), cv2.COLOR_BGR2RGB)
    pw_box, ph_box = 1860, 1046
    px0, py0 = SW - pw_box // 2, 850
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([px0 - 10, py0 + 18, px0 + pw_box + 10, py0 + ph_box + 28], radius=24, fill=(0, 0, 0, 195))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(radius=30)))
    im.paste(Image.fromarray(plate_rgb).resize((pw_box, ph_box), resample=Image.LANCZOS), (px0, py0))
    dr = ImageDraw.Draw(im)
    dr.rectangle([px0, py0, px0 + pw_box, py0 + ph_box], outline=(245, 196, 78, 255), width=8)

    sub_txt = cfg["endcard_sub"]
    dr.text((SW + 4, 2022 + 5), sub_txt, font=f_sub, fill=(0, 0, 0, 210), anchor="mm")
    dr.text((SW, 2022), sub_txt, font=f_sub, fill=(242, 240, 234, 255), anchor="mm")

    yt_line = "WATCH FULL VIDEO ON YOUTUBE"
    yt_w = int(dr.textlength(yt_line, font=f_yt))
    icon_w, icon_h, gap = 112, 78, 32
    ix0, iy0 = SW - (icon_w + gap + yt_w) // 2, 2195
    dr.rounded_rectangle([ix0, iy0, ix0 + icon_w, iy0 + icon_h], radius=20, fill=(224, 34, 38, 255))
    dr.polygon([(ix0 + 44, iy0 + 21), (ix0 + 44, iy0 + 57), (ix0 + 78, iy0 + 39)], fill=(255, 255, 255, 255))
    dr.text((ix0 + icon_w + gap, iy0 + icon_h // 2), yt_line, font=f_yt, fill=(255, 255, 255, 255), anchor="lm")

    btn_w, btn_h = 660, 146
    bx0, by0 = SW - btn_w // 2, 2365
    dr.rounded_rectangle([bx0, by0, bx0 + btn_w, by0 + btn_h], radius=24, fill=(255, 210, 74, 255))
    dr.rounded_rectangle([bx0 + 6, by0 + 6, bx0 + btn_w - 6, by0 + btn_h - 6], radius=20, outline=(255, 242, 180, 220), width=4)
    dr.text((SW, by0 + btn_h // 2 + 2), "LINK IN BIO", font=f_cta, fill=(14, 16, 22, 255), anchor="mm")

    return cv2.cvtColor(np.array(im.convert("RGB").resize((SW, SH), resample=Image.LANCZOS)), cv2.COLOR_RGB2BGR)


def render_caption_rgba(text: str) -> np.ndarray:
    font = load_font(124, "anton")
    words = text.strip().upper().split()
    lines, cur = [], []
    for w in words:
        if cur and len(" ".join(cur + [w])) > 19:
            lines.append(cur); cur = [w]
        else:
            cur.append(w)
    if cur:
        lines.append(cur)
    lines = lines[:2]

    im = Image.new("RGBA", (SW * 2, 460), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sdr, dr = ImageDraw.Draw(sh), ImageDraw.Draw(im)
    line_h = 152
    start_y = 230 - int((len(lines) - 1) * line_h * 0.5)
    positions = []
    for li, wlist in enumerate(lines):
        sp = dr.textlength(" ", font=font) + 8
        widths = [dr.textlength(w, font=font) for w in wlist]
        x = (SW * 2 - (sum(widths) + sp * max(0, len(wlist) - 1))) * 0.5
        y = start_y + li * line_h
        for w, ww in zip(wlist, widths):
            positions.append((x, y, w))
            sdr.text((x + 8, y + 14), w, font=font, fill=(0, 0, 0, 220), anchor="lm")
            x += ww + sp

    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(radius=14.0)))
    dr = ImageDraw.Draw(im)
    for x, y, w in positions:
        base_w = re.sub(r"[^A-Za-z0-9'¥$:\-]", "", w).upper()
        col = (255, 92, 82, 255) if base_w in CRIMSON_WORDS else ((255, 214, 74, 255) if base_w in GOLD_WORDS else (255, 255, 255, 255))
        dr.text((x + 7, y + 9), w, font=font, fill=(6, 8, 12, 245), anchor="lm", stroke_width=12, stroke_fill=(6, 8, 12, 245))
        dr.text((x, y), w, font=font, fill=col, anchor="lm", stroke_width=10, stroke_fill=(10, 12, 18, 255))
    return np.array(im.resize((SW, 230), resample=Image.LANCZOS))


def blit_rgba_9x16(frame_bgr: np.ndarray, rgba: np.ndarray, x: int, y: int, alpha_mul: float = 1.0, scale_pop: float = 1.0):
    if alpha_mul <= 0.005:
        return
    if abs(scale_pop - 1.0) > 0.004:
        oh, ow = rgba.shape[:2]
        nw, nh = max(2, int(round(ow * scale_pop))), max(2, int(round(oh * scale_pop)))
        rgba = cv2.resize(rgba, (nw, nh), interpolation=cv2.INTER_CUBIC)
        x -= (nw - ow) // 2; y -= (nh - oh) // 2
    oh, ow = rgba.shape[:2]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(SW, x + ow), min(SH, y + oh)
    if x1 <= x0 or y1 <= y0:
        return
    sub = rgba[y0 - y:y1 - y, x0 - x:x1 - x]
    a = (sub[:, :, 3:4].astype(np.float32) / 255.0) * alpha_mul
    bgr = sub[:, :, [2, 1, 0]].astype(np.float32)
    frame_bgr[y0:y1, x0:x1] = np.clip(frame_bgr[y0:y1, x0:x1].astype(np.float32) * (1.0 - a) + bgr * a, 0, 255).astype(np.uint8)


def fmt_srt_time(sec: float) -> str:
    ms = int(round(max(0.0, sec) * 1000))
    h, r = divmod(ms, 3600000); m, r = divmod(r, 60000); s, ms = divmod(r, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def build_part(cfg: dict, cues_raw: dict, sfx_bank: dict, crf: int = 21):
    t0 = time.time()
    pnum, slug = cfg["part_num"], cfg["slug"]
    print(f"\n=== BUILDING SHORT EP03 PART {pnum}/4: {slug} ===", flush=True)

    timeline, t = [], 0.0
    for idx, b in enumerate(cfg["beats"]):
        vo = aud.hp(aud.read_wav_48k_mono(SHORTS_VO_DIR / f"{b['id']}.wav"), 72.0)
        vo = np.clip(vo * (0.204 / float(np.sqrt(np.mean(vo ** 2) + 1e-12))), -0.94, 0.94)
        vdur = len(vo) / float(SR)
        lead = 0.04 if idx == 0 else 0.14
        tail = 0.24 if idx < 5 else 0.85
        bdur = round(lead + vdur + tail, 3)
        timeline.append({**b, "vo": vo, "vo_dur": vdur, "lead": lead, "tail": tail,
                         "start": round(t, 3), "end": round(t + bdur, 3), "dur": bdur, "vo_start": round(t + lead, 3)})
        t += bdur

    tot_dur = round(t, 3)
    endcard_dur = 3.80
    endcard_start = round(tot_dur - endcard_dur, 3)

    abs_cues = []
    for b in timeline:
        for c in cues_raw.get(b["id"], {}).get("cues", []):
            cs = round(b["vo_start"] + float(c["start_s"]), 3)
            ce = round(min(tot_dur - 0.05, b["vo_start"] + float(c["end_s"])), 3)
            if ce > cs + 0.15:
                abs_cues.append({"start": cs, "end": ce, "text": c["text"]})

    srt_lines = [f"{i}\n{fmt_srt_time(c['start'])} --> {fmt_srt_time(c['end'])}\n{c['text']}\n" for i, c in enumerate(abs_cues, 1)]
    (REVIEW_DIR / f"{slug}_captions.srt").write_text("\n".join(srt_lines), encoding="utf-8")

    # Mix ZERO-HORN Tokyo 1968 audio with strict Post-AAC TP <= -1.2 dBFS ceiling
    tot_n = int(round(tot_dur * SR))
    vo_bus = np.zeros((tot_n, 2), dtype=np.float32)
    sfx_bus = np.zeros((tot_n, 2), dtype=np.float32)
    vo_act = np.zeros(tot_n, dtype=np.float32)

    for b in timeline:
        aud.place_stereo(vo_bus, np.stack([b["vo"], b["vo"]], axis=1), b["vo_start"], 1.0)
        i0 = max(0, int(round(b["vo_start"] * SR)))
        vo_act[i0:min(tot_n, i0 + len(b["vo"]))] = 1.0
        for si, sname in enumerate(b["sfx"]):
            if sname in sfx_bank:
                aud.place_stereo(sfx_bus, sfx_bank[sname], b["start"] + (0.04 if si == 0 else b["dur"] * 0.45), 0.72)

    aud.place_stereo(sfx_bus, sfx_bank["sub_impact"], endcard_start, 0.65)
    stem = aud.read_any_audio_48k_stereo(PROJ_DIR / "audio_tone" / "stems" / f"{cfg['bgm_stem']}.wav")
    bgm = np.tile(stem, ((tot_n // len(stem)) + 2, 1))[:tot_n]
    bgm *= (0.064 / float(np.sqrt(np.mean(bgm ** 2) + 1e-12)))

    step = 480
    va_s = vo_act[::step]
    kw = max(3, int(round(0.18 * SR / step)))
    kern = np.hanning(kw * 2 + 1).astype(np.float32); kern /= kern.sum()
    sm_va = np.interp(np.arange(tot_n), np.arange(len(va_s)) * step,
                      np.convolve(np.pad(va_s, kw, mode="edge"), kern, mode="valid")[:len(va_s)]).astype(np.float32)
    bgm *= (0.95 - 0.48 * sm_va)[:, None]

    bed = aud.make_clean_loop(PROJ_DIR / "sfx" / ("bed_tokyo_rain.wav" if pnum in (1, 2) else "bed_police_room.wav"), tot_n, 0.012)
    fo = min(int(0.65 * SR), tot_n // 5)
    bgm[-fo:] *= np.linspace(1.0, 0.0, fo)[:, None]
    bed[-fo:] *= np.linspace(1.0, 0.0, fo)[:, None]

    mix = vo_bus + bgm + bed + sfx_bus * 0.78
    pk = float(np.max(np.abs(mix)))
    if pk > 0.96:
        mix *= (0.94 / pk)

    raw_wav = PROJ_DIR / "audio" / f"short_p{pnum}_raw.wav"
    fin_wav = PROJ_DIR / "audio" / f"short_p{pnum}_final.wav"
    aud.write_stereo_wav(mix, raw_wav)
    aud.master_two_pass_loudnorm(raw_wav, fin_wav, target_lufs=-14.0, target_tp=-2.2)

    endcard_bgr = prebake_custom_endcard(cfg)
    cv2.imwrite(str(REVIEW_DIR / f"SHORTS_EP03_ENDCARD_P{pnum}.png"), endcard_bgr)

    plate_cache, bg_cache = {}, {}
    for b in timeline:
        for pid, _, _ in b["plates"]:
            if pid not in plate_cache:
                p_bgr = load_plate(pid)
                plate_cache[pid] = p_bgr
                bg_cache[pid] = (cv2.GaussianBlur(cv2.resize(p_bgr, (SW, SH), interpolation=cv2.INTER_AREA), (0, 0), 36, 36).astype(np.float32) * 0.25).astype(np.uint8)

    header_rgba = prebake_header_rgba(cfg["h1"], cfg["h2"])
    cap_cache = {c["text"]: render_caption_rgba(c["text"]) for c in abs_cues}

    segs = []
    for b in timeline:
        sub_t = b["start"]
        for pid, frac, mode in b["plates"]:
            s_end = min(endcard_start, sub_t + b["dur"] * frac)
            if s_end > sub_t + 0.05:
                segs.append({"pid": pid, "start": sub_t, "end": s_end, "mode": mode})
            sub_t += b["dur"] * frac

    vid_tmp = PROJ_DIR / "work" / f"short_p{pnum}_video.mp4"
    proc = subprocess.Popen([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-threads", "4",
        "-f", "rawvideo", "-vcodec", "rawvideo", "-pix_fmt", "bgr24",
        "-s", f"{SW}x{SH}", "-r", str(FPS), "-i", "pipe:0",
        "-c:v", "libx264", "-preset", "medium", "-tune", "animation", "-crf", str(crf),
        "-pix_fmt", "yuv420p", "-g", "60", str(vid_tmp)
    ], stdin=subprocess.PIPE, creationflags=CNW)

    n_frames = int(round(tot_dur * FPS))
    vp_y, vp_h = 235, 1020

    for fi in range(n_frames):
        gt = fi / float(FPS)
        if gt >= endcard_start:
            lt = gt - endcard_start
            sc = 1.00 + 0.032 * min(1.0, lt / max(0.1, endcard_dur))
            M = cv2.getRotationMatrix2D((SW * 0.5, SH * 0.45), 0.0, sc)
            frame = cv2.warpAffine(endcard_bgr, M, (SW, SH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        else:
            seg = segs[-1]
            for s in segs:
                if s["start"] <= gt < s["end"]:
                    seg = s; break
            pid, lt = seg["pid"], max(0.0, gt - seg["start"])
            u = min(1.0, lt / max(0.2, seg["end"] - seg["start"]))
            mode = seg["mode"]

            frame = bg_cache[pid].copy()
            pl = plate_cache[pid]
            ph, pw = pl.shape[:2]

            scale, fx, fy, dx, dy, rot = 1.06, 0.50, 0.50, 0.0, 0.0, 0.0
            if mode == "zoom_in":
                scale, dx = 1.04 + 0.14 * ease_out(u) + 0.06 * u, 5.0 * math.sin(lt * 1.1)
            elif mode == "zoom_out":
                scale, dx = 1.24 - 0.14 * ease_out(u) - 0.05 * u, 5.0 * math.cos(lt * 1.1)
            elif mode == "pan_lr":
                scale, fx = 1.18, 0.36 + 0.28 * u
            elif mode == "pan_rl":
                scale, fx = 1.18, 0.64 - 0.28 * u
            elif mode == "snap":
                scale, dx = 1.04 + 0.18 * ease_out(min(1.0, lt / 0.28)) + 0.06 * u, 4.5 * math.sin(lt * 1.2)
            elif mode == "dutch":
                scale, rot = 1.12 + 0.10 * u, -1.8 + 2.4 * u
            elif mode == "shake":
                scale = 1.10 + 0.14 * ease_out(min(1.0, lt / 0.24)) + 0.06 * u
                if lt < 0.75:
                    amp = 9.5 * math.exp(-lt * 4.5)
                    dx, dy, rot = amp * math.sin(lt * 95.0), amp * math.cos(lt * 108.0), 1.1 * math.exp(-lt * 4.5) * math.sin(lt * 76.0)
                else:
                    dx = 4.5 * math.sin(lt * 1.2)

            base_s = max(SW / float(pw), vp_h / float(ph)) * scale
            cx = max((SW * 0.5) / base_s + 2, min(pw - (SW * 0.5) / base_s - 2, pw * fx - dx / base_s))
            cy = max((vp_h * 0.5) / base_s + 2, min(ph - (vp_h * 0.5) / base_s - 2, ph * fy - dy / base_s))
            rad = math.radians(rot)
            ca, sa = math.cos(rad) * base_s, math.sin(rad) * base_s
            M = np.array([[ca, -sa, SW * 0.5 - (ca * cx - sa * cy)], [sa, ca, vp_h * 0.5 - (sa * cx + ca * cy)]], dtype=np.float32)
            frame[vp_y:vp_y + vp_h, 0:SW] = cv2.warpAffine(pl, M, (SW, vp_h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101)
            cv2.line(frame, (0, vp_y + vp_h), (SW, vp_y + vp_h), (74, 210, 255), 3)
            blit_rgba_9x16(frame, header_rgba, 0, 0, 1.0)

            for c in abs_cues:
                if c["start"] <= gt <= c["end"]:
                    age, rem = gt - c["start"], c["end"] - gt
                    a = min(1.0, age / 0.06) * min(1.0, rem / 0.06)
                    pop = (0.88 + 0.17 * (age / 0.08)) if age < 0.08 else ((1.05 - 0.05 * ((age - 0.08) / 0.06)) if age < 0.14 else 1.00)
                    blit_rgba_9x16(frame, cap_cache[c["text"]], 0, 1290, max(0.0, a), scale_pop=pop)
                    break

        proc.stdin.write(frame.tobytes())

    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError(f"Short EP03 P{pnum} failed")

    final_mp4 = REVIEW_DIR / f"{slug}.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning", "-threads", "4",
        "-i", str(vid_tmp), "-i", str(fin_wav),
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart", str(final_mp4)
    ], check=True, creationflags=CNW)
    print(f"  [DONE P{pnum}] {final_mp4.name} | {tot_dur:.2f}s | {final_mp4.stat().st_size / 1048576:.2f} MB | {time.time() - t0:.1f}s", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--parts", nargs="*", type=int, default=[1, 2, 3, 4])
    ap.add_argument("--crf", type=int, default=21)
    args = ap.parse_args()

    REVIEW_DIR.mkdir(parents=True, exist_ok=True)
    cues_raw = json.loads((PROJ_DIR / "qa" / "synced_human_cues_ep03.json").read_text(encoding="utf-8"))
    SFX_DIR, FILM_KIT = PROJ_DIR / "sfx", PROJ_DIR / "sfx" / "film_kit"
    sfx_bank = {
        "sub_drop":    aud.load_sfx(SFX_DIR / "sub_drop_deep.wav", 1.2, 0.68),
        "sub_impact":  aud.load_sfx(SFX_DIR / "sub_impact.wav", 0.4, 0.66),
        "riser_short": aud.load_sfx(SFX_DIR / "tension_riser_short.wav", 1.5, 0.48),
        "hit_rev":     aud.load_sfx(SFX_DIR / "hit_revelation.wav", 0.6, 0.64),
        "whoosh_soft": aud.load_sfx(FILM_KIT / "whoosh_soft.wav", 0.45, 0.36),
        "sting":       aud.load_sfx(FILM_KIT / "sting.wav", 0.9, 0.46),
        "slide":       aud.load_sfx(FILM_KIT / "slide.wav", 0.35, 0.38),
        "envelope":    aud.load_sfx(SFX_DIR / "envelope_rip.wav", 1.1, 0.50),
        "paper":       aud.load_sfx(SFX_DIR / "paper_rustle.wav", 1.1, 0.42),
        "pencil":      aud.load_sfx(SFX_DIR / "pencil_write.wav", 1.5, 0.38),
        "spray":       aud.load_sfx(SFX_DIR / "spray_aerosol.wav", 1.8, 0.52),
        "flare":       aud.load_sfx(SFX_DIR / "flare_ignite.wav", 2.8, 0.68),
        "car_door":    aud.load_sfx(SFX_DIR / "car_door_shut.wav", 0.8, 0.56),
        "engine":      aud.load_sfx(SFX_DIR / "engine_idle.wav", 2.2, 0.46),
        "trunk":       aud.load_sfx(SFX_DIR / "trunk_latch.wav", 1.1, 0.44),
        "drawer":      aud.load_sfx(SFX_DIR / "drawer_wood.wav", 1.3, 0.50),
        "stamp":       aud.load_sfx(SFX_DIR / "stamp_withdrawn.wav", 0.5, 0.62),
        "book":        aud.load_sfx(SFX_DIR / "book_close.wav", 0.7, 0.52),
        "type_keys":   aud.load_sfx(SFX_DIR / "type_keys.wav", 1.6, 0.42),
        "footsteps":   aud.load_sfx(SFX_DIR / "footsteps_run.wav", 2.0, 0.48),
        "siren":       aud.load_sfx(SFX_DIR / "distant_siren.wav", 2.4, 0.34),
        "clock_bell":  aud.load_sfx(SFX_DIR / "clock_strike.wav", 1.5, 0.52),
        "keys":        aud.load_sfx(SFX_DIR / "keys_jingle.wav", 1.3, 0.40),
    }
    for cfg in PARTS_CONFIG:
        if cfg["part_num"] in args.parts:
            build_part(cfg, cues_raw, sfx_bank, crf=args.crf)


if __name__ == "__main__":
    main()
