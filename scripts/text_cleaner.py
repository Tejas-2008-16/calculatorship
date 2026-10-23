import re
import os
import glob
from bs4 import BeautifulSoup

def clean_text_from_phrases(text):
    # Map banned/hype words to plain informational wording
    replacements = [
        (r'\bdemocratize\b', 'open access to'),
        (r'\bdemocratizing\b', 'opening access to'),
        (r'\bdemocratizes\b', 'opens access to'),
        (r'\bunlock\b', 'calculate'),
        (r'\bunlocking\b', 'calculating'),
        (r'\bunlocks\b', 'calculates'),
        (r'\bcomprehensive\b', 'detailed'),
        (r'\bmasterclass\b', 'guide'),
        (r'\bblueprint\b', 'guide'),
        (r'\bsupercharge\b', 'grow'),
        (r'\bgame-changer\b', 'useful difference'),
        (r'\bin today\'s fast-paced world\b', 'currently'),
        (r'\bnavigate the landscape\b', 'understand the options'),
        (r'\bnavigating the landscape\b', 'understanding the options'),
        (r'\bdelve\b', 'look into'),
        (r'\bdelving\b', 'looking into'),
        (r'\brobust\b', 'clear'),
        (r'\bseamless\b', 'direct'),
        (r'\bseamlessly\b', 'directly'),
        (r'\bleverage\b', 'use'),
        (r'\bleveraging\b', 'using'),
        (r'\bLet us consider\b', 'For example,'),
        (r'\bIt is important to note that\b', 'Note that'),
        (r'\bIt is important to note\b', 'Note that'),
        (r'\bWhether you are [^,\.]* or [^,\.]*,?\b', ''),
        (r'\b100% free\b', 'free'),
        (r'\bzero risk\b', 'low capital risk'),
        (r'\bdestroys\b', 'reduces'),
        (r'\bdestroying\b', 'reducing'),
        (r'\bsilently halves\b', 'can reduce'),
        (r'\bmassive\b', 'substantial'),
        (r'\bGuaranteed\b', 'Fixed'),
        (r'\bguaranteed returns?\b', 'fixed returns'),
        (r'\bBeat the market\b', 'Track equity returns'),
        (r'\bbeating the market\b', 'tracking equity returns'),
        (r'\bThe Smartest\b', 'Understanding'),
        (r'\bthe smartest\b', 'an effective'),
        (r'\bBest\b', 'Comparing'),
        (r'\bbest\b', 'suitable')
    ]
    for pat, rep in replacements:
        text = re.sub(pat, rep, text, flags=re.I)
    return text

print("Text cleaner module loaded.")
