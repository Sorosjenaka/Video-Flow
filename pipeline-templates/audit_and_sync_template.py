"""Fast 3-Model Flash Pool x 8-Key Blind Audio Auditor & True Audio-Synced Anti-AI Subtitle Builder for EP_REBRAND03.

Verified fast pool: gemini-3.5-flash-lite, gemini-flash-lite-latest, gemini-3.1-flash-lite (timeout=28s, workers=2).
Covers all 80 clips (56 main S001..S056 + 24 serialized 4-part Shorts P1-01..P4-06).
"""
import argparse
import base64
import json
import os
import re
import sys
import time
import urllib.request
import wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate_vo_ep03 as gen

PROJ_DIR = Path(r"D:\Video Experiment\VIDEO ANIMASI\EP_REBRAND03_tokyo_300m_yen_1968")

FLASH_MODELS = [
    "gemini-3.5-flash-lite",
    "gemini-flash-lite-latest",
    "gemini-3.1-flash-lite",
]

PROPER_CASE = {
    "i": "I", "i'm": "I'm", "tokyo": "Tokyo", "tokyo's": "Tokyo's",
    "japan": "Japan", "japan's": "Japan's", "japanese": "Japanese",
    "fuchu": "Fuchu", "fuchū": "Fuchu", "kokubunji": "Kokubunji", "kodaira": "Kodaira",
    "nippon": "Nippon", "trust": "Trust", "toshiba": "Toshiba", "toshiba's": "Toshiba's",
    "nissan": "Nissan", "cedric": "Cedric", "yamaha": "Yamaha", "toyota": "Toyota", "corolla": "Corolla",
    "december": "December", "tuesday": "Tuesday", "youtube": "YouTube",
    "swat": "SWAT", "am": "AM", "pm": "PM", "showa": "Showa",
}

TIME_PREV_WORDS = {"one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirty", "o'clock"}


def load_keys() -> list[str]:
    keys = []
    for p in [Path(r"D:\Video Experiment\RESEARCH\.env.local"), Path(r"D:\Video Experiment\.env.local")]:
        if p.exists():
            for m in re.findall(r"AQ\.[0-9A-Za-z_\-]{25,}|AIza[0-9A-Za-z_\-]{30,}", p.read_text(errors="ignore")):
                if m not in keys:
                    keys.append(m)
    ek = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if ek and ek not in keys:
        keys.append(ek)
    return keys


def wav_dur(p: Path) -> float:
    with wave.open(str(p), "rb") as wf:
        return wf.getnframes() / float(wf.getframerate())


def humanize_doc_text(txt: str, is_sentence_start: bool = False) -> str:
    s = txt.strip()
    s = s.replace("…", ",").replace("...", ",")
    s = s.replace("—", ", ").replace("–", ", ").replace("--", ", ")
    s = s.replace(";", ",")
    s = re.sub(r"(?<!\d):(?!\d)", ",", s)
    s = s.replace("?!", "?").replace("!?", "?")
    s = re.sub(r"!{2,}", "!", s)
    s = re.sub(r"\?{2,}", "?", s)
    s = re.sub(r",\s*,+", ",", s)
    s = re.sub(r",\s*([.!?])", r"\1", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r",$", "", s).strip()

    words = s.split()
    out_w = []
    cap_next = is_sentence_start
    prev_low = ""
    for w in words:
        m = re.match(r"^([^A-Za-z0-9'¥$]*)([A-Za-z0-9'\-¥$]+)([^A-Za-z0-9'¥$]*)$", w)
        if not m:
            out_w.append(w)
            continue
        pre, core, post = m.groups()
        low = core.lower()
        if low == "am":
            is_time = bool(re.search(r"\d$", prev_low)) or (prev_low in TIME_PREV_WORDS)
            fixed = "AM" if is_time else ("Am" if cap_next else "am")
        elif low in PROPER_CASE and low != "trust":
            fixed = PROPER_CASE[low]
        elif core.isupper() and len(core) >= 2 and low not in ("swat", "am", "pm"):
            fixed = low.capitalize() if cap_next else low
        else:
            fixed = core[0].upper() + core[1:] if (cap_next and core and core[0].islower()) else core
        out_w.append(f"{pre}{fixed}{post}")
        prev_low = low
        cap_next = any(ch in post for ch in ".!?")

    res = " ".join(out_w)
    for pat, rep in [
        (r"\bnippon trust bank\b", "Nippon Trust Bank"),
        (r"\bfuchu prison\b", "Fuchu Prison"),
        (r"\btokyo metropolitan police\b", "Tokyo Metropolitan Police"),
        (r"\bnissan cedric\b", "Nissan Cedric"),
        (r"\btoyota corolla\b", "Toyota Corolla"),
        (r"\b300 million yen heist\b", "300 Million Yen Heist"),
        (r"\bpart (\d)\b", r"Part \1"),
    ]:
        res = re.sub(pat, rep, res, flags=re.IGNORECASE)
    res = re.sub(r"[;—–]", "", res)
    res = re.sub(r"(?<!\d):(?!\d)", "", res)
    res = re.sub(r"\.{2,}", ".", res)
    return res.strip()


