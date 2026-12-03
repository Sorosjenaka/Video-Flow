# PROMPT TEGAS UNTUK AI AGENT LAIN ("AGENT CUKI") — KUNCI 100% IDENTIK EP01–EP03!

Gunakan prompt di bawah ini setiap kali AI agent lain hasilnya melenceng, berbeda gaya, atau kamu ingin memaksanya memproduksi **Episode 4 (atau Episode 5+)** persis 100% sama dengan standar **EP01–EP03**.

Cukup ganti `[EP_ID]` dan `[TOPIK_ATAU_FOLDER_EP04]` lalu copas seluruh blok di bawah ke chat agent tersebut:

```text
STOP BERIMPROVISASI DAN STOP BIKIN GAYA SENDIRI!
Hasil video dan thumbnail Episode 4 kamu sebelumnya BERBEDA JAUH dari standar Episode 1–3 saya.

Sekarang ikuti perintah keras ini TANPA BANTAHAN dan TANPA LOMPAT LANGKAH:

1. CLONE / PULL VERSI TERBARU REPO REFERENSI RESMI SAYA:
   https://github.com/Sorosjenaka/Video-Flow
   (Jika folder `Video-Flow` sudah ada, jalankan `git pull origin main` dan jalankan ulang `powershell -ExecutionPolicy Bypass -File .\install_on_new_laptop.ps1` agar aturan `b4pp-ironclad-clone-law.md` dan skill terbaru terpasang!)

2. WAJIB BACA & LIHAT PAKAI MATAMU SENDIRI (`read_file`) SEBELUM MENULIS 1 BARIS KODE ATAU MEMBUAT 1 GAMBAR:
   - Baca penuh: `Video-Flow/rules/b4pp-ironclad-clone-law.md`
   - Baca penuh: `Video-Flow/HOW_TO_WORK_EP04_PLUS.md`
   - Baca penuh: `Video-Flow/skills/b4pp-flow-stickman-studio/SKILL.md`
   - BUKA & AMATI SEMUA 7 GAMBAR BUKTI VISUAL DI `Video-Flow/golden-references/`:
     * `01_THUMB_EP01_HotelNewWorld.jpg`
     * `02_THUMB_EP02_BaringsBank.jpg`
     * `03_THUMB_EP03_Tokyo300M.jpg`
     * `04_MAIN_16x9_7EDITORIAL_EP03.jpg`
     * `05_MAIN_16x9_16UP_EP03.jpg`
     * `06_SHORTS_9x16_4x4_EP03.jpg`
     * `07_SHORTS_9x16_4x4_EP01.jpg`

3. KONFIRMASI VISUAL DULU SEBELUM KERJA:
   Setelah melihat 7 gambar di `golden-references/`, sebutkan secara singkat apa saja perbedaan hasil Episode 4 kamu sebelumnya dibanding standar EP01–EP03 (thumbnail, gaya stickman, teks 16:9, gaya Shorts 9:16, End-Card, audio/ukuran file).

4. KERJAKAN ULANG EPISODE `[EP_ID]` (`[TOPIK_ATAU_FOLDER_EP04]`) DENGAN HUKUM BESI BERIKUT:
   - **DILARANG mengarang skrip render sendiri** (dilarang `ffmpeg zoompan` murahan, MoviePy, atau subtitle CapCut). **WAJIB salin & adaptasi skrip resmi di `Video-Flow/pipeline-templates/`**:
     * Thumbnail: WAJIB pakai `make_thumbnail_b4pp_template.py` di atas plate Google Flow `2K` bersih TANPA TEKS (ruang gelap kosong 40% kiri atas, stickman hero di kanan 55–60%). DILARANG membiarkan AI menulis teks di thumbnail!
     * VO & Retime: WAJIB pakai `generate_vo_template.py` (Gemini TTS `Orus`, 2-solo split untuk 5 Silence Drops, 100% Blind Audit sampai `Flagged: 0`) + `audit_and_sync_template.py` + `build_retime_template.py`.
     * Audio: WAJIB pakai `build_earshot_sfx_template.py` (zero klakson) + `render_bgm_tone_template.py` (`Tone.FeedbackDelay`, DILARANG `Tone.Freeverb`) + `build_master_audio_template.py`. Dengarkan dulu 2 sampel `.wav` 20 detik via `read_file`!
     * Video Utama 16:9: WAJIB pakai `render_16x9_template.py` (`--preview-overlays` dulu -> cek mata -> `--workers 4 --crf 22`, ukuran ~430–540 MB, **ZERO burned-in subtitles**, hanya `6–8` Editorial Archival Captions tanpa kotak, cover `attached_pic` TANPA `-shortest`, Post-AAC `alimiter=limit=0.72` -> `I ≈ -14.0 LUFS` & `TP <= -1.2 dBFS`).
     * 4 Shorts Vertical 9:16 (`Part 1`–`Part 4 Finale`): WAJIB pakai `build_shorts_4part_template.py` (`--crf 21`, font **`Anton.ttf` + `ArchivoBlack.ttf`** dari `pipeline-templates/fonts/`, **ZERO badge `PART X/4`** di header maupun End-Card, subtitle kinetik ALL-CAPS emas/merah, End-Card obsidian `prebake_custom_endcard()` bebas titik kuning nyasar, `4× .srt` terpisah).
   - **Aset Google Flow `2K` (`B4++ Zero-Skin-Tone Expressive Stickman`)**:
     * Jika ada plate shot yang melenceng (warna kulit peach / lengan baju kain / lengan ekstra / resolusi `1K` < 2500px), WAJIB perbaiki hanya shot yang cacat lewat Google Flow `2K Resolusi ditingkatkan` + `flow-pixel-review`!

5. HARD GATE WAJIB SEBELUM LAPOR SELESAI:
   - Jalankan `qa_hardgate_template.py` (WAJIB `black=0`, `freeze=0`, `AI-leaks=0`, `Post-AAC TP <= -1.0 dBFS`, `onset <= 0.15s`, `attached_pic=1`).
   - Bandingkan langsung via `read_file`: Thumbnail baru vs `golden-references/01..03_THUMB_*.jpg`, Contact Sheet 16:9 vs `04..05`, dan Contact Sheet 4×4 Shorts vs `06..07`, lalu tonton klip `.mp4` final.
   - Jika masih ada perbedaan sekecil apa pun dengan EP01–EP03 -> PERBAIKI SENDIRI DULU, JANGAN LAPOR SELESAI!
```
