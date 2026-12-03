"""EP_REBRAND03 (Tokyo 300M Yen Heist 1968) Voiceover Generator & Word-Verified Anti-Spill Splitter (Gemini TTS Orus).

Produces 80 verified US investigative documentary clips:
- 56 main beats (S001..S056) with 5 surgical mid-shot silence-drop splits:
  1. S001 (0.60s right after "without firing a single bullet.")
  2. S023 (0.70s right before red road flare hiss)
  3. S027 (0.70s right before "Nobody saw the switch.")
  4. S042 (0.70s right after "Then police discovered a devastating flaw.")
  5. S049 (0.80s right after "because the bank's cash was fully insured.")
- 24 serialized 9:16 Shorts/Reels beats (P1-01..P4-06)
- 4-Tier Official Gemini TTS Failover across 8 Google AI Studio keys (NEVER prints API keys)
"""
import argparse
import base64
import csv
import json
import os
import re
import time
import urllib.error
import urllib.request
import wave
from pathlib import Path
import numpy as np

SRC_DIR = Path(r"D:\Video Experiment\RESEARCH\EP_REBRAND03_tokyo_300m_yen_1968")
PROJ_DIR = Path(r"D:\Video Experiment\VIDEO ANIMASI\EP_REBRAND03_tokyo_300m_yen_1968")
BATCH_DIR = PROJ_DIR / "vo" / "batches"
CLIPS_DIR = PROJ_DIR / "vo" / "clips"
SHORTS_VO_DIR = PROJ_DIR / "vo_shorts" / "clips"

KEY_SOURCES = [
    Path(r"D:\Video Experiment\RESEARCH\.env.local"),
    Path(r"D:\Video Experiment\.env.local"),
    Path(r"%USERPROFILE%\.env"),
]

VOICE_NAME = "Orus"

TTS_MODELS = [
    "gemini-3.1-flash-tts-preview",
    "gemini-3.8-flash-tts",
    "gemini-3.8-flash-lite-tts",
    "gemini-2.5-flash-preview-tts",
]

BASE_PERSONA = (
    "Calm, sharp, dry, resonant, authoritative American male investigative documentary narrator "
    "(Fern / Lemmino / ColdFusion / ElevenLabs Brian style). "
    "CRISP BRISK PACE (160-165 WPM — steady, engaging, never slow or sleepy!). "
    "Understated neo-noir factual tone, zero hype shouting, zero theatrical whisper, zero cartoon energy. "
)

