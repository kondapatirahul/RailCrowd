from backend.app.modules.analytics.csv_export import safe_cell

def test_formula_labels():
    for value in ("=1+1", " +1", "@SUM(A1)", "\ttext"):
        assert safe_cell(value).startswith("'")
    assert safe_cell("Guntur") == "Guntur"
