# Ex 1: Rs 12,000 MF IDCW -> 10% TDS (Rs 1,200) since > Rs 10,000; 30% slab total tax = 3,744, balance = 2,544
print("MF IDCW 12k: TDS=", 12000*0.10, "Total 31.2%=", round(12000*0.312), "Balance=", round(12000*0.312 - 1200))
# Ex 2: Share dividend Rs 50,000, interest expense Rs 15,000 -> 20% cap = Rs 10,000
print("Sec 57 cap on 50k:", 50000 * 0.20, "Taxable:", 50000 - 10000)
