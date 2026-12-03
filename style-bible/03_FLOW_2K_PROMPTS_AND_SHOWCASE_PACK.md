# `B4+` STYLE BIBLE - Bagian 03: Google Flow `2K` Prompt Pack, Consistency Protocol & 8-Shot Showcase Blueprint

Dokumen ini adalah panduan operasional *prompt engineering* siap pakai untuk mengeksekusi gaya **`B4+ Prestige Illustrated Stickman`** di **Google Flow (`Nano Banana 2.1`, `16:9`, wajib `2K Resolusi ditingkatkan` / `2752×1536`)** dan **`Veo` selektif (`10%–15%` hero beats)**, sekaligus memetakan batas tegas antara aset Google Flow vs compositing lokal `0 kredit` untuk `Bot Video Animasi` / `Bot Video Motions`.

Seluruh blok token visual, 6 arketipe tempat (`P1`–`P6`), progresi 4 tahap palet warna (`Stage 1`–`Stage 4`), dan 10 token kamera (`CAM-01`–`CAM-10`) di dokumen ini dikunci **100% verbatim** dari:
- [`01_ART_LIGHTING_ENVIRONMENTS.md`](file:///d:/Video%20Experiment/RESEARCH/B4_PLUS_STYLE_BIBLE/01_ART_LIGHTING_ENVIRONMENTS.md)
- [`02_ARC_CAMERA_PACING_GRAMMAR.md`](file:///d:/Video%20Experiment/RESEARCH/B4_PLUS_STYLE_BIBLE/02_ARC_CAMERA_PACING_GRAMMAR.md)

> **Batas Workspace & Aturan Keras Studio:**
> - **Batas Peran (`RESEARCH`):** Dokumen ini adalah paket cetak biru prompt, protokol konsistensi, dan spesifikasi serah terima. Tidak ada eksekusi browser Flow, render `.mp4`, maupun generate TTS di workspace `RESEARCH`.
> - **Google Flow `2K` Mandatory Lock:** Seluruh unduhan gambar statis WAJIB memilih **`2K` (`2K Resolusi ditingkatkan`, `2752×1536`)**, **DILARANG KERAS** mengunduh `1K Ukuran asli` (`1376×768`). Jika muncul rate-limit `PUBLIC_ERROR_UNUSUAL_ACTIVITY`, beri jeda 3–5 detik antar klik atau cooldown batch, jangan pernah downgrade diam-diam ke `1K`.
> - **Rule #10 (Grounded Cinema):** Minimal **`95%`** adegan berpijak di arsitektur/ruang dunia nyata. Nol *diagonal split-screen* void/api/petir berulang, nol VFX kartun lebay (tetes keringat raksasa, es, laser mata, mulut "O" slapstick).
> - **Positive Phrasing Hygiene:** Seluruh prompt memakai deskripsi visual positif 100%, bebas larangan kontraproduktif (*"NEVER TWO BACKPACKS"*), bebas kata pemicu huruf/balon kata/cap di dalam prompt positif, bebas onomatope/SFX cetak (*"BOOM"*, *"CLICK"*, *"CRASH"*), dan bebas string angka/teks yang memicu huruf acak AI.

---

## 1. Master `B4+` Google Flow `2K` Style-Lock Formula (Prefix, Modular Slots & Suffix)

Setiap prompt gambar mandiri (`Gambar · 16:9 · Nano Banana 2.1 · x1`) dirakit mengikuti urutan **5 slot modular** agar model memprioritaskan komposisi kamera, arsitektur era-autentik, siluet stickman `B4+`, pencahayaan 3-plane, dan kunci tinta tanpa drift ke 3D plastik maupun kartun datar:

```text
[SLOT 1: B4P_CORE_STYLE_LOCK + CAM-01..CAM-10]
+ [SLOT 2: LOCATION ARCHETYPE (P1..P6) & SPECIFIC ASIAN/GLOBAL ARCHITECTURE]
+ [SLOT 3: B4P_CHARACTER_DNA_LOCK + SCENE SUBJECT, WARDROBE & MICRO-ACTING]
+ [SLOT 4: B4P_DEPTH_LIGHTING_LOCK + STAGE PALETTE (Stage 1..4)]
+ [SLOT 5: B4P_ACTING_GROUNDING_LOCK (CLEAN-FRAME SUFFIX)]
```

### 1.1 Copy-Paste Master Prefix & Suffix (Verbatim dari `01_`)

**MASTER PREFIX (`B4P_CORE_STYLE_LOCK`):**
```text
prestige 2D hand-drawn graphic-novel documentary illustration, refined modern ligne-claire ink and gouache finish, tapered organic dark-charcoal ink contours (#121418) heavier in foreground and lighter slate-tinted linework in background, rich textured matte paint fields with subtle weathering and fine 35mm editorial paper grain, cinematic 16:9 composition
```

**MASTER CHARACTER BLOCK (`B4P_CHARACTER_DNA_LOCK` - wajib masuk di setiap shot yang memuat stickman; lepas hanya pada shot peta/objek murni tanpa karakter):**
```text
iconic B4+ minimalist stickman character: plain circular warm off-white head (#F2EFE9), tiny crisp dark-ink dot/oval eyes and minimal restrained brow/mouth, unclothed slender black-ink stick limbs with coherent shoulder-elbow-wrist reach and clear pelvis branching into two distinct legs with small feet, compact rounded white cartoon gloves outlined in black with readable thumb and real physical grip on props, subtle 1-step cool cel shadow and directional environmental rim light matching room lamps, dark grounded contact shadows anchored beneath feet, optional lightweight era-authentic occupational accessory (vest, lanyard, beanie, coat, helmet) preserving slender stick-figure proportions
```

**MASTER DEPTH & LIGHTING BLOCK (`B4P_DEPTH_LIGHTING_LOCK`):**
```text
strict 3-plane atmospheric depth: dark low-detail foreground framing silhouette, crisp backlit midground hero and single clear story evidence prop, desaturated atmospheric-haze background; motivated practical light pools casting directional warm or fluorescent light against deep legible shadows, controlled exposure keeping off-white character head unclipped
```

**MASTER SUFFIX (`B4P_ACTING_GROUNDING_LOCK` - Rule #10 & Clean Frame):**
```text
restrained documentary micro-acting through natural physical posture, shoulder tension, subtle head tilt, paused hand over object, and believable interaction with real architectural space; grounded real-world staging, pure 2D matte editorial finish, borderless cinematic frame, purely visual unlettered storytelling, blank unlabeled surfaces
```

### 1.2 Tabel Verbatim Lookup - 10 Token Kamera (`02_`), 6 Tempat (`01_`) & 4 Palet (`01_`)

#### A. 10 Locked Camera Framing Tokens (`CAM-01`–`CAM-10`, Verbatim dari `02_`)
| Kode | Verbatim English Camera Token |
|---|---|
| `CAM-01` | `extreme low-angle wide shot looking steeply upward, looming monumental architecture towering into the upper frame and dwarfing a small silhouetted stickman in the lower third, oppressive vertical scale` |
| `CAM-02` | `tight over-the-shoulder medium close-up positioned behind the stickman, dark foreground shoulder framing an illuminated vintage CRT monitor or glowing control console, cool screen light casting onto white-gloved hands` |
| `CAM-03` | `high-angle fixed corner surveillance camera perspective looking diagonally downward across the interior room, subtle wide-angle lens distortion, candid detached documentary framing` |
| `CAM-04` | `compressed telephoto medium shot framed tightly through a narrow concrete doorway or steel corridor gap, heavy dark foreground wall edges creating claustrophobic frame-within-a-frame occlusion` |
| `CAM-05` | `clean orthographic architectural cutaway cross-section view slicing open the building structure or underground earth strata, exposed interior rooms pipes and structural beams clearly readable in crisp 2D technical illustration` |
| `CAM-06` | `extreme macro close-up focusing sharply on a single concrete physical clue or mechanical detail beside white-gloved stickman fingers, shallow depth of field isolating the object against a dim moody background` |
| `CAM-07` | `tilted 12-degree Dutch-angle medium close-up capturing sudden disorientation and loss of control, off-kilter architectural lines, urgent recoiling stickman posture with white gloves raised defensively` |
| `CAM-08` | `expansive cinematic wide establishing shot anchoring a single tiny stickman silhouette off-center in the lower third against a vast atmospheric landscape or empty night street, deep three-plane spatial haze` |
| `CAM-09` | `voyeuristic three-quarter medium shot peering past out-of-focus foreground pillars, venetian blind slats, or stacked steel cabinets toward an unaware stickman lit by a single practical lamp in the midground` |
| `CAM-10` | `strict 90-degree top-down flat-lay bird's-eye view looking straight down onto a dimly lit wooden desk surface with unfolded paper maps, case folders, and a white-gloved stickman hand resting at the edge` |

#### B. 6 Locked Place Archetype Quick Tokens (`P1`–`P6`, Verbatim dari `01_`)
| Kode | Verbatim English Place Token |
|---|---|
| `P1` | `rain-slicked Asian urban street at night, weathered shophouses, tangled utility wires, sodium-vapor orange puddles, muted neon mist, dark foreground pole` |
| `P2` | `claustrophobic weathered concrete basement and machine shaft, rusted pipes, foreground steel railing, cracked damp walls, single caged amber lamp in deep slate shadows` |
| `P3` | `dim 1990s bank control room and server vault, beige CRT monitors glowing emerald/amber, dot-matrix printer paper stacks, steel server racks with tiny LEDs, CRT rim-light` |
| `P4` | `rain-lashed night disaster site, halogen floodlight towers cutting pale-amber beams through mist and rain streaks, foreground caution tape, wet mud/debris, silhouetted rig or cranes` |
| `P5` | `dim bureaucratic office at night, venetian blinds casting cool diagonal light, single warm banker lamp pooling over manila folders and red-stamped ledgers, olive-gray filing cabinets` |
| `P6` | `tactile 2D editorial architectural cutaway on textured drafting paper or dark slate blueprint, crisp ink cross-section with tiny stickmen for scale, terracotta/amber/teal coding, purely visual unlettered technical diagram` |

#### C. 4 Locked Stage Palette Tokens (`Stage 1`–`Stage 4`, Verbatim dari `01_`)
| Tahap | Babak | Verbatim English Stage Palette Token |
|---|---|---|
| `Stage 1: Normalcy` | Act 1 (`0:25–1:45`) / Setup | `muted archival daylight palette, warm slate shadows (#232B35), putty concrete midtones (#C4B89E), soft tungsten key (#F2D29B), muted teal accent (#4A7C82)` |
| `Stage 2: Unease` | Act 2–3 (`1:45–5:30`) / Anomali | `tense investigative palette, deep steel-navy shadows (#151D27), weathered olive-gray interiors (#4B5866), sickly fluorescent (#C8E0DC) and single amber desk pool (#E5A94C)` |
| `Stage 3: Crisis` | Act 0 / Act 4 (`5:30–8:15`) / Klimaks | `high-contrast thriller crisis palette, deep midnight-indigo shadows (#0C1017), wet dark asphalt/debris (#2D3540), harsh sodium-amber floodlight (#F29F38) or emerald CRT glow (#4EE69E), surgical emergency crimson accent (#D6382C)` |
| `Stage 4: Aftermath` | Act 5 (`8:15–9:30+`) / Epilog | `desaturated bleak aftermath palette, ashen slate shadows (#1B2129), pale rain-fog gray (#999EA3), cold overcast dawn light (#DCE3E8), faded rust accent (#8C4B42)` |

### 1.3 Tabel Sanitasi Prompt (Anti-Text Trigger & Anti-Backfire)

| Hindari di Prompt Positif (Memicu Teks AI / Efek Terbalik) | Ganti dengan Frasa Visual Positif `B4+` |
|---|---|
| `"NEVER TWO BACKPACKS"`, `"DO NOT DRAW EXTRA HANDS"` | Sebutkan jumlah tepat secara positif: `single dark canvas satchel worn across the right shoulder`, `both compact white-gloved hands gripping the steel flashlight` |
| `"no text, no speech bubbles, no watermarks"` | Pakai `B4P_ACTING_GROUNDING_LOCK`: `borderless cinematic frame, purely visual unlettered storytelling, blank unlabeled surfaces` |
| `"printer showing FANDATION typo and $1,000,000,000"` | `continuous-feed dot-matrix paper sheet showing faint unlettered horizontal data bars with a single sharp crimson underline mark` *(teks asli dipasang lokal `2x` supersampled)* |
| `"red folder labeled ACCOUNT 88888"` | `thick crimson-tabbed archival ledger folder with faint blank column rules` *(label `88888` dipasang di compositing lokal)* |
| `"BOOM! CRACK! loud alarm ringing!"` | `jagged diagonal structural fracture splitting the concrete pillar with falling fine plaster dust particles and a glowing crimson beacon lamp overhead` |
| `"CCTV HUD REC 11:22 AM overlay"` | Gunakan murni `CAM-03` tanpa menyebut antarmuka kamera; seluruh siku sudut `REC` dan timestamp dipasang lokal (`opacity 55%`) |

---

## 2. Character & World Consistency Protocol (Episode `55–65` Shot, Nol Background Leakage)

Episode `8–12 menit` membutuhkan **`55–65` master shot `2K`** (`~85%–90%` static plate + `6–9` klip `Veo` hero). Masalah paling sering saat memakai fitur referensi gambar di Google Flow adalah **background leakage** (dinding ruang kantor ikut muncul saat karakter pindah ke jalan hujan) dan **style drift** (stickman berubah jadi 3D plastik atau sarung tangan menghilang jadi garis hitam).

### 2.1 Aturan 3-Slot Reference Chaining (Anti-Leakage Lock)

Pasang maksimal **2–3 gambar referensi** di Google Flow sesuai fungsi terpisah berikut:

| Slot Referensi | Sumber Aset | Kapan Dipasang | Kapan WAJIB Dilepas |
|---|---|---|---|
| **Slot 1 - Style Authority Anchor (Permanen)** | 1 plate `2K` kalibrasi `B4+` terbaik yang sudah lulus 6-Point Visual QA (menunjukkan tinta tapered `#121418`, tekstur gouache + grain tipis, kepala `#F2EFE9`, sarung tangan putih). | **SELALU terpasang** di seluruh `55–65` shot agar bahasa gambar tidak pernah drift. | Hanya diganti ke *Cutaway Style Anchor* khusus saat menggarap shot `P6` (`CAM-05` / `CAM-10`). |
| **Slot 2 - Character Turnaround Sheet (Kondisional)** | 1 lembar **4-View `B4+` Character Turnaround Sheet** (depan, 3/4, samping, belakang) untuk protagonis/tokoh berulang, dirender di atas **latar abu-abu datar polos (`#8E949B`) tanpa furnitur, tanpa langit, tanpa lantai berpola**. | **HANYA** pada shot yang menampilkan karakter berulang tersebut (mis. Nick Leeson berjaket trading teal, atau insinyur Sidoarjo berhelm proyek kuning kusam). | **LEPAS** pada shot kerumunan baru, shot objek murni (`CAM-06`), peta (`CAM-10`), atau cutaway (`CAM-05`). |
| **Slot 3 - Scene Continuity Anchor (Rolling Intra-Lokasi)** | Shot establishing (`Sxxx`) yang sudah lulus QC di **ruangan dan pencahayaan yang persis sama**. | **HANYA** saat membuat shot lanjutan *medium/OTS/macro* di ruangan yang sama (mis. `S012` wide ruang server -> dilampirkan untuk `S013` `CAM-02` OTS layar CRT). | **WAJIB LEPAS SEKETIKA** begitu pindah lokasi (indoor -> outdoor, kantor -> jalan malam, ruang mesin -> cutaway). Inilah kunci **0% background leakage**. |

### 2.2 Protokol `Agen Flow` ON + `Memori` 3-Rule Lock (Hemat 85% Waktu)

Sebelum masuk ke `S001`, aktifkan **`Agen Flow` ON** di proyek Google Flow dan simpan **3 aturan permanen di panel `Memori`**:
1. **Memori #1 - `B4+` Style & Preset Lock:** Preset wajib `Gambar · 16:9 · Nano Banana 2.1 · x1`. Seluruh output mempertahankan tinta *tapered dark-charcoal* (`#121418`), tekstur *gouache* + *35mm grain* tipis, pencahayaan praktis 3-plane, bidang visual tanpa huruf, dan tampilan 2D murni.
2. **Memori #2 - `B4+` Stickman Anatomy Lock:** Kepala bulat *warm off-white* (`#F2EFE9`) dengan 1-step *cel shadow* + *rim light* ruang, tungkai tinta hitam proporsional (bahu-siku-pergelangan logis, pinggul bercabang 2 kaki jelas), sarung tangan putih bulat dengan ibu jari terbaca dan kontak nyata pada properti.
3. **Memori #3 - Episode Cast & Wardrobe Lock:** Daftar singkat 2–3 tokoh berulang khusus episode aktif (mis. *"Lead Auditor: thin-rimmed glasses, rumpled white collared shirt, access lanyard; Site Engineer: dull yellow hardhat, weathered reflective vest, rubber boots"*).

**Eksekusi Batch & Download `2K`:**
- Kelompokkan prompt per **lokasi yang sama** dalam batch **`8–10` shot** per submit agar Slot 3 (Scene Continuity) bisa dipertahankan bersih per klaster ruangan, lalu lepas Slot 3 sebelum batch lokasi berikutnya.
- Unduh **100% hasil lolos QC** melalui menu `Unduh` -> **`2K` (`2K Resolusi ditingkatkan`, `2752×1536`)**. Beri jeda `3–5 detik` antar klik unduh `2K` untuk mencegah `PUBLIC_ERROR_UNUSUAL_ACTIVITY`. Verifikasi otomatis di `log.csv` bahwa setiap file memiliki `width >= 2500`.

### 2.3 Protokol `2-State Local Reveal` & Pair Cepat `CAM-03` / `CAM-06`

Untuk memenuhi hukum keras **`<= 3.0 detik` visual state progression** (`02_` Bagian 3.2) tanpa membuat *cross-dissolve* yang menggandakan mata/tungkai:
- **Pasangan Identik (`Before -> After`):** Gunakan gambar `Sxxx_A` (lulus QC `2K`) sebagai referensi langsung di Flow untuk menghasilkan `Sxxx_B` dengan frasa *"preserve exact camera framing, architecture, and stickman body position from reference; update only [single local evidence state]"*.
- **Contoh Pair `CAM-06` (Macro Evidence - `Before -> After`):**
  - *State A:* `CAM-06` + `P3` - jari bersarung tangan putih menempel pada kertas printer dot-matrix utuh yang baru keluar dari mesin di bawah cahaya CRT hijau `#4EE69E`.
  - *State B:* Komposisi identik, kertas terlipat macet dengan 1 garis merah `#D6382C` menyorot baris data yang berhenti. Di compositing lokal, lakukan transisi alpha lokal **`0.30s`** + hold **`>= 0.50s`**.
- **Contoh Pair `CAM-03` (Overhead CCTV POV):**
  - Gunakan `CAM-03` + `P3` (`Stage 2`) untuk menangkap ruang server kosong sepi dari sudut plafon; saat pelaku masuk di `Sxxx_B`, tambahkan hanya siluet stickman mendekati rak server sementara sudut kamera tetap terkunci 100%, lalu pasang siku sudut CCTV `REC` secara lokal.

---

## 3. 8 Ready-to-Generate Flagship `B4+` Showcase Prompts

Kedelapan prompt di bawah ini siap langsung diuji di **Google Flow (`Gambar · 16:9 · Nano Banana 2.1 · x1` -> unduh `2K Resolusi ditingkatkan`)** untuk membuktikan loncatan kualitas `B4+` di seluruh **6 arketipe tempat (`P1`–`P6`)**, **4 tahap palet (`Stage 1`–`Stage 4`)**, **1 Architectural Cutaway (`CAM-05`)**, dan **1 High-CTR US Thumbnail Concept** di atas 5 kasus thriller Asia nyata.

> **Alokasi `Veo` Disiplin (`10%–15%` Budget):** Dari 8 showcase ini, prompt `Veo` 5-detik disediakan pada **4 momen hero atmosfer/fluida** (Shot 1, 2, 3, 4), sedangkan Shot 5, 6, 7, dan 8 sengaja dikunci sebagai **Static `2K` + 2.5D Compositing** untuk menjaga presisi anatomi tangan, garis teknis cutaway, dan ketajaman thumbnail.

---

### Showcase 01 - `P1` Wet Asian Night Street · `CAM-08` · `Stage 3: Crisis`
- **Kasus & Babak:** *Tokyo 300 Million Yen Heist (Japan, 1968)* - Act 4 Climax (`6:15`, momen asap suar merah di bawah mobil kas bank).
- **Kunci yang Dipakai:** `P1` + `CAM-08` + `Stage 3: Crisis` + `B4P_*` Locks.

**Google Flow `2K` Prompt (`Nano Banana 2.1 · 16:9`):**
```text
prestige 2D hand-drawn graphic-novel documentary illustration, refined modern ligne-claire ink and gouache finish, tapered organic dark-charcoal ink contours (#121418) heavier in foreground and lighter slate-tinted linework in background, rich textured matte paint fields with subtle weathering and fine 35mm editorial paper grain, cinematic 16:9 composition. expansive cinematic wide establishing shot anchoring a single tiny stickman silhouette off-center in the lower third against a vast atmospheric landscape or empty night street, deep three-plane spatial haze. rain-slicked Asian urban street at night, weathered shophouses, tangled utility wires, sodium-vapor orange puddles, muted neon mist, dark foreground pole, boxy 1968 Japanese bank sedan stopped crooked near a wet curb with a glowing crimson road flare curling thick red-tinted mist beneath its chassis. iconic B4+ minimalist stickman character: plain circular warm off-white head (#F2EFE9), tiny crisp dark-ink dot/oval eyes and minimal restrained brow/mouth, unclothed slender black-ink stick limbs with coherent shoulder-elbow-wrist reach and clear pelvis branching into two distinct legs with small feet, compact rounded white cartoon gloves outlined in black with readable thumb and real physical grip on props, subtle 1-step cool cel shadow and directional environmental rim light matching room lamps, dark grounded contact shadows anchored beneath feet, wearing a Showa-era white motorcycle police helmet with dark visor and weathered dark raincoat preserving slender stick-figure proportions, standing eerily still beside a parked white patrol motorcycle while four distant bank-clerk stickmen recoil backward into rainy storefront shadows. strict 3-plane atmospheric depth: dark low-detail foreground framing silhouette, crisp backlit midground hero and single clear story evidence prop, desaturated atmospheric-haze background; motivated practical light pools casting directional warm or fluorescent light against deep legible shadows, controlled exposure keeping off-white character head unclipped. high-contrast thriller crisis palette, deep midnight-indigo shadows (#0C1017), wet dark asphalt/debris (#2D3540), harsh sodium-amber floodlight (#F29F38), surgical emergency crimson accent (#D6382C). restrained documentary micro-acting through natural physical posture, shoulder tension, subtle head tilt, paused hand over object, and believable interaction with real architectural space; grounded real-world staging, pure 2D matte editorial finish, borderless cinematic frame, purely visual unlettered storytelling, blank unlabeled surfaces.
```

**Optional `Veo` 5-Second Hero Motion Prompt (Ambil `2.2s–3.0s` terbersih):**
```text
Maintain exact 2D hand-drawn ligne-claire ink and gouache illustration style and locked static wide camera angle. Steady diagonal rain streaks fall through the orange sodium streetlight cones, thick crimson-lit smoke curls slowly out from beneath the stopped 1968 sedan, wet asphalt puddles shimmer subtly with orange and crimson reflections, while the helmeted stickman figure remains motionless with crisp steady ink contours and purely visual unlettered surfaces.
```

**Mengapa Jauh Mengungguli Baseline `B4`:**
Baseline `B4` (*street*) memakai langit biru datar, jalan raya Barat kosong, dan mobil kuning generik tanpa penghalang *foreground*. `B4+` menggantinya dengan ruko Tokyo 1968 basah kuyup, kabel listrik kusut, siluet tiang listrik di *foreground*, pantulan natrium `#F29F38` yang berkontras tajam melawan aksen merah suar `#D6382C`, dan skala luas `CAM-08` yang menonjolkan ketenangan mengerikan pelaku di tengah hujan.

---

### Showcase 02 - `P2` Concrete Basement & Machine Shaft · `CAM-04` · `Stage 2: Unease`
- **Kasus & Babak:** *Hotel New World Collapse (Singapore, 1986)* - Act 2 First Ignored Crack (`2:10`, retakan struktural pertama di kolom parkir bawah tanah).
- **Kunci yang Dipakai:** `P2` + `CAM-04` + `Stage 2: Unease` + `B4P_*` Locks.

**Google Flow `2K` Prompt (`Nano Banana 2.1 · 16:9`):**
```text
prestige 2D hand-drawn graphic-novel documentary illustration, refined modern ligne-claire ink and gouache finish, tapered organic dark-charcoal ink contours (#121418) heavier in foreground and lighter slate-tinted linework in background, rich textured matte paint fields with subtle weathering and fine 35mm editorial paper grain, cinematic 16:9 composition. compressed telephoto medium shot framed tightly through a narrow concrete doorway or steel corridor gap, heavy dark foreground wall edges creating claustrophobic frame-within-a-frame occlusion. claustrophobic weathered concrete basement and machine shaft, rusted pipes, foreground steel railing, cracked damp walls, single caged amber lamp in deep slate shadows, massive load-bearing square concrete column at midground splitting with a sharp jagged diagonal hairline fracture and a thin trickle of pale concrete dust resting on the wet floor. iconic B4+ minimalist stickman character: plain circular warm off-white head (#F2EFE9), tiny crisp dark-ink dot/oval eyes and minimal restrained brow/mouth, unclothed slender black-ink stick limbs with coherent shoulder-elbow-wrist reach and clear pelvis branching into two distinct legs with small feet, compact rounded white cartoon gloves outlined in black with readable thumb and real physical grip on props, subtle 1-step cool cel shadow and directional environmental rim light matching room lamps, dark grounded contact shadows anchored beneath feet, wearing a damp rolled-sleeve maintenance shirt and cloth utility belt preserving slender stick-figure proportions, leaning cautiously forward while both white-gloved hands grip a heavy tubular metal flashlight aimed directly onto the structural fissure, slight wary head tilt. strict 3-plane atmospheric depth: dark low-detail foreground framing silhouette, crisp backlit midground hero and single clear story evidence prop, desaturated atmospheric-haze background; motivated practical light pools casting directional warm or fluorescent light against deep legible shadows, controlled exposure keeping off-white character head unclipped. tense investigative palette, deep steel-navy shadows (#151D27), weathered olive-gray interiors (#4B5866), sickly fluorescent (#C8E0DC) and single amber desk pool (#E5A94C). restrained documentary micro-acting through natural physical posture, shoulder tension, subtle head tilt, paused hand over object, and believable interaction with real architectural space; grounded real-world staging, pure 2D matte editorial finish, borderless cinematic frame, purely visual unlettered storytelling, blank unlabeled surfaces.
```

**Optional `Veo` 5-Second Hero Motion Prompt (Ambil `1.8s–2.5s` terbersih):**
```text
Maintain exact 2D hand-drawn ink and gouache illustration style and locked telephoto doorframe composition. Fine pale concrete dust particles drift slowly downward through the narrow flashlight beam across the fractured pillar, while the single caged overhead amber lamp flickers gently once. The stickman engineer holds steady with only a subtle breathing shift, preserving crisp ink anatomy and purely visual unlettered surfaces.
```

**Mengapa Jauh Mengungguli Baseline `B4`:**
Baseline `B4` (*motor-room*) menaruh ruangan terang merata abu-abu biru tanpa kontras kedalaman dan ekspresi datar. `B4+` memeras ruang lewat bingkai pintu gelap `CAM-04`, mematikan cahaya merata menjadi 1 kolam lampu sangkar amber + sorot senter berdebu melawan *deep steel-navy* `#151D27`, serta menampilkan genggaman dua sarung tangan putih yang solid dan membumi di lantai beton basah.

---

### Showcase 03 - `P3` Vintage Control Room & Bank Server Vault · `CAM-02` · `Stage 3: Crisis`
- **Kasus & Babak:** *Bangladesh Bank $1B SWIFT Heist (Dhaka, 2016)* - Act 0 Cold Open (`0:06`, printer dot-matrix SWIFT mendadak berhenti di subuh Jumat).
- **Kunci yang Dipakai:** `P3` + `CAM-02` + `Stage 3: Crisis` + `B4P_*` Locks.

**Google Flow `2K` Prompt (`Nano Banana 2.1 · 16:9`):**
```text
prestige 2D hand-drawn graphic-novel documentary illustration, refined modern ligne-claire ink and gouache finish, tapered organic dark-charcoal ink contours (#121418) heavier in foreground and lighter slate-tinted linework in background, rich textured matte paint fields with subtle weathering and fine 35mm editorial paper grain, cinematic 16:9 composition. tight over-the-shoulder medium close-up positioned behind the stickman, dark foreground shoulder framing an illuminated vintage CRT monitor or glowing control console, cool screen light casting onto white-gloved hands. dim 1990s bank control room and server vault, beige CRT monitors glowing emerald/amber, dot-matrix printer paper stacks, steel server racks with tiny LEDs, CRT rim-light, continuous-feed perforated tractor paper jammed halfway out of the aging bank printer showing faint unlettered green-bar data rows and a single surgical crimson status LED glowing on the control chassis. iconic B4+ minimalist stickman character: plain circular warm off-white head (#F2EFE9), tiny crisp dark-ink dot/oval eyes and minimal restrained brow/mouth, unclothed slender black-ink stick limbs with coherent shoulder-elbow-wrist reach and clear pelvis branching into two distinct legs with small feet, compact rounded white cartoon gloves outlined in black with readable thumb and real physical grip on props, subtle 1-step cool cel shadow and directional environmental rim light matching room lamps, dark grounded contact shadows anchored beneath feet, wearing thin-rimmed eyeglasses, a rumpled white collared shirt and an access lanyard preserving slender stick-figure proportions, hunched intently forward with one white-gloved hand frozen two centimeters above the jammed printer paper tray and the other resting tensely on the beige desk edge. strict 3-plane atmospheric depth: dark low-detail foreground framing silhouette, crisp backlit midground hero and single clear story evidence prop, desaturated atmospheric-haze background; motivated practical light pools casting directional warm or fluorescent light against deep legible shadows, controlled exposure keeping off-white character head unclipped. high-contrast thriller crisis palette, deep midnight-indigo shadows (#0C1017), wet dark asphalt/debris (#2D3540), emerald CRT glow (#4EE69E), surgical emergency crimson accent (#D6382C). restrained documentary micro-acting through natural physical posture, shoulder tension, subtle head tilt, paused hand over object, and believable interaction with real architectural space; grounded real-world staging, pure 2D matte editorial finish, borderless cinematic frame, purely visual unlettered storytelling, blank unlabeled surfaces.
```

**Optional `Veo` 5-Second Hero Motion Prompt (Ambil `2.0s–2.6s` terbersih):**
```text
Maintain exact 2D hand-drawn ink and gouache texture and locked over-the-shoulder framing. Subtle emerald phosphor scan-shimmer breathes gently across the beige CRT screen and white-gloved hand, while tiny background server rack status lights and the single crimson printer alert LED blink at a calm steady pulse. Stickman posture stays frozen in quiet shock with crisp steady ink lines and purely visual unlettered surfaces.
```

**Mengapa Jauh Mengungguli Baseline `B4`:**
Menggantikan pose *eye-level* statis dengan sudut intim `CAM-02` yang memaksa penonton ikut menatap layar dan printer yang macet. Pendar fosfor hijau `#4EE69E` memantul lembut di pipi kepala `#F2EFE9` dan sarung tangan putih tanpa meledak silau, sementara satu titik merah `#D6382C` menjadi magnet mata instan untuk *First-3-Second Gate*.

---

### Showcase 04 - `P4` Rain-Lashed Disaster Floodlight Site · `CAM-01` · `Stage 3: Crisis`
- **Kasus & Babak:** *Sidoarjo Mud Volcano (Indonesia, 2006)* - Act 4 Climax (`6:30`, semburan lumpur panas dan uap menembus malam hujan di sekitar rig Banjar Panji-1).
- **Kunci yang Dipakai:** `P4` + `CAM-01` + `Stage 3: Crisis` + `B4P_*` Locks.

**Google Flow `2K` Prompt (`Nano Banana 2.1 · 16:9`):**
```text
prestige 2D hand-drawn graphic-novel documentary illustration, refined modern ligne-claire ink and gouache finish, tapered organic dark-charcoal ink contours (#121418) heavier in foreground and lighter slate-tinted linework in background, rich textured matte paint fields with subtle weathering and fine 35mm editorial paper grain, cinematic 16:9 composition. extreme low-angle wide shot looking steeply upward, looming monumental architecture towering into the upper frame and dwarfing a small silhouetted stickman in the lower third, oppressive vertical scale. rain-lashed night disaster site, halogen floodlight towers cutting pale-amber beams through mist and rain streaks, foreground caution tape, wet mud/debris, silhouetted rig or cranes, towering rusted steel oil-drilling derrick looming against storm-heavy clouds while a surging column of dark steaming mud and white vapor erupts from fractured earth beside flooded East Java concrete barriers. iconic B4+ minimalist stickman character: plain circular warm off-white head (#F2EFE9), tiny crisp dark-ink dot/oval eyes and minimal restrained brow/mouth, unclothed slender black-ink stick limbs with coherent shoulder-elbow-wrist reach and clear pelvis branching into two distinct legs with small feet, compact rounded white cartoon gloves outlined in black with readable thumb and real physical grip on props, subtle 1-step cool cel shadow and directional environmental rim light matching room lamps, dark grounded contact shadows anchored beneath feet, wearing a dull yellow safety hardhat, mud-splattered reflective work vest and dark rubber boots preserving slender stick-figure proportions, standing small in the lower-left third gripping a rain-soaked metal clipboard while looking steeply upward toward the erupting derrick. strict 3-plane atmospheric depth: dark low-detail foreground framing silhouette, crisp backlit midground hero and single clear story evidence prop, desaturated atmospheric-haze background; motivated practical light pools casting directional warm or fluorescent light against deep legible shadows, controlled exposure keeping off-white character head unclipped. high-contrast thriller crisis palette, deep midnight-indigo shadows (#0C1017), wet dark asphalt/debris (#2D3540), harsh sodium-amber floodlight (#F29F38), surgical emergency crimson accent (#D6382C). restrained documentary micro-acting through natural physical posture, shoulder tension, subtle head tilt, paused hand over object, and believable interaction with real architectural space; grounded real-world staging, pure 2D matte editorial finish, borderless cinematic frame, purely visual unlettered storytelling, blank unlabeled surfaces.
```

**Optional `Veo` 5-Second Hero Motion Prompt (Ambil `2.2s–3.0s` terbersih):**
```text
Maintain exact 2D graphic-novel ink and gouache rendering and locked low-angle perspective. Heavy diagonal rain slashes through the pale-amber halogen floodlight beams, dark steaming mud surges and billows upward from the ground fissure, yellow caution tape in the dark foreground trembles slightly in the wind, while the towering steel rig silhouette and small stickman engineer remain crisp, grounded, and purely visual with unlettered surfaces.
```

**Mengapa Jauh Mengungguli Baseline `B4`:**
Baseline `B4` tidak memiliki skala bencana arsitektural yang membuat penonton merinding. Kombinasi `CAM-01` + `P4` mengubah siluet stickman kecil berhelm kuning menjadi pengukur skala manusia yang autentik di bawah menara bor raksasa, dengan berkas lampu sorot halogen lukisan 2D (*painted rain shafts*) yang terasa seperti film dokumenter festival, bukan CGI plastik.

---

### Showcase 05 - `P5` Dim Bureaucratic / Evidence Office · `CAM-09` · `Stage 2: Unease`
- **Kasus & Babak:** *Barings Bank Account 88888 (Singapore, 1995)* - Act 3 Cover-Up (`4:15`, Nick Leeson diam-diam menyembunyikan kerugian di ruang kantor sepi selepas jam bursa).
- **Kunci yang Dipakai:** `P5` + `CAM-09` + `Stage 2: Unease` + `B4P_*` Locks.

**Google Flow `2K` Prompt (`Nano Banana 2.1 · 16:9`):**
```text
prestige 2D hand-drawn graphic-novel documentary illustration, refined modern ligne-claire ink and gouache finish, tapered organic dark-charcoal ink contours (#121418) heavier in foreground and lighter slate-tinted linework in background, rich textured matte paint fields with subtle weathering and fine 35mm editorial paper grain, cinematic 16:9 composition. voyeuristic three-quarter medium shot peering past out-of-focus foreground pillars, venetian blind slats, or stacked steel cabinets toward an unaware stickman lit by a single practical lamp in the midground. dim bureaucratic office at night, venetian blinds casting cool diagonal light, single warm banker lamp pooling over manila folders and red-stamped ledgers, olive-gray filing cabinets, stacked 1990s trading order slips and a coiled corded desk telephone beside an open thick crimson-tabbed ledger folder on the scarred wooden desk. iconic B4+ minimalist stickman character: plain circular warm off-white head (#F2EFE9), tiny crisp dark-ink dot/oval eyes and minimal restrained brow/mouth, unclothed slender black-ink stick limbs with coherent shoulder-elbow-wrist reach and clear pelvis branching into two distinct legs with small feet, compact rounded white cartoon gloves outlined in black with readable thumb and real physical grip on props, subtle 1-step cool cel shadow and directional environmental rim light matching room lamps, dark grounded contact shadows anchored beneath feet, wearing a muted 1990s teal-and-slate trading jacket and neck ID lanyard preserving slender stick-figure proportions, shoulders slumped under silent pressure with one white-gloved hand pressing down the corner of the crimson-tabbed ledger and the other holding a dark fountain pen paused mid-air. strict 3-plane atmospheric depth: dark low-detail foreground framing silhouette, crisp backlit midground hero and single clear story evidence prop, desaturated atmospheric-haze background; motivated practical light pools casting directional warm or fluorescent light against deep legible shadows, controlled exposure keeping off-white character head unclipped. tense investigative palette, deep steel-navy shadows (#151D27), weathered olive-gray interiors (#4B5866), sickly fluorescent (#C8E0DC) and single amber desk pool (#E5A94C). restrained documentary micro-acting through natural physical posture, shoulder tension, subtle head tilt, paused hand over object, and believable interaction with real architectural space; grounded real-world staging, pure 2D matte editorial finish, borderless cinematic frame, purely visual unlettered storytelling, blank unlabeled surfaces.
```

**Catatan Motion (`2K` Static Plate - JANGAN pakai `Veo`):**
Shot ini memfokuskan genggaman pulpen, lipatan map merah, dan bilah tirai *venetian*; memakai `Veo` berisiko melelehkan jari sarung tangan dan garis bilah tirai. Hidupkan murni dengan **2.5D Surge-and-Hold** (`0.0–1.8s` Calm Hold `1.00` -> `1.8–2.15s` Snap Punch-In `1.36x` ke map merah + pulpen di tangan -> `2.15–3.0s` Hold + foley goresan pulpen & ketukan jam dinding).

**Mengapa Jauh Mengungguli Baseline `B4`:**
`CAM-09` memposisikan penonton seperti auditor yang mengintip diam-diam dari balik lemari arsip dan tirai gelap. Kontras dingin-hangat antara cahaya kota dari tirai (`#C8E0DC`) dan satu kolam lampu meja banker (`#E5A94C`) menciptakan rasa bersalah dan paranoia tanpa satu pun dialog atau VFX lebay.

---

### Showcase 06 - `P6` Tactile Map Table · `CAM-10` · `Stage 4: Aftermath`
- **Kasus & Babak:** *Tokyo 300 Million Yen Heist (Japan, 1968 - 1975 Statute of Limitations)* - Act 5 Cold Fallout (`8:45`, 7 tahun investigasi dengan 170.000 polisi dan 110.000 tersangka berakhir buntu di atas meja bukti subuh yang sepi).
- **Kunci yang Dipakai:** `P6` (Map Table Variant) + `CAM-10` + `Stage 4: Aftermath` + `B4P_*` Locks.

**Google Flow `2K` Prompt (`Nano Banana 2.1 · 16:9`):**
```text
prestige 2D hand-drawn graphic-novel documentary illustration, refined modern ligne-claire ink and gouache finish, tapered organic dark-charcoal ink contours (#121418) heavier in foreground and lighter slate-tinted linework in background, rich textured matte paint fields with subtle weathering and fine 35mm editorial paper grain, cinematic 16:9 composition. strict 90-degree top-down flat-lay bird's-eye view looking straight down onto a dimly lit wooden desk surface with unfolded paper maps, case folders, and a white-gloved stickman hand resting at the edge. tactile 2D editorial illustration on textured drafting paper, terracotta/amber/teal coding, purely visual unlettered technical diagram, rendered as a clean top-down archival Tokyo district street map unfolded across worn dark timber, surrounded by closed faded-rust manila case dossiers, a brass compass divider, blank monochrome evidence photo frames, and three tiny colored map pins marking dead-end alleys. iconic B4+ minimalist stickman character: compact rounded white cartoon gloves outlined in black with readable thumb and real physical grip on props, slender black-ink stick forearms entering cleanly from the lower desk edge resting motionless beside the closed case folder with soft grounded contact shadows on the paper. strict 3-plane atmospheric depth: dark low-detail foreground framing silhouette, crisp backlit midground hero and single clear story evidence prop, desaturated atmospheric-haze background; motivated practical light pools casting directional warm or fluorescent light against deep legible shadows, controlled exposure keeping off-white character head unclipped. desaturated bleak aftermath palette, ashen slate shadows (#1B2129), pale rain-fog gray (#999EA3), cold overcast dawn light (#DCE3E8), faded rust accent (#8C4B42). restrained documentary micro-acting through natural physical posture, shoulder tension, subtle head tilt, paused hand over object, and believable interaction with real architectural space; grounded real-world staging, pure 2D matte editorial finish, borderless cinematic frame, purely visual unlettered storytelling, blank unlabeled surfaces.
```

**Catatan Motion (`2K` Static Plate - JANGAN pakai `Veo`):**
Plate `2K` ini menjadi kanvas sempurna untuk **Zero-Credit Local Compositing**: gambar garis *Red-String / Case Pin Trace* animasi SVG tipis yang menghubungkan 3 pin rute pelarian Tokyo, lalu tarik *Scale Pull-Out* lambat `1.24 -> 1.00` saat suara Brian menutup narasi kedaluwarsa kasus.

**Mengapa Jauh Mengungguli Baseline `B4`:**
Baseline `B4` tidak memiliki tata bahasa *evidence flat-lay* untuk menyajikan data geografis atau penutup dingin. `CAM-10` + palet pucat subuh `Stage 4: Aftermath` (`#1B2129`, `#999EA3`, `#DCE3E8`, `#8C4B42`) menghadirkan nuansa *cold-case archive* kelas dokumenter Netflix/Vox sambil tetap menjaga tangan sarung tangan putih sebagai benang merah visual channel.

---

### Showcase 07 - Architectural Cutaway (`P6` + `CAM-05`) · `Stage 1: Normalcy` + Structural Failure Highlight
- **Kasus & Babak:** *Hotel New World (Singapore, 1986)* - Act 2 Heatmap Peak #1 (`2:45`, bedah teknis mengapa gedung 6 lantai tersebut runtuh total dalam 60 detik akibat kesalahan hitung beban mati oleh insinyur struktur).
- **Kunci yang Dipakai:** `P6` + `CAM-05` + `Stage 1: Normalcy` (Archival Drafting Paper) + Terracotta Load-Failure Accent (`#C84332`).

**Google Flow `2K` Prompt (`Nano Banana 2.1 · 16:9`):**
```text
prestige 2D hand-drawn graphic-novel documentary illustration, refined modern ligne-claire ink and gouache finish, tapered organic dark-charcoal ink contours (#121418) heavier in foreground and lighter slate-tinted linework in background, rich textured matte paint fields with subtle weathering and fine 35mm editorial paper grain, cinematic 16:9 composition. clean orthographic architectural cutaway cross-section view slicing open the building structure or underground earth strata, exposed interior rooms pipes and structural beams clearly readable in crisp 2D technical illustration. tactile 2D editorial architectural cutaway on textured warm drafting paper (#E6DEC8), crisp ink cross-section with tiny stickmen for scale, terracotta/amber/teal coding, purely visual unlettered technical diagram, slicing cleanly through a six-story 1980s Singapore concrete hotel building resting on an underground parking garage, showing upper hotel bedrooms with heavy ceramic wall cladding, a mid-level nightclub lounge, a ground-floor bank lobby, and thick concrete rooftop air-conditioning cooling towers pressing down onto slender under-reinforced basement support columns highlighted in stark terracotta red (#C84332) with hairline diagonal stress fractures. iconic B4+ minimalist stickman character: tiny plain circular warm off-white heads (#F2EFE9), slender black-ink stick limbs and compact white gloves placed inside the bank lobby, upper guest rooms, and basement garage for immediate human scale, carrying out calm ordinary morning routines oblivious to the strained columns below. strict 3-plane atmospheric depth: dark low-detail foreground framing silhouette, crisp backlit midground hero and single clear story evidence prop, desaturated atmospheric-haze background; motivated practical light pools casting directional warm or fluorescent light against deep legible shadows, controlled exposure keeping off-white character head unclipped. muted archival daylight palette, warm slate shadows (#232B35), putty concrete midtones (#C4B89E), soft tungsten key (#F2D29B), muted teal accent (#4A7C82), clean warm drafting-paper backdrop (#E6DEC8). restrained documentary micro-acting through natural physical posture, shoulder tension, subtle head tilt, paused hand over object, and believable interaction with real architectural space; grounded real-world staging, pure 2D matte editorial finish, borderless cinematic frame, purely visual unlettered storytelling, blank unlabeled surfaces.
```

**Catatan Motion (`2K` Static Plate MANDATORY - DILARANG `Veo`):**
`Veo` merusak garis ortografis dan proporsi lantai cutaway. Gunakan `2K` plate ini untuk **Heatmap Peak #1**: pecah menjadi 3 sub-beat cepat (`<= 2.0s` per beat) memakai pan vertikal dari cooling tower atap -> lantai kamar -> *Snap Punch-In* `1.42x` ke pilar merah bata basement + pasang *Blueprint Vector Arrows* arah beban tekan secara lokal (`2x` supersampled) + 1 *Freeze-Frame Silence Drop* (`0.7s`).

**Mengapa Jauh Mengungguli Baseline `B4`:**
Mengubah penjelasan teknis yang rawan membosankan (*Lecturer Mode*) menjadi puncak *Most-Replayed* visual yang setara *Architectural Digest / Johnny Harris* namun tetap memakai stickman `B4+` mungil di tiap lantai sehingga penonton langsung merasakan taruhan nyawa (*Stakes*) dari setiap ton beban beton di atas kepala mereka.

---

### Showcase 08 - High-CTR US Thumbnail Concept (`16:9` `2K`) · `P2` + `CAM-07` · `Stage 3: Crisis`
- **Kasus & Judul Pasangan (`02_` Bagian 5.2):** *Hotel New World (Singapore, 1986)*
  - **Judul Video (US High-CTR):** *The Building That Forgot Its Own Weight*
  - **Teks Overlay Lokal (`<= 3` kata, non-duplikat judul):** **`60 SECONDS`** (ditempatkan di *negative space* gelap kiri-atas, font sans tebal krem/putih + aksen merah `#D6382C`; **JANGAN** di-generate di Flow).
  - **Uji 3-Elemen *Squint Test* (`170px`):** (1) Lobi beton gelap lampu sodium; (2) Stickman petugas di sepertiga kanan mendongak panik dengan dua sarung tangan putih terangkat defensif; (3) Satu pilar beton utama di tengah terbelah retakan diagonal lebar menyala kontras dengan serpihan debu jatuh. Sudut kanan-bawah sengaja dibiarkan bersih untuk label durasi YouTube.

**Google Flow `2K` Prompt (`Nano Banana 2.1 · 16:9` - Clean Base Plate, Teks Dipasang Lokal):**
```text
prestige 2D hand-drawn graphic-novel documentary illustration, refined modern ligne-claire ink and gouache finish, tapered organic dark-charcoal ink contours (#121418) heavier in foreground and lighter slate-tinted linework in background, rich textured matte paint fields with subtle weathering and fine 35mm editorial paper grain, cinematic 16:9 composition. tilted 12-degree Dutch-angle medium close-up capturing sudden disorientation and loss of control, off-kilter architectural lines, urgent recoiling stickman posture with white gloves raised defensively. claustrophobic dim 1986 Singapore concrete hotel lobby, foreground reception desk corner and shadowed pillar edge, cracked damp structural concrete walls bathed in harsh sodium-amber overhead light where a single massive central concrete support column fractures violently along a dramatic wide diagonal split illuminated by a sharp crimson warning glow from an emergency exit lamp, clouds of crisp pale plaster dust and falling concrete chips cascading downward; upper-left quadrant kept open in deep clean dark shadow for clean negative space. iconic B4+ minimalist stickman character: plain circular warm off-white head (#F2EFE9), tiny crisp dark-ink dot/oval eyes and minimal restrained brow/mouth, unclothed slender black-ink stick limbs with coherent shoulder-elbow-wrist reach and clear pelvis branching into two distinct legs with small feet, compact rounded white cartoon gloves outlined in black with readable thumb and real physical grip on props, subtle 1-step cool cel shadow and directional environmental rim light matching room lamps, dark grounded contact shadows anchored beneath feet, positioned clearly in the right third of the frame wearing a rumpled hotel-desk waistcoat and tie preserving slender stick-figure proportions, head tilted sharply upward with narrowed tense eyes and both white-gloved hands raised defensively as he recoils from the splitting central pillar. strict 3-plane atmospheric depth: dark low-detail foreground framing silhouette, crisp backlit midground hero and single clear story evidence prop, desaturated atmospheric-haze background; motivated practical light pools casting directional warm or fluorescent light against deep legible shadows, controlled exposure keeping off-white character head unclipped. high-contrast thriller crisis palette, deep midnight-indigo shadows (#0C1017), wet dark asphalt/debris (#2D3540), harsh sodium-amber floodlight (#F29F38), surgical emergency crimson accent (#D6382C). restrained documentary micro-acting through natural physical posture, shoulder tension, subtle head tilt, paused hand over object, and believable interaction with real architectural space; grounded real-world staging, pure 2D matte editorial finish, borderless cinematic frame, purely visual unlettered storytelling, blank unlabeled surfaces.
```

**Catatan Finishing Thumbnail (Lokal, `0 Kredit`):**
1. Unduh hasil Flow pada **`2K` (`2752×1536`)**, downscale tajam (`INTER_LANCZOS4`) ke `1920×1080` (`PNG/JPG <= 2 MB`).
2. Tambahkan overlay 2 kata **`60 SECONDS`** di area gelap kiri-atas (`y = 14%–34%`, `x = 6%–42%`) dengan font bold sans krem `#F2EFE9` + outline gelap `#0C1017` (atau angka `60` dalam `#D6382C`).
3. Jalankan pre-test wajib: perkecil ke lebar **`170px`** dan cek **grayscale** - kepala stickman putih, pilar retak tengah, dan angka `60 SECONDS` wajib terbaca instan dalam `0.3 detik`, serta sudut kanan-bawah 100% bebas elemen krusial.

**Mengapa Jauh Mengungguli Baseline `B4`:**
Memadukan siluet karakter ikonik yang langsung dikenali sebagai brand channel dengan ketegangan arsitektur sinematik (`CAM-07` 12° Dutch-angle + pencahayaan kontras 20% lebih dramatis) tanpa wajah manusia AI palsu, tanpa *clickbait* berbohong, dan tanpa huruf AI cacat.

---

## 4. Hybrid Pipeline Matrix (`Flow 2K` vs Selective `Veo` vs Local 2.5D Compositing)

Matriks ini mengunci pembagian kerja paling efisien antara **Google Flow** (sumber gambar & klip hero) dan **Bot Produksi Lokal (`Bot Video Animasi` / `Bot Video Motions`)** untuk satu episode `8–12 menit` (`55–65` master shot):

| Layer / Elemen Produksi | Engine & Budget | Spesifikasi Teknis Wajib | Alasan & Batas Larangan |
|---|---|---|---|
| **Static Scene Plates (`85%–90%` = `48–56` shot)** | **Google Flow `Nano Banana 2.1`** (`16:9`, `x1`) | Wajib unduh **`2K` (`2752×1536`)**, verifikasi `width >= 2500`. Gunakan 3-Slot Reference Chaining anti-leakage. | Menjaga anatomi stickman, sarung tangan putih, tinta tapered `#121418`, dan tekstur gouache tetap tajam silet meski di-zoom `1.45x` pada master `1080p`. **DILARANG `1K`.** |
| **Hero Atmospheric Motion (`10%–15%` = `6–9` shot max)** | **Google Flow `Veo`** (`5s` source -> potong **`1.8s–3.0s`** terbersih) | Hanya untuk fluida/cuaca/asap/lampu berkedip (*lumpur menyembur, hujan di lampu halogen, asap suar merah, pendar CRT, debu jatuh*). | **DILARANG** memakai `Veo` pada cutaway (`CAM-05`), peta (`CAM-10`), close-up genggaman jari (`CAM-06`), atau shot berhuruf. Wajib lolos cek `anatomy_contact` sebelum masuk timeline. |
| **2.5D Camera Motion (`Surge-and-Hold`)** | **Lokal `0 Kredit`** (`HyperFrames` / `FFmpeg`, `INTER_LANCZOS4` + `INTER_CUBIC`) | `55–65%` Calm Hold (`1.000->1.012`), `12–15%` Snap Punch-In (`0.20–0.40s` `1.00->1.45` lalu hold), `8–10%` Scale Pull-Out, `8–10%` Whip/Micro-Roll (`±2°`), `3–5%` Impact Shake (`±5–10px`). | **Matikan Ken Burns linear** agar tidak terasa seperti *AI slideshow*. Memenuhi hukum keras `<= 3.0s` visual state progression lewat sub-beat splitting & `2-State Local Reveal` (`0.30s` alpha lokal). |
| **Diegetic Overlays, HUD & Subtitles** | **Lokal `0 Kredit`** (Layer akhir `1920×1080`, **`2x` supersampling** anti-jagged) | - Subtitle 1 baris bawah (`3–6` kata, `-0.05s` audio-synced, Anti-AI Sanitized)<br>- Archival Timestamp kiri-atas (`1.8–2.5s`)<br>- CCTV Corner HUD (`CAM-03`, `opacity 55%`)<br>- Blueprint Arrows (`CAM-05`) & Red-String Route (`CAM-10`)<br>- Stark Chapter Cards (`0.9–1.4s`) & Thumbnail Text (`2–4` kata) | **0% teks AI cacat** dari Google Flow. Seluruh angka, tanggal, rute merah, dan subtitle 100% akurat secara faktual dan tajam di layar HP maupun TV 4K. |
| **Voiceover, Room-Tone & Silence Drops** | **Bot Produksi** (ElevenLabs + FFmpeg / SoundCraft CLI) | Narator **Brian** (`nPczCjzI2devNBz1zQrb`, `155–170 WPM`, First-Frame Gate `<= 0.15s`), 1 ambient room-tone bed per lokasi (`-22..-26 dB`), foley kausal presisi, **Silence Drops `0.5–1.0s`**, Master **`-14.0 LUFS`**, True Peak `<= -1.0 dBFS`, `48 kHz`. | Kontras keheningan mutlak sebelum klimaks/twist jauh lebih mencekam daripada musik horor nonstop. |

---

## 5. Quick-Start Eksekusi untuk User (Nol Tebak-Tebakan)

Gunakan paket ini lewat 2 jalur langsung:
1. **Jalur Uji Visual Cepat (`4–8` Sampel Google Flow `2K` - 15 Menit):**
   - Buka Google Flow -> pilih `Gambar · 16:9 · Nano Banana 2.1 · x1`.
   - Salin-tempel **Showcase 01, 02, 03, 04, 07, dan 08** dari Bagian 3 di atas.
   - Unduh semuanya pada **`2K` (`2K Resolusi ditingkatkan`)**, lalu audit memakai **6-Point Visual QA Gate** (`01_` Bagian 7): cek proporsi tungkai, sarung tangan putih, bayangan kontak, 3-plane depth, dan 0% huruf bocor.
   - Pilih 1 hasil terbaik sebagai **Slot 1 Style Authority Anchor** permanen untuk produksi Episode 1.
2. **Jalur Produksi Episode 1 Penuh (`55–65` Shot, `8–10 Menit`):**
   - Pilih 1 dari 5 kasus flagship (`02_` Bagian 5.2) di workspace `RESEARCH` -> susun `MASTER_SCRIPT.md` (6-Act Arc + 2 Heatmap Peaks + 0 AI Slop) -> rakit daftar `S001..S060` memakai rumus 5-slot Bagian 1 -> serahkan paket siap salin ke **`Bot Video Animasi`** / **`Bot Video Motions`** (audio Brian + compositing `Surge-and-Hold` + `2x` overlay diegetik + QA final).
