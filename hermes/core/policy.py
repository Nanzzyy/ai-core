import time
import httpx
from functools import wraps
from core.logger import logger

def with_retry(max_retries: int = 3, initial_delay: float = 1.0, backoff_factor: float = 2.0):
    """
    Decorator untuk menerapkan Exponential Backoff Retry Policy pada request transport.
    Hanya mendeteksi kegagalan transien (Network Errors & 5xx Server Errors).
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            retries = 0
            delay = initial_delay
            
            while retries <= max_retries:
                try:
                    return func(*args, **kwargs)
                except (httpx.ConnectError, httpx.ConnectTimeout, httpx.NetworkError) as e:
                    reason = f"Network Timeout/Connection Error: {type(e).__name__}"
                except httpx.HTTPStatusError as e:
                    # Hanya retry jika terkena 5xx (Server Error), 4xx jangan di-retry karena kesalahan klien
                    if e.response.status_code >= 500:
                        reason = f"HTTP Server Error Status: {e.response.status_code}"
                    else:
                        raise e
                except Exception as e:
                    # Eror logika atau internal di luar transport langsung dilempar ke atas
                    raise e
                
                retries += 1
                if retries > max_retries:
                    logger.error(f"Policy Failure: Batas maksimum retry ({max_retries}) tercapai. Aksi digagalkan.")
                    raise

                logger.warning(
                    f"Transport Gagal ({reason}). Mencoba kembali dalam {delay} detik... "
                    f"(Percobaan ke-{retries} dari {max_retries})"
                )
                time.sleep(delay)
                delay *= backoff_factor
                
        return wrapper
    return decorator
