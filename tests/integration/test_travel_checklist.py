def test_public_checklist(client):
    response = client.get("/travel-tools/")
    assert response.status_code == 200
    assert b"Travel checklist" in response.data
    assert b"Ticket or booking reference" in response.data
