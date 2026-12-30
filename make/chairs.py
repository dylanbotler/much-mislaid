# The hall chairs, and what people left on them. Each chair is 200 wide, with its feet at y=300.
CHAIR = '''<ellipse cx="100" cy="299" rx="84" ry="7" fill="#000" opacity=".16"/>
<path d="M56 180l-5 106h9l6-106zM144 180l5 106h-9l-6-106z" fill="#54301d"/>
<path d="M45 178Q41 100 48 42q1-7 8-7t7 7q-4 70 0 136zM155 178q4-78-3-136-1-7-8-7t-7 7q4 70 0 136z" fill="#7d4728"/>
<path d="M50 44q50-18 100 0v27q-50-16-100 0zM56 104q44-11 88 0v15q-44-11-88 0z" fill="#8f5531"/>
<path d="M46 166h108l16 24H30z" fill="#a5663b"/><path d="M30 190h140v12q-70 7-140 0z" fill="#7d4728"/>
<path d="M34 200h13l-3 100h-9zM166 200h-13l3 100h9z" fill="#7d4728"/><path d="M43 246h114v7H43z" fill="#6a3a21"/>'''

THINGS = {
    'Sunday': ('a torch, switched on', '''<path d="M135 158L330 112v92L135 180z" fill="#fff3a8" opacity=".55"/>
<rect x="58" y="160" width="60" height="19" rx="5" fill="#c8443a"/><path d="M116 160l19-7v33l-19-7z" fill="#8f2d27"/><path d="M133 153h5v33h-5z" fill="#fff3a8"/><rect x="80" y="156" width="15" height="5" rx="2" fill="#f4e6c8"/>'''),
    'Tuesday': ('a hand of cards', '''<g stroke="#b9ad94" stroke-width="1.5" fill="#fffdf6"><rect x="78" y="112" width="44" height="66" rx="5" transform="rotate(-24 100 182)"/><rect x="78" y="112" width="44" height="66" rx="5"/><rect x="78" y="112" width="44" height="66" rx="5" transform="rotate(24 100 182)"/></g>
<g fill="#c8443a"><path id="h" d="M100 162c-24-17-15-32-6-32 4 0 6 4 6 6 0-2 2-6 6-6 9 0 18 15-6 32z" transform="rotate(24 100 182)"/><path d="M89 124q-7-5-4-9t4 1q1-5 4-1t-4 9z"/><path d="M89 124q-7-5-4-9t4 1q1-5 4-1t-4 9z" transform="rotate(-24 100 182)"/></g>'''),
    'Wednesday': ('a hat', '''<path d="M62 172q-2-46 16-49 12-1 22 6 10-7 22-6 18 3 16 49z" fill="#5d6b57"/><path d="M61 158h78l1 14H60z" fill="#2f3a35"/><path d="M38 171q62 -10 124 0 4 12-62 12t-62-12z" fill="#6f7f67"/>'''),
    'Thursday': ('a cup of tea', '''<path d="M88 116q-9-11 0-21t0-21M108 116q-9-11 0-21t0-21" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".75"/>
<ellipse cx="100" cy="179" rx="48" ry="7" fill="#dfeaf0"/><path d="M132 137q25-4 22 13-3 16-29 14" fill="none" stroke="#fdfbf6" stroke-width="7"/><path d="M64 128h72q0 48-26 50H90q-26-2-26-50z" fill="#fdfbf6"/><path d="M65 140h70l-2 9H67z" fill="#4f7f96"/><ellipse cx="100" cy="128" rx="36" ry="6" fill="#a8673a"/>'''),
    'Friday': ('a suitcase', '''<path d="M84 108v-9q0-7 7-7h18q7 0 7 7v9" fill="none" stroke="#3b2a3f" stroke-width="7"/><rect x="48" y="107" width="104" height="73" rx="8" fill="#6b4f7a"/><path d="M66 107h9v73h-9zM125 107h9v73h-9z" fill="#4c3659"/><path d="M48 132h104v4H48z" fill="#3b2a3f"/><rect x="92" y="129" width="16" height="11" rx="2" fill="#e3c46a"/>'''),
    'Saturday': ('nothing on it, and a handbag on the floor beside it', '''<g transform="translate(178 0)"><ellipse cx="22" cy="306" rx="48" ry="6" fill="#000" opacity=".16"/><path d="M0 252q2-48 22-48t22 48" fill="none" stroke="#1f5560" stroke-width="7"/><path d="M4 250q2-16 18-16 15 0 18 16z" fill="#e58aa0"/><path d="M-14 247h72l9 51q1 8-8 8h-74q-9 0-8-8z" fill="#2f7a87"/><path d="M-14 247h72l2 12h-76z" fill="#1f5560"/><circle cx="22" cy="265" r="5" fill="#e3c46a"/></g>'''),
    'Monday': ('nothing on it', ''),
}

def one(day):
    "A chair by itself, to go above a day."
    label, thing = THINGS[day]
    return f'<svg class="chair" viewBox="-80 20 360 295" role="img" aria-label="A hall chair with {label}.">{CHAIR}{thing}</svg>'.replace(' id="h"', '')

def row(view, links=True):
    "All seven against the wall. The last stands a bit apart."
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}" role="group" aria-label="Seven chairs along the wall of a village hall">',
        '<path d="M-3000-3000h7200v3340h-7200z" fill="#efe3c4"/><path d="M-3000 196h7200v144h-7200z" fill="#7fa392"/><path d="M-3000 190h7200v10h-7200z" fill="#5c8171"/><path d="M-3000 328h7200v12h-7200z" fill="#5c8171"/><path d="M-3000 340h7200v900h-7200z" fill="#d0a572"/><path d="M-3000 376h7200v2h-7200zM-3000 424h7200v3h-7200z" fill="#b98d5b"/>']
    for i, (day, (label, thing)) in enumerate(THINGS.items()):
        x = 34 + i * 157 + (42 if day == 'Monday' else 0)
        g = f'<g transform="translate({x} 150) scale(.74)">{CHAIR}{thing}</g>'
        out.append(f'<a href="#{day.lower()}" aria-label="{day}: a chair with {label}">{g}</a>' if links else g)
    return '\n'.join(out).replace(' id="h"', '') + '</svg>'
