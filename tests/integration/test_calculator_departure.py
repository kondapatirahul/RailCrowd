def test_calculator_departure(dashboard_app):
    client = dashboard_app.test_client()
    url = "/travel-tools/calculators/departure"
    assert client.get(url).status_code == 200
    response = client.post(url, data={'minutes': '90', 'transfer': '30', 'buffer': '15'})
    assert response.status_code == 200
    assert '45 minutes available'.encode() in response.data
    assert b"Enter valid values" in client.post(url, data={}).data
