import glob
import re

calc_files = sorted(glob.glob('*calculator*.html') + ['index.html', 'lumpsum.html', 'step-up.html', 'goal.html', 'budget-planner.html'])

updated_files = 0
for fpath in set(calc_files):
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    orig = content
    # For rate/cagr/interest/percentage inputs -> inputmode="decimal"
    def repl_rate(m):
        tag = m.group(0)
        if 'inputmode' in tag:
            return tag
        return tag[:-1] + ' inputmode="decimal">'
    
    content = re.sub(r'<input[^>]*type="number"[^>]*id="[^"]*(?:rate|cagr|return|percent|fitment)[^"]*"[^>]*>', repl_rate, content, flags=re.I)
    
    # For amount/principal/salary/tenure/deposit/corpus/withdrawal/period -> inputmode="numeric"
    def repl_num(m):
        tag = m.group(0)
        if 'inputmode' in tag:
            return tag
        return tag[:-1] + ' inputmode="numeric">'
    
    content = re.sub(r'<input[^>]*type="number"[^>]*>', repl_num, content, flags=re.I)
    
    if content != orig:
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(content)
        updated_files += 1

print(f"Added inputmode attributes across {updated_files} calculator files.")
