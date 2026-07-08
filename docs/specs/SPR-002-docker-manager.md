# SPR-002 — Enterprise Docker Manager

- **Status:** 🟢 Ready for Development
- **Priority:** ⭐⭐⭐⭐⭐ Critical
- **Milestone:** Milestone 4 — Infrastructure Integration

## 🎯 Target Arsitektur & Folder Blueprint
Setiap agen pengembang wajib mengisolasi fungsionalitas ke dalam arsitektur berlapis (*layered architecture*) berikut:
`app/routers/docker.py` -> `app/services/docker_service.py` -> `app/integrations/docker_client.py`

### 1. File Deliverables Matriks
1. `app/integrations/docker_client.py` : Murni konektivitas low-level Docker SDK via UNIX socket (`/var/run/docker.sock`).
2. `app/services/docker_service.py` : Agregasi metrik CPU/RAM, kalkulasi string memory formatting, dan manipulasi bisnis.
3. `app/routers/docker.py` : Endpoint API FastAPI terproteksi read-only filter.
4. `app/schemas/docker.py` : Validasi kontrak data berbasis Pydantic V2.
5. `app/exceptions/docker.py` : Kustomisasi mapping error daemon (503) dan container missing (404).

## 🛡️ Aturan Validasi Khusus (Guardian Baseline)
- Semua HTTP Verb berbasis `GET` diizinkan lolos (*bypass validation*).
- Semua HTTP Verb bermutasi status (`POST`, `PUT`, `DELETE`) wajib diblokir instan dengan kode **403 Forbidden** sampai modul Engine Guardian diimplementasikan penuh.
- Dilarang keras menggunakan pemanggilan shell `subprocess`.