def normalize_cues(raw_cues: list[dict], clip_dur: float, lookahead_s: float = 0.05) -> list[dict]:
    cleaned, after_end = [], True
    for c in raw_cues:
        txt = humanize_doc_text(str(c.get("text", "")), is_sentence_start=after_end)
        if not txt:
            continue
        if len(txt) > 44 and len(txt.split()) >= 6:
            ws = txt.split()
            mid = len(ws) // 2
            p1, p2 = " ".join(ws[:mid]), " ".join(ws[mid:])
            s0, e0 = float(c.get("start_s", 0.0)), float(c.get("end_s", clip_dur))
            tm = s0 + (e0 - s0) * (len(p1) / max(1, len(p1) + len(p2)))
            cleaned.append({"start_s": s0, "end_s": tm, "text": p1})
            cleaned.append({"start_s": tm, "end_s": e0, "text": p2})
        else:
            cleaned.append({"start_s": float(c.get("start_s", 0.0)), "end_s": float(c.get("end_s", clip_dur)), "text": txt})
        after_end = txt.endswith((".", "!", "?"))

    if not cleaned:
        return []
    max_e = max(c["end_s"] for c in cleaned)
    if max_e > clip_dur * 1.04 and max_e > 0:
        ratio = clip_dur / max_e
        for c in cleaned:
            c["start_s"] *= ratio
            c["end_s"] *= ratio

    out = []
    for i, c in enumerate(cleaned):
        s = max(0.0, c["start_s"] - lookahead_s)
        e = min(clip_dur + 0.04, max(s + 0.35, c["end_s"] - 0.02))
        if i == 0 and s < 0.20:
            s = 0.0
        if out:
            prev = out[-1]
            if s < prev["end_s"]:
                mid = 0.5 * (prev["end_s"] + s)
                prev["end_s"] = round(max(prev["start_s"] + 0.25, mid), 3)
                s = prev["end_s"]
            elif s - prev["end_s"] < 0.28:
                prev["end_s"] = round(s, 3)
        out.append({"start_s": round(s, 3), "end_s": round(e, 3), "text": c["text"]})

    if out and out[-1]["end_s"] < clip_dur - 0.05:
        out[-1]["end_s"] = round(clip_dur, 3)

    dedup = []
    for c in out:
        if dedup and dedup[-1]["text"].lower().rstrip(".!?") == c["text"].lower().rstrip(".!?"):
            dedup[-1]["end_s"] = c["end_s"]
        else:
            dedup.append(c)
    return dedup


