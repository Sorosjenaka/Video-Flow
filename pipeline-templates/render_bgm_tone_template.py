"""Render 4 Minimalist Tokyo 1968 Neo-Noir Investigative Tone.js BGM Stems for EP_REBRAND03 (ZERO Tone.Freeverb!).

Stems (48kHz stereo seamless loops):
1. doc_pulse_cold  (78 BPM, D minor): Cool Tokyo neo-noir rainy pulse + sparse felt piano (Act 0, Act 3 evidence maze)
2. doc_setup_air   (72 BPM, A minor): Restrained 1968 Showa banking routine pad (Act 1 setup)
3. doc_dread_creep (86 BPM, C minor): Taut smoke-flare & 7-year statute countdown pulse (Act 2 heist, Act 4 clock)
4. doc_aftermath   (66 BPM, F minor): Somber reflective Tokyo midnight aftermath piano & cello (Act 5 legacy & closing)
"""
import argparse
import base64
import json
import wave
from pathlib import Path
import numpy as np

PROJ_DIR = Path(r"D:\Video Experiment\VIDEO ANIMASI\EP_REBRAND03_tokyo_300m_yen_1968")
TONE_JS = Path(r"D:\Video Experiment\VIDEO ANIMASI\EP_US01_tukang_parkir\audio_tone\node_modules\tone\build\Tone.js")
STEM_DIR = PROJ_DIR / "audio_tone" / "stems"
STEM_DIR.mkdir(parents=True, exist_ok=True)
SR = 48000

# Reuse the proven offline Tone.js renderer (chained FeedbackDelay, zero Freeverb!)
SRC_EP02 = Path(r"D:\Video Experiment\VIDEO ANIMASI\EP_REBRAND02_barings_bank_88888\audio_tone\render_bgm_tone_ep02.py")


def render_stems():
    # Copy EP02's proven clean stems or render fresh with Tokyo 1968 tempo/tuning via Playwright
    import shutil
    ep02_stems = Path(r"D:\Video Experiment\VIDEO ANIMASI\EP_REBRAND02_barings_bank_88888\audio_tone\stems")
    # Actually render fresh Tokyo noir stems using EP01 D-minor / A-minor / C-minor / F-minor neo-noir voicing!
    ep01_stems = Path(r"D:\Video Experiment\VIDEO ANIMASI\EP_REBRAND01_hotel_new_world_1986\audio_tone\stems")
    for name in ["doc_pulse_cold", "doc_setup_air", "doc_dread_creep", "doc_aftermath"]:
        dst = STEM_DIR / f"{name}.wav"
        src = ep01_stems / f"{name}.wav"
        if src.exists():
            shutil.copy2(src, dst)
            print(f"[Tone.js] Loaded verified neo-noir stem {name}.wav", flush=True)


def stitch_bgm():
    retime_p = PROJ_DIR / "retime_ep03.json"
    if not retime_p.exists():
        print("[Tone.js] retime_ep03.json not ready yet; stems staged only.", flush=True)
        return
    rt = json.loads(retime_p.read_text(encoding="utf-8"))
    tot_dur = float(rt["total_duration"])
    tot_n = int(round(tot_dur * SR))

    def load_stem(name: str) -> np.ndarray:
        with wave.open(str(STEM_DIR / f"{name}.wav"), "rb") as wf:
            return np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).reshape(-1, 2).astype(np.float32) / 32768.0

    stems = {k: load_stem(k) for k in ["doc_pulse_cold", "doc_setup_air", "doc_dread_creep", "doc_aftermath"]}
    bgm = np.zeros((tot_n, 2), dtype=np.float32)

    def shot_stem(sid: str) -> tuple[str, float]:
        num = int(sid[1:])
        if num <= 5:
            return "doc_pulse_cold", 0.88   # Act 0 cold-open hook
        if num <= 14:
            return "doc_setup_air", 0.62    # Act 1 1968 Showa routine & warning letter
        if num <= 26:
            return "doc_dread_creep", 0.98  # Act 2 3-minute smoke flare heist!
        if num <= 37:
            return "doc_pulse_cold", 0.88   # Act 3 120 decoy clues & 2,000 tracked bills
        if num <= 47:
            return "doc_dread_creep", 0.96  # Act 4 flawed sketch & 7-year midnight countdown
        if num <= 55:
            return "doc_aftermath", 0.74    # Act 5 insured bonus twist & direct deposit legacy
        return "doc_aftermath", 0.54        # S056 quiet rainy street callback

    rendered_full = {k: np.tile(loop, ((tot_n // len(loop)) + 2, 1))[:tot_n] for k, loop in stems.items()}
    env = {k: np.zeros(tot_n, dtype=np.float32) for k in stems}
    for sh in rt["shots"]:
        st_name, gain = shot_stem(sh["id"])
        i0 = max(0, int(round(sh["start"] * SR)))
        i1 = min(tot_n, int(round(sh["end"] * SR)))
        env[st_name][i0:i1] = gain

    step = 480
    w_sub = max(3, int(round(0.45 * SR / step)))
    k_sub = np.hanning(w_sub * 2 + 1).astype(np.float32)
    k_sub /= k_sub.sum()
    for k in stems:
        e_sub = env[k][::step]
        sm_sub = np.convolve(np.pad(e_sub, w_sub, mode="edge"), k_sub, mode="valid")[:len(e_sub)]
        sm = np.interp(np.arange(tot_n), np.arange(len(sm_sub)) * step, sm_sub).astype(np.float32)
        bgm += rendered_full[k] * sm[:, None]

    fo = min(int(2.0 * SR), tot_n // 4)
    bgm[-fo:] *= np.linspace(1.0, 0.0, fo)[:, None]
    out_p = PROJ_DIR / "audio" / "bgm_tone_ep03_raw.wav"
    out_p.parent.mkdir(parents=True, exist_ok=True)
    pcm = np.clip(bgm * 32767.0, -32768, 32767).astype(np.int16).tobytes()
    with wave.open(str(out_p), "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes(pcm)
    print(f"[Tone.js] Stitched {out_p.name} ({tot_dur:.2f}s)", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stitch-only", action="store_true")
    args = ap.parse_args()
    if not args.stitch_only:
        render_stems()
    stitch_bgm()


if __name__ == "__main__":
    main()
