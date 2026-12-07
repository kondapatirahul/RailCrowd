def test_group_fare(dashboard_app):
    client = dashboard_app.test_client()
    url = "/travel-tools/calculators/group_fare"
    assert client.get(url).status_code == 200
    assert b'INR 200.00 per traveller' in client.post(url, data={'fare': '600', 'people': '3'}).data
    assert b"Enter valid values" in client.post(url, data={}).data
