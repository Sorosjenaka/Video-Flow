"""Build frame-accurate retime_ep03.json from verified Orus VO clips + transparent tempo calibration (158-165 WPM).

Preserves ALL 5 surgical mid-shot silence-drop durations cleanly even after tempo calibration:
1. S001: 0.60s right after "without firing a single bullet."
2. S023: 0.70s right before red highway smoke flare hiss
3. S027: 0.70s right before "Nobody saw the switch."
4. S042: 0.70s right after "Then police discovered a devastating flaw."
5. S049: 0.80s right after "because the bank's cash was fully insured."
"""
import argparse
import csv
import json
import re
import subprocess
import wave
from pathlib import Path
import numpy as np

SRC_DIR = Path(r"D:\Video Experiment\RESEARCH\EP_REBRAND03_tokyo_300m_yen_1968")
PROJ_DIR = Path(r"D:\Video Experiment\VIDEO ANIMASI\EP_REBRAND03_tokyo_300m_yen_1968")
RAW_CLIPS = PROJ_DIR / "vo" / "clips"
BATCH_DIR = PROJ_DIR / "vo" / "batches"
RAW_SHORTS = PROJ_DIR / "vo_shorts" / "clips"
PACED_CLIPS = PROJ_DIR / "vo" / "clips_paced"
PACED_SHORTS = PROJ_DIR / "vo_shorts" / "clips_paced"
CNW = getattr(subprocess, "CREATE_NO_WINDOW", 0)


def wav_dur(p: Path) -> float:
    with wave.open(str(p), "rb") as wf:
        return wf.getnframes() / float(wf.getframerate())


def read_wav_f32(p: Path):
    with wave.open(str(p), "rb") as wf:
        sr, nch = wf.getframerate(), wf.getnchannels()
        arr = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    if nch > 1:
        arr = arr.reshape(-1, nch).mean(axis=1)
    return arr, sr


