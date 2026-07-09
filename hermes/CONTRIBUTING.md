# Panduan Kontribusi Pengembangan Provider Plugin Hermes

Terima kasih telah berkontribusi pada Hermes! Untuk menjaga kode tetap stabil, teruji, dan bebas dari utang teknis (*technical debt*), setiap penambahan provider baru **WAJIB** mengikuti aturan baku di bawah ini.

## 🏛️ Topologi Struktur Berkas (Sesuai ADR-0005)

Setiap plugin baru wajib diletakkan di dalam folder terisolasi di bawah direktori `plugins/`:

```text
plugins/nama_provider/
├── __init__.py
├── client.py         # Lapisan Transport khusus provider
├── models.py         # Kontrak Objek Domain (Dataclass / Slots)
├── commands.py       # Lapisan CLI Presentasi & Tampilan Tabel
└── services/         # Logika Bisnis & Transformasi Data
    ├── __init__.py
    └── *.py
---

### 📋 Langkah 2: Eksekusi Pembuatan `CHANGELOG.md`

Selanjutnya, mari kunci catatan rilis terstruktur mengikuti format *Keep a Changelog*:

```bash
cat << 'EOF' > /opt/ai-core/hermes/CHANGELOG.md
# Changelog — Hermes Orchestrator

Semua perubahan penting pada proyek ini akan didokumentasikan di berkas ini mengikuti standar [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

## [1.3.0] - 2026-07-09
### Added
- Integrasi **AI-Core Provider** (`hermes ai health`) dengan validasi uptime probe berbasis string.
- Modul introspeksi otomatis `core/registry.py` lewat global command `hermes doctor`.
- Dokumen standarisasi arsitektur `docs/adr/ADR-0005-provider-architecture.md`.
- Berkas standardisasi operasional `CONTRIBUTING.md` dan `CHANGELOG.md`.

### Changed
- **Platform Hardening (H7.5)**: Refactor massal transport layer ke `core/http.py` menggunakan `HTTPTransport` (Connection pooling & TLS session reuse).
- Migrasi manajemen variabel lingkungan ke `pydantic-settings` terpusat di `core/settings.py`.
- Penyederhanaan sub-command `health` agar menggunakan data pipeline terpadu dari level service.

## [1.2.0] - 2025-11-15
### Added
- Integrasi **Cloudflare Provider** untuk pengelolaan DNS Record, Tunnels, dan Zone Management.
- Penerapan Centralized Logging di `/logs/hermes.log` menggunakan `RotatingFileHandler`.

## [1.1.0] - 2025-09-20
### Added
- Integrasi **Docker Backend Link** untuk membaca kontener, status logs, start, dan stop via port internal.
- Plugin Engine System Core untuk pemuatan modul secara dinamis (*Dynamic Dependency Injection*).

## [1.0.0] - 2025-08-05
### Added
- Rilis perdana struktur dasar CLI Orkestrator Hermes.