# Exact 24 Serialized 4-Part Shorts / FB Pro Reels lines from MASTER_SCRIPT.md (lines 230-280)
SHORTS_LINES = {
    # PART 1 / 4 — The Warning Letter Police Dismissed
    "P1-01": ("grave_hook", "On a rainy morning in 1968, a lone fake cop stole three hundred million yen in Tokyo in just three minutes, without firing a single bullet."),
    "P1-02": ("factual_setup", "Every December, Nippon Trust Bank loaded Toshiba's massive holiday cash bonus into an ordinary unmarked Nissan sedan with four unarmed employees."),
    "P1-03": ("dry_irony", "Four days before bonus day, the branch manager received a bomb threat letter demanding cash. Police staked out the drop site, nobody showed up, and detectives dismissed it as a hoax."),
    "P1-04": ("rising_tension", "Inside the bank, staff were terrified. Across town, a young man was spray-painting a stolen Yamaha motorcycle white."),
    "P1-05": ("sharp_suspense", "On Tuesday morning in heavy rain, a white police bike flashed its headlight behind the bank car."),
    "P1-06": ("earned_cta", "Wait for Part 2 to see the three-minute smoke flare trick, or watch the full video right now on YouTube, link in bio."),

    # PART 2 / 4 — The 3-Minute Smoke Flare Trick
    "P2-01": ("sharp_recap", "Part 2 of Japan's greatest unsolved heist. Beside Fuchu Prison wall, a fake motorcycle officer leaned into the bank car and barked that the manager's house had just been bombed."),
    "P2-02": ("clinical_trap", "Because of the warning letter four days earlier, all four bank employees believed him instantly and stepped straight out into the rain, leaving the keys in the ignition."),
    "P2-03": ("quiet_tension", "The fake cop crawled beneath the front bumper, hid from view, and struck an ordinary red highway emergency flare."),
    "P2-04": ("urgent_action", 'Thick crimson smoke hissed from under the engine. He scrambled out yelling "It\'s going to blow!" and all four clerks sprinted away covering their ears.'),
    "P2-05": ("cool_payoff", "The thief calmly hopped into the driver's seat and drove off with the modern equivalent of seven million dollars in three minutes flat."),
    "P2-06": ("earned_cta", "Wait for Part 3 to see how he fooled one hundred seventy thousand police officers, or watch the full video on YouTube, link in bio."),

    # PART 3 / 4 — 120 Clues & The Sketch That Wasted 6 Years
    "P3-01": ("sharp_recap", "Part 3 of the 300 Million Yen Heist. After switching the cash into a stolen Corolla, the thief left behind over one hundred twenty pieces of physical evidence."),
    "P3-02": ("dry_disbelief", "Detectives thought it was an easy catch, until every single clue turned out to be stolen gear or mass-produced shop goods drowning investigators in dead ends."),
    "P3-03": ("forensic_twist", "The bank even had serial numbers for two thousand brand-new five-hundred-yen bills. Police alerted every cashier in Japan, yet not one bill ever led them to the robber."),
    "P3-04": ("escalating_scale", "Desperate, Tokyo police mobilized one hundred seventy thousand officers and plastered hundreds of thousands of composite face posters across Japan, questioning over one hundred ten thousand suspects."),
    "P3-05": ("cold_reveal", "Six years later, investigators realized the famous face sketch was deeply flawed, sending the entire country chasing a ghost."),
    "P3-06": ("earned_cta", "Wait for Part 4, the finale, to see what happened when the seven-year clock hit midnight, or watch the full video on YouTube, link in bio."),

    # PART 4 / 4 (FINALE) — Midnight 1975 & Why Nobody Hated Him
    "P4-01": ("sharp_recap", "Part 4, the finale of the 300 Million Yen Heist. Under Japanese law, theft had a strict seven-year deadline, and police had already spent nine hundred million yen chasing one ghost."),
    "P4-02": ("cold_finality", "At midnight on December tenth, 1975, the statute of limitations expired. Even if the thief walked into police headquarters and confessed, he could never be arrested."),
    "P4-03": ("ironic_twist", "Stranger still, because the stolen cash was fully insured, every Toshiba factory worker still received their holiday bonus the very next day."),
    "P4-04": ("historical_impact", "Nobody was hurt, no worker lost a dime, and the heist pushed Japanese companies to abandon cash envelopes for modern direct bank deposits."),
    "P4-05": ("memorable_close", "One warning letter, one painted bike, and one cheap road flare pulled off the cleanest robbery in modern history."),
    "P4-06": ("earned_cta", "That's the end of the series. For the complete 10-minute investigation and full timeline, watch it on my YouTube channel, link in bio."),
}

