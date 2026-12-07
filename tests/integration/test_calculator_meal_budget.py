def test_meal_budget(dashboard_app):
    client = dashboard_app.test_client()
    url = "/travel-tools/calculators/meal_budget"
    assert client.get(url).status_code == 200
    assert b'INR 600.00' in client.post(url, data={'people': '2', 'meals': '3', 'price': '100'}).data
    assert b"Enter valid values" in client.post(url, data={}).data
