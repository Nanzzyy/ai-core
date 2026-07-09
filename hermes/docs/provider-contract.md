# Kontrak Plugin Provider Resmi Hermes — Versi v0.1.0-RC1

Dokumen ini mendefinisikan batas struktural dan kontrak polimorfik yang wajib dipenuhi oleh setiap provider infrastruktur yang mendaftar ke dalam ekosistem Hermes.

## 🧱 Persyaratan Atribut Kelas Utama

Setiap kelas plugin terluar di dalam file `commands.py` wajib mengekspos properti berikut:
* `name` (str): Identifikasi unik berhuruf kecil (misal: `docker`, `cloudflare`).
* `version` (str): Penanda rilis semantic versioning komponen plugin.
* `description` (str): Penjelasan satu baris fungsionalitas modul.
* `status` (str): Kategori kesiapan operasional (`Ready`, `Blocked`, `Experimental`).
* `mode` (str): Hak akses pembacaan sistem (`Read`, `Read/Write`, `-`).

## ⚙️ Deklarasi Protokol Metode

```python
def execute(self, args: list[str]) -> None:
    """Menerima runtunan parameter sub-command dari CLI Registry dan mengurus rendering UI."""
    pass

def ping(self) -> int:
    """Mengetok pintu jaringan internal provider. Wajib mengembalikan angka latensi murni (ms)."""
    pass
🚨 Hukum Pembagian Lapisan (Layer Constraints)

    Client Layer (client.py): Bertindak sebagai pure network transport. Dilarang mengolah bisnis logic.

    Service Layer (services/): Bertindak sebagai mesin transformasi data dari raw dict/text menjadi Objek Domain Model (dataclass(slots=True)).

    Command Layer (commands.py): Pure presentation layer. Dilarang melakukan manipulasi kunci kamus mentah (JSON/Dict parsing). Hanya boleh menampilkan visualisasi atribut dari Objek Model murni.
    EOF
