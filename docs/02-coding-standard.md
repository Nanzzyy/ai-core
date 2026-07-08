# AI Core - Enterprise Coding Standard

## 1. Asynchronous API Rules
- Semua endpoint router **WAJIB** menggunakan fungsi asinkron (`async def`).
- Skema response harus menggunakan kelas validasi **Pydantic**.
- **DILARANG** mengembalikan *dictionary* mentah (`return {"key": "value"}`) langsung dari lapisan Service. Gunakan objek skema resmi yang terdefinisi di `app/schemas/`.
- Router hanya bertindak sebagai pengatur lalu lintas (*traffic controller*) dan pemanggil Service. **DILARANG** meletakkan logika bisnis (*business logic*) di dalam file router.

## 2. Logging, Exception, & Tracing Standard
- Gunakan `loguru` (`app_logger`) untuk merekam jejak operasi. Penggunaan `print()` dilarang keras.
- Semua pengecualian (*exceptions*) harus ditangkap (*catch*) dan dicatat. **DILARANG** mengirimkan *traceback* mentah internal Python ke sisi klien demi alasan keamanan.
- Setiap request yang masuk harus disuntikkan `Request-ID` melalui middleware pelacak untuk kebutuhan audit log di `logs/guardian.log`.

## 3. Subsystem Interactivity Rules (Docker & Cloudflare)
- **Docker SDK (Socket Connectivity)** adalah satu-satunya jalur resmi untuk berinteraksi dengan Docker Engine.
- **DILARANG** memanggil *subprocess* shell shell seperti `subprocess.run(["docker", ...])` kecuali dalam kondisi darurat terisolasi yang disetujui *Architect*.
- Skema alur otorisasi mutasi sistem mengikuti pipeline wajib: 
  `User Command` -> `Plan Generation` -> `Guardian Validation` -> `User Confirmation` -> `Execution`.
