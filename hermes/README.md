# Hermes 🧠 (Home Infrastructure Orchestrator) — v0.1.0-RC1

Hermes adalah sebuah *Local Reasoning Orchestration Platform* terisolasi yang dirancang khusus untuk memantau, mendiagnosis, dan mengambil keputusan taktis otomatis atas infrastruktur homelab secara deterministik tanpa bergantung pada *cloud provider* eksternal.

## 🏛️ Arsitektur Pipa Penalaran (Core Architecture)

Hermes memisahkan tugas pengelolaan sistem ke dalam beberapa lapisan ketat demi menjaga kestabilan dan akurasi logika kecerdasan buatan:
1. **Transport Layer (`client.py`)**: Bertindak sebagai *pure network backbone* (HTTP/API Client) dengan kebijakan *timeout*, *backoff retry*, dan *logging* terpusat.
2. **Service Layer (`services/`)**: Melakukan transformasi dari *raw payload data* menjadi Objek Domain Model (`dataclass`) yang kaya atribut.
3. **Presentation Layer (`commands.py`)**: Bertanggung jawab penuh atas visualisasi terminal (CLI) kepada pengguna tanpa melakukan pemrosesan kamus data mentah.
4. **AI Reasoning Layer (H10)**: Mengonsumsi data keadaan sistem secara terisolasi berbasis fakta empiris via `ContextBuilder` dan template Markdown, mencegah *AI hallucination* secara absolut.

## 🗂️ Matriks Status Provider (v0.1.0-RC1)

| Provider | Komponen Utama | Status Operasional |
| :--- | :--- | :--- |
| **Docker** | Engine API, Container Inspection | 🟢 Stable |
| **Cloudflare** | DNS Management, Tunnel Health | 🟢 Stable |
| **Tailscale** | Device Peer Extraction | 🟢 Stable |
| **AI-Core** | Local LLM Integration Link | 🟢 Stable |
| **RouterOS** | MikroTik RouterBOARD | ❄️ Frozen (Waiting Hardware) |
| **Proxmox** | Virtualization Layer | ❄️ Frozen (Planned v0.3) |
| **Home Assistant**| IoT/Smart Home Metrics | ❄️ Frozen (Planned v0.3) |

## 🚀 Panduan Instalasi Cepat

Hermes dibangun menggunakan ekosistem modern Python dan dikelola secara efisien menggunakan `uv`.

```bash
# Clone dan masuk ke repositori
git clone [https://github.com/username/hermes.git](https://github.com/username/hermes.git)
cd hermes

# Buat virtual environment dan install seluruh dependensi
uv venv
uv pip install -e .

⚙️ Konfigurasi Lingkungan (.env)

Buat berkas .env pada root direktori proyek Anda:
Ini, TOML

DOCKER_API_URL=http://localhost:8000
CLOUDFLARE_API_TOKEN=your_token_here
TAILSCALE_API_KEY=your_key_here
AI_CORE_URL=http://localhost:8000

🎛️ Perintah CLI Utama
Bash

# Memeriksa kesehatan seluruh jaringan sirkuit infrastruktur
PYTHONPATH=. uv run python3 cli.py doctor

# Menghasilkan laporan status operasional terpadu
PYTHONPATH=. uv run python3 cli.py report

# Membekukan kondisi infrastruktur saat ini ke dalam storage lokal
PYTHONPATH=. uv run python3 cli.py snapshot

# Melontarkan pertanyaan penalaran berbasis fakta empiris riil ke AI
PYTHONPATH=. uv run python3 cli.py ask "Kenapa docker offline?"

🗺️ Roadmap Masa Depan

    v0.1.0-RC1: Stabilization, Local Memory, and Hardening (Rilis Saat Ini).

    v0.2.x: Telegram/Discord Notification Engine, Internal Cron Scheduler, Lightweight Web Dashboard.

    v1.0.0: Production-ready Production Release with Multi-host support.

📄 Lisensi

Proyek ini dilindungi di bawah Hak Cipta MIT License.
