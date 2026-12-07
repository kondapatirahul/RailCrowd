def test_trip_savings(dashboard_app):
    client = dashboard_app.test_client()
    url = "/travel-tools/calculators/trip_savings"
    assert client.get(url).status_code == 200
    assert b'INR 200.00 per week' in client.post(url, data={'target': '1000', 'saved': '200', 'weeks': '4'}).data
    assert b"Enter valid values" in client.post(url, data={}).data
