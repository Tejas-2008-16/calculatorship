import glob
import re

html_files = sorted(glob.glob('*.html'))
for fpath in html_files:
    with open(fpath, 'r', encoding='utf-8', errors='ignore') as fp:
        c = fp.read()
    
    modified = False
    if 'google-adsense-account' in c:
        c = re.sub(r'<meta[^>]*google-adsense-account[^>]*>', '', c, flags=re.I)
        modified = True
    if 'googlesyndication.com' in c:
        c = re.sub(r'<link[^>]*googlesyndication\.com[^>]*>', '', c, flags=re.I)
        c = re.sub(r'<script[^>]*googlesyndication\.com[^>]*></script>', '', c, flags=re.I)
        modified = True
    
    if modified:
        with open(fpath, 'w', encoding='utf-8') as fp_out:
            fp_out.write(c)
        print(f"Cleaned preconnect/meta in {fpath}")

print("Preconnect and residual meta cleaned.")
