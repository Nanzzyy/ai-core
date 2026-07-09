# ADR-0005: Standarisasi Struktur Topologi Provider Plugin

## Status
Approved (2026-07-09)

## Konteks
Untuk memastikan pengembangan provider baru (Proxmox, UniFi, MikroTik, Ollama, dll.) berjalan konsisten, efisien, dan seragam, diperlukan batasan tanggung jawab yang mutlak di setiap lapisan kode.

## Keputusan Arsitektur

Setiap provider baru wajib mengikuti topologi folder berikut:

```text
plugins/provider_name/
├── __init__.py
├── client.py
├── models.py
├── commands.py
└── services/
    ├── __init__.py
    └── *.py
