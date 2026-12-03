"""Build EP_REBRAND03 (Tokyo 300M Yen Heist 1968) ZERO-HORN Neo-Noir Master Audio (48kHz Stereo, -14.0 LUFS, TP <= -1.0 dBFS).

Features:
- 100% Verified Clean Earshot SFX & Room-Tone Beds (ZERO car horns!)
- 4 Minimalist Tokyo Neo-Noir Tone.js Stems with Dynamic Emotional Automation
- ALL 5 Mandatory Surgical Silence Drops:
  1. S001 (0.60s after "without firing a single bullet.")
  2. S023 (0.70s right before red highway smoke flare hiss!)
  3. S027 (0.70s right before "Nobody saw the switch.")
  4. S042 (0.70s right after "Then police discovered a devastating flaw." + Withdrawn stamp!)
  5. S049 (0.80s right after "because the bank's cash was fully insured.")
- Exports 20s Opening & 20s Smoke-Flare Heist Climax audition WAVs for direct ear verification before video render!
"""
import json
import subprocess
import wave
from pathlib import Path

import numpy as np
from scipy.signal import butter, filtfilt, resample_poly

PROJ_DIR = Path(r"D:\Video Experiment\VIDEO ANIMASI\EP_REBRAND03_tokyo_300m_yen_1968")
CLIPS_DIR = PROJ_DIR / "vo" / "clips_paced"
SFX_DIR = PROJ_DIR / "sfx"
FILM_KIT = SFX_DIR / "film_kit"
SR = 48000
CNW = getattr(subprocess, "CREATE_NO_WINDOW", 0)


def hp(sig: np.ndarray, cutoff: float) -> np.ndarray:
    b, a = butter(2, cutoff / (SR * 0.5), btype="high")
    return filtfilt(b, a, sig).astype(np.float32)


def read_wav_48k_mono(p: Path) -> np.ndarray:
    with wave.open(str(p), "rb") as wf:
        sr, nch = wf.getframerate(), wf.getnchannels()
        arr = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    if nch > 1:
        arr = arr.reshape(-1, nch).mean(axis=1)
    if sr != SR:
        g = int(np.gcd(SR, sr))
        arr = resample_poly(arr, SR // g, sr // g).astype(np.float32)
    return arr


def read_any_audio_48k_stereo(p: Path) -> np.ndarray:
    r = subprocess.run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-threads", "2",
        "-i", str(p), "-ar", str(SR), "-ac", "2", "-f", "f32le", "pipe:1"
    ], capture_output=True, check=True, creationflags=CNW)
    return np.frombuffer(r.stdout, dtype=np.float32).reshape(-1, 2).copy()


