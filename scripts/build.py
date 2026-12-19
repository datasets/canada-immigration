"""Build Canada's international migration components, quarterly since 1946, for Canada and each province and
territory, from Statistics Canada table 17-10-0040-01 (Estimates of the components of international migration,
quarterly): https://www150.statcan.gc.ca/n1/tbl/csv/17100040-eng.zip
Writes data/quarterly.csv (every region and quarter) and data/annual.csv (Canada, complete calendar years).
Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import urllib.request
import zipfile
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://www150.statcan.gc.ca/n1/tbl/csv/17100040-eng.zip"

# Statistics Canada component name -> column name
COMPONENTS = {
    "Immigrants": "immigrants",
    "Emigrants": "emigrants",
    "Returning emigrants": "returning_emigrants",
    "Net temporary emigration": "net_temporary_emigration",
    "Net emigration": "net_emigration",
    "Net non-permanent residents": "net_non_permanent_residents",
    "Non-permanent residents, inflows": "non_permanent_residents_in",
    "Non-permanent residents, outflows": "non_permanent_residents_out",
}
COLS = list(COMPONENTS.values())


def main():
    data = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=120).read()
    text = zipfile.ZipFile(io.BytesIO(data)).read("17100040.csv").decode("utf-8-sig")
    cells = defaultdict(dict)
    regions = []
    for r in csv.DictReader(io.StringIO(text)):
        assert r["UOM"] == "Persons" and r["SCALAR_FACTOR"] == "units", r
        if r["GEO"] not in regions:
            regions.append(r["GEO"])
        if r["VALUE"] == "":
            continue
        cells[(r["REF_DATE"] + "-01", r["GEO"])][COMPONENTS[r["Components of population growth"]]] = int(float(r["VALUE"]))
    assert regions[0] == "Canada" and len(cells) > 4000, (regions[:2], len(cells))
    keys = sorted(cells, key=lambda k: (k[0], regions.index(k[1])))
    for k in keys:
        c = cells[k]
        # Statistics Canada: net emigration = emigrants - returning emigrants (+ net temporary emigration, 1991 to June 2016)
        if "net_emigration" in c:
            assert c["net_emigration"] == c["emigrants"] - c["returning_emigrants"] + c.get("net_temporary_emigration", 0), (k, c)
        if "non_permanent_residents_in" in c:
            assert c["net_non_permanent_residents"] == c["non_permanent_residents_in"] - c["non_permanent_residents_out"], (k, c)
    with open(ROOT / "data" / "quarterly.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["date", "region"] + COLS)
        for k in keys:
            w.writerow(list(k) + [cells[k].get(c, "") for c in COLS])

    # Canada by calendar year: sum the four quarters; a component is blank unless all four quarters exist
    years = defaultdict(lambda: defaultdict(list))
    for (date, region), c in cells.items():
        if region == "Canada":
            for col in ("immigrants", "emigrants", "net_emigration", "net_non_permanent_residents"):
                if col in c:
                    years[int(date[:4])][col].append(c[col])
    annual = []
    for y in sorted(years):
        if len(years[y]["immigrants"]) < 4:
            continue  # incomplete latest year
        row = {"year": y}
        for col in ("immigrants", "emigrants", "net_emigration", "net_non_permanent_residents"):
            v = years[y][col]
            row[col] = sum(v) if len(v) == 4 else ""
        if "" not in (row["net_emigration"], row["net_non_permanent_residents"]):
            row["net_international_migration"] = row["immigrants"] - row["net_emigration"] + row["net_non_permanent_residents"]
        else:
            row["net_international_migration"] = ""
        annual.append(row)
    fields = ["year", "immigrants", "emigrants", "net_emigration", "net_non_permanent_residents", "net_international_migration"]
    with open(ROOT / "data" / "annual.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(annual)
    print(f"{len(keys)} quarterly rows, {keys[0][0]} to {keys[-1][0]}; {len(annual)} years, {annual[0]['year']} to {annual[-1]['year']}")


if __name__ == "__main__":
    main()
