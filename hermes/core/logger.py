import logging
import os
from logging.handlers import RotatingFileHandler
from core.settings import settings

# Setup struktur folder log jika belum ada
LOG_DIR = "/opt/ai-core/hermes/logs"
LOG_FILE = os.path.join(LOG_DIR, "hermes.log")

# Inisialisasi root logger platform
logger = logging.getLogger("hermes")
logger.setLevel(logging.DEBUG if settings.debug else logging.INFO)

# Hindari duplikasi handler jika modul di-import berulang kali
if not logger.handlers:
    # Set rotasi log: Maksimal 5MB per berkas, simpan hingga 3 backup lama
    file_handler = RotatingFileHandler(
        LOG_FILE, maxBytes=5 * 1024 * 1024, backupCount=3, encoding="utf-8"
    )
    
    # Format log standar industri untuk forensik homelab
    formatter = logging.Formatter(
        fmt="%(asctime)s [%(levelname)s] (%(name)s) %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    
    # Jika mode debug aktif di .env, kita izinkan log mengalir juga ke console
    if settings.debug:
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
