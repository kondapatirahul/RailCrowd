def test_connection_buffer(dashboard_app):
    client = dashboard_app.test_client()
    url = "/travel-tools/calculators/connection_buffer"
    assert client.get(url).status_code == 200
    assert b'25 minutes of spare time' in client.post(url, data={'gap': '45', 'transfer': '20'}).data
    assert b"Enter valid values" in client.post(url, data={}).data
