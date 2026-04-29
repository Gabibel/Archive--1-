from app import app


def test2():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Items" in response.data