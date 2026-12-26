#!/usr/bin/env python3
"""US electricity generation by source, monthly since 1973 and yearly since 1949, from tables 7.2a and 10.6 of the US
Energy Information Administration's Monthly Energy Review. Standard library only.

python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
"""
import csv, datetime, gzip, io, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
URL = 'https://www.eia.gov/totalenergy/data/browser/csv.php?tbl='
P = 'Electricity Net Generation '
# column: (table, EIA series, its description)
SERIES = {'coal': ('T07.02A', 'CLETPUS', P + 'From Coal, All Sectors'), 'natural_gas': ('T07.02A', 'NGETPUS', P + 'From Natural Gas, All Sectors'),
          'petroleum': ('T07.02A', 'PAETPUS', P + 'From Petroleum, All Sectors'), 'other_fossil_gases': ('T07.02A', 'OJETPUS', P + 'From Other Fossil Gases, All Sectors'),
          'nuclear': ('T07.02A', 'NUETPUS', P + 'From Nuclear Electric Power, All Sectors'), 'hydro': ('T07.02A', 'HVETPUS', P + 'From Conventional Hydroelectric Power, All Sectors'),
          'wind': ('T07.02A', 'WYETPUS', P + 'From Wind, All Sectors'), 'solar': ('T07.02A', 'SOETPUS', P + 'From Solar, All Sectors'),
          'geothermal': ('T07.02A', 'GEETPUS', P + 'From Geothermal, All Sectors'), 'wood': ('T07.02A', 'WDETPUS', P + 'From Wood, All Sectors'),
          'waste': ('T07.02A', 'WSETPUS', P + 'From Waste, All Sectors'), 'pumped_storage': ('T07.02A', 'HPETPUS', P + 'From Hydroelectric Pumped Storage, All Sectors'),
          'total': ('T07.02A', 'ELETPUS', P + 'Total (including from sources not shown), All Sectors'),
          'small_scale_solar': ('T10.06', 'SOT7PUS', 'Small-Scale Solar Photovoltaic Generation: Total (All Sectors)')}
UNIT = 'Million Kilowatthours'
def fetch(url):
    for i in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'DataHub (+https://datahub.io)'}), timeout=180).read()
        except OSError:
            if i == 4: raise
            time.sleep(15 * (i + 1))
live = '--offline' not in sys.argv
table = {}
for t in ('T07.02A', 'T10.06'):
    keep = ROOT / 'archive' / f'{t}.csv.gz'
    raw = fetch(URL + t) if live else gzip.decompress(keep.read_bytes())
    got = list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig')))); assert got and set(got[0]) == {'MSN', 'YYYYMM', 'Value', 'Column_Order', 'Description', 'Unit'}, ('columns changed', t, raw[:200])
    for col, (tab, code, name) in SERIES.items():
        if tab != t: continue
        rows = [r for r in got if r['MSN'] == code]; assert rows and all(r['Description'] == name and r['Unit'] == UNIT for r in rows), ('series, name or unit changed', code)
        for r in rows:
            assert len(r['YYYYMM']) == 6 and 1 <= int(r['YYYYMM'][4:]) <= 13, r
            v = r['Value'].strip(); assert (r['YYYYMM'], col) not in table, ('twice', r)
            table[r['YYYYMM'], col] = None if v == 'Not Available' else float(v) / 1000   # billion kilowatt-hours; any other text stops the build
    if live: keep.parent.mkdir(exist_ok=True); keep.write_bytes(gzip.compress(raw, 9, mtime=0))
def build(name, key, periods, label):
    out = []
    for p in periods:
        v = {c: table.get((p, c)) for c in SERIES}
        assert all(v[c] is not None for c in ('coal', 'natural_gas', 'petroleum', 'hydro', 'total')), ('main source blank', p)
        parts = sum(x or 0 for c, x in v.items() if c not in ('total', 'small_scale_solar')); assert abs(parts - v['total']) < max(1, .006 * v['total']), ('sources do not add up', p, parts, v['total'])
        out.append({key: label(p), **{c: '' if x is None else f'{x:.3f}'.replace('-0.000', '0.000') for c, x in v.items()}})
    with open(ROOT / 'data' / f'{name}.csv', 'w', newline='') as h: w = csv.DictWriter(h, list(out[0]), lineterminator='\n'); w.writeheader(); w.writerows(out)
    print(name, len(out), 'rows to', out[-1][key]); return out
months = sorted({p for p, c in table if p[4:] != '13' and c == 'coal'}); years = sorted({p for p, c in table if p[4:] == '13' and c == 'coal'})
want = [f'{y}{m:02d}' for y in range(1973, 2100) for m in range(1, 13)]; assert months == want[:len(months)] and len(months) >= 645, ('months missing', months[0], months[-1], len(months))
assert years == [f'{y}13' for y in range(1949, 1949 + len(years))] and len(years) >= 77, ('years missing', years[0], years[-1])
m = build('monthly', 'month', months, lambda p: f'{p[:4]}-{p[4:]}-01'); y = build('annual', 'year', years, lambda p: p[:4])
for a in y:   # a year must equal its twelve months
    s = [float(r['total']) for r in m if r['month'][:4] == a['year']]
    if s: assert len(s) == 12 and abs(sum(s) - float(a['total'])) < 1, ('months do not make the year', a['year'])
if live: assert (datetime.date.today() - datetime.date.fromisoformat(m[-1]['month'])).days <= 170, ('source has stopped', m[-1]['month'])
