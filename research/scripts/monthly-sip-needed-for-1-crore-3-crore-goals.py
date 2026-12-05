def sip_needed(goal, r_ann, yrs):
    r = r_ann / 12
    n = yrs * 12
    return goal / (((1+r)**n - 1) / r * (1+r))

for goal in [10000000, 20000000, 30000000, 50000000]:
    for yrs in [10, 15, 20, 25, 30]:
        row = [round(sip_needed(goal, r, yrs)) for r in [0.08, 0.10, 0.12, 0.14]]
        print(f"Goal={goal//10000000}Cr {yrs}y: {row}")
