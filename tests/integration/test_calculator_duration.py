def test_calculator_duration(dashboard_app):
    client = dashboard_app.test_client()
    url = "/travel-tools/calculators/duration"
    assert client.get(url).status_code == 200
    response = client.post(url, data={'hours': '2', 'minutes': '30', 'waiting': '45'})
    assert response.status_code == 200
    assert '3 hours 15 minutes'.encode() in response.data
    assert b"Enter valid values" in client.post(url, data={}).data
