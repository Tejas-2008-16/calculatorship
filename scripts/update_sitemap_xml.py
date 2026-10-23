with open('sitemap.xml', 'r', encoding='utf-8') as f:
    content = f.read()

# Update lastmod for index.html and blog.html
content = content.replace(
    '<loc>https://www.calculatorship.in/</loc>\n    <lastmod>2026-10-18</lastmod>',
    '<loc>https://www.calculatorship.in/</loc>\n    <lastmod>2026-10-21</lastmod>'
)
content = content.replace(
    '<loc>https://www.calculatorship.in/blog.html</loc>\n    <lastmod>2026-10-18</lastmod>',
    '<loc>https://www.calculatorship.in/blog.html</loc>\n    <lastmod>2026-10-21</lastmod>'
)

# Add 3 new articles before </urlset>
new_entries = '''  <url>
    <loc>https://www.calculatorship.in/muhurat-trading-2026-diwali-guide-india.html</loc>
    <lastmod>2026-10-21</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>
  <url>
    <loc>https://www.calculatorship.in/how-to-apply-ipo-india-upi-asba-guide.html</loc>
    <lastmod>2026-10-21</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>
  <url>
    <loc>https://www.calculatorship.in/home-loan-balance-transfer-guide-india.html</loc>
    <lastmod>2026-10-21</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>
</urlset>'''

content = content.replace('</urlset>', new_entries)

with open('sitemap.xml', 'w', encoding='utf-8') as f:
    f.write(content)

print("sitemap.xml successfully updated with 3 new URLs and refreshed lastmod.")
