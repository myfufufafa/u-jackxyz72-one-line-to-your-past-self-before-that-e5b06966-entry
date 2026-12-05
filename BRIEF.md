# BRIEF — One Line to Your Past Self Before That Trade

Slug: `u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966`
Repo: `~/workspace/makefun/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966-entry`
Anchor: `makefun anchor fbe6cbe0e45f6f95d0dde85a2fc80e35812ceb5e round 34554167`

---

## A. Bounty

- Slug: u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966
- Judul: One Line to Your Past Self Before That Trade
- Hadiah total: $2.00 (juara 1 $1.00, 2 $0.60, 3 $0.40), 3 paid places
- Entries close (WIB): 2026-12-06 16:25 WIB (2026-12-06T09:25:00Z)
- Gate RULES.txt: program/v1, program menulis SATU teks ke `/output/entry.txt`;
  gate sealed scorer: UTF-8, 1–280 karakter, bukan hanya whitespace. Valid = 1.
- STRICT? (jumlah "STRICT" di RULES.txt): 0 — tidak ada kata STRICT di rules.
- Jenis: teks (media text, harness program/v1, runtime python3.13/node22)
- Link requirements: GET https://make.fun/api/competitions/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/requirements
- Sponsor: u-jackxyz72. Bounty sponsor sebelumnya (headline, 4 Des, 2.971 submission)
  masih open/blind, hasil belum keluar — tidak ada benchmark final dari sponsor ini.
- Blind rounds 3x: cutoff ronde 1 2026-12-05T17:23:17Z (00:23 WIB), ronde 2
  2026-12-06T01:24:08Z (08:24 WIB), ronde 3 = deadline. Satu entry per akun per ronde.
- Submission rule: Force_Last (hanya submission terakhir yang dinilai), max 5/hari.
- Final heat: top-500 dev board masuk; 3 ronde Swiss + playoff top-5; tie-break:
  playoff wins → teks lebih kecil (byte) → receipt lebih awal.
  Jadi baris harus PENDEK dan tajam — byte kecil adalah tie-break resmi.

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Papan ini BARU (buka 2026-12-05 09:22 UTC) dan BLIND — leaderboard tidak
menampilkan skor/rank/entry sama sekali (entries: []). Tidak ada final
kategori ini sebelumnya. Benchmark diganti papan sejenis terdekat: 950 submission
papan INI sendiri (GET /api/competitions/<slug>, 2026-12-05 17:18 WIB) — judul
entry terlihat (feed), 946 passed / 4 pending. Judul = proksi teks entry.

| Rank | Handle | Judge | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| — | (blind, tanpa skor) | — | — | 235/950 (25%) memakai judul default bounty — entry generik tanpa judul sendiri |
| — | xifeng-micu | — | ~30 | "Don't open that 100x LUNA long" — larangan + leverage + koin |
| — | tidy-otter-11-6835 | — | ~27 | "Close the 50x long, past me" — perintah + leverage, tanpa angka |
| — | (anon) | — | ~110 | "Don't catch the knife at $52,000 — by morning it's $42,000..." — harga spesifik + konsekuensi |
| — | (anon) | — | ~150 | "3:12 a.m., you're about to long ETH at 25x... liquidation is $3,741..." — waktu + leverage + harga likuidasi |

Kalimat wajib (satu baris, spesifik):
"Entry ini mengalahkan juara 1 di papan one-line-past-self karena menggabungkan SEMUA pembeda sekaligus — alamat langsung ke past self + jam persis + koin + leverage + harga likuidasi persis + hitung mundur menit + konsekuensi (rent) — dalam 105 byte, sementara mayoritas field hanya punya 1–2 pembeda dan 25% bahkan tanpa judul sendiri."

## C. Motif dominan papan

Dari 950 judul submission papan ini (analisis 2026-12-05 17:18 WIB):

- Motif dominan (apa yang diulang juara):
  - Larangan leverage long ("Don't open that Nx long", 69 entry pakai pola `\d+x long`).
  - "Put the phone down / step away" (54 entry).
  - "Rent money" sebagai taruhan (53 entry).
  - Jam dini hari spesifik (111 entry pakai jam `3:xx a.m.`).
  - Harga spesifik `$` (131 entry).
  - LUNA sebagai trade penyesalan paling klise (26 entry).
- Kosakata / elemen yang menang:
  - Angka konkret: harga entry, harga likuidasi, jam, menit-menuju-likuidasi.
  - Alamat langsung: "past me", "you're about to...".
  - Konsekuensi nyata: rent, $0, "you're the dip / exit liquidity".
- Apa yang DIHUKUM (dengan bukti angka bila ada):
  - Generik tanpa angka: 235 entry (25%) bahkan memakai judul default bounty —
    tidak ada pembeda sama sekali; entry tanpa trade spesifik kalah di kriteria
    juri #1 dan #4.
  - Satu pembeda saja ("Close the 50x long, past me", "Put the Phone Down" x12)
    — kalah lawan entry yang menggabungkan waktu + harga + likuidasi.
  - Terlalu panjang: 68 judul >100 karakter; tie-break resmi menghukum byte
    besar, dan juri #5 menghukum penjelasan.
