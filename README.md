# Bug Bounty Pipeline — khusus agent Muse

Paket skill workflow/pipeline bug bounty untuk agent **Muse** (Meta). Berisi 17 skill custom siap pasang di `~/workspace/custom-skills/` agent Muse, plus dokumen doktrin dan annex Lensa 24 sebagai referensi.

Sumber skill audit: repo `zimamltf/Workflow-Backup-cilucilok` (16 skill). Skill `bug_bounty_pipeline` adalah workflow orkestrasi 3 subagent untuk Muse.

## Formasi pipeline (3 subagent berurutan)

1. **Subagent 1 — Researcher program bounty**: sensus program open bounty self-hosted yang benar-benar membayar, verifikasi kanal laporan/scope/reward, nilai peluang pakai angka, pilih 1 lane, klaim atomik, tulis brief.
2. **Subagent 2 — Hunter/executor**: DEEPSCAN + LENSA FULL 1–24 cross-check + TEKNIK FULL three-state accounting, BOMBARDIR executed fence, akun uji sendiri, PoC reproducible + fix konkret.
3. **Subagent 3 — Pelapor**: gerbang VALID-VALID-VALID (dupe total, negative control, refutasi 3× + reproduksi 3×), lapor ke user dulu, **langsung buat draft laporan di Gmail** begitu temuan lolos gate (draft bukan kirim), draft + kit langsung begitu temuan lolos gate, kirim final hanya atas kata user, lampiran tanpa zip, SENT-check tepat 1.

## Aturan bersama

- Self-hosted saja: email / form / GitHub private report. Platform hanya bila user menunjuk langsung.
- Hanya program open bounty yang benar-benar membayar; vendor bounce/delay/block/not-found tidak diaudit lagi.
- Anti-skip: hanya 3 pengecualian bernama — bot-wall persisten sesudah wall protocol, akun uji tak terobtainable (bukti 2 rute), uang/KYC.
- Blackhat mainnet di-flag dengan angka kerusakan: informasikan, jangan eksekusi.
- Tanpa kredensial/password/token di repo ini.

## Skill di dalam paket (17)

`bug_bounty_pipeline` (orkestrasi), `bug_bounty_audit`, `security-audit-methodology`, `client-code-auditor`, `differential-review`, `false-positive-check`, `fleet_guard_checkpointing`, `forefy-audit-framework`, `fork-poc-discipline`, `graphify-codebase-mapping`, `invariant-fuzz-campaign`, `live-path-verification`, `manual-repro-evidence`, `pashov-audit-agents`, `property-based-testing`, `test_account_provisioning`, `web3-hunt-checklists`.

Tiap skill berisi `SKILL.md` + `skill.yaml` (metadata Muse agar terindeks pencarian skill).

## Cara pasang di agent Muse

Salin semua folder di `skills/` ke `~/workspace/custom-skills/` agent Muse, lalu perintah di chat, misalnya: "Jalankan pipeline bug bounty, subagent 1 sensus program dulu". Draft laporan Gmail butuh konektor Gmail terhubung di agent Muse.

## Referensi

- `docs/` — doktrin, gerbang kit, remainder, konsistensi, improvisasi, ops guard.
- `annex-lens24/` — annex 196 item Point 24 (71 Web2 · 49 Web3 · 76 methodology).

## Upgrade v2 — powerful mode (2026-12-30)
- `connectors/bugbounty-fyi/` — client MCP bugbounty.fyi siap pakai (read-only, tanpa API key) + CONNECTOR.md; subagent 1 sensus paralel dari database 21.880 program.
- `scripts/lane.py` — lane manager: klaim atomik, status, remainder pool, tutup lane.
- `scripts/score.py` — skor peluang program pakai angka (reward/difficulty/competition/window/cost).
- `templates/` — brief lane, FINDINGS, draft laporan, kit manifest; format sama tiap run.
- Skill pipeline v2: sensus paralel + shortlist berskor, depth-first remainder, chain leg wajib, deployed-vs-source fingerprint, endpoint census total, annex Lensa 24 aktif, reply-watch ledger, improvement loop yang ditanam ke skill.
