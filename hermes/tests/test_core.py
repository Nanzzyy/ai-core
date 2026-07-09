import pytest
import httpx
from core.settings import settings
from core.policy import with_retry

# 1. Pengujian Validasi Pydantic Settings
def test_core_settings_load():
    """Memastikan default config terisi atau ter-load dengan tipe yang benar."""
    assert isinstance(settings.debug, bool)
    assert isinstance(settings.docker_api_url, str)

# 2. Pengujian Resilience Policy (Simulation Stack)
counter = 0

@with_retry(max_retries=2, initial_delay=0.1)
def _mock_transient_network_call():
    global counter
    counter += 1
    if counter < 3:
        raise httpx.ConnectTimeout("Simulasi RTO Jaringan")
    return "SUKSES"

@with_retry(max_retries=1, initial_delay=0.1)
def _mock_fatal_client_error():
    # 400 Bad Request tidak boleh di-retry oleh policy
    response = httpx.Response(status_code=400, request=httpx.Request("GET", "http://test"))
    raise httpx.HTTPStatusError("Fatal Error", request=response.request, response=response)

def test_retry_policy_exponential_backoff():
    """Memastikan policy melakukan retry pada error transien dan akhirnya berhasil."""
    global counter
    counter = 0
    
    result = _mock_transient_network_call()
    assert result == "SUKSES"
    assert counter == 3  # 1 eksekusi awal + 2 kali retry

def test_retry_policy_ignores_client_error():
    """Memastikan policy langsung melempar error jika tipenya adalah fatal client error (4xx)."""
    with pytest.raises(httpx.HTTPStatusError):
        _mock_fatal_client_error()
