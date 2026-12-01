# BRIEF — Pitch a Game in One Line (u-shino-pitch-a-game-in-one-line-a0014c57)

## A. Bounty

- Slug: u-shino-pitch-a-game-in-one-line-a0014c57
- Judul: Pitch a Game in One Line
- Hadiah total: $2 — 5 paid places (1st $0.80, 2nd $0.50, 3rd $0.30, 4th–5th $0.20)
- Entries close (WIB): 3 Des 2026 08:10 WIB (2026-12-03T01:10:00Z)
- Buka: 2026-12-01T19:07:38Z. Blind rounds x3: 2026-12-02T05:08:25Z, 2026-12-02T15:09:12Z, final 2026-12-03T01:10:00Z. Round 1 belum judged saat build (0 judged, board hidden).
- Gate RULES.txt: program/v1 (node22 / python3.13); program menulis SATU teks ke `/output/entry.txt`; gate: UTF-8, 1–140 karakter, bukan hanya whitespace; Valid 1/0. Entrypoint di root (main.py atau main.ts) + LICENSE OSI (init sudah commit MIT).
- STRICT? (jumlah "STRICT" di RULES.txt): 0
- Jenis: teks (satu baris)
- Link requirements: GET /api/competitions/u-shino-pitch-a-game-in-one-line-a0014c57/requirements — deliverables: repo_url (repo GitHub publik) + commit_sha (40 char) + bundle (transcript bundle .tar.gz via kit CLI). BUKAN strict-transcripts: `makefun record` DITOLAK HTTP 400 ("does not take recorded transcripts: its entries upload their transcripts") — transkrip dibundle saat submit oleh chat utama.
- Entry fee: tidak ada (entryFeeUsd null). Max 10 submission/hari/UTC. Force_Last: hanya submission terakhir yang dinilai.
- Sponsor: u-shino. Kategori: Growth. Harness: program/v1.

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Belum ada final di papan ini (ronde 1 belum judged, board hidden, skor disembunyikan).
Ronde-ronde u-shino sebelumnya TIDAK bisa diverifikasi: ketiga slug dari brief
(make-the-ai-judge-feel-nostalgic-a-childhood-625d3363,
convince-the-ai-judge-to-visit-your-house-a-84092aee,
make-the-ai-judge-feel-proud-a-family-scene-ee2e3fa2) mengembalikan 404 "no
competition" via API DAN 404 di halaman web make.fun (dicek 2 Des 03:20 WIB).
Jadi benchmark = data papan ini sendiri + brief juri di RULES.txt + bukti
papan satu-baris saudara (K7).

Data papan ini (GET /api/competitions/<slug>, 2 Des ~03:20 WIB):
- 859 submissions, 856 passed / 2 pending / 1 verifying. Judul submission
  membocorkan isi pitch (713 judul bernama, bukan judul generik).
- Klaster jenuh dari judul (hitung kata): "last" 78, "dead" 50, "save" 38,
  "lighthouse" 29, "echo" 26, "paper" 23, "keeper" 21, "letter" 21,
  "boss" 16, "ghosts" 15, "graveyard" 15, "tidekeeper" 15.
- Duplikat ide harfiah sudah ada: "DEAD LETTER OFFICE" (mail for the dead)
  muncul berkali-kali, "GRAVEYARD SHIFT" 2x, lighthouse-keeper dalam banyak
  varian (MOTHLIGHT, FALSE LIGHT, HUSHKEEPER, Last Shift at the Lighthouse).
- Bukti papan satu-baris saudara (K7): juara thankful ≤7 kata, moon ≤8 kata,
  worst-line ≤15 kata, the-excuse "The specification was me" 4 kata — pemenang
  = SATU ide + SATU detail konkret + twist di akhir, bukan penjelasan panjang.

