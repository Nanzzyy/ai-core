# ADR 0003: Log API Snapshot-First Implementation

## Status
Accepted

## Konteks
Klien (termasuk agen Hermes) membutuhkan kapabilitas untuk membaca log operasional dari kontainer Docker. Namun, pembacaan log secara *streaming* (via Async Iterator/WebSocket/SSE) melibatkan kompleksitas tinggi terkait manajemen alokasi memori, *timeout*, pembatalan koneksi (*cancellation*), dan *buffering*.

## Keputusan
Kami memutuskan untuk mengimplementasikan pembacaan log berbasis **Snapshot Terisolasi (Non-Streaming)** terlebih dahulu menggunakan parameter `follow=false`. Kontrak respons dirancang menggunakan struktur array terbungkus (`lines: list[LogLine]`) untuk mencegah *breaking change* di masa depan ketika atribut pelengkap seperti `timestamp` atau jenis `stream` diaktifkan. Validasi ketat juga diterapkan pada batas atas parameter `tail` (maksimal 5000 baris) dan penolakan skenario *stream* kosong via Pydantic validator untuk menjaga kestabilan *resource* server server backend.

## Konsekuensi
Klien tidak dapat menerima log secara *real-time continuous stream* pada fase ini dan harus melakukan *polling* manual jika membutuhkan data terbaru. Kompleksitas infrastruktur backend tetap terjaga sangat rendah, aman dari kebocoran memori, dan mudah diuji secara deterministik.
