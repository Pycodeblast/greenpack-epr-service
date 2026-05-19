import pandas as pd


def reconcile(declared_data, producer_id, month):

    df = pd.read_csv("data/erp_feed.csv")

    erp_rows = df[
        (df["producer_id"] == producer_id) &
        (df["month"] == month)
    ]

    results = []

    for category, declared_value in declared_data.items():

        row = erp_rows[erp_rows["category"] == category]

        if row.empty:
            continue

        procured_value = float(row.iloc[0]["procured_kg"])

        difference_percent = (
            abs(declared_value - procured_value)
            / procured_value
        ) * 100

        status = "FLAGGED" if difference_percent > 5 else "OK"

        results.append({
            "category": category,
            "declared_kg": declared_value,
            "procured_kg": procured_value,
            "difference_percent": round(difference_percent, 2),
            "status": status
        })

    return results