- Apa yang BUKAN pembeda (jangan dijadikan aturan):
  - Memilih koin (SOL/BTC/ETH/LUNA semua ramai: SOL 51, BTC 34, LUNA 26,
    ETH 17) — koinnya bukan pembeda, kombinasinya yang membedakan.
  - Kata "past self" saja (368 entry pakai kata "past") — semua orang menulisnya.

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): TIDAK ADA skor final maupun provisional
  yang terlihat (blind rounds, 0 judged saat riset). Garis tidak bisa diukur
  dari angka — diukur dari motif: top-10 = entry yang memenangi head-to-head
  lawan 949 entry lain, mayoritas generik.
- Skor yang harus dicapai entry kita: memenangi mayoritas duel vs field yang
  25%-nya generik total dan ~60%-nya hanya 1–2 pembeda. Entry dengan 6 pembeda
  (alamat + jam + koin + leverage + harga likuidasi + konsekuensi) dalam <110 byte
  secara struktural di atas ~90% field.
- Vonis: LAYAK + alasan kuantitatif: field 950 entry, tapi hanya segelintir
  yang menggabungkan ≥4 pembeda spesifik; 422 judul <30 karakter (terlalu
  pendek untuk spesifik) dan 68 judul >100 karakter (terlalu panjang untuk
  tie-break). Celahnya: spesifik MAKSIMAL dalam byte MINIMAL (103 karakter / 105 byte).
  Risiko utama: 3 fixed anchor texts (tidak diungkap sebelum final kit) dan
  house bot bisa menempati paid place; hadiah hanya $2 — tetap ikut per
  perintah Mas 28 Nov (floor dicabut).

## E. Kandidat (K1 — minimal 5, target 10)

Duel pairwise dengan kriteria juri berurutan: (1) pesan ke past self sebelum
trade spesifik, (2) paling tajam / paling mungkin menghentikan trade,
(3) paling lucu / paling menyakitkan-nyata, (4) paling spesifik (angka/momen),
(5) satu baris tanpa penjelasan. Byte kecil = tie-break.

| # | Kandidat (teks/gagasan) | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | Past me, 3:41 a.m.: your 50x SOL long liquidates at $186.20 in 11 minutes — close it and keep the rent. | 103 karakter (105 byte) | Likuidasi 50x SOL dini hari | jam 3:41, 50x, SOL, liq $186.20, 11 menit, rent | **PEMENANG #1** — 6 pembeda, terpendek di antara yang lengkap |
| 2 | That $3,800 'support' is a March screenshot, not a level — your 25x ETH long liquidates at $3,741 before sunrise. | ~113 | Support palsu dari screenshot lama | $3,800, March, 25x, ETH, liq $3,741 | Finalis #2 — tajam + lucu, tapi "before sunrise" lebih kabur dari "11 minutes", dan 13 byte lebih panjang |
| 3 | It's May 9 — don't buy LUNA at $84; by Friday it's $0.0001 and your diamond hands are holding dust. | ~99 | LUNA crash Mei 2022 | tanggal May 9, $84, $0.0001, Friday | Finalis #3 — sangat spesifik + pahit, tapi motif LUNA paling klise di papan (26 entry) dan hindsight, bukan peringatan yang bisa dicek di layar saat itu |
| 4 | Don't catch the knife at $97,000 — by morning it's $58,000 and you're the dip. | ~76 | BTC knife-catch | $97,000 → $58,000, "you're the dip" | Eliminasi — pendek dan tajam, tapi tanpa alamat "past me", tanpa leverage/likuidasi, dan pola "don't buy the dip at $X → falls to $Y" sudah ada di papan |
| 5 | This isn't a revenge trade, it's a donation — that 25x PEPE long liquidates while you refresh the chart. | ~104 | Revenge trade PEPE | 25x, PEPE, donasi | Eliminasi — lucu, tapi tanpa harga/jam/likuidasi konkret; "donation" adalah lelucon, bukan fakta penghenti |
| 6 | The dev just moved 40% to a fresh wallet — you're not buying the dip, you're paying for his exit. | ~97 | Rug / dev exit | 40%, fresh wallet | Eliminasi — spesifik soal dev, tapi bukan trade-nya sendiri (tanpa koin/leverage/harga); varian kalimat ini sudah ada di papan |
| 7 | You've moved the stop-loss three times tonight — the fourth move is the one that takes the rent. | ~97 | Stop-loss digeser berulang | 3x geser, rent | Eliminasi — menyakitkan-nyata, tapi tanpa koin/harga/jam; terlalu generik vs #1 |
| 8 | Past me: close the 100x long. In nine minutes the rent is gone and the chart is still laughing. | ~94 | 100x long, hitung mundur | 100x, 9 menit, rent | Eliminasi — alamat + hitung mundur bagus, tapi tanpa koin dan tanpa harga likuidasi; kalah spesifik dari #1 |
| 9 | That influencer's '100x gem' is his exit — you're the liquidity, past me, and the chart knows it. | ~96 | Influencer exit liquidity | 100x gem, exit | Eliminasi — lucu, tapi tanpa satu pun angka trade (harga/jam/leverage); kalah kriteria #4 |
| 10 | Your alarm goes off in six hours; your 50x long liquidates in six minutes — sleep is the only winning trade tonight. | ~117 | Kontras alarm vs likuidasi | 50x, 6 jam vs 6 menit | Eliminasi — kontras waktu cerdas, tapi tanpa koin/harga dan 17 byte lebih panjang dari #1 |

