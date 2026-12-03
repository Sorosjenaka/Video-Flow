# PROMPT 0 — Setup & Migrasi Laptop Baru (Cukup Copas 1 Kali!)

Di laptop baru, cukup tempel prompt ini ke Antigravity / AI Agent — agen akan otomatis membaca repo `https://github.com/Sorosjenaka/Video-Flow` beserta seluruh daftar GitHub & tools di `TOOLS_AND_GITHUB_DEPS.md` lalu memasangnya:

```text
Saya baru migrasi ke laptop baru. Tolong clone dan baca penuh repo GitHub saya ini:
https://github.com/Sorosjenaka/Video-Flow

Ikuti panduan di `README.md` dan `TOOLS_AND_GITHUB_DEPS.md`:
1. Jalankan `.\install_on_new_laptop.ps1 -InstallCoreTools` untuk memasang:
   - Seluruh Skills (`b4pp-flow-stickman-studio`, `b4pp-thriller-doc-cinema-production`, `flow-stickman-qc`, `2d-longform-viral-camera-pacing-fx`), Rules (`google-flow-2k-mandatory.md`, `flow-still-parallel-qc.md`, `character-pose-variety.md`), dan Subagents (`flow-pixel-review.md`, `flow-shot-brief.md`) ke `~/.gemini/config/` & `~/.claude/`.
   - Core GitHub Tools: `Leonxlnx/earshot`, `JuneYaooo/rea-video`, `gnipbao/moodreel`, `Clipwing/skills`.
   - Python packages (`pipeline-templates/requirements.txt`) & Playwright Chromium.
2. Cek & install system CLI yang belum ada (`python`, `ffmpeg`, `ffprobe`, `node`, `uv`, `yt-dlp`) secara CPU-safe di Windows.
3. Siapkan file `.env.local` dari `pipeline-templates/.env.example` agar saya tinggal isi `GEMINI_API_KEY`, dan pastikan font `Anton.ttf` + `ArchivoBlack.ttf` tersedia.
4. Tanyakan ke saya apakah perlu sekalian pasang Tier 2/3 tambahan dari `TOOLS_AND_GITHUB_DEPS.md` (`DeusData/codebase-memory-mcp`, `INK-Q/agy-fast`, Storytold Craft Suite, `nexu-io/open-design`, serta repo backup `Sorosjenaka/Motion-Skill` & `Sorosjenaka/Research-and-Story-Telling-`).
5. Laporkan status semua alat dalam tabel singkat agar saya bisa langsung masuk ke Prompt 1.
```
