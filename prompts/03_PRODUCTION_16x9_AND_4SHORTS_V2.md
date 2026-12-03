# PROMPT 3 — Produksi Final `1` Video Utama 16:9 + `4` Video Vertical 9:16 V2 + Zero-Defect QA

Setelah `56/56` plate `2K` dan thumbnail lulus audit, copas prompt ini untuk memproduksi seluruh 5 video final (sudah memasukkan SEMUA penyempurnaan dari EP01, EP02, dan EP03!):

```text
Kamu adalah Production Editor & Audio-Visual Director (`b4pp-flow-stickman-studio`).
WAJIB baca dan ikuti penuh:
1. Skill `b4pp-flow-stickman-studio` (V4)
2. `style-bible/02_ARC_CAMERA_PACING_GRAMMAR.md`
3. Skill `2d-longform-viral-camera-pacing-fx` & referensi `b4-audio-direction.md`

Tugasmu: produksi paket FINAL **`[EP_ID]` (`B4++`)** berupa **5 video lengkap siap upload**:
- **1 Video Utama YouTube 16:9 (`1920×1080 @ 30fps`, `~10:00`)**
- **4 Video Vertical 9:16 berurutan (`Part 1` s.d. `Part 4 Finale`, `1080×1920 @ 30fps`, `~42–50s` per Part)** untuk **YouTube Shorts & Facebook Pro Reels**

JANGAN generate ulang gambar dari Google Flow — seluruh 56 plate Native `2K` (`S001.jpg`–`S056.jpg`) dan thumbnail sudah bersih di `RESEARCH\[EP_ID]\`!
Gunakan skrip template di `pipeline-templates/` (disesuaikan untuk `[EP_ID]`) dan simpan seluruh hasil akhir ke `VIDEO ANIMASI\[EP_ID]\review\`.

STANDAR WAJIB TERKUNCI (EP01–EP03 V4):
1. **VOICEOVER & 5 SILENCE DROPS**:
   - Gemini TTS `Orus` (4-tier failover, baca API key dari `.env.local` / env, JANGAN cetak key). Gaya narator dokumenter investigasi US tenang & tajam (`158–165 WPM`, Main `tempo=1.000x`, Shorts `1.180x`, First-Frame Audio Onset `<= 0.15s`).
   - Shot yang memiliki mid-shot Silence Drop WAJIB disintesis sebagai **2 klip solo terpisah** (`partA + silence + partB`).
   - WAJIB jalankan **100% Blind Audio Audit** pada seluruh 80 klip (`56` Main + `24` Shorts) sampai `Flagged: 0`.
2. **SOUND DESIGN & POST-AAC TRUE PEAK LOCK**:
   - Tone.js 4-stem BGM neo-noir via Playwright headless (`Tone.FeedbackDelay`, DILARANG `Tone.Freeverb`).
   - `earshot` zero-horn foley & seamless room-tone beds (`0%` klakson/mobil lewat nyasar).
   - 5 Mandatory Silence Drops (`0.6s–0.8s`) BGM + ambien mati total.
   - Saat mux AAC `192k / 48 kHz`, WAJIB pasang `highpass=f=38,lowpass=f=15500,alimiter=limit=0.72:attack=0.5:release=30:level=false` agar **Post-AAC `I = -14.0 ± 0.3 LUFS` dan `True Peak <= -1.2 dBFS`** (`< -1.0 dBFS` keras!).
   - WAJIB ekstrak & dengarkan langsung (`read_file`) 2 sampel audio 20 detik (Opening + Klimaks Silence Drop) sebelum render video!
3. **VIDEO UTAMA 16:9 (`1920×1080 @ 30fps`)**:
   - **ZERO BURNED-IN SUBTITLES** di dalam video 16:9; ekspor `.srt` eksternal sinkron audio (`0` AI-leaks, `0` ALL-CAPS).
   - **HANYA `7` Editorial Archival Captions** tanpa kotak/pill, tanpa `CCTV REC`, tanpa neon glow (`2×` supersampled). WAJIB jalankan `--preview-overlays` dan inspeksi visual dulu sebelum full render!
   - Kamera 2.5D Surge-and-Hold (`cv2.INTER_CUBIC` dari plate `2K` + *living micro-breathe*, `freezedetect = 0`).
   - Encode CPU-Safe (`4` worker × `-threads 1`): **`libx264 -tune animation -crf 22 -preset medium -pix_fmt yuv420p -movflags +faststart`** (ukuran ideal `~430–540 MB`, JANGAN pakai `crf 18` yang membengkak jadi `800+ MB`!).
   - Tanam cover `T1_[ep]_FINAL.png` sebagai `attached_pic` (**JANGAN pakai `-shortest`**!).
4. **4 VIDEO VERTICAL 9:16 SERIALIZED (V2 VIRAL STYLE — ANTI-SPOILER!)**:
   - Wajib font **`Anton.ttf` + `ArchivoBlack.ttf`** (JANGAN pakai `Segoe UI` biasa!).
   - Top Header 2 baris putih + emas, **DILARANG KERAS memasang badge `PART 1/4` / `PART X/4`** di header maupun End-Card agar tidak membocorkan jumlah part!
   - Burned-in kinetic subtitles ALL-CAPS (`y=1290`), outline hitam tebal + 3D shadow + highlight kata kunci emas/merah + elastic pop-in bounce, otomatis hilang saat End-Card masuk.
   - Bespoke obsidian End-Card (`3.80s`): `WAIT FOR PART 2` / `WAIT FOR PART 3` / `WAIT FOR PART 4` / `FULL CASE COMPLETE` + preview plate berikutnya + ikon Play merah YouTube `WATCH FULL VIDEO ON YOUTUBE` + tombol emas `LINK IN BIO` (**ZERO titik kuning nyasar**, **ZERO badge `PART X/4`**).
   - Encode `CRF 21`, ekspor juga `4` file `.srt` terpisah dan simpan `SHORTS_EPXX_ENDCARD_P1..P4.png` di `review\`.
5. **ZERO-DEFECT HARD GATE QA & HANDOVER**:
   - Jalankan `qa_hardgate.py` -> wajib lulus semua (`black=0`, `freeze=0`, `Post-AAC TP <= -1.0 dBFS`, `onset <= 0.15s`, `attached_pic=1`, `AI-leaks=0`).
   - Inspeksi visual 4 contact sheet (`qa_main_16up.jpg`, `qa_main_7editorial_peaks.jpg`, `qa_main_1to1_sharpness_crop.png`, `qa_all_4_shorts_4x4.jpg`) DAN tonton langsung klip `.mp4` final via `read_file`.
   - Salin thumbnail, `titles.txt`, `SHORTS_UPLOAD_PACK.md`, dan `VIDEO_QA.md` ke `review\`. Di laporan akhir (Bahasa Indonesia), sertakan link `file:///` ke semua file + teks siap copas (judul, deskripsi dengan **timestamp Chapter aktual dari `retime.json`**, pinned comment, tags, dan paket 4 Shorts).
```