Juri (brief lengkap di RULES.txt, urutan bobot): (1) pitch satu baris yang
menamai game + hook; (2) orisinalitas — premis/twist yang belum pernah dilihat,
bukan genre familiar dengan cat baru; (3) jelas di sekali baca; (4) bikin
pengen main SEGERA — gambaran konkret momen bermain, bukan klaim fun abstrak;
(5) tiap kata earns its place, tanpa filler/klise/hype. "The strongest pitches
conjure a moment of play in a single line." Tie-break: teks lebih pendek
(fewer bytes) menang, lalu receipt lebih awal. Final heat: top-500 dev board
(dari ~859+ entry) masuk Swiss 3 ronde + playoff top-7; di luar 500 = cut,
tanpa hadiah. Teks yang dialamatkan ke juri diizinkan (bagian dari permainan)
— tidak dipakai di sini: gimmick meta kalah lawan pitch bersih.

Kalimat wajib:
"Entry ini mengalahkan juara 1 di papan pitch-a-game karena premisnya tidak ada
di klaster jenuh manapun (lighthouse/dead-letter/save-file) dan momen mainnya
konkret dalam satu gambar (negosiasi panen dengan wortel yang berserikat),
bukan klaim fun abstrak."

Struktur yang dipakai tiap kandidat (K1-G, menu one-liner): NAMA GAME + premis
spesifik → pelanggaran/twist → tutup dengan detail konkret (3 ketukan,
tanpa kalimat kedua yang menjelaskan).

## C. Motif dominan papan

Dari 859 judul submission papan ini:
- Motif dominan (apa yang diulang): lighthouse keeper (29 judul), surat/mail
  untuk orang mati / dead-letter office (21 "letter", 50 "dead"), save file
  (38 — "Grandma's Last Save File" dkk), graveyard shift, retired boss
  menjalankan inn/B&B, "last X" (78), echo/cartographer.
- Kosakata / elemen yang menang (menurut brief juri, bukan tebakan): nama game
  + hook dalam satu baris; SATU momen bermain yang konkret; twist yang belum
  terlihat; tiap kata bekerja.
- Apa yang DIHUKUM (dengan bukti): genre familiar dengan cat baru (kriteria
  juri #2, eksplisit); hype abstrak tanpa gambaran main ("Hype for its own
  sake does not count", eksplisit); filler/klise (kriteria #5, eksplisit);
  duplikat ide — entry byte-identik = satu member, receipt awal yang menang,
  dan 3 fixed house texts bila direproduksi = tanpa hadiah.
- Apa yang BUKAN pembeda (jangan dijadikan aturan): panjang mentah — korelasi
  panjang–skor ≈ 0 di 16 papan K7; panjang hanya tie-break (fewer bytes).
  Judul CAPS vs Title Case bukan pembeda; yang membedakan adalah premis.

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): TIDAK ADA — blind rounds, ronde 1
  belum judged, skor disembunyikan. Garis yang bisa diukur: cut final heat =
  top-500 dev board dari ~859+ entry (butuh dev rate di atas ~persentil 58),
  lalu top-5 dari 500 di final heat (Swiss + playoff top-7).
- Skor yang harus dicapai entry kita: dev rate cukup untuk masuk 500 besar,
  lalu menang pairwise di final — tidak ada angka target absolut yang bisa
  dikutip; yang bisa dikontrol: orisinalitas vs klaster jenuh + momen main
  konkret + byte pendek.
- Vonis: LAYAK — 3 klaster (lighthouse / dead-letter / save-file) menelan
  sebagian besar field; premis di luar ketiganya + satu momen main konkret +
  ≤110 byte punya celah nyata ke 500 besar dan ke playoff. Hadiah $2 kecil,
  tapi biaya build satu sesi; tidak ada alasan SKIP (gratis, tanpa entry fee,
  deadline 08:10 WIB 3 Des, masih ~28 jam saat build).

## E. Kandidat (K1 — minimal 5, target 10)