def call_gemini_audio(idx: int, wav_p: Path, prompt: str, keys: list[str], json_mode: bool = False) -> str:
    b64 = base64.b64encode(wav_p.read_bytes()).decode("ascii")
    gen_cfg = {"temperature": 0.0}
    if json_mode:
        gen_cfg["responseMimeType"] = "application/json"
    payload = {
        "contents": [{"parts": [{"inlineData": {"mimeType": "audio/wav", "data": b64}}, {"text": prompt}]}],
        "generationConfig": gen_cfg,
    }
    data = json.dumps(payload).encode("utf-8")
    for att in range(20):
        mdl = FLASH_MODELS[(idx + att) % len(FLASH_MODELS)]
        key = keys[(idx + att * 3) % len(keys)]
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{mdl}:generateContent?key={key}"
        req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"}, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=28) as resp:
                obj = json.loads(resp.read().decode("utf-8"))
            return obj["candidates"][0]["content"]["parts"][0]["text"].strip()
        except Exception:
            time.sleep(1.2)
    raise RuntimeError(f"Gemini audio call failed for {wav_p.name}")


def load_expected_map() -> dict:
    return {k: v["spoken"] for k, v in gen.load_dialogs().items()}


def run_blind(ids: list[str], keys: list[str], paced: bool = False):
    exp = load_expected_map()
    clips_dir = PROJ_DIR / "vo" / ("clips_paced" if paced else "clips")
    shorts_dir = PROJ_DIR / "vo_shorts" / ("clips_paced" if paced else "clips")
    prompt = "Transcribe EVERY spoken word in this English audio clip verbatim from start to end. Return ONLY the plain text transcript."

    def job(i_cid):
        i, cid = i_cid
        p = (shorts_dir if cid.startswith("P") else clips_dir) / f"{cid}.wav"
        return cid, call_gemini_audio(i, p, prompt, keys, json_mode=False)

    results = {}
    with ThreadPoolExecutor(max_workers=2) as ex:
        for cid, heard in ex.map(job, enumerate(ids)):
            results[cid] = heard

    flagged, report = [], {}
    for cid in ids:
        e, h = exp[cid], results[cid]
        ew = re.findall(r"[a-z]+", e.lower())
        hw = re.findall(r"[a-z]+", h.lower())
        ok_s = len(ew) >= 2 and len(hw) >= 2 and (ew[0] in hw[:3] or ew[1] in hw[:3])
        ok_e = len(ew) >= 2 and len(hw) >= 2 and (ew[-1] in hw[-3:] or ew[-2] in hw[-3:])
        is_flag = (not ok_s or not ok_e or abs(len(ew) - len(hw)) >= 7)
        report[cid] = {"expected": e, "heard": h, "start_ok": ok_s, "end_ok": ok_e, "words_heard": len(hw), "words_exp": len(ew), "flagged": is_flag}
        if is_flag:
            flagged.append(cid)
            print(f"[FLAG] {cid}: start_ok={ok_s} end_ok={ok_e} words={len(hw)}/{len(ew)}\n  EXP  : {e}\n  HEARD: {h}", flush=True)
        else:
            print(f"[PASS] {cid:5s} ({len(hw):2d}/{len(ew):2d}w): {h[:76]}", flush=True)

    (PROJ_DIR / "qa" / "blind_audit_ep03.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"\nBlind Audit Complete: {len(ids)} clips | Flagged: {len(flagged)} {flagged}", flush=True)


def run_build_cues(keys: list[str], ids_filter: list[str] | None = None):
    exp = load_expected_map()
    clips_dir = PROJ_DIR / "vo" / "clips_paced"
    shorts_dir = PROJ_DIR / "vo_shorts" / "clips_paced"
    wavs = sorted(clips_dir.glob("S*.wav")) + sorted(shorts_dir.glob("P*.wav"))
    if ids_filter:
        wavs = [w for w in wavs if w.stem in set(ids_filter)]
    out_p = PROJ_DIR / "qa" / "synced_human_cues_ep03.json"
    existing = json.loads(out_p.read_text(encoding="utf-8")) if out_p.exists() else {}

    def job(i_w):
        i, w = i_w
        cid = w.stem
        dur = round(wav_dur(w), 3)
        if cid in existing and abs(existing[cid].get("dur", 0) - dur) < 0.08 and existing[cid].get("cues"):
            return cid, existing[cid]
        ref_txt = exp[cid]
        prompt = (
            f"Listen carefully to this {dur:.2f}-second English documentary narration clip.\n"
            f"Verified exact spoken text (preserve Tokyo, Fuchu, Kokubunji, Kodaira, Nippon Trust Bank, Toshiba, Nissan Cedric, Yamaha, Toyota Corolla): \"{ref_txt}\"\n"
            f"Split the spoken audio into crisp, natural 1-line YouTube documentary subtitle cues "
            f"(3 to 6 words, max 40 chars each) with EXACT audio timestamps `start_s` and `end_s` "
            f"matching the actual spoken onset/offset in the audio waveform (accurate to 0.05s).\n"
            f"STRICT ANTI-AI RULES: NEVER use `;`, `:`, `—`, `--`, `...`, `!!`, or `?!` (except time like 9:30 AM). Natural sentence case ONLY.\n"
            f'Return STRICT JSON ONLY: {{"cues": [{{"start_s": 0.00, "end_s": 1.35, "text": "..."}}]}}'
        )
        raw = call_gemini_audio(i, w, prompt, keys, json_mode=True)
        res = json.loads(raw)
        if isinstance(res, list) and res:
            res = res[0]
        cues = normalize_cues(res.get("cues", []), dur)
        print(f"  [SYNCED] {cid:5s} ({dur:5.2f}s, {len(cues):2d} cues)", flush=True)
        return cid, {"id": cid, "dur": dur, "cues": cues}

    out_map = dict(existing)
    with ThreadPoolExecutor(max_workers=2) as ex:
        for cid, obj in ex.map(job, enumerate(wavs)):
            out_map[cid] = obj

    all_keys = sorted([k for k in out_map if k.startswith("S")]) + sorted([k for k in out_map if k.startswith("P")])
    ordered = {k: out_map[k] for k in all_keys}
    out_p.parent.mkdir(parents=True, exist_ok=True)
    out_p.write_text(json.dumps(ordered, indent=2), encoding="utf-8")

    leaks, long_c, diff_n = 0, 0, 0
    for cid, obj in ordered.items():
        ew = set(re.findall(r"[a-z]+", exp[cid].lower()))
        joined = " ".join(c["text"] for c in obj["cues"])
        for c in obj["cues"]:
            t = c["text"]
            if re.search(r"[;—–]|--|\.\.\.|!!|\?!|(?<!\d):(?!\d)", t):
                leaks += 1
                print(f"  [AI-LEAK] {cid}: {t}", flush=True)
            if len(t) > 46:
                long_c += 1
        hw = re.findall(r"[a-z]+", joined.lower())
        weird = [w for w in hw if w not in ew and len(w) >= 3]
        if weird:
            diff_n += 1
            print(f"  [WORD-DIFF] {cid}: {weird}", flush=True)
    print(f"\n[SYNC COMPLETE] {len(ordered)} clips saved -> {out_p.name} | AI-Leaks={leaks} | Long(>46ch)={long_c} | WordDiffs={diff_n}", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["blind", "build-cues"], required=True)
    ap.add_argument("--ids", nargs="*")
    ap.add_argument("--paced", action="store_true")
    args = ap.parse_args()
    keys = load_keys()
    print(f"[Fast 3-Model Flash Pool] Loaded {len(keys)} keys x {len(FLASH_MODELS)} models", flush=True)
    if args.mode == "blind":
        ids = args.ids if args.ids else ([f"S{i:03d}" for i in range(1, 57)] + [f"P{p}-0{j}" for p in range(1, 5) for j in range(1, 7)])
        run_blind(ids, keys, paced=args.paced)
    elif args.mode == "build-cues":
        run_build_cues(keys, ids_filter=args.ids)


if __name__ == "__main__":
    main()
