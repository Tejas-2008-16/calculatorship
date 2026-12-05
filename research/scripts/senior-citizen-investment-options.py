corpus = 3000000
for name, rate in [("SCSS", 0.082), ("POMIS (joint)", 0.074), ("Senior FD (sample)", 0.075), ("RBI FRSB", 0.0805)]:
    gross = round(corpus * rate)
    post_5 = round(gross * (1 - 0.052))
    post_30 = round(gross * (1 - 0.312))
    print(f"{name}: gross={gross}, post_5%={post_5}, post_30%={post_30}")
