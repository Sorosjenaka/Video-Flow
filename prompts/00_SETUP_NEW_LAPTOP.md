# PROMPT 0 — Setup & Migrasi Laptop Baru (Cukup Sekali Saja!)

Jalankan terlebih dahulu `.\install_on_new_laptop.ps1` di folder hasil clone `https://github.com/Sorosjenaka/Video-Flow`, lalu copas prompt ini ke Antigravity / agent di laptop baru agar environment langsung diverifikasi:

```text
Saya baru migrasi dari laptop lama menggunakan repo GitHub `https://github.com/Sorosjenaka/Video-Flow`.
Tolong bantu cek dan siapkan environment produksi `b4pp-flow-stickman-studio` di laptop Windows ini:
1. Pastikan skill `b4pp-flow-stickman-studio`, `b4pp-thriller-doc-cinema-production`, `flow-stickman-qc`, dan `2d-longform-viral-camera-pacing-fx` sudah terpasang di `~/.gemini/config/skills/` dan `~/.claude/skills/`.
2. Pastikan rules (`google-flow-2k-mandatory.md`, `flow-still-parallel-qc.md`) dan subagents (`flow-pixel-review.md`, `flow-shot-brief.md`) sudah aktif.
3. Cek ketersediaan `python`, `ffmpeg`, `ffprobe`, `node`, `playwright` (Chromium), `opencv-python`, `pillow`, `numpy`, dan `earshot` CLI. Install yang belum ada (CPU-safe, tanpa beban GPU).
4. Pastikan file `.env.local` untuk `GEMINI_API_KEY` (atau beberapa key rotasi Google AI Studio) sudah siap dan font `Anton.ttf` + `ArchivoBlack.ttf` tersedia.
5. Laporkan status kesiapan dalam tabel singkat agar saya bisa langsung masuk ke Prompt 1.
```
