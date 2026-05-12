def test_auth_success(client):
    r = client.get("/")
    assert r.status_code != 401