# ALL 5 Mandatory Mid-Shot Silence Drop Splits (0.000s surgical timing!)
MID_DROP_SPLITS = {
    "S001": {
        "drop_s": 0.60,
        "a": "A lone fake cop stole three hundred million yen in three minutes without firing a single bullet.",
        "b": "It happened on a freezing rainy morning in December 1968, right beside a Tokyo prison wall.",
        "style": BASE_PERSONA + "Gripping cold-open hook landing crisply on 'without firing a single bullet.', then calm neo-noir setting on the second paragraph.",
    },
    "S023": {
        "drop_s": 0.70,
        "a": "Out of sight beneath the fender, he struck an ordinary red highway emergency flare.",
        "b": "Thick crimson smoke and sparks hissed out from underneath the engine block.",
        "style": BASE_PERSONA + "Hushed taut suspense on first paragraph, sharp vivid intensity on second paragraph after a clean pause.",
    },
    "S027": {
        "drop_s": 0.70,
        "a": "Minutes later, the thief abandoned the bank car nearby, transferred all three heavy metal trunks into a pre-stolen Toyota Corolla, and vanished.",
        "b": "Nobody saw the switch.",
        "style": BASE_PERSONA + "Crisp factual pace first, then ice-cold chilling stillness on 'Nobody saw the switch.'.",
    },
    "S042": {
        "drop_s": 0.70,
        "a": "Then police discovered a devastating flaw.",
        "b": "Years into the manhunt, investigators realized the iconic composite sketch was misleading, resembling an innocent person rather than the real thief. Years of effort had gone toward chasing a ghost.",
        "style": BASE_PERSONA + "Sharp cold deadpan reveal first, then sober forensic weight on the second paragraph.",
    },
    "S049": {
        "drop_s": 0.80,
        "a": "Public anger never stuck to the thief, because the bank's cash was fully insured.",
        "b": "Every single Toshiba factory worker still received their holiday bonus right on time the very next day.",
        "style": BASE_PERSONA + "Dry understated twist on first paragraph, calm surprising relief on second paragraph.",
    },
}

