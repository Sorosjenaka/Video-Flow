# Video-Flow — `B4++` Google Flow Stickman Documentary Studio (Migration & Prompt Pack)

Repositori migrasi **all-in-one** untuk memproduksi serial dokumenter investigasi US bergaya **Fern / Lemmino / ColdFusion** dengan karakter **`B4++ Zero-Skin-Tone Expressive Stickman`** dari **Google Flow Native `2K` (`2752×1536`)** — menghasilkan paket **1 Video Utama YouTube 16:9 (`~10 menit`, `CRF 22`, ZERO burned-in subs)** + **4 Video Vertical 9:16 berurutan (`Part 1`–`Part 4 Finale` untuk YouTube Shorts & Facebook Pro Reels)**.

Teruji penuh lintas 3 episode produksi nyata:
- **EP01**: *Hotel New World (Singapore, 1986)*
- **EP02**: *The Man Who Broke Barings Bank (`Account 88888`, 1995)*
- **EP03**: *How a Fake Cop Stole 300 Million Yen in 3 Minutes (Tokyo, 1968)*

---

## SUPER-PROMPT MIGRASI 1-COPAS DI LAPTOP BARU

Di laptop baru, kamu cukup **copas 1 blok ini** ke chat Antigravity / AI Agent — agen akan otomatis membaca repo ini beserta seluruh daftar GitHub & tools di [`TOOLS_AND_GITHUB_DEPS.md`](TOOLS_AND_GITHUB_DEPS.md) dan memasangnya:

```text
Saya baru migrasi ke laptop baru. Tolong clone dan baca penuh repo GitHub saya ini:
https://github.com/Sorosjenaka/Video-Flow

Ikuti panduan di `README.md` dan `TOOLS_AND_GITHUB_DEPS.md`:
1. Jalankan `.\install_on_new_laptop.ps1 -InstallCoreTools` untuk memasang seluruh Skills, Rules, Subagents (`~/.gemini/config/` & `~/.claude/`), Python packages, Playwright Chromium, dan clone core GitHub tools (`Leonxlnx/earshot`, `JuneYaooo/rea-video`, `gnipbao/moodreel`, `Clipwing/skills`).
2. Cek & install runtime yang belum ada (Python, FFmpeg, Node.js, uv, yt-dlp) secara CPU-safe di Windows.
3. Siapkan template `.env.local` dari `pipeline-templates/.env.example` agar saya tinggal isi `GEMINI_API_KEY`.
4. Jika saya minta "install Tier 3 juga", lanjutkan pasang Storytold Craft Suite, OpenDesign, `codebase-memory-mcp`, `agy-fast`, dan repo backup `Sorosjenaka/Motion-Skill` + `Sorosjenaka/Research-and-Story-Telling-`.
5. Setelah beres, laporkan status semua tools dalam tabel singkat supaya saya bisa langsung pakai Prompt 1 dari `prompts/PROMPTS_ALL_IN_ONE_COPYPASTE.md`.
```

---

## Atau Jalankan Manual via PowerShell (3 Menit!)

```powershell
git clone https://github.com/Sorosjenaka/Video-Flow.git
cd Video-Flow

# Opsi A: Pasang Skills + Rules + Subagents saja (cepat, 10 detik)
powershell -ExecutionPolicy Bypass -File .\install_on_new_laptop.ps1

# Opsi B: Pasang Skills + Rules + Subagents + Core GitHub Tools (earshot, rea-video, moodreel, clipwing-skills) + Python deps
powershell -ExecutionPolicy Bypass -File .\install_on_new_laptop.ps1 -InstallCoreTools
```

---

## Daftar Lengkap Tools & Repo GitHub yang Dipakai

Lihat katalog lengkap beserta URL GitHub terverifikasi, versi, lokasi folder, perintah install, dan template `mcp_config.json` di:
- **[`TOOLS_AND_GITHUB_DEPS.md`](TOOLS_AND_GITHUB_DEPS.md)**

Ringkasan cepat repo GitHub penting di dalamnya:
- **Core Video/Audio**: `Leonxlnx/earshot`, `JuneYaooo/rea-video`, `gnipbao/moodreel`, `Clipwing/skills`, `yt-dlp/yt-dlp`
- **Agent & MCP Speed**: `DeusData/codebase-memory-mcp`, `INK-Q/agy-fast`
- **Storytold Craft Suite (Opsional)**: `storytold/effectcraft`, `storytold/filmcraft`, `storytold/soundcraft`, `storytold/vectorcraft`, `storytold/texturecraft`, `storytold/solidcraft`
- **Design & Repo Pribadi Lain (Opsional)**: `nexu-io/open-design`, `artemnovitckii/claude-animation-skills`, `Sorosjenaka/Motion-Skill`, `Sorosjenaka/Research-and-Story-Telling-`

