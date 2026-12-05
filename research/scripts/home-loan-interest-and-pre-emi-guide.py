def emi(p, r_ann, yrs):
    r = r_ann / 12
    n = yrs * 12
    return p * r * (1+r)**n / ((1+r)**n - 1)

p, r_ann, yrs = 400000, 0.12, 5
e = emi(p, r_ann, yrs)
print(f"4L @ 12% 5yr EMI: {round(e, 2)}, total={round(e*60)}, interest={round(e*60 - p)}")
bal = p
for m in range(1, 4):
    intr = bal * (r_ann/12)
    prin = e - intr
    bal -= prin
    print(f"M{m}: EMI={round(e,2)}, Int={round(intr,2)}, Prin={round(prin,2)}, Bal={round(bal,2)}")
# Pre-EMI on Rs 10,00,000 disbursed out of Rs 40,00,000 @ 8.5%
print("Pre-EMI 10L @ 8.5%:", round(1000000 * 0.085 / 12, 2))
# 50L @ 8.5% 20yr: normal vs 1 extra EMI/yr
p2, r2, y2 = 5000000, 0.085, 20
e2 = emi(p2, r2, y2)
bal2, tot_int2 = p2, 0
for m in range(1, y2*12+1):
    i = bal2 * (r2/12)
    tot_int2 += i
    bal2 -= (e2 - i)
bal3, tot_int3, m3 = p2, 0, 0
while bal3 > 0:
    m3 += 1
    i = bal3 * (r2/12)
    tot_int3 += i
    pay = e2 + (e2 if m3 % 12 == 0 else 0)
    bal3 = max(0, bal3 - (pay - i))
print(f"50L 20yr: normal_int={round(tot_int2)}, extra_emi_int={round(tot_int3)}, saved={round(tot_int2-tot_int3)}, months={m3}")