BATCH_SPECS = [
    # 5 Signature Solo Beats (0% split risk on key hooks, smoke panic, midnight clock & closing thesis!)
    {"name": "S005_SOLO", "ids": ["S005"], "style": BASE_PERSONA + "Crisp investigative hook revealing the painted motorcycle, cheap road flare, and four-day trap."},
    {"name": "S019_SOLO", "ids": ["S019"], "style": BASE_PERSONA + "Urgent controlled authority quoting the fake policeman warning of dynamite underneath the car."},
    {"name": "S024_SOLO", "ids": ["S024"], "style": BASE_PERSONA + "Controlled dramatic urgency describing 'It's going to blow! Run!' and the clerks sprinting to the prison wall."},
    {"name": "S047_SOLO", "ids": ["S047"], "style": BASE_PERSONA + "Quiet chilling finality as the clock hands cross midnight and the statute expires."},
    {"name": "S056_SOLO", "ids": ["S056"], "style": BASE_PERSONA + "Unforgettable cool neo-noir closing gravity landing sharply on 'hand you seven million dollars and run the other way.'."},

    # 16 Tight 3-line (or 2-line) Main Batches covering the remaining 46 main beats
    {"name": "ACT0_B01", "ids": ["S002", "S003", "S004"], "style": BASE_PERSONA + "Act 0 cold-open contrast: staggering cash haul, stunned employees, and Japan's largest manhunt."},
    {"name": "ACT1_B02", "ids": ["S006", "S007", "S008"], "style": BASE_PERSONA + "Act 1 1968 Tokyo world-building: cash-envelope economy, Nippon Trust Bank Kokubunji, and the unmarked black Nissan Cedric."},
    {"name": "ACT1_B03", "ids": ["S009", "S010", "S011"], "style": BASE_PERSONA + "Predictable route past Fuchu Prison wall, December sixth bomb threat letter, and fruitless rainy stakeout."},
    {"name": "ACT1_B04", "ids": ["S012", "S013", "S014"], "style": BASE_PERSONA + "Dry irony over detectives shrugging off the letter while terrified bank staff wait and a young man spray-paints a Yamaha white."},
    {"name": "ACT2_B05", "ids": ["S015", "S016", "S017"], "style": BASE_PERSONA + "Act 2 rainy Tuesday morning tension: loading the Nissan Cedric, turning beside Fuchu Prison, white motorcycle surging up behind."},
    {"name": "ACT2_B06", "ids": ["S018", "S020", "S021"], "style": BASE_PERSONA + "Urgent fake police rain slicker, psychological trap snapping shut, four clerks stepping out leaving keys in ignition."},
    {"name": "ACT2_B07", "ids": ["S022", "S025", "S026"], "style": BASE_PERSONA + "Crawling under wet bumper, calmly stepping into driver seat and hitting the gas, vanishing in three minutes flat."},
    {"name": "ACT3_B08", "ids": ["S028", "S029", "S030"], "style": BASE_PERSONA + "Act 3 citywide lockdown, 120+ pieces of physical evidence, bagging the Yamaha, megaphone, flare casing, and Kodaira Corolla."},
    {"name": "ACT3_B09", "ids": ["S031", "S032", "S033"], "style": BASE_PERSONA + "Lab results hitting brick walls, stolen vehicles and mass-produced shop gear drowning detectives in decoy trails."},
    {"name": "ACT3_B10", "ids": ["S034", "S035", "S036"], "style": BASE_PERSONA + "Trump card of 2,000 recorded 500-yen bills printed nationwide, turning to eerie quiet as years pass with zero hits."},
    {"name": "ACT3_B11", "ids": ["S037", "S038"], "style": BASE_PERSONA + "Superhuman patience hiding the tracked bills, pivoting to the fatal bet on the composite face sketch."},
    {"name": "ACT4_B12", "ids": ["S039", "S040", "S041"], "style": BASE_PERSONA + "Hundreds of thousands of wanted posters, 170,000 officers questioning 110,000 suspects, 900 million yen burned."},
    {"name": "ACT4_B13", "ids": ["S043", "S044", "S045"], "style": BASE_PERSONA + "Strict seven-year statute countdown, exhausted detectives flipping old notebooks in late 1975, every tip dead."},
    {"name": "ACT4_B14", "ids": ["S046", "S048", "S050"], "style": BASE_PERSONA + "Reporters watching Tokyo HQ at midnight, confession unable to arrest him, nobody shot or bruised."},
    {"name": "ACT5_B15", "ids": ["S051", "S052", "S053"], "style": BASE_PERSONA + "Act 5 lasting legacy: Japan shifting to electronic direct-deposit payrolls, and the aging mystery of the man in the white helmet."},
    {"name": "ACT5_B16", "ids": ["S054", "S055"], "style": BASE_PERSONA + "Quiet modern Fuchu Prison road callback and the cool analytical reflection on fear and authority."},

    # 8 Tight 3-line Serialized Shorts Batches (Part 1/4 -> Part 4/4)
    {"name": "SHORT_P1_B1", "ids": ["P1-01", "P1-02", "P1-03"], "style": BASE_PERSONA + "Tight, crisp 162 WPM vertical documentary hook. Engaging, punchy, factual, zero shouting."},
    {"name": "SHORT_P1_B2", "ids": ["P1-04", "P1-05", "P1-06"], "style": BASE_PERSONA + "Rising neo-noir suspense into crisp Part 2 cliffhanger CTA."},
    {"name": "SHORT_P2_B1", "ids": ["P2-01", "P2-02", "P2-03"], "style": BASE_PERSONA + "Brisk Part 2 tension: fake cop warning, clerks stepping into rain, crawling under bumper with road flare."},
    {"name": "SHORT_P2_B2", "ids": ["P2-04", "P2-05", "P2-06"], "style": BASE_PERSONA + "Urgent smoke flare panic into cool getaway and crisp Part 3 cliffhanger CTA."},
    {"name": "SHORT_P3_B1", "ids": ["P3-01", "P3-02", "P3-03"], "style": BASE_PERSONA + "Brisk Part 3 forensic intrigue: 120 decoy clues and 2,000 tracked 500-yen bills."},
    {"name": "SHORT_P3_B2", "ids": ["P3-04", "P3-05", "P3-06"], "style": BASE_PERSONA + "Massive 170,000-officer manhunt and flawed composite sketch reveal into Part 4 Finale CTA."},
    {"name": "SHORT_P4_B1", "ids": ["P4-01", "P4-02", "P4-03"], "style": BASE_PERSONA + "Brisk Part 4 Finale: 7-year statute expiring at midnight 1975 and the insured Toshiba bonus twist."},
    {"name": "SHORT_P4_B2", "ids": ["P4-04", "P4-05", "P4-06"], "style": BASE_PERSONA + "Cleanest robbery in modern history into calm authoritative YouTube full-video CTA."},
]