---

## Daftar Prompt Siap Copas (`prompts/`)

Cukup buka file yang dibutuhkan, ganti `[EP_ID]` dan `[TOPIK]`, lalu tempel ke chat:

| Tahap | File Prompt | Kegunaan |
|---|---|---|
| **Semua Jadi 1** | [`prompts/PROMPTS_ALL_IN_ONE_COPYPASTE.md`](prompts/PROMPTS_ALL_IN_ONE_COPYPASTE.md) | Cheat-sheet lengkap Prompt 0 s.d. Prompt 4 dalam 1 file |
| **Tahap 0** | [`prompts/00_SETUP_NEW_LAPTOP.md`](prompts/00_SETUP_NEW_LAPTOP.md) | Setup otomatis semua tools, repo GitHub & environment di laptop baru |
| **Tahap 1** | [`prompts/01_RESEARCH_AND_SCRIPT_B4PP.md`](prompts/01_RESEARCH_AND_SCRIPT_B4PP.md) | Riset fakta + Naskah 5-Act (`56` shot) + 4 Shorts + `dialog.csv` + `prompts.json` + SEO Pack |
| **Tahap 2** | [`prompts/02_GOOGLE_FLOW_2K_GENERATION_QC.md`](prompts/02_GOOGLE_FLOW_2K_GENERATION_QC.md) | Generate `56` plate Native `2K` (`2752×1536`) + Thumbnail di Google Flow + Parallel Pixel QC |
| **Tahap 3** | [`prompts/03_PRODUCTION_16x9_AND_4SHORTS_V2.md`](prompts/03_PRODUCTION_16x9_AND_4SHORTS_V2.md) | Produksi Final `1× 16:9` (`CRF 22`, ZERO burned-in subs, 7 Editorial Captions, 5 Silence Drops, Post-AAC `TP <= -1.2 dBFS`) + `4× 9:16` Shorts V2 (`Anton+ArchivoBlack`, ZERO `PART X/4` badge, Obsidian End-Cards) + Zero-Defect QA |
| **Tahap 4** | [`prompts/04_QUICK_FIX_AND_REVISION.md`](prompts/04_QUICK_FIX_AND_REVISION.md) | Perbaikan cepat ukuran file, True Peak audio, atau repair 1–3 shot Flow |
| **Kunci Agent Lain!** | [`prompts/05_DISCIPLINE_AGENT_CUKI_FIX_EP04.md`](prompts/05_DISCIPLINE_AGENT_CUKI_FIX_EP04.md) | **Prompt Tegas Anti-Ngarang** untuk memaksa AI agent lain meniru 100% EP01–EP03 (Thumbnail + 16:9 + 4 Shorts) |

---

## Struktur Repositori

```text
Video-Flow/
├── README.md                        # Panduan + Super-Prompt 1-Copas laptop baru
├── HOW_TO_WORK_EP04_PLUS.md         # SOP Wajib 9 Langkah Berurutan (Anti-Improvisasi!)
├── TOOLS_AND_GITHUB_DEPS.md         # Daftar lengkap semua GitHub repo, CLI, MCP & plugin
├── install_on_new_laptop.ps1        # Installer 1-klik (Skills/Rules/Agents + opsi -InstallCoreTools)
├── golden-references/               # 7 gambar bukti visual EP01-EP03 (WAJIB dibuka agent via read_file!)
├── prompts/                         # Semua prompt siap copas (termasuk Prompt 05 Anti-Ngarang)
├── skills/                          # Skill permanen (b4pp-flow-stickman-studio V4, dll.)
├── rules/                           # b4pp-ironclad-clone-law.md (12 Larangan Keras) + 2K Flow + QC
├── agents/                          # Definisi subagent flow-pixel-review & flow-shot-brief
├── style-bible/                     # 3 dokumen Style Bible B4++ terkunci
├── pipeline-templates/              # Skrip Python & Tone.js bebas-secret + make_thumbnail_b4pp_template.py + font OFL
└── examples/                        # Blueprint & QA referensi lengkap dari EP01, EP02, dan EP03
```
