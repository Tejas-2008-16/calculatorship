# Primary Research: Rupee Cost Averaging (RCA) in Mutual Funds

## 1. Mathematical Foundation & Theory
- **Core Principle:** Rupee Cost Averaging (RCA) is the systematic process of investing a fixed monetary amount (e.g., ₹5,000) at regular calendar intervals into a variable-price asset (such as an equity mutual fund NAV).
- **The Inequality of Means:**
  - Let $I$ be the fixed installment amount across $n$ intervals.
  - Let $P_1, P_2, \dots, P_n$ be the prevailing Net Asset Values (NAVs).
  - Units purchased in interval $i$: $U_i = I / P_i$.
  - Total units purchased: $U_{total} = \sum_{i=1}^n \frac{I}{P_i} = I \sum_{i=1}^n \frac{1}{P_i}$.
  - Total monetary capital invested: $C_{total} = n \times I$.
  - **Average Purchase Price Per Unit:**
    $$\text{Average Cost} = \frac{C_{total}}{U_{total}} = \frac{n \times I}{I \sum_{i=1}^n \frac{1}{P_i}} = \frac{n}{\sum_{i=1}^n \frac{1}{P_i}} = \text{Harmonic Mean of } \{P_i\}$$
  - **Average Market NAV (Simple Arithmetic Mean):**
    $$\text{Average NAV} = \frac{1}{n} \sum_{i=1}^n P_i$$
  - **Theorem:** By the Arithmetic Mean - Harmonic Mean Inequality ($\text{AM} \ge \text{HM}$), the investor's average cost per unit is **always strictly lower** than the simple average of market NAVs whenever NAV prices fluctuate ($\text{HM} < \text{AM}$).

## 2. 6-Month Volatility Simulation (Code-Verified)
- Monthly SIP: ₹5,000 for 6 months (Total = ₹30,000).
- NAV Trajectory:
  - Month 1: ₹50.00 $\rightarrow$ 100.000 units
  - Month 2: ₹40.00 (Market correction) $\rightarrow$ 125.000 units
  - Month 3: ₹32.00 (Market bottom) $\rightarrow$ 156.250 units
  - Month 4: ₹40.00 (Recovery) $\rightarrow$ 125.000 units
  - Month 5: ₹48.00 (Rebound) $\rightarrow$ 104.167 units
  - Month 6: ₹52.00 (New high) $\rightarrow$ 96.154 units
- Total Units Acquired: **706.571 units**.
- Simple Arithmetic Average NAV: $(50 + 40 + 32 + 40 + 48 + 52) / 6 = \mathbf{₹43.67}$.
- Actual Average Cost per Unit: $₹30,000 / 706.571 = \mathbf{₹42.46}$.
- The investor acquired units at an effective discount of **₹1.21/unit (2.77%)** below the average market price.
- Portfolio value at Month 6 (NAV ₹52.00): $706.571 \times 52 = \mathbf{₹36,741.67}$ (+₹6,741.67 or **+22.47%** return).
- Comparison with Lump-Sum of ₹30,000 on Day 1 (NAV ₹50.00):
  - Lump-sum units: $30,000 / 50 = 600.000$ units.
  - Final Value at Month 6: $600 \times 52 = ₹31,200$ (+₹1,200 or **+4.00%** return).
  - Outperformance of SIP: **+₹5,541.67** due to aggressive unit accumulation during the Month 2–3 dip!

## 3. Boundary Conditions: When RCA Works vs Underperforms
- **Optimal Conditions for RCA:**
  - Highly volatile, cyclical, sideways, or bear-to-bull recovery markets.
  - Behavioral benefit: Eliminates FOMO, timing paralysis, and emotional panic selling.
- **Underperformance Condition (The Rising Bull Market Trap):**
  - In a continuous, uninterrupted monotonic bull market where NAV rises steadily every month, lump-sum investing on Day 1 mathematically beats SIP, because later SIP installments purchase units at progressively higher prices.
  - However, because market bottoms and peaks are impossible to forecast reliably, RCA provides the essential hedge against timing risk.

## 4. Primary Sources & Empirical Studies
1. AMFI India (Association of Mutual Funds in India): Principles of Systematic Investment Plans.
2. SEBI Investor Education Guidelines on Dollar/Rupee Cost Averaging.
3. Benjamin Graham, *The Intelligent Investor* (Chapter 3: Portfolio Selection and Dollar-Cost Averaging).