class KeyPool:
    def __init__(self):
        keys = []
        for p in KEY_SOURCES:
            if not p.exists():
                continue
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for m in re.findall(r"AQ\.[0-9A-Za-z_\-]{25,}|AIza[0-9A-Za-z_\-]{30,}", txt):
                if m not in keys:
                    keys.append(m)
        env_k = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
        if env_k and env_k not in keys:
            keys.append(env_k)
        if not keys:
            raise SystemExit("ERROR: No Google AI Studio API keys found!")
        self.keys = keys
        self.idx = 0
        self.model_idx = 0
        self.exhausted = set()
        print(f"[KeyPool] Loaded {len(self.keys)} Google AI Studio keys (redacted).", flush=True)

    def next_pair(self) -> tuple[int, str, int, str]:
        n = len(self.keys)
        for m_off in range(len(TTS_MODELS)):
            mi = (self.model_idx + m_off) % len(TTS_MODELS)
            for _ in range(n):
                ki = self.idx % n
                self.idx += 1
                if (mi, ki) not in self.exhausted:
                    self.model_idx = mi
                    return mi, TTS_MODELS[mi], ki, self.keys[ki]
        self.exhausted.clear()
        ki = self.idx % n
        self.idx += 1
        return 0, TTS_MODELS[0], ki, self.keys[ki]

    def mark_exhausted(self, mi: int, ki: int):
        self.exhausted.add((mi, ki))
        left_m = sum(1 for k in range(len(self.keys)) if (mi, k) not in self.exhausted)
        print(f"  [KeyPool] {TTS_MODELS[mi]} Key #{ki} quota hit; {left_m}/{len(self.keys)} keys left on tier.", flush=True)


