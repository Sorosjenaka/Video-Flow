# B4+ STYLE BIBLE: Art Direction, Lighting & Environments ("Prestige Illustrated Stickman")

Dokumen ini adalah panduan otoritatif arah seni (*art direction*), desain karakter, tata cahaya 3-lapis, 6 arketipe tempat (*gaya tempat*), progresi palet warna 4 babak, dan token visual terkunci untuk sistem **`B4+ Prestige Illustrated Stickman`**.

Target audiens: **penonton dewasa AS (YouTube dokumenter investigasi long-form 8-12 menit)** untuk kasus thriller nyata Asia dan global yang jarang dibahas kreator Barat (Lumpur Sidoarjo 2006, Runtuhnya Hotel New World Singapura 1986, Pembobolan SWIFT Bangladesh Bank 2016, Perampokan 300 Juta Yen Tokyo 1968, Skandal Barings Bank Account 88888 Singapura 1995).

Standar visual: terasa seperti **novel grafis investigasi kelas festival / sinema editorial 2D** (paduan disiplin tinta *Ligne Claire* modern, tata cahaya *noir* Asia, dan kejernihan siluet stickman ikonik), **BUKAN** kartun anak pagi, **BUKAN** 3D plastik/Pixar, dan **BUKAN** *AI concept-art slop* yang licin.

---

## 1. Diagnosis Baseline `B4` -> Upgrade `B4+`

Audit langsung terhadap dua referensi `B4 Survival Thriller` (`motor-room` dan `street`) serta `style-lock.txt` menunjukkan bahwa fondasi B4 sudah kuat di satu hal krusial: **kepala bulat putih + tubuh garis hitam + sarung tangan putih** bebas dari *uncanny valley* AI dan langsung terbaca di layar ponsel maupun TV. Namun, 8 celah visual membuat baseline `B4` masih terbaca seperti komik web / kartun ringan alih-alih dokumenter thriller dewasa:

