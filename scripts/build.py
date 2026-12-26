#!/usr/bin/env python3
"""US home heating oil and propane prices, every winter week since 1990, by state, from the US Energy Information Administration.

pip install xlrd==2.0.1
python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
"""
import csv, datetime, gzip, re, sys, time, urllib.request
from pathlib import Path
import xlrd
ROOT = Path(__file__).resolve().parent.parent
live = "--offline" not in sys.argv
def workbook(url):
    raw_file = ROOT / "archive" / (url.rsplit("/", 1)[1].lower() + ".gz")
    if live:
        req = urllib.request.Request(url, headers={"User-Agent": "DataHub (+https://datahub.io)"})
        for i in range(5):
            try: raw = urllib.request.urlopen(req, timeout=180).read(); break
            except OSError:
                if i == 4: raise
                time.sleep(15 * (i + 1))
        raw_file.write_bytes(gzip.compress(raw, 9, mtime=0))
    book = xlrd.open_workbook(file_contents=gzip.decompress(raw_file.read_bytes())); s = book.sheet_by_name("Data 1")
    days = [xlrd.xldate_as_datetime(s.cell_value(r, 0), book.datemode).date().isoformat() for r in range(3, s.nrows)]
    out = {}
    for c in range(1, s.ncols):
        h = re.sub(r"\s+", " ", str(s.cell_value(2, c))).strip(); assert h not in out, ("heading twice", h)
        out[h] = {d: s.cell_value(r + 3, c) for r, d in enumerate(days) if s.cell_type(r + 3, c) == xlrd.XL_CELL_NUMBER}
    return days, out
def write(name, rows):
    with open(ROOT / "data" / f"{name}.csv", "w", newline="") as h:
        w = csv.DictWriter(h, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)

URLS = {"heating_oil": "https://www.eia.gov/dnav/pet/xls/PET_PRI_WFR_A_EPD2F_PRS_DPGAL_W.xls", "propane": "https://www.eia.gov/dnav/pet/xls/PET_PRI_WFR_A_EPLLPA_PRS_DPGAL_W.xls"}
HEAD = {"heating_oil": r"(?:Weekly )+(.+?) No\. 2 Heating Oil Residential Price \(Dollars per Gallon\)", "propane": r"(?:Weekly )+(.+?) Propane Residential Price \(Dollars per Gallon\)"}
REGIONS = {"U.S.": "United States", "U.S. Weekly": "United States", "East Coast (PADD 1)": "East Coast", "New England (PADD 1A)": "New England", "Central Atlantic (PADD 1B)": "Central Atlantic", "Lower Atlantic (PADD 1C)": "Lower Atlantic", "PADD 2": "Midwest", "Midwest (PADD 2)": "Midwest", "Gulf Coast (PADD 3)": "Gulf Coast", "Rocky Mountain (PADD 4)": "Rocky Mountain"}
STATES = set("Alabama,Arkansas,Colorado,Connecticut,Delaware,District of Columbia,Florida,Georgia,Idaho,Illinois,Indiana,Iowa,Kansas,Kentucky,Louisiana,Maine,Maryland,Massachusetts,Michigan,Minnesota,Mississippi,Missouri,Montana,Nebraska,New Hampshire,New Jersey,New York,North Carolina,North Dakota,Ohio,Oklahoma,Pennsylvania,Rhode Island,South Carolina,South Dakota,Tennessee,Texas,Utah,Vermont,Virginia,West Virginia,Wisconsin,Wyoming".split(","))
RANK = {"country": 0, "region": 1, "state": 2}
table, us = {}, {}
for fuel, url in URLS.items():
    days, cols = workbook(url); names = set()
    for h, t in cols.items():
        m = re.fullmatch(HEAD[fuel], h); assert m, ("heading or unit changed", h)
        name = REGIONS.get(m[1], m[1]); assert name in REGIONS.values() or name in STATES, ("new area", name); assert name not in names, name; names.add(name)
        level = "country" if name == "United States" else "region" if name in REGIONS.values() else "state"
        for d, v in t.items():
            assert .4 < v < 12, ("implausible", fuel, name, d, v); assert datetime.date.fromisoformat(d).weekday() == 0, ("not a Monday", d)
            if name == "United States": us.setdefault(d, {"week": d, "heating_oil_usd_per_gallon": "", "propane_usd_per_gallon": ""})[f"{fuel}_usd_per_gallon"] = f"{v:.3f}"
            else: table.setdefault((d, RANK[level], name), {"week": d, "area": name, "level": level, "heating_oil_usd_per_gallon": "", "propane_usd_per_gallon": ""})[f"{fuel}_usd_per_gallon"] = f"{v:.3f}"
    assert len(names) >= {"heating_oil": 29, "propane": 46}[fuel], (fuel, "areas gone", len(names))
rows = [us[d] for d in sorted(us)]; out = [table[k] for k in sorted(table)]
last = datetime.date.fromisoformat(rows[-1]["week"]); today = datetime.date.today()
assert len(rows) >= 795 and rows[0]["week"] == "1990-10-01", ("short file", len(rows))
if live:   # prices are collected from October to March only
    winter = (today.month, today.day) >= (10, 25) or (today.month, today.day) <= (3, 31); assert (today - last).days <= (24 if winter else 215), ("source has stopped", last)
assert all(rows[-1].values()), ("newest week not complete", rows[-1])
write("us-weekly", rows); write("by-area-weekly", out)
print(len(rows), "weeks to", last, "|", len(out), "area rows |", rows[-1])
