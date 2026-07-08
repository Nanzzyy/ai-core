import pytest
from pydantic import ValidationError
from app.schemas.docker.logs import ContainerLogsQuery

def test_logs_query_validation_success_default():
    query = ContainerLogsQuery()
    assert query.tail == 100
    assert query.stdout is True
    assert query.stderr is True

def test_logs_query_validation_tail_exceeds_maximum():
    with pytest.raises(ValidationError):
        ContainerLogsQuery(tail=5001)

def test_logs_query_validation_both_streams_false():
    with pytest.raises(ValidationError) as excinfo:
        ContainerLogsQuery(stdout=False, stderr=False)
    
    errors = excinfo.value.errors()
    
    # 1. Pastikan struktur error metadata Pydantic valid
    assert len(errors) == 1
    assert errors[0]["type"] == "value_error"
    assert errors[0]["loc"] == ()
    
    # 2. Uji murni perilakunya lewat Inner Exception sesuai review Tech Lead
    inner_exception = errors[0]["ctx"]["error"]
    assert isinstance(inner_exception, ValueError)
    assert str(inner_exception) == "Klien harus memilih minimal salah satu stream: stdout=true atau stderr=true."