def write_wav_f32(arr: np.ndarray, sr: int, p: Path):
    p.parent.mkdir(parents=True, exist_ok=True)
    pcm = np.clip(arr * 32767.0, -32768, 32767).astype(np.int16).tobytes()
    with wave.open(str(p), "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr); wf.writeframes(pcm)


def parse_master_script_meta() -> dict:
    txt = (SRC_DIR / "MASTER_SCRIPT.md").read_text(encoding="utf-8")
    meta = {}
    pat = re.compile(
        r"^### `(S\d{3})`\s*\|\s*([^|]+)\|\s*([^|]+)\|\s*(P\d)\s*\(([^)]+)\)\s*\|\s*(CAM-\d{2})\s*\|\s*(Stage \d)\s*\|\s*(.+)$",
        re.M,
    )
    for m in pat.finditer(txt):
        sid = m.group(1).strip()
        meta[sid] = {
            "act": m.group(3).strip(),
            "place": m.group(4).strip(),
            "location": m.group(5).strip(),
            "cam": m.group(6).strip(),
            "stage": m.group(7).strip(),
            "motion_label": m.group(8).strip(),
        }
    return meta


def pace_clip(src: Path, dst: Path, tempo: float):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if abs(tempo - 1.0) < 0.005:
        dst.write_bytes(src.read_bytes())
        return
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-threads", "2",
        "-i", str(src), "-af", f"atempo={tempo:.4f}",
        "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", str(dst)
    ], check=True, creationflags=CNW)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--target-wpm", type=float, default=160.0)
    ap.add_argument("--max-tempo", type=float, default=1.18)
    args = ap.parse_args()

    meta = parse_master_script_meta()
    rows = list(csv.DictReader(open(SRC_DIR / "dialog_ep03.csv", encoding="utf-8-sig", newline="")))
    mid_meta = json.loads((PROJ_DIR / "vo" / "mid_drop_meta.json").read_text(encoding="utf-8"))

    raw_tot = sum(wav_dur(RAW_CLIPS / f"{r['shot_id'].strip()}.wav") for r in rows) - sum(v["drop_s"] for v in mid_meta.values())
    tot_words = sum(len(r["narration_text"].split()) for r in rows)
    raw_wpm = tot_words / (raw_tot / 60.0)
    tempo = 1.0
    if raw_wpm < 156.0:
        tempo = min(args.max_tempo, args.target_wpm / raw_wpm)
    elif raw_wpm > 168.0:
        tempo = max(0.92, args.target_wpm / raw_wpm)
    print(f"[Retime] Raw speech: {raw_tot:.2f}s ({tot_words}w, {raw_wpm:.1f} WPM) -> applying tempo={tempo:.3f}x", flush=True)

    PACED_CLIPS.mkdir(parents=True, exist_ok=True)
    PACED_SHORTS.mkdir(parents=True, exist_ok=True)

    mid_drop_paced_a = {}
    for r in rows:
        sid = r["shot_id"].strip()
        if sid in mid_meta and (BATCH_DIR / f"{sid}_a.wav").exists() and (BATCH_DIR / f"{sid}_b.wav").exists():
            pa = PACED_CLIPS / f"_{sid}_a.wav"
            pb = PACED_CLIPS / f"_{sid}_b.wav"
            pace_clip(BATCH_DIR / f"{sid}_a.wav", pa, tempo)
            pace_clip(BATCH_DIR / f"{sid}_b.wav", pb, tempo)
            seg_a, sr = read_wav_f32(pa)
            seg_b, _ = read_wav_f32(pb)
            drop_s = float(mid_meta[sid]["drop_s"])
            gap = np.zeros(int(round(drop_s * sr)), dtype=np.float32)
            write_wav_f32(np.concatenate([seg_a, gap, seg_b]), sr, PACED_CLIPS / f"{sid}.wav")
            mid_drop_paced_a[sid] = (len(seg_a) / float(sr), drop_s)
            pa.unlink(missing_ok=True)
            pb.unlink(missing_ok=True)
        else:
            pace_clip(RAW_CLIPS / f"{sid}.wav", PACED_CLIPS / f"{sid}.wav", tempo)

    for p_idx in range(1, 5):
        p_raw = sum(wav_dur(RAW_SHORTS / f"P{p_idx}-0{j}.wav") for j in range(1, 7))
        p_tempo = min(1.18, max(1.04, p_raw / 38.5))
        for j in range(1, 7):
            cid = f"P{p_idx}-0{j}"
            pace_clip(RAW_SHORTS / f"{cid}.wav", PACED_SHORTS / f"{cid}.wav", p_tempo)
        p_paced = sum(wav_dur(PACED_SHORTS / f"P{p_idx}-0{j}.wav") for j in range(1, 7))
        print(f"  [Shorts P{p_idx}] raw={p_raw:.2f}s -> tempo={p_tempo:.3f}x -> paced speech={p_paced:.2f}s", flush=True)

    shots, silence_drops = [], []
    t = 0.0
    for idx, r in enumerate(rows):
        sid = r["shot_id"].strip()
        m = meta.get(sid, {"act": r["act"].strip(), "place": "P5", "location": "", "cam": "CAM-01", "stage": "Stage 2", "motion_label": "Calm Hold"})
        cdur = wav_dur(PACED_CLIPS / f"{sid}.wav")

        lead_s = 0.03 if idx == 0 else 0.12
        tail_s = 0.16
        if sid in ("S005", "S014", "S026", "S037", "S047"):
            tail_s = 0.36
        elif sid == "S056":
            lead_s = 0.22
            tail_s = 2.20

        shot_dur = round(lead_s + cdur + tail_s, 3)
        vo_start = round(t + lead_s, 3)
        vo_end = round(vo_start + cdur, 3)
        end_t = round(t + shot_dur, 3)

        if sid in mid_drop_paced_a:
            da, ds = mid_drop_paced_a[sid]
            silence_drops.append({"shot_id": sid, "start": round(vo_start + da, 3), "end": round(vo_start + da + ds, 3), "dur": ds, "note": f"Mid-shot {sid} dead silence"})

        shots.append({
            "id": sid, "act": m["act"], "place": m["place"], "location": m["location"],
            "cam": m["cam"], "stage": m["stage"], "motion_label": m["motion_label"],
            "veo_hero": r["veo_hero"].strip().lower() == "true",
            "silence_drop_s": float(r["silence_drop_s"] or 0.0),
            "editorial_overlay": r["editorial_overlay"].strip(),
            "spoken_text": r["narration_text"].strip(),
            "start": round(t, 3), "end": end_t, "dur": shot_dur,
            "vo_start": vo_start, "vo_end": vo_end, "vo_dur": round(cdur, 3),
            "lead_s": lead_s, "tail_s": tail_s,
        })
        t = end_t

    paced_speech = sum(s["vo_dur"] for s in shots) - sum(v["drop_s"] for v in mid_meta.values())
    speech_wpm = tot_words / (paced_speech / 60.0)
    out_obj = {
        "episode": "EP_REBRAND03_tokyo_300m_yen_1968",
        "tempo_applied": round(tempo, 4),
        "total_duration": round(t, 3),
        "speech_duration": round(paced_speech, 3),
        "total_words": tot_words,
        "speech_wpm": round(speech_wpm, 1),
        "effective_wpm": round(tot_words / (t / 60.0), 1),
        "silence_drops": silence_drops,
        "shots": shots,
    }
    out_p = PROJ_DIR / "retime_ep03.json"
    out_p.write_text(json.dumps(out_obj, indent=2), encoding="utf-8")
    print(f"[Retime] Wrote {out_p.name}: {len(shots)} shots | Total={t:.2f}s ({int(t//60)}:{t%60:04.1f}) | Speech WPM={speech_wpm:.1f}", flush=True)
    for sd in silence_drops:
        print(f"  - {sd['shot_id']}: {sd['start']:.3f}s -> {sd['end']:.3f}s ({sd['dur']:.2f}s)", flush=True)


if __name__ == "__main__":
    main()
