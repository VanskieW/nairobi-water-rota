import json, re, csv, statistics as st
from geo import C, INSTITUTION, BULK, LOW, HIGH

D = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
SL = 2  # slots per hour (30-min resolution)
N = 168 * SL

def t(day, hm):
    h, m = (hm.split(':') + ['0'])[:2]
    return (D.index(day) * 24 + int(h)) * SL + int(m) // 30

def parse(s):
    full = [0] * N; lp = [0] * N
    if s.strip() == '24/7':
        return [1] * N, lp
    for w in s.split(','):
        w = w.strip(); mask = full
        if w.startswith('LP '):
            mask = lp; w = w[3:]
        m = re.fullmatch(r'(\w{3}) ([\d:]+)-(\w{3}) ([\d:]+)', w)
        assert m, w
        a, b = t(m[1], m[2]), t(m[3], m[4])
        if b <= a: b += N  # wraps past Sunday
        for i in range(a, b): mask[i % N] = 1
    return full, lp

def longest_gap(mask):
    if all(mask): return 0
    if not any(mask): return N
    best = cur = 0
    for v in mask + mask:
        cur = cur + 1 if not v else 0
        best = max(best, cur)
    return min(best, N)

rows = []
for f in ['p1.txt', 'p2.txt']:
    for line in open(f):
        if not line.strip() or line.startswith('#'): continue
        p = line.rstrip('\n').split('|')
        region, zone, area, sched, loc = p[:5]
        note = p[5] if len(p) > 5 else ''
        full, lp = parse(sched)
        any_ = [a or b for a, b in zip(full, lp)]
        hrs = sum(full) / SL
        days = sorted({i // (24 * SL) for i, v in enumerate(full) if v})
        use = 'Institution / commercial' if loc in INSTITUTION else 'Bulk offtake' if loc in BULK else 'Residential'
        tier = '' if use != 'Residential' else ('Low-income / informal' if loc in LOW else 'High-income' if loc in HIGH else 'Middle-income')
        lat, lon = C[loc]
        rows.append(dict(region=region, zone=zone, area=area, schedule=sched, loc=loc, note=note,
            hours=hrs, lp_hours=sum(lp) / SL, share=round(hrs / 168, 4), supply_days=len(days),
            day_list=[D[d] for d in days], gap_h=longest_gap(any_) / SL, always=hrs == 168,
            use=use, tier=tier, lat=lat, lon=lon,
            mask=''.join('2' if l and not f_ else str(f_) for f_, l in zip(full, lp))))

# ---- summaries ----
def summ(group):
    h = [r['hours'] for r in group]
    return dict(n=len(group), median=st.median(h), mean=round(st.mean(h), 1),
                p247=sum(r['always'] for r in group), min=min(h), max=max(h),
                gap_median=st.median([r['gap_h'] for r in group]))

out = dict(by_region={}, by_use={}, by_tier={}, by_region_res={})
for k in sorted({r['region'] for r in rows}):
    out['by_region'][k] = summ([r for r in rows if r['region'] == k])
    res = [r for r in rows if r['region'] == k and r['use'] == 'Residential']
    out['by_region_res'][k] = summ(res)
for k in ['Residential', 'Institution / commercial', 'Bulk offtake']:
    out['by_use'][k] = summ([r for r in rows if r['use'] == k])
for k in ['Low-income / informal', 'Middle-income', 'High-income']:
    out['by_tier'][k] = summ([r for r in rows if r['tier'] == k])

# hourly city coverage: share of residential rows with supply at each hour of week
res = [r for r in rows if r['use'] == 'Residential']
cov = [round(sum(r['mask'][i] == '1' for r in res) / len(res), 3) for i in range(0, N, SL)]
out['hourly_residential_coverage'] = cov
out['n_rows'] = len(rows)
# Gini of hours across residential rows
h = sorted(r['hours'] for r in res); n = len(h)
out['gini_res'] = round(sum((2 * (i + 1) - n - 1) * x for i, x in enumerate(h)) / (n * sum(h)), 3)

json.dump(dict(rows=rows, summary=out), open('schedule.json', 'w'))
with open('schedule.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    cols = ['region','zone','area','schedule','hours','lp_hours','supply_days','gap_h','use','tier','lat','lon','note']
    w.writerow(cols)
    for r in rows: w.writerow([r[c] for c in cols])

print(json.dumps({k: v for k, v in out.items() if k != 'hourly_residential_coverage'}, indent=1))
