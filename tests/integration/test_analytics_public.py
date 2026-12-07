def test_public_analytics_pages(client):
    for page in ("crowd_trends", "station_stats", "coach_stats", "travel_advice"):
        response = client.get(f"/analytics/{page}?days=7")
        assert response.status_code == 200
        assert b"Busy share" in response.data
        csv = client.get(f"/analytics/{page}.csv?days=7")
        assert csv.status_code == 200
        assert b"Busy share (%)" in csv.data
