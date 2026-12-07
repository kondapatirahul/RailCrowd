"""Guard against merge regressions in the shared footer and travel routes."""
from backend.app.modules.travel_tools.calculators import TOOLS
from backend.app.modules.travel_tools.workspace import WORKSPACES


def test_all_registered_travel_pages(client):
    for path in ('/', '/travel-tools/', '/travel-tools/calculators', '/travel-tools/calculators/', '/travel-tools/workspace'):
        assert client.get(path).status_code == 200, path
    for key in TOOLS:
        path = f'/travel-tools/calculators/{key}'
        assert client.get(path).status_code == 200, path
        assert b'Enter valid values' in client.post(path, data={}).data, path
    for key in WORKSPACES:
        path = f'/travel-tools/workspace/{key}'
        assert client.get(path).status_code == 200, path
    assert client.get('/travel-tools/calculators/not-a-tool').status_code == 404
    assert client.get('/travel-tools/workspace/not-a-workspace').status_code == 404
