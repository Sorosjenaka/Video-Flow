# PROMPT 1 — Riset Fakta, Naskah 5-Act (`~10 Menit`) + 4 Shorts Bersambung & Prompt Google Flow (`56` Shot)

Ganti `[EP_ID]` (contoh: `EP_REBRAND04_db_cooper_1971`) dan `[TOPIK]` lalu tempel ke chat:

```text
Kamu adalah Investigative Documentary Researcher & Master Script Architect (`b4pp-flow-stickman-studio`).
WAJIB baca skill `b4pp-flow-stickman-studio` dan `style-bible/01_ART_LIGHTING_ENVIRONMENTS.md`, `02_ARC_CAMERA_PACING_GRAMMAR.md`, `03_FLOW_2K_PROMPTS_AND_SHOWCASE_PACK.md` sebelum menulis.

Buat paket pra-produksi LENGKAP untuk episode baru:
- **EP_ID**: `[EP_ID]` (contoh: `EP_REBRAND04_nama_kasus_tahun`)
- **Topik / Kasus Nyata**: `[TOPIK]` (target audiens YouTube US, Bahasa Inggris natural gaya Fern / Lemmino / ColdFusion)
- **Folder Output**: `RESEARCH\[EP_ID]\`

Hasilkan seluruh file berikut secara sinkron 1-to-1:
1. `01_FACT_DOSSIER.md` — Fakta historis terverifikasi via web search (tanggal, jam, nominal uang asli & nilai hari ini, nama lokasi, kronologi akurat, sumber primer).
2. `MASTER_SCRIPT.md`:
   - **Video Utama 16:9 (`~10:00`, `1,550–1,680` kata, 5-Act, tepat `56` shot `S001–S056`)**:
     - Wajib **ZERO AI-slop** (dilarang `;`, `—`, `--`, `...`, `!!`, `?!`, dan klise AI seperti *"delve"*, *"tapestry"*, *"in a world where"*).
     - Wajib tanam **5 Mandatory Silence Drops (`0.6s–0.8s`)** tepat di titik hook pembuka, ketegangan puncak, twist investigasi, dan ironi akhir.
     - Wajib tandai **HANYA `7` Editorial Archival Captions** (tanggal/angka/lokasi/status hukum — BUKAN subtitle dialog!).
     - Wajib tandai mode kamera per shot (`Calm Hold`, `Snap Punch-In`, `Scale Pull-Out`, `Precision Pan`, `Impact Shake`).
   - **4 Skrip Bersambung Vertical 9:16 (`Part 1` s.d. `Part 4 Finale`, masing-masing `6` beat `P1-01..P4-06`, durasi target `40–48s` per Part)** dengan hook kuat di kalimat pertama dan CTA penutup *"Wait for Part 2/3/4... or watch the full video right now on YouTube, link in bio."* (Part 4: *"That's the end of the series... watch it on my YouTube channel, link in bio."*).
3. `dialog_[ep].csv` — 56 baris sinkron: `shot_id, act, timecode, camera_mode, silence_drop_s, editorial_overlay, narration_text`.
4. `prompts_[ep].json` — 56 prompt gambar Google Flow `16:9` dengan kunci anatomi **`B4++ Zero-Skin-Tone Expressive Stickman`** WAJIB di setiap shot berkarakter:
   - Kepala bulat putih kapur murni (`#F8F6F0`), **ZERO skin tone**, ekspresi mata/alis tajam bergaya novel grafis, rambut/topi/kacamata sesuai era, **ZERO telinga, ZERO hidung realistis**.
   - Tubuh memakai rompi/vest **tanpa lengan baju kain**, **tepat 2 lengan garis stick hitam tipis**, **sarung tangan kartun putih kapur**, 2 kaki garis stick hitam.
   - Latar neo-noir/historis kaya tekstur, pencahayaan sinematik, ZERO teks acak.
   - Sertakan juga prompt **Thumbnail Utama 16:9 (`T1_FINAL`)**, **Varian Clean Tanpa Teks (`T1_B_CLEAN_NOTEXT`)**, dan metadata 4 End-Card Shorts.
5. `titles_[ep].txt` — 1 Primary Winner Title (`<= 55` char) + 4 A/B Test Titles + Deskripsi YouTube ber-Chapter (0 em-dash) + Pinned Comment pemicu debat + Tags (`<= 500` char).
6. `SHORTS_UPLOAD_PACK_[ep].md` — Judul, deskripsi + CTA link in bio, dan 6 hashtag tertarget siap copas untuk Part 1–4 (YT Shorts + FB Pro Reels).
```
