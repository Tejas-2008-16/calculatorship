import re

with open('blog.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update meta description and og:description
content = content.replace(
    'Explore 103 comprehensive, independent financial guides on SIPs, Mutual Funds, Income Tax, PPF, SWP, Home Loans, and Retirement Planning for Indian investors.',
    'Explore 106 comprehensive, independent financial guides on SIPs, Mutual Funds, Income Tax, PPF, SWP, Home Loans, and Retirement Planning for Indian investors.'
)
content = content.replace(
    'Browse 103 independent financial guides on SIPs, mutual funds, income tax, PPF, and retirement planning for Indian investors.',
    'Browse 106 independent financial guides on SIPs, mutual funds, income tax, PPF, and retirement planning for Indian investors.'
)

# 2. Update hero text
content = content.replace(
    '<strong id="total-articles-count" style="color:var(--emerald-dark); font-weight:800;">103</strong>',
    '<strong id="total-articles-count" style="color:var(--emerald-dark); font-weight:800;">106</strong>'
)

# 3. Update category filter pills and counts
old_pills = '<button class="filter-pill-btn active" data-category="All">All (103)</button><button\n\t\t\t\t\tclass="filter-pill-btn" data-category="SIP & Mutual Funds">SIP & Mutual Funds\n\t\t\t\t\t(19)</button><button class="filter-pill-btn"\n\t\t\t\t\tdata-category="Tax & Financial Planning">Tax & Financial Planning (40)</button><button class="filter-pill-btn"\n\t\t\t\t\tdata-category="Retirement & Pension">Retirement & Pension (9)</button><button\n\t\t\t\t\tclass="filter-pill-btn" data-category="Fixed Income & FDs">Fixed Income & FDs\n\t\t\t\t\t(14)</button><button class="filter-pill-btn"\n\t\t\t\t\tdata-category="Personal Finance & Budgeting">Personal Finance & Budgeting\n\t\t\t\t\t(5)</button><button class="filter-pill-btn"\n\t\t\t\t\tdata-category="Goal Planning & Wealth">Goal Planning & Wealth (11)</button><button class="filter-pill-btn"\n\t\t\t\t\tdata-category="Loans & Real Estate">Loans & Real Estate (5)</button>'

# Let's inspect regex for pills to be robust
pills_pattern = r'<div class="blog-filter-pills" id="categoryFilterBar">.*?</div>'
new_pills_html = '''<div class="blog-filter-pills" id="categoryFilterBar">

\t\t\t\t<button class="filter-pill-btn active" data-category="All">All (106)</button><button
\t\t\t\t\tclass="filter-pill-btn" data-category="SIP & Mutual Funds">SIP & Mutual Funds
\t\t\t\t\t(19)</button><button class="filter-pill-btn"
\t\t\t\t\tdata-category="Tax & Financial Planning">Tax & Financial Planning (40)</button><button class="filter-pill-btn"
\t\t\t\t\tdata-category="Retirement & Pension">Retirement & Pension (9)</button><button
\t\t\t\t\tclass="filter-pill-btn" data-category="Fixed Income & FDs">Fixed Income & FDs
\t\t\t\t\t(14)</button><button class="filter-pill-btn"
\t\t\t\t\tdata-category="Personal Finance & Budgeting">Personal Finance & Budgeting
\t\t\t\t\t(5)</button><button class="filter-pill-btn"
\t\t\t\t\tdata-category="Goal Planning & Wealth">Goal Planning & Wealth (13)</button><button class="filter-pill-btn"
\t\t\t\t\tdata-category="Loans & Real Estate">Loans & Real Estate (6)</button>

\t\t\t</div>'''

content = re.sub(pills_pattern, new_pills_html, content, flags=re.DOTALL)

# 4. Update stats line
content = content.replace(
    'Showing <strong id="visible-articles-count" style="color:var(--text-primary);">103</strong> of <span id="total-count-badge">103</span>',
    'Showing <strong id="visible-articles-count" style="color:var(--text-primary);">106</strong> of <span id="total-count-badge">106</span>'
)

# 5. Remove existing NEW badges
# Search for <span style="background:var(--emerald); color:#fff; font-size:0.72rem; font-weight:800; padding:2px 8px; border-radius:4px; text-transform:uppercase; letter-spacing:0.5px;">NEW</span>
badge_pattern = r'<span\s+style="background:var\(--emerald\);\s*color:#fff;\s*font-size:0\.72rem;\s*font-weight:800;\s*padding:2px\s*8px;\s*border-radius:4px;\s*text-transform:uppercase;\s*letter-spacing:0\.5px;">NEW</span>'
content = re.sub(badge_pattern, '', content)

# 6. Prepend the 3 new cards right after:
# <div id="articlesGrid"\s+style="[^"]*">
grid_anchor = '<div id="articlesGrid"\n\t\t\t\tstyle="display:grid; grid-template-columns:repeat(auto-fill, minmax(360px, 1fr)); gap:28px;">'

new_cards_html = grid_anchor + '''
\t\t\t\t<!-- ===== 21 Oct 2026 (New Strategic Releases) ===== -->

\t\t\t\t<article class="calc-link-card article-card-item" data-category="Goal Planning &amp; Wealth"
\t\t\t\t\tdata-desc="muhurat trading 2026 diwali muhurat trading time bse nse timings rules samvat 2083 muhurat trading vs sip closing auction session"
\t\t\t\t\tdata-title="muhurat trading 2026 diwali timings rules should you invest"
\t\t\t\t\tstyle="padding:32px;">
\t\t\t\t\t<div>
\t\t\t\t\t\t<div
\t\t\t\t\t\t\tstyle="display:flex; justify-content:space-between; align-items:center; margin-bottom:14px; gap:8px; flex-wrap:wrap;">
\t\t\t\t\t\t\t<div style="display:flex; align-items:center; gap:8px;">
\t\t\t\t\t\t\t\t<span class="meta-cat">Goal Planning &amp; Wealth</span>
\t\t\t\t\t\t\t\t<span
\t\t\t\t\t\t\t\t\tstyle="background:var(--emerald); color:#fff; font-size:0.72rem; font-weight:800; padding:2px 8px; border-radius:4px; text-transform:uppercase; letter-spacing:0.5px;">NEW</span>
\t\t\t\t\t\t\t</div>
\t\t\t\t\t\t\t<span class="article-date-tag">Published: 21 Oct 2026</span>
\t\t\t\t\t\t</div>
\t\t\t\t\t\th3 style="font-size:1.28rem; font-weight:800; line-height:1.4;"><a
\t\t\t\t\t\t\t\thref="muhurat-trading-2026-diwali-guide-india.html"
\t\t\t\t\t\t\t\tstyle="color:var(--text-primary);">Muhurat Trading 2026: Diwali Timings, Rules &amp; Whether You Should Invest</a></h3>
\t\t\t\t\t\tp
\t\t\t\t\t\t\tstyle="margin:14px 0 22px; font-size:0.98rem; color:var(--text-secondary); line-height:1.65;">
\t\t\t\t\t\t\tOfficial NSE and BSE session timings for Samvat 2083 on 8 Nov 2026, closing auction rules, real settlement obligations, capital gains taxes, and why keeping a steady SIP beats festive hype.</p>
\t\t\t\t\t</div>
\t\t\t\t\t<div
\t\t\t\t\t\tstyle="display:flex; justify-content:space-between; align-items:center; margin-top:auto;">
\t\t\t\t\t\ta class="card-action" href="muhurat-trading-2026-diwali-guide-india.html"
\t\t\t\t\t\t\tstyle="font-size:0.96rem; font-weight:700;">Read Full Guide &rarr;</a>
\t\t\t\t\t\t<span style="font-size:0.85rem; color:var(--text-secondary); font-weight:600;">12 min read</span>
\t\t\t\t\t</div>
\t\t\t\t</article>

\t\t\t\t<article class="calc-link-card article-card-item" data-category="Goal Planning &amp; Wealth"
\t\t\t\t\tdata-desc="how to apply for ipo in india upi asba ipo lot size allotment process listing gain tax retail investor limit sebi t3 timeline"
\t\t\t\t\tdata-title="how to apply for an ipo in india via upi step by step allotment tax"
\t\t\t\t\tstyle="padding:32px;">
\t\t\t\t\t<div>
\t\t\t\t\t\t<div
\t\t\t\t\t\t\tstyle="display:flex; justify-content:space-between; align-items:center; margin-bottom:14px; gap:8px; flex-wrap:wrap;">
\t\t\t\t\t\t\t<div style="display:flex; align-items:center; gap:8px;">
\t\t\t\t\t\t\t\t<span class="meta-cat">Goal Planning &amp; Wealth</span>
\t\t\t\t\t\t\t\t<span
\t\t\t\t\t\t\t\t\tstyle="background:var(--emerald); color:#fff; font-size:0.72rem; font-weight:800; padding:2px 8px; border-radius:4px; text-transform:uppercase; letter-spacing:0.5px;">NEW</span>
\t\t\t\t\t\t\t</div>
\t\t\t\t\t\t\t<span class="article-date-tag">Published: 21 Oct 2026</span>
\t\t\t\t\t\t</div>
\t\t\t\t\t\th3 style="font-size:1.28rem; font-weight:800; line-height:1.4;"><a
\t\t\t\t\t\t\t\thref="how-to-apply-ipo-india-upi-asba-guide.html"
\t\t\t\t\t\t\t\tstyle="color:var(--text-primary);">How to Apply for an IPO in India via UPI: Step-by-Step Guide, Allotment &amp; Tax</a></h3>
\t\t\t\t\t\tp
\t\t\t\t\t\t\tstyle="margin:14px 0 22px; font-size:0.98rem; color:var(--text-secondary); line-height:1.65;">
\t\t\t\t\t\t\tMaster the UPI ASBA application flow in 7 clear steps, understand lot size math, the ₹5 Lakh UPI limit, how oversubscription lotteries work, T+3 listing timelines, and 20% listing gains tax.</p>
\t\t\t\t\t</div>
\t\t\t\t\t<div
\t\t\t\t\t\tstyle="display:flex; justify-content:space-between; align-items:center; margin-top:auto;">
\t\t\t\t\t\ta class="card-action" href="how-to-apply-ipo-india-upi-asba-guide.html"
\t\t\t\t\t\t\tstyle="font-size:0.96rem; font-weight:700;">Read Full Guide &rarr;</a>
\t\t\t\t\t\t<span style="font-size:0.85rem; color:var(--text-secondary); font-weight:600;">14 min read</span>
\t\t\t\t\t</div>
\t\t\t\t</article>

\t\t\t\t<article class="calc-link-card article-card-item" data-category="Loans &amp; Real Estate"
\t\t\t\t\tdata-desc="home loan balance transfer switching saves money breakeven math balance transfer charges calculator switch home loan top up eblr mclr"
\t\t\t\t\tdata-title="home loan balance transfer in india when switching actually saves money breakeven math"
\t\t\t\t\tstyle="padding:32px;">
\t\t\t\t\t<div>
\t\t\t\t\t\t<div
\t\t\t\t\t\t\tstyle="display:flex; justify-content:space-between; align-items:center; margin-bottom:14px; gap:8px; flex-wrap:wrap;">
\t\t\t\t\t\t\t<div style="display:flex; align-items:center; gap:8px;">
\t\t\t\t\t\t\t\t<span class="meta-cat">Loans &amp; Real Estate</span>
\t\t\t\t\t\t\t\t<span
\t\t\t\t\t\t\t\t\tstyle="background:var(--emerald); color:#fff; font-size:0.72rem; font-weight:800; padding:2px 8px; border-radius:4px; text-transform:uppercase; letter-spacing:0.5px;">NEW</span>
\t\t\t\t\t\t\t</div>
\t\t\t\t\t\t\t<span class="article-date-tag">Published: 21 Oct 2026</span>
\t\t\t\t\t\t</div>
\t\t\t\t\t\th3 style="font-size:1.28rem; font-weight:800; line-height:1.4;"><a
\t\t\t\t\t\t\t\thref="home-loan-balance-transfer-guide-india.html"
\t\t\t\t\t\t\t\tstyle="color:var(--text-primary);">Home Loan Balance Transfer in India: When Switching Actually Saves Money (Break-Even Math)</a></h3>
\t\t\t\t\t\tp
\t\t\t\t\t\t\tstyle="margin:14px 0 22px; font-size:0.98rem; color:var(--text-secondary); line-height:1.65;">
\t\t\t\t\t\t\tCalculate your exact break-even month before refinancing. Worked ₹50 Lakh loan math, processing and MODT charges, RBI zero-prepayment penalty rules, internal rate resets, and top-up traps.</p>
\t\t\t\t\t</div>
\t\t\t\t\t<div
\t\t\t\t\t\tstyle="display:flex; justify-content:space-between; align-items:center; margin-top:auto;">
\t\t\t\t\t\ta class="card-action" href="home-loan-balance-transfer-guide-india.html"
\t\t\t\t\t\t\tstyle="font-size:0.96rem; font-weight:700;">Read Full Guide &rarr;</a>
\t\t\t\t\t\t<span style="font-size:0.85rem; color:var(--text-secondary); font-weight:600;">13 min read</span>
\t\t\t\t\t</div>
\t\t\t\t</article>
'''

if grid_anchor in content:
    content = content.replace(grid_anchor, new_cards_html)
else:
    # fallback regex
    content = re.sub(r'(<div id="articlesGrid"[^>]*>)', r'\1' + new_cards_html[len(grid_anchor):], content)

with open('blog.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("blog.html successfully updated with 3 new cards, counts (106), and NEW badges reset.")
