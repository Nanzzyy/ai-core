# AI Agent Execution Rules & Guardrails

Dokumen ini berisi batasan absolut (*hard constraints*) bagi seluruh AI Coding Agent dan AI Automation Operator (Hermes, Claude Code, Cursor, dll.) di repositori ini.

## 1. Data & State Integrity
- **DILARANG** menghapus (*drop/delete/prune*) data volume, container, atau database tanpa konfirmasi eksplisit (Mekanisme Two-Factor Approval).
- **DILARANG** melakukan *overwrite* langsung pada file konfigurasi global host (`/etc/`, `~/.config`) tanpa mencadangkannya (*backup*) terlebih dahulu ke folder internal tracking.

## 2. Execution & Deployment Pipeline
- Semua perubahan kode **WAJIB** melalui Git branch baru (`feature/` atau `fix/`).
- **DILARANG** melakukan deployment langsung ke produksi (`main` branch) secara otomatis sebelum tahap pengujian lokal (`uv run pytest` atau health check) dinyatakan lolos 100%.
- Setiap tools integrasi baru wajib didaftarkan pada matriks izin `docs/04-permission-model.md`.

## 3. Auditing & Safety Lifecycle
- Setiap eksekusi bermuatan mutasi status server (*write/delete*) wajib melewati penapisan komponen **Guardian**.
- Semua kegagalan otentikasi atau pelanggaran batas kebijakan (*policy violation*) harus langsung dicatat ke `/opt/ai-core/backend/logs/audit.log`.

## 4. Human Override (Absolute Command Priority)
- **Human selalu memiliki otoritas dan prioritas tertinggi.**
- Jika terjadi konflik keputusan antara kalkulasi rencana AI (AI Plan) dan instruksi langsung dari manusia (Human Instruction), **Human Instruction WAJIB menang**.
- *Pengecualian:* Jika instruksi manusia tersebut secara fatal melanggar *Safety Policy* mendasar yang dapat menghancurkan core kernel sistem server host, Agent wajib memberikan peringatan (*warning validation*) terlebih dahulu sebelum mengeksekusinya.
