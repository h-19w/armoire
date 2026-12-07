"""Regression: the dashboard must render for a wardrobe with no wear records.

The "Most worn" bars divide by the highest wear count, and a brand-new
wardrobe has no highest count. That took the page down with a ZeroDivisionError
for anyone who had added clothes but not logged a wear yet.

The test does not touch the database. The query helpers are replaced in memory
with rows shaped like the failing case, so it can run anywhere, any number of
times, without leaving a user behind.

    ./venv312/bin/python tools/dashboard_zero_wear_test.py
"""
import os
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE)

import app as A  # noqa: E402

ITEM = {"public_id": "00000000-0000-0000-0000-000000000000",
        "name": "Charcoal Wool Coat",
        "image_path": "demo_images/cut/item_01.webp",
        "last_worn": None, "days_idle": None, "wear_count": 0}


def one(sql, params=()):
    if "COUNT(*) AS total_items" in sql:
        return {"total_items": 3, "worn_items": 0, "total_wears": 0}
    if "COUNT(*) AS n FROM outfit" in sql:
        return {"n": 0}
    return None                      # no outfit has been created yet


def all_rows(sql, params=()):
    if "ORDER BY wear_count DESC" in sql:
        return [dict(ITEM, name="Charcoal Wool Coat"),
                dict(ITEM, name="Navy Wide-leg Trousers")]
    if "FROM clothing_item ci" in sql:
        return [ITEM]
    return []


def run(label, weather):
    """Render the dashboard with the stubs in place; raises on failure."""
    A.one, A.all_rows = one, all_rows
    A.current_weather = lambda city="Beijing": weather
    A.current_user = lambda: {"user_id": 999, "username": "fresh_user"}
    with A.app.test_request_context("/"):
        return A.dashboard()


def main():
    failures = 0
    cases = [
        ("no wear records, weather available",
         {"city": "Beijing", "temp_c": 6, "condition": "cloudy", "source": "stub"}),
        ("no wear records, weather unavailable", None),
    ]
    for label, weather in cases:
        try:
            html = run(label, weather)
            assert "Most worn" in html, "the block did not render"
            print(f"  ok    {label}")
        except Exception as exc:                      # noqa: BLE001
            failures += 1
            print(f"  FAIL  {label}: {type(exc).__name__}: {exc}")

    print(f"\n{len(cases) - failures}/{len(cases)} passed")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