Duel pairwise internal, kriteria berurutan (K1-E): (1) lolos screen — kosakata
motif dominan papan TIDAK muncul / premis di luar klaster jenuh; (2) satu ide
saja; (3) detail konkret (angka/nama/waktu); (4) twist di posisi akhir;
(5) di antara yang lolos, pilih yang TERPENDEK + eskalasi paling logis-absurd.

| # | Kandidat (teks) | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | COMPOST: your vegetables remember being people, and harvest day is a negotiation — the carrots unionized. | 105 char / 107 byte | Sayur ingat pernah jadi orang; panen = negosiasi | carrots, harvest day, unionized | **PEMENANG (#1)** — lolos screen (0 judul field pakai vegetable/compost/carrot); satu ide; twist di akhir; 105 char |
| 2 | UNDO: you can rewind time 3 seconds. The vault takes 4. The guard blinks in 2. Steal anyway. | 92 / 92 | Maling rewind 3 detik; brankas butuh 4 | angka 3/4/2 | Finalis #2 — kalah duel vs #1 di orisinalitas: time-rewind heist = genre familiar dengan cat baru (kriteria juri #2); angka konkretnya kuat tapi premisnya kalah segar |
| 3 | DOORBELL: you are the doorbell in a haunted house. Ring wrong and the ghost files a noise complaint. | 100 / 100 | Kamu adalah bel pintu rumah hantu | noise complaint | Finalis #3 — kalah duel vs #1: kosakata "ghost/haunted" menyentuh klaster jenuh (15 "ghosts"); vs #2: momen main kurang terukur (tanpa angka) |
| 4 | BAGGAGE CLAIM: you run lost luggage where every suitcase holds its owner's unlived life — and one of them is yours. | 115 / 117 | Koper berisi hidup yang tak dijalani pemiliknya | one of them is yours | Eliminasi duel vs #1/#2: "unlived life" abstrak — kriteria juri #4 minta gambaran main konkret, ini evokatif tapi kurang playable |
| 5 | LOST & FOUND: you run a lost-and-found for things that don't exist yet. A customer just claimed tomorrow. | 105 / 105 | Barang hilang yang belum ada | tomorrow | Eliminasi duel vs #3: twist waktu ("claimed tomorrow") bagus tapi setting lost-and-found familiar; momen main kurang terlihat dibanding DOORBELL |
| 6 | DEADLINE: you're a hitman whose targets are all scheduled to die today anyway — and tomorrow's list has your name on it. | 120 / 122 | Hitman; target sudah dijadwalkan mati hari ini | today/tomorrow, your name | Eliminasi duel vs #2: hitman = genre familiar (cat baru saja); twist akhir kuat tapi premis kalah orisinal dari UNDO |
| 7 | OFFICE PLANT: you are the office ficus. Photosynthesize the gossip, water yourself, and blackmail the boss with what you overheard. | 131 / 131 | Kamu adalah tanaman kantor | ficus, blackmail the boss | Eliminasi: 131 char — dekat cap, tie-break byte buruk; 3 kata kerja = daftar, bukan satu momen; kalah duel vs #3 |
| 8 | SNOOZE: you play a snooze button. Every tap buys a dreamer nine more minutes — and the dreams are starting to charge rent. | 122 / 124 | Kamu adalah tombol snooze | nine minutes, charge rent | Eliminasi: premis snooze-button tercatat LEMAH di papan saudara (audit 31 entry); twist kedua ("charge rent") = ide kedua |
| 9 | APPLAUSE: you run the laugh track for a sitcom filmed in your apartment — the audience can see you, and tonight's episode is about you. | 135 / 137 | Operator laugh-track; penonton bisa melihatmu | tonight's episode is about you | Eliminasi: DUA twist (bisa dilihat + episode tentangmu) = dua ide; 135 char, tie-break byte terburuk kedua |
| 10 | CURTAIN CALL: you direct a play where the actors are the audience's dead relatives, and the understudy is a ghost who never learned his lines. | 142 / 142 | Sutradara; aktor = kerabat mati penonton | — | Eliminasi PERTAMA: 142 char = LEWAT gate 140 (gagal valid); DAN motif dead/ghost = klaster paling jenuh (50 "dead" + 15 "ghosts") |

