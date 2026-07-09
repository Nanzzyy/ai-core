import os

class Config:
    BACKEND_URL = os.getenv("HERMES_BACKEND_URL", "http://127.0.0.1:8888/api/v1/docker")
    # Dinaikkan ke 15 detik untuk mengakomodasi grace period Docker Engine (10s)
    TIMEOUT = float(os.getenv("HERMES_TIMEOUT", "15.0"))

config = Config()