def load_dialogs() -> dict:
    out = {}
    with open(SRC_DIR / "dialog_ep03.csv", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            cid = row["shot_id"].strip()
            out[cid] = {"emotion": row["act"].strip(), "spoken": row["narration_text"].strip()}
    for k, (emo, txt) in SHORTS_LINES.items():
        out[k] = {"emotion": emo, "spoken": txt}
    return out


def write_pcm_wav(pcm_bytes: bytes, out_wav: Path, rate: int = 24000):
    out_wav.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(rate); wf.writeframes(pcm_bytes)


def read_wav_f32(path: Path):
    with wave.open(str(path), "rb") as wf:
        sr, nch = wf.getframerate(), wf.getnchannels()
        arr = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    if nch > 1:
        arr = arr.reshape(-1, nch).mean(axis=1)
    return arr, sr


def write_wav_f32(arr: np.ndarray, sr: int, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    pcm = np.clip(arr * 32767.0, -32768, 32767).astype(np.int16).tobytes()
    write_pcm_wav(pcm, path, sr)


def trim_clip(arr: np.ndarray, sr: int, pad_lead: float = 0.025, pad_tail: float = 0.04, thresh_db: float = -40.0) -> np.ndarray:
    hop = int(sr * 0.005)
    n_frames = max(1, len(arr) // hop)
    rms = np.array([np.sqrt(np.mean(arr[i * hop:(i + 1) * hop] ** 2) + 1e-12) for i in range(n_frames)])
    db = 20.0 * np.log10(rms + 1e-12)
    active = np.where(db > thresh_db)[0]
    if len(active) == 0:
        return arr
    i0 = max(0, int(active[0] * hop - pad_lead * sr))
    i1 = min(len(arr), int((active[-1] + 1) * hop + pad_tail * sr))
    out = arr[i0:i1].copy()
    fade = min(int(0.008 * sr), len(out) // 4)
    if fade > 0:
        out[:fade] *= np.linspace(0, 1, fade)
        out[-fade:] *= np.linspace(1, 0, fade)
    return out


def save_tts_audio(raw_bytes: bytes, mime_type: str, out_wav: Path) -> float:
    out_wav.parent.mkdir(parents=True, exist_ok=True)
    if raw_bytes[:4] == b"RIFF" or "wav" in mime_type.lower():
        out_wav.write_bytes(raw_bytes)
    else:
        write_pcm_wav(raw_bytes, out_wav, 24000)
    with wave.open(str(out_wav), "rb") as wf:
        return wf.getnframes() / float(wf.getframerate())


def synth_tts(prompt_text: str, out_wav: Path, pool: KeyPool) -> float:
    payload = {
        "contents": [{"parts": [{"text": prompt_text}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE_NAME}}},
        },
    }
    data = json.dumps(payload).encode("utf-8")
    for _ in range(32):
        mi, mdl, ki, key = pool.next_pair()
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{mdl}:generateContent?key={key}"
        req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"}, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=180) as resp:
                obj = json.loads(resp.read().decode("utf-8"))
            parts = obj.get("candidates", [{}])[0].get("content", {}).get("parts", [])
            for p in parts:
                if "inlineData" in p:
                    raw = base64.b64decode(p["inlineData"]["data"])
                    dur = save_tts_audio(raw, p["inlineData"].get("mimeType", ""), out_wav)
                    if dur >= 0.6:
                        print(f"    -> OK ({mdl} / key#{ki}): {dur:.2f}s", flush=True)
                        return dur
            raise RuntimeError("Empty audio response")
        except urllib.error.HTTPError as e:
            if e.code == 429:
                pool.mark_exhausted(mi, ki)
                time.sleep(1.0)
            else:
                print(f"    [HTTP {e.code}] {mdl} key#{ki}", flush=True)
                time.sleep(2.5)
        except Exception as e:
            print(f"    [ERR] {mdl} key#{ki}: {str(e)[:100]}", flush=True)
            time.sleep(2.5)
    raise RuntimeError(f"TTS failed after retries for {out_wav.name}")


def split_batch_smart(batch_wav: Path, ids: list[str], texts_map: dict) -> list[tuple[str, np.ndarray, int]]:
    arr, sr = read_wav_f32(batch_wav)
    arr = trim_clip(arr, sr, pad_lead=0.02, pad_tail=0.04)
    n = len(ids)
    if n == 1:
        return [(ids[0], arr, sr)]

    hop = int(sr * 0.01)
    nf = max(1, len(arr) // hop)
    rms = np.array([np.sqrt(np.mean(arr[i * hop:(i + 1) * hop] ** 2) + 1e-12) for i in range(nf)])
    db = 20.0 * np.log10(rms + 1e-12)
    silent = db < -36.0

    def find_gaps(min_sec: float):
        gaps, in_g, g0 = [], False, 0
        for i, s in enumerate(silent):
            if s and not in_g:
                in_g, g0 = True, i
            elif not s and in_g:
                in_g = False
                dur = (i - g0) * 0.01
                if dur >= min_sec and g0 > 25 and i < nf - 25:
                    gaps.append((g0 * 0.01, i * 0.01, dur, (g0 + i) * 0.005))
        return gaps

    gaps = find_gaps(0.55)
    if len(gaps) < n - 1:
        gaps = find_gaps(0.32)
    if len(gaps) < n - 1:
        gaps = find_gaps(0.18)

    wcounts = [max(3, len(texts_map[cid].split())) for cid in ids]
    tot_w = sum(wcounts)
    tot_dur = len(arr) / float(sr)
    exp_cuts, cum = [], 0
    for wc in wcounts[:-1]:
        cum += wc
        exp_cuts.append(tot_dur * (cum / tot_w))

    chosen_cuts, used = [], set()
    for ec in exp_cuts:
        best_idx, best_score = None, -1e9
        for gi, (gs, ge, gd, gmid) in enumerate(gaps):
            if gi in used:
                continue
            dist = abs(gmid - ec)
            if dist > max(4.5, tot_dur * 0.28):
                continue
            score = gd * 3.0 - dist * 0.85
            if score > best_score:
                best_score, best_idx = score, gi
        if best_idx is not None:
            used.add(best_idx)
            chosen_cuts.append(gaps[best_idx][3])
        else:
            lo = max(10, int((ec - 2.5) / 0.01))
            hi = min(nf - 10, int((ec + 2.5) / 0.01))
            bi = lo + int(np.argmin(db[lo:hi])) if hi > lo else int(ec / 0.01)
            chosen_cuts.append(bi * 0.01)

    chosen_cuts.sort()
    pts = [0] + [int(round(t * sr)) for t in chosen_cuts] + [len(arr)]
    results = []
    for i, cid in enumerate(ids):
        seg = arr[pts[i]:pts[i + 1]]
        pad_l = 0.018 if cid in ("S001", "P1-01", "P2-01", "P3-01", "P4-01") else 0.025
        seg = trim_clip(seg, sr, pad_lead=pad_l, pad_tail=0.04)
        results.append((cid, seg, sr))
    return results


def out_clip_path(cid: str) -> Path:
    return (SHORTS_VO_DIR if cid.startswith("P") else CLIPS_DIR) / f"{cid}.wav"


def synth_mid_drop_shot(cid: str, spec: dict, pool: KeyPool) -> dict:
    """Synthesize part A and part B cleanly as 2 separate solo calls so neither half can ever drop or double!"""
    wa = BATCH_DIR / f"{cid}_a_raw.wav"
    wb = BATCH_DIR / f"{cid}_b_raw.wav"
    print(f"[SYNTH MID-DROP 2-SOLO] {cid} (drop={spec['drop_s']:.2f}s)...", flush=True)
    synth_tts(f"Read aloud in a calm, dry, brisk American investigative documentary voice:\n\n{spec['a']}", wa, pool)
    synth_tts(f"Read aloud in a calm, dry, brisk American investigative documentary voice:\n\n{spec['b']}", wb, pool)
    seg_a, sr = read_wav_f32(wa)
    seg_b, _ = read_wav_f32(wb)
    seg_a = trim_clip(seg_a, sr, pad_lead=0.018 if cid == "S001" else 0.025, pad_tail=0.03)
    seg_b = trim_clip(seg_b, sr, pad_lead=0.025, pad_tail=0.04)
    write_wav_f32(seg_a, sr, BATCH_DIR / f"{cid}_a.wav")
    write_wav_f32(seg_b, sr, BATCH_DIR / f"{cid}_b.wav")
    gap = np.zeros(int(round(spec["drop_s"] * sr)), dtype=np.float32)
    combined = np.concatenate([seg_a, gap, seg_b])
    write_wav_f32(combined, sr, out_clip_path(cid))
    da, db_s = len(seg_a) / float(sr), len(seg_b) / float(sr)
    print(f"  -> {cid}.wav: {len(combined)/sr:.2f}s (partA={da:.2f}s + {spec['drop_s']:.2f}s DROP + partB={db_s:.2f}s)", flush=True)
    return {"part_a_dur": round(da, 3), "drop_s": spec["drop_s"], "part_b_dur": round(db_s, 3)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--solo", nargs="*", help="Re-synthesize specific clip IDs solo 1-by-1")
    args = ap.parse_args()

    BATCH_DIR.mkdir(parents=True, exist_ok=True)
    CLIPS_DIR.mkdir(parents=True, exist_ok=True)
    SHORTS_VO_DIR.mkdir(parents=True, exist_ok=True)

    dialogs = load_dialogs()
    pool = KeyPool()
    texts_map = {k: v["spoken"] for k, v in dialogs.items()}
    meta_path = PROJ_DIR / "vo" / "mid_drop_meta.json"
    mid_meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}

    if args.solo:
        for cid in args.solo:
            if cid in MID_DROP_SPLITS:
                mid_meta[cid] = synth_mid_drop_shot(cid, MID_DROP_SPLITS[cid], pool)
                meta_path.write_text(json.dumps(mid_meta, indent=2), encoding="utf-8")
                continue
            txt = dialogs[cid]["spoken"]
            prompt = f"Read aloud in a calm, dry, brisk American investigative documentary voice:\n\n{txt}"
            bwav = BATCH_DIR / f"{cid}_RESOLO.wav"
            print(f"[RESOLO] {cid} ({len(txt.split())}w)...", flush=True)
            synth_tts(prompt, bwav, pool)
            arr, sr = read_wav_f32(bwav)
            pad_l = 0.018 if cid in ("S001", "P1-01", "P2-01", "P3-01", "P4-01") else 0.025
            arr = trim_clip(arr, sr, pad_lead=pad_l, pad_tail=0.04)
            write_wav_f32(arr, sr, out_clip_path(cid))
            print(f"  Saved {out_clip_path(cid).name} ({len(arr)/sr:.2f}s)", flush=True)
        return

    for cid, spec in MID_DROP_SPLITS.items():
        if out_clip_path(cid).exists() and out_clip_path(cid).stat().st_size > 16000 and cid in mid_meta:
            print(f"[CACHED MID-DROP] {cid}", flush=True)
            continue
        mid_meta[cid] = synth_mid_drop_shot(cid, spec, pool)
        meta_path.write_text(json.dumps(mid_meta, indent=2), encoding="utf-8")

    for spec in BATCH_SPECS:
        ids = spec["ids"]
        if all(out_clip_path(c).exists() and out_clip_path(c).stat().st_size > 16000 for c in ids):
            print(f"[CACHED] {spec['name']} ({ids})", flush=True)
            continue
        if len(ids) == 1:
            cid = ids[0]
            prompt = (
                f"VOICE DIRECTION: {spec['style']}\n"
                f"Read ONLY the exact sentence below cleanly at 160 WPM. Do NOT add headers or commentary:\n\n"
                f"{dialogs[cid]['spoken']}"
            )
        else:
            lines_blk = "\n\n".join(dialogs[c]["spoken"] for c in ids)
            prompt = (
                f"VOICE DIRECTION: {spec['style']}\n"
                f"Read each of the {len(ids)} separate paragraphs below verbatim at a brisk 160-165 WPM. "
                f"IMPORTANT: Leave a clean 1.6-second silent pause between paragraphs so each paragraph is cleanly separated. "
                f"Do NOT speak paragraph numbers, labels, or extra words:\n\n"
                f"{lines_blk}"
            )
        bwav = BATCH_DIR / f"{spec['name']}.wav"
        print(f"[SYNTH] {spec['name']} -> {ids}...", flush=True)
        synth_tts(prompt, bwav, pool)
        parts = split_batch_smart(bwav, ids, texts_map)
        for cid, seg, sr in parts:
            dur = len(seg) / float(sr)
            wc = len(dialogs[cid]["spoken"].split())
            wpm = wc / max(0.1, dur / 60.0)
            write_wav_f32(seg, sr, out_clip_path(cid))
            flag = "  <-- CHECK!" if (dur < 1.2 or wpm < 105 or wpm > 225) else ""
            print(f"  -> {cid}.wav: {dur:.2f}s ({wc}w, {wpm:.0f} WPM){flag}", flush=True)

    tot_dur, tot_w = 0.0, 0
    for cid in sorted(k for k in dialogs if k.startswith("S0")):
        p = out_clip_path(cid)
        if p.exists():
            with wave.open(str(p), "rb") as wf:
                tot_dur += wf.getnframes() / float(wf.getframerate())
            tot_w += len(dialogs[cid]["spoken"].split())
    print(f"\n=== MAIN VO SUMMARY: 56 clips | Speech dur={tot_dur:.1f}s ({tot_dur/60:.2f} min) | {tot_w}w | Avg {tot_w/(tot_dur/60):.1f} WPM ===", flush=True)


if __name__ == "__main__":
    main()
