def test_seat_capacity(dashboard_app):
    client = dashboard_app.test_client()
    url = "/travel-tools/calculators/seat_capacity"
    assert client.get(url).status_code == 200
    assert b'15 seats remaining' in client.post(url, data={'capacity': '80', 'occupied': '65'}).data
    assert b"Enter valid values" in client.post(url, data={}).data