| Aspek Visual | Celah pada Baseline `B4` (Hasil Audit Referensi) | Upgrade Wajib `B4+` ("Prestige Illustrated Stickman") |
| :--- | :--- | :--- |
| **1. Bobot Garis Tinta (*Line Weight*)** | Garis hitam *monoline* seragam di depan, tengah, dan gedung jauh; membuat jarak terasa datar. | **Tapered calligraphic ink**: kontur depan lebih tegas, kontur karakter sedang dan organik, latar jauh memakai garis tipis berwarna *slate/indigo* (bukan hitam pekat). |
| **2. Permukaan & Tekstur (*Materiality*)** | Bidang warna *cel* polos terlalu bersih dan steril (dinding, lantai, mobil tampak seperti plastik/vektor rata). | **Tactile gouache & editorial print finish**: patina beton lembap, noda air hujan, goresan logam tua, plus *fine analog paper/film grain* tipis (2-3%). |
| **3. Pencahayaan & Rentang Kontras** | Interior ruang mesin terang merata abu-abu biru; lampu plafon mati/datar; tidak ada *deep darks* sejati. | **Motivated Practical Light Pools**: sumber cahaya nyata menciptakan kolam cahaya terarah melawan bayangan dalam (*deep darks* `#0D1118` s.d. `#161B26`, standar `p2 = 0.04-0.11`, nol *crushed black* mati). |
| **4. Integrasi Karakter ke Ruang** | Kepala putih murni (`#FFFFFF`) dan bayangan lantai tipis membuat karakter tampak seperti stiker ditempel di atas latar. | **Optical Grounding**: kepala memakai *warm off-white* (`#F2EFE9`) dengan 1-tingkat *cel shadow* + **rim light lingkungan** (amber/cyan/merah darurat) serta **contact shadow** gelap tegas di bawah kaki dan properti. |
| **5. Kedalaman Atmosfer (3-Plane)** | Bidang gambar didominasi 2 lapis (midground + backdrop datar); tidak ada bingkai depan (*foreground framing*). | **Strict 3-Plane Depth**: siluet/objek gelap di *foreground* + hero *backlit* tajam di *midground* + kabut udara/uap/hujan tipis (*atmospheric haze*) di *background*. |
| **6. Spesifisitas Lokasi ("Gaya Tempat")** | Arsitektur generik Barat (kota kotak polos, sedan generik, beanie kuning serbaguna). | **Grounded Regional Worldbuilding**: arsitektur spesifik era dan negara (ruko/shophouse Singapura 1986, gang neon/natrium Tokyo 1968, ruang trading CRT 1995, rig lumpur Jawa Timur 2006). |
| **7. Palet & Suasana Emosi** | Adegan jalanan memakai langit biru cerah dan taksi kuning jenuh seperti kartun anak-anak. | **Controlled Documentary Grading**: saturasi terkendali, kontras suhu hangat-vs-dingin (amber natrium vs bayangan biru-slate), progresi warna 4 babak mengikuti eskalasi kasus. |
| **8. Akting & Ekspresi Karakter** | Pose berdiri kaku, mulut huruf "O" dan alis kartun generik. | **Grounded Micro-Acting (Rule #10)**: emosi lewat bahasa tubuh nyata (bahu turun, jeda tangan di atas sakelar, kepala miring waspada, genggaman mengeras), nol efek kartun murahan. |

---

## 2. Character Design Upgrade (`B4+` Stickman DNA)

`B4+` **mengunci** siluet ikonik stickman agar penonton langsung mengenali identitas kanal, tetapi mengangkat standar gambarnya setara ilustrasi editorial kelas atas.

### A. Elemen yang Dikunci (Non-Negotiable)
1. **Kepala Bulat Minimalis**: lingkaran putih hangat (`#F2EFE9`, hindari `#FFFFFF` silau agar *rim light* terbaca), tanpa hidung, tanpa telinga, tanpa tekstur kulit manusia.
2. **Wajah Hemat Garis**: dua titik/oval mata tinta gelap (`#121418`), garis alis tipis opsional hanya saat emosi penting, mulut garis pendek sederhana (hanya muncul saat bicara/tegang/terkejut; default tenang bisa tanpa mulut).
3. **Anatomi Stickman Utuh (Gerbang Proporsi B4)**:
   - Tubuh garis hitam tunggal yang konsisten (atau siluet pakaian tipis yang tetap memperlihatkan proporsi stickman ramping, BUKAN badan manusia berotot/tabung tebal).
   - Lengan harus punya proporsi bahu-siku-pergelangan yang logis di setiap sudut (depan, 3/4, samping). Dilarang memanjangkan lengan seperti karet demi meraih properti.
   - Pinggul harus bercabang jelas menjadi **dua kaki terpisah** dengan paha, lutut, dan telapak kaki kecil (atau sepatu siluet sederhana).
4. **Sarung Tangan Putih Bulat**: telapak bulat kompak, ibu jari dan jari sederhana terbaca jelas, kontur tinta hitam, tersambung kontinu ke pergelangan. Saat memegang objek (senter, clipboard, gagang telepon, tuas), wajib ada **kontak dan oklusi jari nyata**, dilarang melayang di dekat benda.

### B. Elemen Upgrade `B4+`
1. **Tapered Calligraphic Ink**: ketebalan garis sedikit bervariasi secara alami seperti pena celup/kuas tinta presisi, dengan tepi sedikit organik.
2. **Environmental Rim Lighting & Bounce**: sisi kepala dan sarung tangan yang menghadap sumber cahaya menerima garis *rim highlight* tipis sesuai warna lampu ruang (misal amber `#F2A93B`, hijau CRT `#4EE69E`, atau biru hujan `#6BA4C8`), sementara sisi belakang menerima bayangan cel dingin lembut (`#C9D2DC` di atas kepala putih).
3. **Grounded Contact Shadows**: wajib ada bayangan kontak gelap dan terarah di lantai tepat menyentuh kedua kaki serta di permukaan meja tempat tangan/properti bertumpu.
4. **Wardrobe & Props Autentik Sesuai Kasus**:
   - Pakaian bersifat **ringan dan fungsional** sebagai penanda peran tanpa mengubah anatomi stickman.
   - Contoh siap pakai:
     - *Sidoarjo 2006 / Site Engineer*: helm proyek kuning kusam/putih, rompi keselamatan reflektif lusuh, clipboard berlumpur, sepatu bot karet.
     - *Hotel New World 1986 / Penyelamat & Penghuni*: jaket kerja basah, senter tabung logam besar, masker debu kain, kemeja lengan digulung.
     - *Barings Bank 1995 / Trader SIMEX*: jaket trading tahun 1990-an (warna kontras kusam seperti teal/mustard tua), kalung ID lanyard, pulpen, slip order kertas.
     - *Tokyo 1968 / Polisi & Pegawai Bank*: helm putih polisi motor era Showa dengan visor gelap, mantel jas hujan/trench coat tua, kotak logam uang, suar merah (*flare*).
     - *Bangladesh Bank 2016 / Staf SWIFT & Auditor*: kemeja putih lengan panjang agak kusut, kacamata bingkai tipis, kartu akses, tumpukan cetakan dot-matrix.

### C. Kamus Micro-Acting & Aturan Ketat Rule #10
Setiap pose harus terasa seperti potongan adegan film dokumenter rekonstruksi, bukan komik slapstick.

- **Akting yang Wajib Dipakai**:
  - *Curiga / Menemukan Anomali*: badan sedikit condong maju ke layar atau kertas, satu tangan berhenti menggantung 2 cm di atas keyboard/sakelar, kepala miring 8 derajat.
  - *Kelelahan / Tekanan Diam*: bahu sedikit melorot, satu tangan memegang kening atau bersandar di meja logam, postur membelakangi sebagian kamera di bawah satu lampu meja.
  - *Waspada / Bahaya Mendekat*: langkah tertahan (*mid-stride freeze*), kepala menoleh 3/4 ke arah sumber suara/cahaya di luar frame, genggaman pada senter atau gagang pintu mengeras.
  - *Panik Terkendali*: kedua tangan menahan dokumen/setir/pegangan besi, tubuh miring menjauh dari retakan atau semburan, sudut mata menyempit tajam (bukan melotot kartun).
  - *Kontemplasi / Aftermath*: siluet 3/4 dari belakang memandang lokasi kejadian yang sepi di balik jendela basah atau garis polisi, kedua tangan masuk saku atau menggantung rileks.
- **Larangan Mutlak (Rule #10 Anti-Slop)**:
  - DILARANG tetes keringat kartun raksasa, garis aura marah, mata melompat keluar, bintang pusing, atau mulut "O" kartun anak-anak.
  - DILARANG adegan klise AI berupa karakter berdiri di ruang hitam kosong (*black void*) dengan latar belakang terbelah api dan petir (*void/fire/lightning split*). Setiap adegan wajib berpijak pada **ruang arsitektural atau objek bukti fisik nyata**.

---

## 3. 3-Plane Atmospheric Depth & Cinematic Lighting Stack

Prinsip inti dari sistem pencahayaan V6 (`"It was one thing: the light"`) diterjemahkan penuh ke dalam media ilustrasi 2D `B4+`:

### A. Arsitektur 3 Bidang Kedalaman (*3-Plane Depth*)
1. **Plane 1: Foreground Silhouette / Depth Cue (10-20% tepi frame)**
   - Elemen nyata yang dekat dengan lensa: kusen pintu besi, pagar berkarat, sudut monitor CRT, tepi tirai venetian, kabel menjuntai, pilar beton, rintik hujan tipis di dekat kamera.
   - Perlakuan visual: nilai gelap (*deep value*), detail rendah, boleh sedikit *soft edge* agar membingkai pandangan langsung ke subjek utama.
2. **Plane 2: Crisp Backlit Midground Hero (Fokus Utama)**
   - Lokasi karakter stickman dan **properti bukti kunci** (*setiap beat cerita = 1 properti fisik yang bisa dibaca penonton*, misalnya printer macet, retakan kolom beton, slip transaksi, koper uang).
   - Perlakuan visual: garis tinta paling tajam, kontras lokal tertinggi, tersorot langsung oleh kolam cahaya praktis (*key pool*) dan garis *rim light*.
3. **Plane 3: Atmospheric Haze Background (Kedalaman Dunia)**
   - Dinding jauh, lorong memanjang, cakrawala kota Asia berkabut hujan, rak server memanjang, atau lereng lokasi bencana.
   - Perlakuan visual: saturasi turun 25-40%, kontur tinta menipis dan berubah menjadi tinta berwarna gelap redup (*muted slate/indigo linework*), terpisah oleh lapisan kabut tipis/uap/hujan (*aerial perspective*).

### B. Katalog Sumber Cahaya Praktis (*Motivated Practical Lights*)
Tidak ada cahaya "datang entah dari mana". Setiap terang di frame harus punya sumber fisik yang masuk akal:
- **Sodium Vapor Streetlights** (`#F29F38` -> `#D97724`): cahaya jalanan oranye-amber khas kota Asia malam hari; membentuk pantulan panjang bergerigi di aspal basah.
- **Flickering Cold Fluorescent Tubes** (`#CFE9E6` -> `#8FB8B5`): lampu neon tabung tua di ruang bawah tanah, lorong bank, atau kantor polisi; menciptakan suasana dingin, klinis, dan tidak nyaman.
- **Emerald / Amber CRT Monitor Glow** (`#4EE69E` / `#F2B84B`): pendar layar monitor tabung tahun 1980-2010 yang menerangi langsung wajah bulat putih karakter dan tumpukan kertas di depannya dalam ruangan redup.
- **Industrial Amber Halogen Floodlights** (`#F5B041` -> `#FFF1C9`): lampu sorot proyek/darurat yang menembus hujan atau debu dengan berkas cahaya diagonal tipis (*subtle painted dust/rain shafts*, bukan bloom 3D berlebihan).
- **Emergency Red Beacon / Warning LED** (`#D6382C`): aksen kecil tapi dominan secara psikologis di panel kontrol, mesin lift, atau suar jalan; dipakai hemat hanya untuk memicu sinyal bahaya.
- **Rain Reflections & Wet Speculars**: genangan air, kaca jendela berembun, dan aspal hujan memantulkan potongan warna lampu secara geometris-lukisan (*painterly flat strokes*), bukan refleksi raytraced photorealistic.

### C. Disiplin Kontras, Eksposur & Tekstur Akhir
- **Target Kontras**: bayangan terdalam berada di kisaran gelap bernuansa (`#0D1118` s.d. `#18202C`) agar detail ruangan malam tetap terbaca (*legible night*), melawan sorotan hangat terkontrol.
- **Anti-Overexposure Lock**: dilarang membuat lantai, meja, atau kepala karakter meledak menjadi putih polos tanpa batas. Jaga detail tinta tetap bersih di area terang.
- **Tactile Finish**: tambahkan sapuan cat gouache lembut pada bidang besar (langit, dinding beton, aspal) dan *fine 35mm editorial grain* sangat tipis (2-3%) supaya gambar terasa seperti cetak ilustrasi film, bebas kesan "plastik digital AI".

---

## 4. 6 Signature Location Archetypes ("Gaya Tempat" Worldbuilding Kit)

Gunakan 6 arketipe tempat ini sebagai pustaka utama lokasi agar seluruh episode terasa satu semesta sinematik yang kaya, autentik Asia/global, dan tidak pernah mengulang ruangan kosong generik.

### Archetype 01: Wet Neon/Sodium Asian Urban Alley & Street
- **Cocok untuk**: Tokyo 300M Yen Heist 1968, jalanan Singapura 1986/1995, pinggiran kota Jakarta/Surabaya malam, rute pelarian atau pembuka suasana kota.
- **Spatial Blocking**:
  - *FG*: sudut tiang listrik basah dengan tempelan stiker pudar, kaca spion mobil, atau tepi payung/kanopi seng meneteskan air.
  - *MG*: karakter stickman melangkah atau berhenti di zebra cross / gang ruko, kendaraan spesifik era (sedan Jepang kotak 1968, taksi lawas, motor bebek), genangan memantulkan cahaya.
  - *BG*: deretan ruko/shophouse bertingkat, unit AC berkarat, kabel listrik melintang, papan reklame neon/kanji/aksara lokal agak berkabut hujan.
- **Practical Lights & Material**: lampu jalan natrium amber (`#F29F38`), aksen neon cyan/merah redup (`#48A9A6`, `#C94A3D`), aspal gelap basah (`#1B222C`), dinding semen berlumut lembap.
- **English Place Token**:
  ```text
  rain-slicked Asian urban street at night, dense shophouses and weathered concrete facades, tangled overhead utility wires, rusted AC units, glowing sodium-vapor orange streetlights reflecting in wet asphalt puddles, muted neon signage in atmospheric mist, foreground utility pole silhouette
  ```

### Archetype 02: Claustrophobic Industrial / Concrete Basement & Machine Shaft
- **Cocok untuk**: Ruang bawah tanah / kolom retak Hotel New World 1986, ruang mesin lift, terowongan utilitas, ruang genset atau pompa bertekanan.
- **Spatial Blocking**:
  - *FG*: rangka pagar besi, pipa baja berkarat melintang atas/samping, atau kusen pintu baja berat setengah terbuka.
  - *MG*: karakter dengan senter atau helm memeriksa retakan beton struktural, panel sekring terbuka, atau mesin katrol raksasa dengan bayangan panjang.
  - *BG*: lorong beton sempit menghilang ke kegelapan biru-slate, kabel menjuntai, noda rembesan air, tangga besi vertikal.
- **Practical Lights & Material**: satu lampu sangkar darurat kawat hangat (`#E89D3C`) atau tabung neon dingin berkedip (`#B8D8D8`), beton kasar retak (`#4A525A`), karat besi (`#7A442E`), partikel debu halus di sorot senter.
- **English Place Token**:
  ```text
  claustrophobic weathered concrete basement and industrial machine room, exposed rusted pipes, steel catwalk railing in dark foreground, damp water-stained walls with structural cracks, single caged overhead work lamp casting harsh warm pool against deep slate-blue shadows, subtle floating dust motes in flashlight beam
  ```

### Archetype 03: Vintage 1980s-2010s High-Stakes Control Room / CRT Trading Floor / Bank Server Vault
- **Cocok untuk**: Barings Bank Account 88888 Singapura 1995, ruang server SWIFT Bangladesh Bank 2016, ruang kontrol pengeboran/pembangkit.
- **Spatial Blocking**:
  - *FG*: sudut belakang monitor CRT krem-abu tua, gulungan kertas printer dot-matrix berserakan, atau bingkai kaca ruang kontrol.
  - *MG*: karakter di depan meja penuh tombol/terminal CRT menyala hijau/amber, layar angka transaksi, telepon kabel melingkar, printer yang berhenti atau terus mencetak, jam dinding menunjukkan zona waktu internasional (Tokyo/Singapore/New York).
  - *BG*: barisan rak server pita magnetik berkedip LED kecil, papan kutipan bursa atau peta jaringan kaca, jendela gelap gedung pencakar langit di luar.
- **Practical Lights & Material**: pendar fosfor hijau CRT (`#4EE69E`) atau amber terminal (`#F2B84B`) menyinari wajah stickman, plastik beige komputer jadul (`#B9B29E`), baja rak server (`#262E3A`), lampu meja kecil.
- **English Place Token**:
  ```text
  dimly lit vintage 1990s bank control room and server vault, bulky beige CRT monitors glowing with emerald-green and amber data screens, continuous-feed dot-matrix printer spilling paper trays, dark steel server racks with tiny status LEDs, world-clock wall row in shadowed background, monitor glow rim-lighting the stickman
  ```

### Archetype 04: Rain-Lashed Disaster / Floodlight Infrastructure Site
- **Cocok untuk**: Semburan Lumpur Sidoarjo 2006, reruntuhan pasca-kolaps Hotel New World 1986, blokade jalan raya malam, lokasi kecelakaan industri.
- **Spatial Blocking**:
  - *FG*: pita garis polisi/pembatas kuning-hitam miring, kerucut lalu lintas basah, atau siluet ekskavator/barikade besi di tepi frame.
  - *MG*: karakter memakai rompi reflektif/jas hujan menghadapi skala bencana (retakan tanah beruap, lumpur tebal gelap, tumpukan puing beton bertulang, tanggul darurat).
  - *BG*: siluet menara rig pengeboran atau crane menjulang menembus kabut hujan dan uap panas, deretan lampu sorot menara kuning tajam.
- **Practical Lights & Material**: lampu sorot menara halogen (`#F5B041`) menembus hujan diagonal tipis, kilatan strobo biru/merah teredam jauh (`#3B7EA1`, `#C93B2B`), lumpur abu-cokelat basah (`#4A443D`), langit malam mendung berat (`#141B24`).
- **English Place Token**:
  ```text
  rain-lashed industrial disaster site at night, towering halogen floodlights cutting diagonal pale-amber beams through mist and diagonal rain streaks, yellow caution tape and metal barricade in dark foreground, textured mud, cracked concrete debris and distant silhouetted drill rig or cranes under heavy storm-slate sky
  ```

### Archetype 05: Dim Bureaucratic / Evidence / Interrogation Office
- **Cocok untuk**: Ruang audit penemuan kecurangan, meja detektif Tokyo 1968, kantor arsip pengadilan/regulator, ruang interogasi atau kesaksian.
- **Spatial Blocking**:
  - *FG*: sisi bingkai tirai *venetian blinds*, tumpukan map kertas cokelat manila, atau sudut gelas kopi dingin di tepi meja.
  - *MG*: meja kerja kayu/baja tua disorot satu lampu meja arsitek/banker; dokumen dengan cap merah, peta lipat, foto bukti hitam-putih, atau buku besar rekening terbuka lebar di depan karakter.
  - *BG*: lemari arsip baja hijau-abu kusam, papan gabus penuh catatan dan benang tipis, jendela berkabut cahaya kota malam di balik bilah tirai.
- **Practical Lights & Material**: kolam cahaya hangat tunggal lampu meja (`#EBA84A`) di atas kertas krem tua (`#E8DFC8`), garis bayangan tirai venetian di dinding kusam (`#3A434C`), aksen tinta cap merah (`#B83227`).
- **English Place Token**:
  ```text
  dim bureaucratic investigative office at night, slatted venetian blinds casting diagonal cool city light across worn plaster wall, single warm banker desk lamp pooling amber light over manila folders, red-stamped ledgers and scattered evidence papers, muted olive-gray steel filing cabinets and corkboard in shadowed background
  ```

### Archetype 06: Clean Tactile Architectural Cutaway / Isometric Cross-Section & Map Table
- **Cocok untuk**: Menjelaskan mekanisme teknis (bagaimana kolom Hotel New World gagal menopang beban, jalur pipa sumur Banjar Panji-1 Sidoarjo, alur 5 langkah peretasan SWIFT New York Fed-Manila, rute pengejaran mobil uang Tokyo 1968).
- **Spatial Blocking**:
  - *FG*: tepi meja gambar kayu gelap atau batas bingkai kertas arsitektur, penggaris kuningan atau pin penanda tipis di pojok (opsional).
  - *MG*: potongan melintang (*cross-section*) 2D isometrik/ortografis yang bersih dan taktil (lapisan tanah geologi, lantai gedung terbelah rapi dengan karakter stickman mungil di dalam ruangan sebagai pembanding skala, atau peta rute kota bergaya cetak arsip).
  - *BG*: latar kertas arsip hangat bertekstur halus (`#E6DEC8`) atau cetak biru slate gelap (`#16222E`) bergantung babak cerita, dengan garis penunjuk teknis tipis (tanpa teks panjang terbakar di gambar).
- **Practical Lights & Material**: pencahayaan studio editorial merata tapi berdimensi (*soft directional shading*), tekstur kertas kapas/cetak biru halus, kode warna fungsional (merah bata untuk titik gagal/bahaya `#C84332`, amber untuk aliran/rute `#E59A38`, teal untuk sistem normal `#3D7A80`).
- **English Place Token**:
  ```text
  tactile editorial 2D architectural cutaway illustration on textured warm drafting paper or dark slate blueprint backdrop, crisp ink cross-section diagram showing structural layers and tiny white-headed stickmen for scale, clean muted technical color coding in terracotta red, amber and teal, subtle paper grain, purely visual unlettered technical diagram
  ```

---

## 5. 4-Stage Color Palette Progression

Setiap video dokumenter 8-12 menit wajib memindahkan suhu warna dan kepadatan bayangan mengikuti busur cerita agar penonton merasakan eskalasi psikologis tanpa sadar.

| Babak & Durasi Tipikal | Suasana Cerita | Base / Shadow (BG) | Midtone Arsitektur | Practical Key Light | Accent / Alert | Tint Kepala Stickman |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Stage 1: Normalcy** *(0:00-2:00 / Setup & Dunia Normal)* | Tenang, meyakinkan, agak hangat/nostalgia arsip, belum terasa ancaman. | `#232B35` *(Warm Slate)* | `#7D847B` / `#C4B89E` *(Putty Concrete / Warm Paper)* | `#F2D29B` *(Soft Morning / Warm Tungsten)* | `#4A7C82` *(Muted Teal)* | `#F5F2EA` |
| **Stage 2: Unease** *(2:00-5:30 / Anomali, Kesalahan Kecil, Investigasi)* | Dingin, pengap, mulai terasa ada yang janggal; kontras bayangan menajam. | `#151D27` *(Deep Steel Navy)* | `#4B5866` / `#6F7A73` *(Weathered Concrete / Office Olive)* | `#C8E0DC` / `#E5A94C` *(Sickly Fluorescent / Single Desk Lamp)* | `#D48A2F` *(Warning Amber)* | `#EBECE8` *(Bayangan cel `#B8C3CE`)* |
| **Stage 3: Crisis** *(5:30-9:00 / Titik Pecah, Bencana, Konfrontasi)* | Kontras tertinggi, bayangan dalam dramatis, cahaya sorot sempit dan tajam. | `#0C1017` *(Deep Midnight Indigo)* | `#2D3540` / `#4A3F39` *(Wet Asphalt / Mud & Debris)* | `#F29F38` / `#4EE69E` *(Harsh Floodlight / CRT Glow)* | `#D6382C` *(Emergency Crimson)* | `#EFECE6` *(Rim tajam amber/merah)* |
| **Stage 4: Aftermath** *(9:00-11:30 / Reruntuhan, Vonis, Refleksi Dingin)* | Sepi, desaturasi tinggi, cahaya subuh berkabut atau sore pucat yang membekas. | `#1B2129` *(Ashen Slate)* | `#636A72` / `#999EA3` *(Pale Ash / Rain Fog)* | `#DCE3E8` / `#D9B88F` *(Overcast Dawn / Pale Low Sun)* | `#8C4B42` *(Faded Rust)* | `#ECEEEB` *(Rim pucat dingin)* |

**Aturan Transisi Antar-Babak**:
- Jangan melompat dari Stage 1 ke Stage 3 lalu balik mendadak tanpa alasan plot (*flashback* boleh berganti suhu warna secara tegas asalkan konsisten: misal *flashback* 1968/1986 lebih hangat-sepia arsip `#C4B89E`, masa kini/krisis lebih dingin-slate `#151D27`).
- Aksen merah `#D6382C` disimpan ketat untuk **momen krisis atau bukti fatal** (lampu peringatan, angka kerugian, retakan kritis, garis merah di peta). Jangan menghamburkannya di babak Normalcy.

---

## 6. Locked `B4+` Visual Token Sheet (Untuk `@prompt-engineer`)

Seluruh prompt gambar Google Flow (**wajib unduh `2K` / `2K Resolusi ditingkatkan`, `2752×1536`, dilarang `1K`**) HARUS merakit blok token Bahasa Inggris terkunci di bawah ini. Seluruh token untuk prompt utama disusun dengan **positive visual phrasing** agar tidak memicu artefak terbalik pada Nano Banana 2.1.

### A. Core Style Lock (`B4P_CORE_STYLE_LOCK`)
```text
prestige 2D hand-drawn graphic-novel documentary illustration, refined modern ligne-claire ink and gouache finish, tapered organic dark-charcoal ink contours (#121418) heavier in foreground and lighter slate-tinted linework in background, rich textured matte paint fields with subtle weathering and fine 35mm editorial paper grain, cinematic 16:9 composition
```

### B. Character DNA Lock (`B4P_CHARACTER_DNA_LOCK`)
```text
iconic B4+ minimalist stickman character: plain circular warm off-white head (#F2EFE9), tiny crisp dark-ink dot/oval eyes and minimal restrained brow/mouth, unclothed slender black-ink stick limbs with coherent shoulder-elbow-wrist reach and clear pelvis branching into two distinct legs with small feet, compact rounded white cartoon gloves outlined in black with readable thumb and real physical grip on props, subtle 1-step cool cel shadow and directional environmental rim light matching room lamps, dark grounded contact shadows anchored beneath feet, optional lightweight era-authentic occupational accessory (vest, lanyard, beanie, coat, helmet) preserving slender stick-figure proportions
```

### C. 3-Plane Depth & Lighting Lock (`B4P_DEPTH_LIGHTING_LOCK`)
```text
strict 3-plane atmospheric depth: dark low-detail foreground framing silhouette, crisp backlit midground hero and single clear story evidence prop, desaturated atmospheric-haze background; motivated practical light pools casting directional warm or fluorescent light against deep legible shadows, controlled exposure keeping off-white character head unclipped
```

### D. Grounded Acting & Clean-Frame Suffix (`B4P_ACTING_GROUNDING_LOCK` - Rule #10)
```text
restrained documentary micro-acting through natural physical posture, shoulder tension, subtle head tilt, paused hand over object, and believable interaction with real architectural space; grounded real-world staging, pure 2D matte editorial finish, borderless cinematic frame, purely visual unlettered storytelling, blank unlabeled surfaces
```

### E. QA Reject Guardrail (`B4P_REJECT_GUARDRAIL` - Untuk Verifier / Negative Field, JANGAN ditempel mentah ke positive prompt)
Daftar elemen yang wajib ditolak pada tahap review prompt dan seleksi hasil `2K`:
- 3D CGI render, shading plastik Pixar, fotorealisme kamera, atau *glossy digital concept art*.
- Wajah manusia realistis, hidung, telinga, tekstur kulit, atau tubuh/lengan berotot tebal.
- Palet kartun anak pagi yang terlalu jenuh/terang atau latar vektor kosong datar.
- Kepala putih polos menyala (`#FFFFFF` tanpa bayangan cel), sarung tangan melayang terpisah, lengan karet melar, atau sambungan pinggul-kaki patah.
- Efek kartun berlebihan (tetes keringat raksasa, mata melotot, mulut "O" slapstick, es/laser) serta latar klise ruang kosong gelap dengan *split-screen* api/petir.
- Bayangan hitam pekat mati (*crushed black*), *bloom/lens-flare* neon berlebih, atau teks/label/subtitle/watermark yang ikut tercetak di dalam gambar.

### F. Stage Palette Quick Tokens (`B4P_STAGE_PALETTE_TOKENS`)
- **Stage 1 (Normalcy)**: `muted archival daylight palette, warm slate shadows (#232B35), putty concrete midtones (#C4B89E), soft tungsten key (#F2D29B), muted teal accent (#4A7C82)`
- **Stage 2 (Unease)**: `tense investigative palette, deep steel-navy shadows (#151D27), weathered olive-gray interiors (#4B5866), sickly fluorescent (#C8E0DC) and single amber desk pool (#E5A94C)`
- **Stage 3 (Crisis)**: `high-contrast thriller crisis palette, deep midnight-indigo shadows (#0C1017), wet dark asphalt/debris (#2D3540), harsh sodium-amber floodlight (#F29F38) or emerald CRT glow (#4EE69E), surgical emergency crimson accent (#D6382C)`
- **Stage 4 (Aftermath)**: `desaturated bleak aftermath palette, ashen slate shadows (#1B2129), pale rain-fog gray (#999EA3), cold overcast dawn light (#DCE3E8), faded rust accent (#8C4B42)`

### G. Place Archetype Quick Tokens (`B4P_PLACE_ARCHETYPE_TOKENS`)
- **P1 (Asian Night Street)**: `rain-slicked Asian urban street at night, weathered shophouses, tangled utility wires, sodium-vapor orange puddles, muted neon mist, dark foreground pole`
- **P2 (Basement / Shaft)**: `claustrophobic weathered concrete basement and machine shaft, rusted pipes, foreground steel railing, cracked damp walls, single caged amber lamp in deep slate shadows`
- **P3 (Vintage Control / CRT)**: `dim 1990s bank control room and server vault, beige CRT monitors glowing emerald/amber, dot-matrix printer paper stacks, steel server racks with tiny LEDs, CRT rim-light`
- **P4 (Disaster Floodlight Site)**: `rain-lashed night disaster site, halogen floodlight towers cutting pale-amber beams through mist and rain streaks, foreground caution tape, wet mud/debris, silhouetted rig or cranes`
- **P5 (Dim Evidence Office)**: `dim bureaucratic office at night, venetian blinds casting cool diagonal light, single warm banker lamp pooling over manila folders and red-stamped ledgers, olive-gray filing cabinets`
- **P6 (Architectural Cutaway)**: `tactile 2D editorial architectural cutaway on textured drafting paper or dark slate blueprint, crisp ink cross-section with tiny stickmen for scale, terracotta/amber/teal coding, purely visual unlettered technical diagram`

---

## 7. Gerbang Audit Visual `B4+` (6-Point Verifier Checklist)

Setiap prompt maupun gambar final (`2K`) WAJIB lulus 6 gerbang berikut sebelum masuk timeline produksi:
1. **Silhouette & Anatomy Gate**: Kepala bulat *warm off-white*, lengan punya proporsi bahu-siku-pergelangan logis, pinggul bercabang 2 kaki utuh, sarung tangan putih tersambung ke pergelangan dan benar-benar menggenggam properti.
2. **Optical Grounding Gate**: Ada bayangan kontak gelap di bawah kaki dan *rim light* / bayangan cel 1-tingkat di kepala yang sesuai arah lampu ruangan (nol kesan stiker melayang).
3. **3-Plane Depth Gate**: Terlihat jelas elemen *foreground* gelap pembingkai, hero + properti bukti di *midground*, dan latar jauh yang lebih redup/berkabut.
4. **Motivated Light & Contrast Gate**: Ada sumber cahaya praktis yang jelas, *deep darks* terbaca (bukan datar abu-abu, bukan hitam pekat mati), dan kepala karakter tidak *overexposed*.
5. **Regional Authenticity & Rule #10 Gate**: Tempat terasa nyata sesuai negara/era kasus; akting tubuh natural; nol tetes keringat kartun, nol ruang *void* api/petir, nol teks/subtitle terbakar.
6. **2D Prestige Craft Gate**: Terlihat jelas tinta organik dan tekstur gouache/grain tipis; 0% bocor ke 3D Pixar plastik atau fotorealisme AI.
