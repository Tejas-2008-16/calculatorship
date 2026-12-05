p, r = 500000, 0.07
# Quarterly compounding for 3 years
fv_q = p * (1 + r/4)**(4*3)
# Simple interest
fv_s = p * (1 + r*3)
# Monthly payout (discounted) vs quarterly payout
q_pay = p * r / 4
m_pay = p * r / 12
# Accrued interest after 180 days (simple/quarterly approx)
acc_180 = p * r * (180/365)
print(f"5L @ 7% 3yr: compound_q={round(fv_q)}, simple={round(fv_s)}, q_payout={round(q_pay,2)}, m_payout={round(m_pay,2)}, acc_180d={round(acc_180,2)}")
