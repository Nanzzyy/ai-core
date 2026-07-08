# ADR-002: Penggunaan Docker SDK vs Subprocess Shell

## Status
🟢 Approved

## Konteks
Platform membutuhkan jalur interaksi dengan Docker Engine lokal di server untuk membaca status container, memeriksa penggunaan resource, dan memanipulasi network/volume.

## Keputusan
Kami memutuskan untuk menggunakan **Docker SDK untuk Python** via koneksi UNIX Socket (`/var/run/docker.sock`) sebagai jalur utama, dan melarang penggunaan perintah berbasis *shell command* seperti `subprocess.run(["docker", ...])`.

## Konsekuensi
- **Kelebihan:** - Keamanan jauh lebih tinggi (terhindar dari celah *Command Injection*).
  - Kecepatan eksekusi lebih instan karena berbasis API call, bukan spawning proses shell baru.
  - Hasil kembalian (response) bertipe data objek terstruktur, mempermudah validasi Pydantic.
- **Kekurangan:** Menuntut penanganan *exception* konektivitas socket secara asinkronus yang lebih ketat jika Docker Engine mengalami *restart*.
