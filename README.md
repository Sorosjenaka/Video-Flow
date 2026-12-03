# Video-Flow — `B4++` Google Flow Stickman Documentary Studio (Migration & Prompt Pack)

Repositori migrasi lengkap untuk memproduksi serial dokumenter investigasi US bergaya **Fern / Lemmino / ColdFusion** dengan karakter **`B4++ Zero-Skin-Tone Expressive Stickman`** dari **Google Flow Native `2K` (`2752×1536`)** — menghasilkan paket **1 Video Utama YouTube 16:9 (`~10 menit`, `CRF 22`, ZERO burned-in subs)** + **4 Video Vertical 9:16 berurutan (`Part 1`–`Part 4 Finale` untuk YouTube Shorts & Facebook Pro Reels)**.

Teruji penuh lintas 3 episode produksi nyata:
- **EP01**: *Hotel New World (Singapore, 1986)*
- **EP02**: *The Man Who Broke Barings Bank (`Account 88888`, 1995)*
- **EP03**: *How a Fake Cop Stole 300 Million Yen in 3 Minutes (Tokyo, 1968)*

---

## Cara Migrasi Cepat ke Laptop Baru (3 Menit!)

### Langkah 1 — Clone Repo di Laptop Baru
```powershell
git clone https://github.com/Sorosjenaka/Video-Flow.git
cd Video-Flow
```

### Langkah 2 — Jalankan Installer Otomatis (Skills + Rules + Subagents)
```powershell
powershell -ExecutionPolicy Bypass -File .\install_on_new_laptop.ps1
```
Skrip ini otomatis menyalin seluruh:
- **Skills** (`b4pp-flow-stickman-studio`, `b4pp-thriller-doc-cinema-production`, `flow-stickman-qc`, `2d-longform-viral-camera-pacing-fx`) ke `~/.gemini/config/skills/` **dan** `~/.claude/skills/`
- **Rules** (`google-flow-2k-mandatory.md`, `flow-still-parallel-qc.md`, `character-pose-variety.md`) ke `~/.gemini/config/rules/`
- **Subagents** (`flow-pixel-review.md`, `flow-shot-brief.md`) ke `~/.gemini/config/agents/`

### Langkah 3 — Siapkan API Key & Dependensi Python
1. Salin `pipeline-templates/.env.example` menjadi `.env.local` di root workspace kamu, lalu isi `GEMINI_API_KEY` (atau beberapa key rotasi Google AI Studio). **Jangan pernah commit `.env.local` ke GitHub!**
2. Install paket Python:
   ```powershell
   pip install -r .\pipeline-templates\requirements.txt
   ```
3. Pastikan `ffmpeg` & `ffprobe` ada di PATH, lalu buka `prompts/00_SETUP_NEW_LAPTOP.md` dan tempel ke Antigravity agar environment diverifikasi penuh.

---

## Daftar Prompt Siap Copas (`prompts/`)

Cukup buka file yang dibutuhkan, ganti `[EP_ID]` dan `[TOPIK]`, lalu tempel ke chat:

| Tahap | File Prompt | Kegunaan |
|---|---|---|
| **Semua Jadi 1** | [`prompts/PROMPTS_ALL_IN_ONE_COPYPASTE.md`](prompts/PROMPTS_ALL_IN_ONE_COPYPASTE.md) | Cheat-sheet lengkap Prompt 0 s.d. Prompt 4 dalam 1 file |
| **Tahap 0** | [`prompts/00_SETUP_NEW_LAPTOP.md`](prompts/00_SETUP_NEW_LAPTOP.md) | Cek & lengkapi environment di laptop baru (cukup sekali) |
| **Tahap 1** | [`prompts/01_RESEARCH_AND_SCRIPT_B4PP.md`](prompts/01_RESEARCH_AND_SCRIPT_B4PP.md) | Riset fakta + Naskah 5-Act (`56` shot) + 4 Shorts + `dialog.csv` + `prompts.json` + SEO Pack |
| **Tahap 2** | [`prompts/02_GOOGLE_FLOW_2K_GENERATION_QC.md`](prompts/02_GOOGLE_FLOW_2K_GENERATION_QC.md) | Generate `56` plate Native `2K` (`2752×1536`) + Thumbnail di Google Flow + Parallel Pixel QC |
| **Tahap 3** | [`prompts/03_PRODUCTION_16x9_AND_4SHORTS_V2.md`](prompts/03_PRODUCTION_16x9_AND_4SHORTS_V2.md) | Produksi Final `1× 16:9` (`CRF 22`, ZERO burned-in subs, 7 Editorial Captions, 5 Silence Drops, Post-AAC `TP <= -1.2 dBFS`) + `4× 9:16` Shorts V2 (`Anton+ArchivoBlack`, ZERO `PART X/4` badge, Obsidian End-Cards) + Zero-Defect QA |
| **Tahap 4** | [`prompts/04_QUICK_FIX_AND_REVISION.md`](prompts/04_QUICK_FIX_AND_REVISION.md) | Perbaikan cepat ukuran file, True Peak audio, atau repair 1–3 shot Flow |

---

## Struktur Repositori

```text
Video-Flow/
├── README.md
├── install_on_new_laptop.ps1        # Installer 1-klik ke ~/.gemini/config & ~/.claude
├── prompts/                         # Semua prompt siap copas per tahap
├── skills/                          # Skill permanen (b4pp-flow-stickman-studio V4, dll.)
├── rules/                           # Aturan keras 2K Google Flow & Parallel QC
├── agents/                          # Definisi subagent flow-pixel-review & flow-shot-brief
├── style-bible/                     # 3 dokumen Style Bible B4++ terkunci
├── pipeline-templates/              # Skrip Python & Tone.js bebas-secret + font OFL + .env.example
└── examples/                        # Blueprint & QA referensi dari EP01, EP02, dan EP03
```

---

## Standar Kunci Kualitas V4 (Hasil Evaluasi EP01–EP03)
- **Google Flow `2K` Wajib**: `2752×1536` (`2K Resolusi ditingkatkan`), dilarang keras `1K`, karakter **Zero-Skin-Tone Stickman** (kepala kapur putih, sleeveless vest, tepat 2 lengan stick hitam + sarung tangan putih).
- **16:9 Main Master**: `CRF 22` (`~430–540 MB` tajam, tidak bengkak `800+ MB`), **ZERO burned-in subtitles**, hanya `6–8` Editorial Archival Captions tanpa kotak, cover thumbnail `attached_pic` (tanpa `-shortest`), Post-AAC `I ≈ -14.0 LUFS` & `TP <= -1.2 dBFS`.
- **4× 9:16 Shorts / FB Pro Reels**: Tipografi `Anton + ArchivoBlack` ALL-CAPS kinetik, **TANPA badge `PART X/4`** (anti-spoiler), End-Card obsidian bersih (`WAIT FOR PART 2/3/4` / `FULL CASE COMPLETE` + YouTube play icon + `LINK IN BIO`, tanpa titik nyasar).
