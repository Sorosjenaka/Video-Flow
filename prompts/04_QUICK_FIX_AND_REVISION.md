# PROMPT 4 — Prompt Cepat Revisi / Perbaikan Spesifik

### A. Fix Ukuran Video 16:9 Terlalu Besar (>600 MB) atau Post-AAC True Peak > -1.0 dBFS
```text
Tolong perbaiki file final 16:9 di `VIDEO ANIMASI\[EP_ID]\review\`:
1. Jika ukuran file > 600 MB, re-encode dengan `libx264 -tune animation -crf 22 -preset medium -pix_fmt yuv420p -movflags +faststart` (`-threads 4` CPU-safe).
2. Jika Post-AAC True Peak > -1.0 dBFS, re-mux audio dengan `-af "highpass=f=38,lowpass=f=15500,alimiter=limit=0.72:attack=0.5:release=30:level=false"` (AAC 192k 48kHz) sampai `TP <= -1.2 dBFS` dan `I ≈ -14.0 LUFS`.
3. Pastikan cover `attached_pic` tetap tertanam (JANGAN pakai `-shortest`) lalu verifikasi dengan `ffprobe` + `ebur128` dan perbarui `VIDEO_QA.md`.
```

### B. Repair 1–3 Shot Google Flow yang Cacat Tanpa Mengulang Semua
```text
Hanya perbaiki shot `[S0XX, S0YY]` di `RESEARCH\[EP_ID]\shots\` menggunakan skill `flow-stickman-qc`:
- Alasan reject: `[sebutkan cacat, misal: ada lengan ekstra / warna kulit peach / teks acak]`
- Generate ulang dengan kunci `B4++ Zero-Skin-Tone Stickman`, wajib lolos `flow-pixel-review`, wajib unduh `2K Resolusi ditingkatkan` (`>= 2500 px`), lalu timpa file `S0XX.jpg` dan render ulang HANYA chunk 16:9 & Short Part yang memakai shot tersebut.
```