def write_stereo_wav(arr: np.ndarray, out_p: Path):
    out_p.parent.mkdir(parents=True, exist_ok=True)
    pcm = np.clip(arr * 32767.0, -32768, 32767).astype(np.int16).tobytes()
    with wave.open(str(out_p), "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes(pcm)


def place_stereo(bus: np.ndarray, sig: np.ndarray, start_s: float, gain: float = 1.0):
    i0 = int(round(start_s * SR))
    if i0 >= len(bus):
        return
    src_off = 0
    if i0 < 0:
        src_off, i0 = -i0, 0
    if src_off >= len(sig):
        return
    L = min(len(bus) - i0, len(sig) - src_off)
    if L > 0:
        bus[i0:i0 + L] += sig[src_off:src_off + L] * gain


def apply_silence_drop(bus: np.ndarray, t0: float, t1: float, fade_s: float = 0.030):
    s0, s1 = max(0, int(round(t0 * SR))), min(len(bus), int(round(t1 * SR)))
    if s1 <= s0:
        return
    f = min(int(fade_s * SR), (s1 - s0) // 3)
    if f > 0:
        bus[s0:s0 + f] *= np.linspace(1.0, 0.0, f)[:, None]
        bus[s0 + f:s1 - f] = 0.0
        bus[s1 - f:s1] *= np.linspace(0.0, 1.0, f)[:, None]
    else:
        bus[s0:s1] = 0.0


def load_sfx(p: Path, max_s: float = 0.0, target_peak: float = 0.60, trim_silence: bool = True) -> np.ndarray:
    arr = read_any_audio_48k_stereo(p)
    if trim_silence:
        mono = np.abs(arr).mean(axis=1)
        pk = float(np.max(mono)) + 1e-9
        act = np.where(mono > pk * 0.025)[0]
        if len(act) > 0:
            arr = arr[max(0, int(act[0] - 0.010 * SR)):min(len(arr), int(act[-1] + 0.08 * SR))]
    if max_s > 0 and len(arr) > int(max_s * SR):
        arr = arr[:int(max_s * SR)].copy()
    pk = float(np.max(np.abs(arr))) + 1e-9
    arr = arr * (target_peak / pk)
    fade = min(int(0.018 * SR), len(arr) // 5)
    if fade > 0:
        arr[:fade] *= np.linspace(0.0, 1.0, fade)[:, None]
        arr[-fade:] *= np.linspace(1.0, 0.0, fade)[:, None]
    return arr.astype(np.float32)


def make_clean_loop(p: Path, tot_n: int, target_rms: float = 0.014) -> np.ndarray:
    arr = read_any_audio_48k_stereo(p)
    xf = min(int(0.5 * SR), len(arr) // 4)
    if xf > 0 and len(arr) > xf * 2:
        body = arr[:-xf].copy()
        w = np.linspace(0.0, 1.0, xf)[:, None]
        body[:xf] = body[:xf] * w + arr[-xf:] * (1.0 - w)
        arr = body
    rms = float(np.sqrt(np.mean(arr ** 2) + 1e-12))
    arr = arr * (target_rms / rms)
    return np.tile(arr, ((tot_n // len(arr)) + 2, 1))[:tot_n].astype(np.float32)


def master_two_pass_loudnorm(raw_wav: Path, final_wav: Path, target_lufs: float = -14.0, target_tp: float = -1.8):
    r1 = subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-threads", "4", "-i", str(raw_wav),
        "-af", f"highpass=f=32,lowpass=f=16500,loudnorm=I={target_lufs}:TP={target_tp}:LRA=7:print_format=json",
        "-f", "null", "-"
    ], capture_output=True, text=True, check=True, creationflags=CNW)
    s = r1.stderr
    m = json.loads(s[s.rfind("{"):s.rfind("}") + 1])
    af2 = (
        f"highpass=f=32,lowpass=f=16500,"
        f"loudnorm=I={target_lufs}:TP={target_tp}:LRA=7:linear=true:"
        f"measured_I={m['input_i']}:measured_LRA={m['input_lra']}:"
        f"measured_TP={m['input_tp']}:measured_thresh={m['input_thresh']}:"
        f"offset={m['target_offset']},alimiter=limit=0.76:attack=0.5:release=35:level=disabled"
    )
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-threads", "4",
        "-i", str(raw_wav), "-af", af2, "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(final_wav)
    ], check=True, creationflags=CNW)
    r3 = subprocess.run([
        "ffmpeg", "-hide_banner", "-threads", "2", "-i", str(final_wav),
        "-af", "loudnorm=I=-14:TP=-1.0:LRA=7:print_format=json", "-f", "null", "-"
    ], capture_output=True, text=True, check=True, creationflags=CNW)
    s3 = r3.stderr
    m3 = json.loads(s3[s3.rfind("{"):s3.rfind("}") + 1])
    print(f"[Master] {final_wav.name} -> I={m3['input_i']} LUFS | TP={m3['input_tp']} dBFS | LRA={m3['input_lra']} LU", flush=True)
    return m3


def main():
    rt = json.loads((PROJ_DIR / "retime_ep03.json").read_text(encoding="utf-8"))
    tot_dur = float(rt["total_duration"])
    tot_n = int(round(tot_dur * SR))

    vo_bus = np.zeros((tot_n, 2), dtype=np.float32)
    bed_bus = np.zeros((tot_n, 2), dtype=np.float32)
    sfx_bus = np.zeros((tot_n, 2), dtype=np.float32)
    impact_bus = np.zeros((tot_n, 2), dtype=np.float32)
    vo_active = np.zeros(tot_n, dtype=np.float32)

    shots = {}
    for sh in rt["shots"]:
        sid = sh["id"]
        shots[sid] = sh
        arr = hp(read_wav_48k_mono(CLIPS_DIR / f"{sid}.wav"), 72.0)
        rms = float(np.sqrt(np.mean(arr ** 2) + 1e-12))
        arr = np.clip(arr * (0.200 / rms), -0.94, 0.94)
        place_stereo(vo_bus, np.stack([arr, arr], axis=1), sh["vo_start"], 1.0)
        i0 = max(0, int(round(sh["vo_start"] * SR)))
        vo_active[i0:min(tot_n, i0 + len(arr))] = 1.0

    for sd in rt["silence_drops"]:
        vo_active[max(0, int(round(sd["start"] * SR))):min(tot_n, int(round(sd["end"] * SR)))] = 0.0

    bgm_raw = read_any_audio_48k_stereo(PROJ_DIR / "audio" / "bgm_tone_ep03_raw.wav")[:tot_n]
    if len(bgm_raw) < tot_n:
        bgm_raw = np.pad(bgm_raw, ((0, tot_n - len(bgm_raw)), (0, 0)))
    bgm = bgm_raw * (0.066 / float(np.sqrt(np.mean(bgm_raw ** 2) + 1e-12)))

    step = 480
    va_sub = vo_active[::step]
    k_w = max(3, int(round(0.20 * SR / step)))
    kern = np.hanning(k_w * 2 + 1).astype(np.float32); kern /= kern.sum()
    sm_vo = np.interp(np.arange(tot_n), np.arange(len(va_sub)) * step,
                      np.convolve(np.pad(va_sub, k_w, mode="edge"), kern, mode="valid")[:len(va_sub)]).astype(np.float32)
    duck = 0.92 - 0.50 * sm_vo

    act_env = np.ones(tot_n, dtype=np.float32)
    for sh in rt["shots"]:
        n = int(sh["id"][1:])
        i0, i1 = max(0, int(round(sh["start"] * SR))), min(tot_n, int(round(sh["end"] * SR)))
        if n <= 5: g = 0.88
        elif n <= 14: g = 0.54
        elif n <= 26: g = 1.12  # Act 2 3-minute smoke-flare heist!
        elif n <= 37: g = 0.84
        elif n <= 47: g = 1.04  # Act 4 flawed sketch & 7-year clock
        elif n <= 55: g = 0.68
        else: g = 0.52
        act_env[i0:i1] = g

    ae_sub = act_env[::step]
    kw2 = max(3, int(round(0.60 * SR / step)))
    k2 = np.hanning(kw2 * 2 + 1).astype(np.float32); k2 /= k2.sum()
    act_env_sm = np.interp(np.arange(tot_n), np.arange(len(ae_sub)) * step,
                           np.convolve(np.pad(ae_sub, kw2, mode="edge"), k2, mode="valid")[:len(ae_sub)]).astype(np.float32)
    bgm *= (duck * act_env_sm)[:, None]

    beds = {
        "rain":     make_clean_loop(SFX_DIR / "bed_tokyo_rain.wav", tot_n, 0.016),
        "umbrella": make_clean_loop(SFX_DIR / "bed_rain_umbrella.wav", tot_n, 0.016),
        "room":     make_clean_loop(SFX_DIR / "bed_police_room.wav", tot_n, 0.011),
        "clock":    make_clean_loop(SFX_DIR / "bed_wall_clock.wav", tot_n, 0.014),
        "bank":     make_clean_loop(SFX_DIR / "bed_bank_murmur.wav", tot_n, 0.011),
        "wind":     make_clean_loop(SFX_DIR / "bed_dusk_wind.wav", tot_n, 0.012),
    }

    def pick_bed(sh: dict) -> tuple[str, float]:
        sid, pl = sh["id"], sh["place"]
        if sid in ("S043", "S044", "S047"):
            return "clock", 1.15
        if sid in ("S015", "S016", "S017", "S018", "S019", "S021", "S022", "S023", "S024", "S025", "S026"):
            return "umbrella", 1.10
        if sid in ("S001", "S003", "S006", "S011", "S027", "S028", "S039", "S046", "S054", "S056"):
            return "rain", 1.05
        if pl == "P3":
            return "bank", 0.80
        if pl == "P6":
            return "room", 0.45
        return "room", 0.80

    bed_env = {k: np.zeros(tot_n, dtype=np.float32) for k in beds}
    for sh in rt["shots"]:
        bk, bg = pick_bed(sh)
        bed_env[bk][max(0, int(round(sh["start"] * SR))):min(tot_n, int(round(sh["end"] * SR)))] = bg
    kw_b = max(3, int(round(0.30 * SR / step)))
    kb = np.hanning(kw_b * 2 + 1).astype(np.float32); kb /= kb.sum()
    for bk, loop in beds.items():
        es = bed_env[bk][::step]
        bed_bus += loop * np.interp(np.arange(tot_n), np.arange(len(es)) * step,
                                    np.convolve(np.pad(es, kw_b, mode="edge"), kb, mode="valid")[:len(es)])[:, None]

    # Load verified clean Tokyo 1968 foley & thriller cues
    def pick_or(name: str, fallback: str, max_s: float = 0.0, peak: float = 0.60):
        p = SFX_DIR / f"{name}.wav"
        if not p.exists():
            p = FILM_KIT / f"{fallback}.wav"
        return load_sfx(p, max_s, peak)

    S = {
        "sub_drop":   load_sfx(SFX_DIR / "sub_drop_deep.wav", 1.2, 0.70),
        "sub_impact": load_sfx(SFX_DIR / "sub_impact.wav", 0.4, 0.68),
        "sub_swell":  load_sfx(SFX_DIR / "sub_swell.wav", 2.8, 0.54),
        "riser_long": load_sfx(SFX_DIR / "tension_riser_long.wav", 3.4, 0.54),
        "riser_short":load_sfx(SFX_DIR / "tension_riser_short.wav", 1.5, 0.48),
        "hit_rev":    load_sfx(SFX_DIR / "hit_revelation.wav", 0.6, 0.66),
        "heartbeat":  load_sfx(SFX_DIR / "heartbeat_thump.wav", 4.0, 0.54),
        "whoosh":     load_sfx(FILM_KIT / "whoosh.wav", 0.4, 0.40),
        "whoosh_soft":load_sfx(FILM_KIT / "whoosh_soft.wav", 0.45, 0.36),
        "sting":      load_sfx(FILM_KIT / "sting.wav", 0.9, 0.48),
        "tick":       load_sfx(FILM_KIT / "tick.wav", 0.12, 0.36),
        "slide":      load_sfx(FILM_KIT / "slide.wav", 0.35, 0.38),
        "envelope":   load_sfx(SFX_DIR / "envelope_rip.wav", 1.1, 0.50),
        "paper":      load_sfx(SFX_DIR / "paper_rustle.wav", 1.1, 0.42),
        "pencil":     load_sfx(SFX_DIR / "pencil_write.wav", 1.6, 0.36),
        "spray":      pick_or("spray_aerosol", "whoosh_soft", 1.8, 0.46),
        "flare":      pick_or("flare_ignite", "riser", 3.0, 0.72),
        "match":      pick_or("match_light", "tick", 1.1, 0.64),
        "car_door":   pick_or("car_door_shut", "pop", 0.8, 0.58),
        "engine":     pick_or("engine_idle", "whoosh", 2.4, 0.48),
        "trunk":      load_sfx(SFX_DIR / "trunk_latch.wav", 1.2, 0.46),
        "drawer":     load_sfx(SFX_DIR / "drawer_wood.wav", 1.4, 0.52),
        "stamp":      load_sfx(SFX_DIR / "stamp_withdrawn.wav", 0.5, 0.64),
        "book":       load_sfx(SFX_DIR / "book_close.wav", 0.7, 0.54),
        "lamp":       load_sfx(SFX_DIR / "lamp_switch.wav", 0.25, 0.48),
        "type_keys":  load_sfx(SFX_DIR / "type_keys.wav", 1.6, 0.42),
        "footsteps":  pick_or("footsteps_run", "slide", 2.0, 0.48),
        "siren":      pick_or("distant_siren", "sting", 2.6, 0.32),
        "clock_bell": pick_or("clock_strike", "sting", 1.8, 0.54),
        "keys":       load_sfx(SFX_DIR / "keys_jingle.wav", 1.3, 0.40),
        "crumple":    load_sfx(SFX_DIR / "paper_crumple.wav", 1.2, 0.40),
    }

    sd_by_shot = {sd["shot_id"]: sd for sd in rt["silence_drops"]}

    # Act 0 — Cold Open
    place_stereo(impact_bus, S["sub_impact"], 0.00, 0.48)
    sd1 = sd_by_shot["S001"]
    place_stereo(impact_bus, S["sub_drop"], sd1["end"] + 0.02, 0.64)
    place_stereo(sfx_bus, S["trunk"], shots["S002"]["start"] + 0.8, 0.46)
    place_stereo(impact_bus, S["hit_rev"], shots["S004"]["start"] + 0.05, 0.58)
    place_stereo(impact_bus, S["sting"], shots["S005"]["vo_end"] - 1.4, 0.46)

    # Act 1 — Routine & Bomb Threat Bait
    place_stereo(sfx_bus, S["paper"], shots["S006"]["start"] + 1.4, 0.36)
    place_stereo(sfx_bus, S["trunk"], shots["S008"]["start"] + 1.8, 0.44)
    place_stereo(sfx_bus, S["tick"], shots["S009"]["start"] + 0.8, 0.42)
    place_stereo(sfx_bus, S["envelope"], shots["S010"]["start"] + 1.4, 0.56)
    place_stereo(sfx_bus, S["book"], shots["S012"]["start"] + 1.2, 0.46)
    place_stereo(sfx_bus, S["spray"], shots["S014"]["start"] + 2.2, 0.56)

    # Act 2 — 3 Minutes in the Rain (Smoke Flare Heist Climax!)
    place_stereo(sfx_bus, S["car_door"], shots["S015"]["start"] + 2.2, 0.50)
    place_stereo(sfx_bus, S["engine"], shots["S016"]["start"] + 1.2, 0.42)
    place_stereo(impact_bus, S["riser_short"], shots["S017"]["start"] - 0.8, 0.42)
    place_stereo(sfx_bus, S["siren"], shots["S017"]["start"] + 0.5, 0.36)
    place_stereo(impact_bus, S["sub_impact"], shots["S019"]["start"] + 0.05, 0.58)
    place_stereo(sfx_bus, S["keys"], shots["S021"]["start"] + 2.5, 0.46)
    place_stereo(sfx_bus, S["heartbeat"], shots["S022"]["start"] + 0.6, 0.56)

    # S023: 0.70s DEAD SILENCE -> SHARP MATCH STRIKE + ROAD FLARE IGNITION & HISS!
    sd23 = sd_by_shot["S023"]
    place_stereo(impact_bus, S["match"], sd23["end"] - 0.14, 0.76)
    place_stereo(impact_bus, S["flare"], sd23["end"] + 0.02, 0.82)
    place_stereo(impact_bus, S["sub_drop"], sd23["end"] + 0.04, 0.62)

    place_stereo(impact_bus, S["hit_rev"], shots["S024"]["start"] + 0.04, 0.66)
    place_stereo(sfx_bus, S["footsteps"], shots["S024"]["start"] + 1.6, 0.56)
    place_stereo(sfx_bus, S["car_door"], shots["S025"]["start"] + 2.6, 0.58)
    place_stereo(sfx_bus, S["engine"], shots["S025"]["start"] + 4.0, 0.54)
    place_stereo(sfx_bus, S["engine"], shots["S026"]["start"] + 0.6, 0.44)

    # Act 3 — Switch & 120 Decoy Clues
    sd27 = sd_by_shot["S027"]
    place_stereo(impact_bus, S["sub_impact"], sd27["end"] + 0.02, 0.56)
    place_stereo(sfx_bus, S["siren"], shots["S028"]["start"] + 0.6, 0.38)
    place_stereo(sfx_bus, S["slide"], shots["S029"]["start"] + 1.2, 0.42)
    place_stereo(sfx_bus, S["drawer"], shots["S030"]["start"] + 1.0, 0.48)
    place_stereo(sfx_bus, S["pencil"], shots["S031"]["start"] + 1.4, 0.42)
    place_stereo(sfx_bus, S["tick"], shots["S032"]["start"] + 1.0, 0.42)
    place_stereo(sfx_bus, S["paper"], shots["S034"]["start"] + 1.4, 0.42)
    place_stereo(sfx_bus, S["type_keys"], shots["S035"]["start"] + 1.2, 0.44)
    place_stereo(sfx_bus, S["paper"], shots["S036"]["start"] + 1.0, 0.38)

    # Act 4 — Flawed Sketch & 7-Year Midnight Clock
    place_stereo(sfx_bus, S["pencil"], shots["S038"]["start"] + 1.4, 0.46)
    place_stereo(sfx_bus, S["paper"], shots["S039"]["start"] + 1.4, 0.42)
    place_stereo(sfx_bus, S["drawer"], shots["S041"]["start"] + 1.8, 0.46)

    # S042: 0.70s DEAD SILENCE -> HEAVY "WITHDRAWN" STAMP!
    sd42 = sd_by_shot["S042"]
    place_stereo(impact_bus, S["stamp"], sd42["end"] - 0.08, 0.78)
    place_stereo(impact_bus, S["sub_drop"], sd42["end"] + 0.02, 0.62)

    place_stereo(sfx_bus, S["heartbeat"], shots["S044"]["start"] + 0.8, 0.52)
    place_stereo(impact_bus, S["riser_long"], shots["S046"]["end"] - 3.2, 0.52)
    place_stereo(impact_bus, S["clock_bell"], shots["S047"]["start"] + 1.2, 0.68)

    # Act 5 — Midnight Aftermath & Direct Deposit Legacy
    place_stereo(sfx_bus, S["book"], shots["S048"]["start"] + 1.8, 0.56)
    place_stereo(sfx_bus, S["lamp"], shots["S048"]["start"] + 3.2, 0.52)

    # S049: 0.80s DEAD SILENCE -> INSURED BONUS TWIST!
    sd49 = sd_by_shot["S049"]
    place_stereo(impact_bus, S["sub_impact"], sd49["end"] + 0.02, 0.46)
    place_stereo(sfx_bus, S["stamp"], shots["S050"]["start"] + 1.6, 0.46)
    place_stereo(sfx_bus, S["type_keys"], shots["S052"]["start"] + 1.4, 0.40)
    place_stereo(sfx_bus, S["book"], shots["S055"]["start"] + 1.8, 0.40)

    # ENFORCE ALL 5 SURGICAL SILENCE DROPS ON BGM + AMBIENT + STRAY SFX!
    for sd in rt["silence_drops"]:
        apply_silence_drop(bgm, sd["start"], sd["end"], fade_s=0.028)
        apply_silence_drop(bed_bus, sd["start"], sd["end"], fade_s=0.028)
        apply_silence_drop(sfx_bus, sd["start"], sd["end"], fade_s=0.025)

    fo = min(int(1.8 * SR), tot_n // 4)
    bgm[-fo:] *= np.linspace(1.0, 0.0, fo)[:, None]
    bed_bus[-fo:] *= np.linspace(1.0, 0.0, fo)[:, None]

    mix = vo_bus + bgm + bed_bus + sfx_bus * 0.76 + impact_bus * 0.84
    pk = float(np.max(np.abs(mix)))
    if pk > 0.96:
        mix *= (0.94 / pk)

    raw_out = PROJ_DIR / "audio" / "master_ep03_raw.wav"
    final_out = PROJ_DIR / "audio" / "master_ep03_final.wav"
    write_stereo_wav(mix, raw_out)
    master_two_pass_loudnorm(raw_out, final_out, target_lufs=-14.0, target_tp=-1.8)

    final_arr = read_any_audio_48k_stereo(final_out)
    write_stereo_wav(final_arr[:int(20.0 * SR)], PROJ_DIR / "qa" / "audition_ep03_opening_20s.wav")
    f0 = max(0, int(round((shots["S023"]["start"] - 1.5) * SR)))
    write_stereo_wav(final_arr[f0:min(len(final_arr), f0 + int(20.0 * SR))], PROJ_DIR / "qa" / "audition_ep03_flare_climax_20s.wav")
    print("[Audition] Wrote audition_ep03_opening_20s.wav & audition_ep03_flare_climax_20s.wav", flush=True)


if __name__ == "__main__":
    main()
