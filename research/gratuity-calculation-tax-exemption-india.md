# Research: Gratuity Calculation & Tax Exemption India (15/26 Formula Guide)

**Topic:** Payment of Gratuity Act, 1972 & Section 10(10) Tax Exemption Rules  
**Audience:** Indian salaried employees in the organized private sector and corporate employers.  
**System Clock / Review Date:** 24 November 2026  
**Author:** Tejas Waghmare, Founder & Creator of Calculatorship

---

## 1. Statutory Framework & Primary Sources
- **Governing Legislation:** The Payment of Gratuity Act, 1972.
- **Eligibility (Section 4(1)):**
  - Minimum continuous service of **5 years** with the same establishment.
  - Exception: 5-year requirement is waived in the case of death or disablement of the employee.
- **The Statutory 15/26 Formula (Section 4(2)):**
  $$\text{Gratuity} = \frac{15}{26} \times \text{Last Drawn Salary (Basic + DA)} \times \text{Number of Completed Years of Service}$$
  - **The 26-Day Divisor:** Represents official working days in a month (30 calendar days minus 4 Sundays), establishing the statutory daily wage rate.
  - **Rounding Convention:** Service exceeding **6 months is rounded up** to the nearest whole year (e.g. 10 years 7 months = 11 years; 10 years 5 months = 10 years).
- **Tax Exemption under Section 10(10):**
  - **Government Employees:** Entire gratuity received is 100% tax-exempt without ceiling.
  - **Private Sector Employees (Covered under Gratuity Act):** The least of the following three is exempt:
    1. Actual gratuity received from employer;
    2. Statutory calculated gratuity ($\frac{15}{26} \times \text{Last Drawn Salary} \times \text{Years}$);
    3. Statutory maximum ceiling of **₹20,00,000 (₹20 Lakhs)**.

---

## 2. Mathematical Worked Scenario (Verified with Python)
- **Profile:** Private sector employee resigning after **14 years and 8 months** of continuous service.
- **Tenure Rounding:** 14 years and 8 months $\rightarrow$ rounded up to **15 years**.
- **Last Drawn Monthly Salary:** Basic ₹1,10,000 + DA ₹10,000 = **₹1,20,000/month**.
- **Statutory Gratuity Amount:**
  $$\text{Gratuity} = \frac{15}{26} \times ₹1,20,000 \times 15 = 0.576923 \times ₹1,20,000 \times 15 = \mathbf{₹10,38,461.54}$$
- **Tax Liability:**
  - Because ₹10,38,461.54 is below the ₹20,00,000 statutory ceiling, the **entire ₹10,38,461.54 is 100% tax-free** under Section 10(10).
