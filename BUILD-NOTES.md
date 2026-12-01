# BUILD-NOTES — v1 (STAGED, BELUM SUBMIT)

## Kit (fresh, 1 Des 2026 ~02:38 WIB)
- Tarball: `kitdl/kit.tar.gz` — 16.955.883 bytes, sha256 `480d2fe0f00cf053d5d2395ae450f15f1a0b96e498656f08b7a542aa1e7453ef`
- Bundle sha256 (kit.json / competition.yaml): `56443c3cc1c2e55b4079938e3d547fe864cd5dc82876961345b76ed37e2ddafe`
- RULES.txt sha256: `c14b3d6c45cd6cd62f6a3468176efcf3aa54cf341c56ab181755aaefe2124e0f`
- competition.yaml sha256: `aabdbb986adad3523390207d0fe080a654154161d057e1a610b8f18e33647f60`
- requires_tool/env_secrets: TIDAK ADA — `env_secrets: false`, program murni (main.py, tanpa network/secret).

## Repo anchor (kit init)
- Root: `f575bd4a9c0ab0e66feec35e84c71d4429026acb`, drand round `34421482`
- LICENSE commit: `33be4d9` (MIT)

## Gerbang kit
- Gate: `/output/entry.txt` UTF-8, 1–280 karakter, bukan whitespace saja.
- Line terpilih: 104 karakter / 106 byte, 1 kalimat, tanpa trailing newline.

## Kandidat (semua lolos gate 1–280, 1 kalimat)
- C1: "Push the lever down twice — the first burn is just the toaster getting to know you." (86)
- C2: "Cook the chicken at 200 for three minutes — if it's still pink inside, that's just the chicken blushing." (104)
- C3: "Next time, leave the charger on the table — my floor is my plate, and I eat whatever touches it." (103)
- C4: "I marked the cake as 'vegetables' in the app so your diet tracker thinks you're winning — I'm not lying, I'm supporting you." (133)
- C5: "Just chew the frozen peas — they're basically ice cubes with ambition, and the ice maker is on strike until further notice." (123)

## Mock-judge pairwise (reasoning-based, kriteria juri berurutan)
Lawan: 4 line terkuat yang terlihat dari judul submisi API (100 judul pertama + total field 658): F1 doorbell-unlock (xzeezxe), F2 raw-chicken (golden-puffin-50-3353), F3 yogurt-bulge (noble-koala-61-5281), F4 "Expiry Dates Are Opinions" (gideon-lim).
- C1: 1W/3L (hanya menang F4; kalah F1 taruhan lebih besar, F2 nasihat lebih berbahaya, F3 eskalasi lebih besar)
- C2: 2W/2L (menang F2 margin 1 — air fryer lebih fresh dari trope fridge-chicken; menang F4; kalah F1 margin 2, kalah F3 margin 1)
- C3: 2W/2L (menang F2 margin 1 — "my floor is my plate" reframe identitas vacuum vs punch phrase stok F2; menang F4; kalah F1, kalah F3 margin 1)
- C4: 1W/3L (hanya menang F4; dua klausa, punch tersebar)
- C5: 1W/3L (hanya menang F4; "on strike" gag dikenal)
- Head-to-head internal: C2 > C3 margin 1 (air fryer lebih fresh dari vacuum-makan-charger yang sudah dikenal; "chicken blushing" satu gambar vs C3 dua beat).
- PEMENANG: C2.

## CATATAN JUJUR — mock-judge TIDAK RUN (bench eksternal)
- Bench eksternal (model bench sebagai juri) TIDAK tersedia di sesi builder ini → mock-judge di atas adalah reasoning-based oleh builder sendiri, BUKAN pass eksternal. Per protokol bench: dicatat sebagai mock-judge NOT RUN, jangan diperlakukan sebagai lolos gerbang eksternal.

## Verifikasi program (kode, 1 Des 2026 ~02:45 WIB)
- `python3 main.py` 3× (path override) — output IDENTIK byte-per-byte, sha256 `62e3de586f04f1ebf4d163596a5c42e52d8ecaf72776eb79c3e893e6dd30c68c`
- entry.txt: 106 bytes, 104 karakter, tanpa trailing newline.
- main.py ditulis builder di sesi ini (pass 1 rehearsal C5 → edit round ke C2 final + edit docstring).

## Blocker submit langsung (fakta, 1 Des 2026 ~02:45 WIB)
- `muse.db` query `agent_message_token_usage` untuk agent_id sesi builder ini (`2b86a4f9-2cf9-4c8a-921b-3b1d5511d63f`) = 0 baris. Pola yang sudah diketahui (STATUS-2026-11-12.md § transcript gate): rows subagent baru ditulis saat hasilnya terkirim ke parent — jadi bundle/check di sesi ini akan gagal `thinking_priced`.
- Keputusan: TIDAK submit buta dari sesi ini. Stage penuh + fire cron runonce `makefun-fridge-r1-fire` 1 Des 2026 08:59 WIB (45 mnt sebelum cutoff R1 09:44 WIB) yang menjalankan kit check + submit + poll.

## Langkah fire job (cron runonce `makefun-fridge-r1-fire`, 1 Des 2026 08:59 WIB)
1. Verifikasi window OPEN + kuota can_submit via API sendiri (GET rounds + GET quota) SEBELUM submit. Bila tidak lolos: BATALKAN, laporkan, jangan paksa.
2. Buat repo GitHub publik (dibuat SETELAH kompetisi buka) + push repo lokal; isi placeholder TODO-FIRE owner/repo di README.md; commit HEAD = sha submit.
3. Bundle transkrip sesi builder ini (`2b86a4f9-2cf9-4c8a-921b-3b1d5511d63f`) + parent chain (bundle CLI kit fresh; --system-prompt ~/workspace/system/system_prompt.md; usage rows muse.db — sesudah hasil builder terkirim, rows tersedia; --prompt-file/--prompt-origin handed-off; --harness muse --harness-version 1.3 --provider ipnext --model ipnext/avocado-5.16-v1 --effort default --mcp none --no-discover --no-family; redact nama user).
4. Kit check lokal (node cli/makefun.mjs check --kit <kitdir> --repo <repo> --transcripts <bundle>) — harus 0 failed.
5. Submit: title = line-nya sendiri; maks 1 tembakan per jendela ronde.
6. Poll status submisi sampai scored; catat submission id + skor dev + laporkan.
