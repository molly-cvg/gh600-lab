import csv
def test_no_null_amounts():
    rows = list(csv.DictReader(open("data/sales.csv")))
    assert all(r["amount"] for r in rows)
