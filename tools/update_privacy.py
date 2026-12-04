#!/usr/bin/env python3
"""Update privacy.html with plain-English DPDP-compliant privacy policy."""

import re
from pathlib import Path

NEW_MAIN = """<main class="container page-shell">
  <article class="prose-page">
    <p class="eyebrow">Legal</p>
    <h1>Privacy Policy</h1>
    <p class="lead">Last updated: 2026-12-04</p>

    <div class="summary-box" style="padding:16px;border:1px solid var(--border,#e2e8f0);border-radius:8px;margin:16px 0;">
      <h2>Summary</h2>
      <ul>
        <li><strong>No account or login required:</strong> You can use every calculator and guide without signing up or giving us your name, PAN, or phone number.</li>
        <li><strong>Calculator inputs stay in your browser:</strong> Numbers you type into our calculators are processed locally in JavaScript and are never sent to our servers.</li>
        <li><strong>Consent-first analytics and ads:</strong> Google Analytics 4 and Google AdSense are set to denied by default and only load after you choose to allow them.</li>
        <li><strong>You control your choices:</strong> You can accept, reject non-essential cookies, or customize your preferences at any time using the Cookie settings button below.</li>
        <li><strong>Your DPDP Act rights:</strong> Under India's Digital Personal Data Protection (DPDP) Act, you can email us to request access, correction, or erasure of any personal data we hold.</li>
      </ul>
    </div>

    <nav aria-label="Privacy policy sections">
      <ul>
        <li><a href="#what-we-collect">What we collect</a></li>
        <li><a href="#cookies">Cookies and local storage</a></li>
        <li><a href="#adsense-analytics">Google AdSense and Analytics</a></li>
        <li><a href="#calculators">Calculators</a></li>
        <li><a href="#your-rights">Your rights</a></li>
        <li><a href="#dpdp">Your rights under India's DPDP Act</a></li>
        <li><a href="#children">Children</a></li>
        <li><a href="#changes">Changes</a></li>
        <li><a href="#contact">Contact</a></li>
      </ul>
    </nav>

    <h2 id="what-we-collect">1. What we collect</h2>
    <p>Calculatorship does not have user accounts, login forms, or newsletter sign-ups. We do not collect your name, PAN, Aadhaar, bank details, or calculator inputs.</p>
    <ul>
      <li><strong>If you email us:</strong> We receive your email address and whatever message you send so we can reply.</li>
      <li><strong>Server logs:</strong> Like most static websites hosted on Vercel, basic technical request data (such as IP address, browser type, and requested URL) may be processed temporarily for security and delivery.</li>
    </ul>

    <h2 id="cookies">2. Cookies and local storage</h2>
    <p>We use browser storage for your privacy preference, and—only if you consent—Google Analytics and Google AdSense may set cookies.</p>
    <table>
      <thead>
        <tr><th>Name / Key</th><th>Purpose</th><th>Type</th><th>Duration</th><th>Provider</th></tr>
      </thead>
      <tbody>
        <tr><td><code>calc_consent_v2</code></td><td>Stores your cookie consent choice and timestamp</td><td>localStorage (Essential)</td><td>12 months</td><td>Calculatorship (First-party)</td></tr>
        <tr><td><code>_ga</code>, <code>_ga_*</code></td><td>Measures page views and site usage (only if Analytics is accepted)</td><td>Cookie (Analytics)</td><td>Up to 2 years</td><td>Google Analytics 4 (G-0C93Q0VBQP)</td></tr>
        <tr><td>Google AdSense cookies</td><td>Measures ad delivery and shows relevant ads (only if Advertising is accepted; otherwise non-personalised ads are requested)</td><td>Cookie (Advertising)</td><td>Varies by Google</td><td>Google AdSense (ca-pub-7598871729388798)</td></tr>
      </tbody>
    </table>
    <p><button type="button" class="btn btn-secondary btn-sm" data-cookie-settings>Cookie settings</button></p>

    <h2 id="adsense-analytics">3. Google AdSense and Analytics</h2>
    <p>We use Google Consent Mode v2 with defaults set to <code>denied</code>. Google Analytics 4 (<code>G-0C93Q0VBQP</code>) and Google AdSense (<code>ca-pub-7598871729388798</code>) scripts are only loaded after you grant consent for Analytics or Advertising. If you reject Advertising, we request non-personalised ads (<code>requestNonPersonalizedAds = 1</code>).</p>

    <h2 id="calculators">4. Calculators</h2>
    <p>All calculator inputs (such as SIP amount, loan tenure, or income figures) are calculated locally in your browser using JavaScript. They are not sent over the network and are not saved to <code>localStorage</code>.</p>

    <h2 id="your-rights">5. Your rights</h2>
    <p>You can change or withdraw your cookie consent at any time using the <strong>Cookie settings</strong> button on this page or in the footer of any page, or by clearing your browser's <code>localStorage</code> and cookies.</p>

    <h2 id="dpdp">6. Your rights under India's DPDP Act</h2>
    <p>Under India's Digital Personal Data Protection (DPDP) Act, you have the right to request access to, correction of, or erasure of personal data you have shared with us (for example, emails sent to our contact address). We will honour valid access, correction, and erasure requests sent by email.</p>

    <h2 id="children">7. Children</h2>
    <p>Calculatorship is an educational personal-finance website intended for a general audience and is not directed at children under 18. We do not knowingly collect personal data from children.</p>

    <h2 id="changes">8. Changes</h2>
    <p>If we add new tools, change how cookies are used, or update our practices, we will update this page and change the "Last updated" date at the top.</p>

    <h2 id="contact">9. Contact &amp; Grievance Officer</h2>
    <ul>
      <li><strong>Grievance Contact Name:</strong> Tejas Waghmare</li>
      <li><strong>Email:</strong> <a href="mailto:tejascopywrites@gmail.com">tejascopywrites@gmail.com</a></li>
      <li><strong>Location:</strong> Pune, India</li>
    </ul>
  </article>
</main>"""


def main():
    p = Path("privacy.html")
    tpl = p.read_text("utf-8", errors="replace")
    out = re.sub(r"<main\b[^>]*>.*?</main>", NEW_MAIN, tpl, count=1, flags=re.DOTALL | re.IGNORECASE)
    p.write_text(out, "utf-8")
    print("Updated privacy.html")


if __name__ == "__main__":
    main()
