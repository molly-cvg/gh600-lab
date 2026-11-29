import csv
rows = list(csv.DictReader(open("data/sales.csv")))
print("# Profile report")
print(f"- Rows: {len(rows)}")
print(f"- Columns: {', '.join(rows[0].keys())}")
print(f"- Total amount: {sum(float(r['amount']) for r in rows):.2f}")
