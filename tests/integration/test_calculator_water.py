def test_calculator_water(dashboard_app):
    client = dashboard_app.test_client()
    url = "/travel-tools/calculators/water"
    assert client.get(url).status_code == 200
    response = client.post(url, data={'people': '2', 'bottles': '3', 'size': '500'})
    assert response.status_code == 200
    assert '6 bottles (3 litres)'.encode() in response.data
    assert b"Enter valid values" in client.post(url, data={}).data