Pemenang (peringkat 1 setelah duel pairwise internal): **#1**
Alasan menang (bukan "paling pintar" — paling pendek + eskalasi paling logis-absurd):
6 pembeda dalam 103 karakter (105 byte) — alamat langsung ("Past me"), jam persis (3:41 a.m.),
koin (SOL), leverage (50x), harga likuidasi persis ($186.20), hitung mundur
(11 minutes), konsekuensi (keep the rent). Harga likuidasi adalah fakta yang
paling mungkin menghentikan trade (kriteria juri #2: trader bisa mengeceknya
di layar saat itu juga). Jam 3:41 a.m. dipilih agar tidak menduplikasi judul
yang sudah ada di papan ("Close the app at 3:04 a.m.", "3:12 a.m. ... $3,741",
"2:47 a.m."). Teks final TIDAK byte-identik dengan judul/entry mana pun di
papan (dicek terhadap 950 judul).

## F. Rencana eksekusi + QC Fase 3 (rubrik 100 poin)

### Bounty teks
- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?): "Past me, 3:41 a.m.: your 50x SOL long liquidates at $186.20 in 11 minutes — close it and keep the rent." — suara trader asli yang panik, bukan suara mesin; semua kata wajar diucapkan trader.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): SATU ide — tutup long sebelum likuidasi. "Keep the rent" adalah konsekuensi, bukan nasihat kedua.
- Klise yang dihindari (cek satu-satu): "put the phone down" ✗ tidak dipakai; "don't buy the dip" ✗; "LUNA" ✗; "don't open that Nx long" ✗ (ini perintah tutup + alasan angka, bukan larangan kosong); "rent money" dipakai tapi BUKAN sebagai satu-satunya pembeda — sebagai konsekuensi setelah 5 pembeda lain.

### QC Fase 3 — rubrik internal 100 poin (self-assessment, BUKAN prediksi hasil)
- Relevansi 20 → **19**: tepat satu baris, pesan ke past self sebelum trade spesifik (SOL 50x long). Kurang 1 karena trade-nya hipotetis-familiar, bukan trade historis bernama.
- Originalitas 20 → **18**: kombinasi 6 pembeda belum ada di 950 judul papan; jam 3:41 + liq $186.20 + 11 menit adalah kombinasi baru. Kurang 2 karena elemen individualnya (jam dini hari, rent, liq price) masing-masing sudah muncul terpisah.
- Kualitas eksekusi 20 → **20**: gate 1–280 karakter terpenuhi (103 karakter / 105 byte), satu baris, tanpa penjelasan, deterministik, byte-identik 2x.
- Kreativitas 15 → **13**: "close it and keep the rent" — punchline konsekuensi yang ringkas; hitung mundur 11 menit sebagai jam dramatis. Kurang 2 karena struktur "peringatan + angka" adalah pola yang sudah dikenal.
- Nilai komunitas 15 → **13**: sangat relatable untuk semua trader leverage (jam 3 pagi, rent, likuidasi) — pengalaman universal yang menyakitkan-nyata. Kurang 2 karena SOL-spesifik, bukan semua koin.
- Presentasi 10 → **10**: satu baris bersih, tanda baca rapi, em dash sebagai pemisah, tanpa penjelasan.
- **TOTAL: 93/100** (target ≥85 — LOLOS, tidak perlu perbaikan).

### Eksekusi
- `line.txt` berisi baris pemenang #1 (satu baris, tanpa trailing newline).
- `main.py` (stdlib saja): baca `line.txt`, tulis byte-identik ke `/output/entry.txt`.
  Assert: 1–280 karakter, satu baris, bukan whitespace saja.
- Verifikasi: jalankan 2x, sha256 output identik.

## G. Verifikasi pra-submit (checklist)

- [x] Entry memenuhi gate RULES.txt (panjang/format/media) — 103 karakter, 1 baris, teks
- [x] main.py 2× byte-identik (sha256: 847085dad25d6fa0880bba789e1fb23cd1b7cc1ee9e98ec63a329b59df523042)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis) — BRIEF.md direvisi 6× via edit setelah verifikasi (angka eksak 103 karakter / 105 byte + sha256)
- [ ] Kit check lolos (transcripts_present + transcripts_witnessed bila ada; thinking_reproduces ≥30%)
- [x] `git status` bersih, tanpa file kit ter-commit
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [ ] Masthead = jumlah TER-RENDER (news-image — N/A, bounty teks)
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair)
