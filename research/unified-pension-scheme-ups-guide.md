# Research: Unified Pension Scheme (UPS) Guide

**Topic:** Unified Pension Scheme (UPS) for Central Government Employees (Union Cabinet Notification August 2024, Operational April 2025)  
**Audience:** Central and State Government employees comparing UPS, NPS, and OPS.  
**System Clock / Review Date:** 24 November 2026  
**Author:** Tejas Waghmare, Founder & Creator of Calculatorship

---

## 1. Statutory Framework & Primary Sources
- **Governing Body:** Department of Pension & Pensioners' Welfare (DoPPW), Ministry of Personnel, Public Grievances and Pensions.
- **Notification Date & Inception:** Approved by Union Cabinet on 24 August 2024 based on the Dr. T.V. Somanathan Committee recommendations; operational from 1 April 2025.
- **Five Core Pillars of UPS:**
  1. **Assured Pension:** 50% of the average basic pay drawn in the last 12 months prior to superannuation for minimum qualifying service of 25 years (proportionate pension for service between 10 and 25 years).
  2. **Assured Family Pension:** 60% of the employee's pension immediately prior to death.
  3. **Assured Minimum Pension:** ₹10,000 per month upon superannuation with at least 10 years of service.
  4. **Inflation Indexation:** Dearness Relief (DR) linked to All India Consumer Price Index for Industrial Workers (AICPI-IW), matching serving employees' DA.
  5. **Superannuation Lumpsum:** In addition to pension: $1/10\text{th}$ of monthly emoluments (Basic + DA) for every completed 6 months of service (does not affect Gratuity).
- **Contribution Matrix:**
  - Employee Contribution: 10% of Basic Pay + Dearness Allowance (same as NPS).
  - Government Contribution: Enhanced from 14% to **18.5% of Basic Pay + DA**.

---

## 2. Mathematical Worked Scenario (Verified with Python)
- **Profile:** Retiring Central Government employee with 25 years of qualifying service (50 half-year blocks).
- **Last 12 Months Average Basic:** ₹1,00,000.
- **Dearness Allowance (DA):** 50% (₹50,000). Total Monthly Emoluments = ₹1,50,000.
- **Pension Calculation:**
  - Assured Monthly Pension: $50\% \times ₹1,00,000 = \mathbf{₹50,000/\text{month}}$ + Dearness Relief.
  - Assured Family Pension: $60\% \times ₹50,000 = \mathbf{₹30,000/\text{month}}$ + Dearness Relief.
- **Superannuation Lumpsum Benefit:**
  $$\text{Lumpsum} = 50 \times \left(\frac{₹1,50,000}{10}\right) = 50 \times ₹15,000 = \mathbf{₹7,50,000.00}$$
  *(Received in addition to standard Retirement Gratuity under CCS (Pension) Rules)*.
- **Monthly Government Funding:**
  $$\text{Govt Contribution} = 18.5\% \times ₹1,50,000 = \mathbf{₹27,750/\text{month}}$$
