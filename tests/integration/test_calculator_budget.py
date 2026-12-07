def test_calculator_budget(dashboard_app):
    client = dashboard_app.test_client()
    url = "/travel-tools/calculators/budget"
    assert client.get(url).status_code == 200
    response = client.post(url, data={'fare': '100', 'food': '50', 'transport': '20', 'extra': '10'})
    assert response.status_code == 200
    assert 'INR 180.00'.encode() in response.data
    assert b"Enter valid values" in client.post(url, data={}).data