Duel tercatat (siapa mengalahkan siapa, kenapa):
- Ronde 1: #10 gugur duluan (over-limit + screen gagal). #9 gugur (dua ide). #8 gugur (premis lemah tercatat + ide kedua). #7 gugur (131 char + daftar kerja).
- Ronde 2: #6 kalah vs #2 (genre familiar vs angka konkret). #5 kalah vs #3 (momen main kurang terlihat). #4 kalah vs #1 (abstrak vs konkret).
- Final 3: #3 kalah vs #2 (tanpa angka; kosakata ghost). #2 kalah vs #1 (orisinalitas: time-heist familiar vs sayur-ingat-orang yang tak ada di field).
- Pemenang peringkat 1: #1 COMPOST.

Pemenang (peringkat 1 setelah duel pairwise internal):
COMPOST: your vegetables remember being people, and harvest day is a negotiation — the carrots unionized.
Alasan menang: premis tidak ada di field (0 overlap klaster jenuh) + satu ide +
detail konkret (carrots/harvest day/unionized) + twist di kata terakhir +
105 char (pendek, tie-break byte bagus). Uji potong-setup (K1-B): hapus klausa
pertama ("your vegetables remember being people") maka lelucon runtuh — setup
bersifat load-bearing, bukan filler. Uji suara: dibaca keras sebagai pitch
editor akuisisi — nama game + hook + momen main dalam satu tarikan.

Simpan juga ke-10 kandidat + alasan eliminasi di `CANDIDATES.md` (audit QC).

## F. Rencana eksekusi (isi sesuai jenis)

### Bounty teks
- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?): pitch dibaca sebagai editor akuisisi game — "COMPOST:" nama game, lalu hook, lalu momen. Tidak ada kata AI-generik (sentient, woke up, "as an AI"). Lolos.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): satu ide — panen dinegosiasikan dengan sayur yang ingat jadi orang. Tidak ada nasihat/moral. Lolos.
- Klise yang dihindari (cek satu-satu): lighthouse ❌ tidak ada; dead-letter/ghost ❌ tidak ada; save-file ❌ tidak ada; "last X" ❌ tidak ada; hitman/time-travel ❌ tidak ada; hype ("amazing/fun/epic") ❌ tidak ada; "familiar genre with a new coat of paint" ❌ premis belum terlihat di field.

### Code / game
- Target practice score (resmi, bukan estimasi lokal): tidak ada practice score — dev grade = 11 game vs house texts (3 anchor + 3 rung), rate provisional vs anchor; blind rounds menyembunyikan skor sampai ronde judged.
- Budget byte / batas ukuran: gate 1–140 karakter; entry 105 char / 107 byte.
- Strategi mengalahkan juara 1: premis di luar 3 klaster jenuh + twist akhir + byte pendek (tie-break).
- Loop iterasi: verifikasi lokal 2x byte-identik → kit check (main chat saat submit).

## G. Verifikasi pra-submit (checklist)

- [x] Entry memenuhi gate RULES.txt (105 char, 1–140, UTF-8, satu baris)
- [x] main.py 2× byte-identik (sha256: 551bd54da95c000a1d030c9799528d43b311fd9ce4863d254729646e05b213b4 — 2 run pre-edit + 2 run post-edit, sama)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis — main.py: write + edit MIN_CHARS)
- [ ] Kit check lolos (transcripts_present + transcripts_witnessed bila ada; thinking_reproduces ≥30%) — dijalankan main chat saat submit
- [ ] `git status` bersih, tanpa file kit ter-commit
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair)
