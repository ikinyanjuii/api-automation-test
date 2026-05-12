def test_bad_auth():
    from src.clients.api_client import APIClient
    c = APIClient("bad","bad")
    r = c.get("/")
    assert r.status_code == 404
