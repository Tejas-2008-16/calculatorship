def new_regime_tax(gross):
    ti = max(0, gross - 75000)
    slabs = [(400000,0),(400000,0.05),(400000,0.10),(400000,0.15),(400000,0.20),(400000,0.25),(10**10,0.30)]
    tax, rem = 0, ti
    for cap, r in slabs:
        c = min(rem, cap)
        tax += c * r
        rem -= c
        if rem <= 0: break
    if ti <= 1200000:
        tax = 0
    elif ti - 1200000 < tax:
        tax = ti - 1200000
    sur = 0
    if ti > 5000000:
        rate = 0.10 if ti <= 10000000 else 0.15
        sur = tax * rate
    return round((tax + sur) * 1.04)

def old_regime_tax(gross, ded=0):
    ti = max(0, gross - 50000 - ded)
    slabs = [(250000,0),(250000,0.05),(500000,0.20),(10**10,0.30)]
    tax, rem = 0, ti
    for cap, r in slabs:
        c = min(rem, cap)
        tax += c * r
        rem -= c
        if rem <= 0: break
    if ti <= 500000:
        tax = 0
    sur = 0
    if ti > 5000000:
        rate = 0.10 if ti <= 10000000 else 0.15
        sur = tax * rate
    return round((tax + sur) * 1.04)

salaries = [500000, 750000, 850000, 1000000, 1200000, 1500000, 2000000, 2500000, 3000000, 4000000, 5000000, 7500000, 10000000]
for g in salaries:
    nt = new_regime_tax(g)
    ot = old_regime_tax(g, 0)
    # Find deductions needed in old regime to equal new regime tax
    lo, hi = 0, g
    while lo < hi:
        mid = (lo + hi) // 2
        if old_regime_tax(g, mid) <= nt:
            hi = mid
        else:
            lo = mid + 1
    print(f"{g}: new={nt}, old_no_ded={ot}, ded_needed={lo}")
