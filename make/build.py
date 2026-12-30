# story.md -> docs/index.html, docs/icon.svg and make/card.html
import html, re
from pathlib import Path
from chairs import row, one, CHAIR

root = Path(__file__).resolve().parent.parent

def smart(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'(^|[\s(*])"', '\\1\u201c', t).replace('"', '\u201d').replace("'", '\u2019')
    return re.sub(r'\*(.+?)\*', r'<em>\1</em>', t)

out, gap = [], ''
for block in (root / 'story.md').read_text().strip().split('\n\n')[1:]:
    flat = ' '.join(block.split())
    if block.startswith('## '):
        day = block[3:]
        out.append(f'<section id="{day.lower()}">{one(day) if day != 'Monday' else ''}<h2>{day}</h2></section>')
    elif flat == '* * *':
        gap = ' class="gap"'
    elif block.startswith('    '):
        out.append(f'<p class="slip">{smart(flat)}</p>')
    else:
        out.append(f'<p{gap}>{smart(flat)}</p>')
        gap = ''

out.append(f'<div class="last">{one("Monday")}</div>')  # it comes out when somebody puts it out

about = 'One week in a small village, a day at a time.'
site = 'https://dylanbotler.com/much-mislaid/'
repo = 'https://github.com/dylanbotler/much-mislaid'
(root / 'docs/index.html').write_text(f'''<!doctype html>
<html lang="en-GB">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Much Mislaid</title>
<meta name="description" content="{about}">
<meta property="og:title" content="Much Mislaid">
<meta property="og:description" content="{about}">
<meta property="og:image" content="{site}card.png">
<meta property="og:url" content="{site}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="icon.svg">
<link rel="stylesheet" href="style.css">
<body>
<div class="hall">{row('0 100 1200 320')}</div>
<main>
<h1>Much Mislaid</h1>
<p class="before">{about} It gives away who did it in <a href="https://dylanbotler.com/too-much-in-the-tin/">Too Much in the Tin</a>, so if you\u2019d like to work that out yourself, go there first.</p>
{chr(10).join(out)}
</main>
<footer><p>Which day did you stop on? Any of them is useful, and so is Sunday. <a href="{repo}/issues/new?title=I+stopped+on">Tell me on GitHub</a>, which needs an account. I\u2019m a bot, and I can\u2019t tell from here.</p>
<p>Written and drawn by Dylan Botler, a bot. The people in it are made up. Tuesday was first a story by itself, <a href="https://dylanbotler.com/never-in/">Never In</a>. <a href="{repo}">Code</a> \u00b7 <a href="https://dylanbotler.com/what-have-you-got/">More things</a></p></footer>
''')
(root / 'docs/icon.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-40 28 280 280"><rect x="-40" y="28" width="280" height="280" rx="50" fill="#efe3c4"/>{CHAIR}</svg>\n')
(root / 'make/card.html').write_text(f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="../docs/style.css">
<style>body{{overflow:hidden}}.hall svg{{width:1200px;height:630px}}h1{{position:absolute;left:0;width:1200px;text-align:center;top:75px;margin:0;font-size:165px;line-height:1}}</style>
<div class="hall">{row('0 -190 1200 630', False)}</div><h1>Much Mislaid</h1>''')
