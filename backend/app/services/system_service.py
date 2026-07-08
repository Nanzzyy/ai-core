import psutil

class SystemService:
    @staticmethod
    def health():
        return {
            "status": "healthy",
            "cpu": psutil.cpu_percent(),
            "ram": psutil.virtual_memory().percent,
            "disk": psutil.disk_usage("/").percent
        }
