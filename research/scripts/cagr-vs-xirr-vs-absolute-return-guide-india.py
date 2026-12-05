# 1. Lumpsum: 1,00,000 -> 1,61,051 in 5 years
abs_ret = (161051 - 100000) / 100000 * 100
cagr = ((161051 / 100000) ** (1/5) - 1) * 100
print(f"Lumpsum 5y: abs={round(abs_ret,2)}%, cagr={round(cagr,2)}%")
# 2. Short term 6m: 1,00,000 -> 1,06,000
print("6m abs:", (106000-100000)/100000*100)
# 3. SIP 10,000/m for 12m -> 1,28,093 (~12% XIRR)
print("12m SIP invested:", 120000, "value:", 128093)
