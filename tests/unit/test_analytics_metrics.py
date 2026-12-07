from types import SimpleNamespace
from backend.app.modules.analytics.metrics import summarize

def test_busy_share():
    rows = [SimpleNamespace(crowd_level=x) for x in ("Low", "High", "Very High", "Moderate")]
    assert summarize(rows)["busy_percent"] == 50
    assert summarize(rows)["average"] == 2.5

def test_empty_share():
    assert summarize([])["busy_percent"] == 0
