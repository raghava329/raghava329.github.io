# Rebuilds index.html and projects/*.html from tools/content.json.  Run:  python tools/build.py   (from the site folder)
import json, re, html, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(os.path.join(R, 'tools', 'content.json'), encoding='utf8'))
e = html.escape
def fx(t):
    t = e(t)
    for a, b in [('tan(gamma/2) = cos(alpha) tan(q/2)', 'tan(γ/2) = cos α tan(q/2)'), ('V = 1/2 K n(n-1)(q^2 + gamma^2) and T = 1/2 I_eff q_dot^2', 'V = ½ K n(n−1)(q² + γ²) and T = ½ I<sub>eff</sub> q̇²'),
                 ('alpha = 70 deg', 'α = 70°'), ('1e-12', '10<sup>-12</sup>'), ('1e-5 s', '10<sup>-5</sup> s'), ('1.833e-5 kg m^2', '1.833×10<sup>-5</sup> kg m²'), ('2x2', '2×2'), ('3x3', '3×3'), ('4x4', '4×4'), ('6x6', '6×6'),
                 ('n x n', 'n×n'), ('N m', 'N·m'), ('k = 0.0525 N·m/rad', 'k = 0.0525 N·m/rad'), (' x ', ' × '), ('q^2', 'q²'), (' - ', ' – ')]:
        t = t.replace(a, b)
    return t
def dates(t): return e(t).replace(' - ', ' – ')
def page(title, body, p, nav_home):
    pre = '' if p == 0 else '../'
    n = d['site']
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="Portfolio of {e(n['name'])}, {e(n['tagline'])}.">
<link rel="stylesheet" href="{pre}assets/css/style.css"></head><body>
<header class="top"><a class="brand" href="{pre}index.html">{e(n['name'])}</a><nav><a href="{pre}index.html#about">About</a><a href="{pre}index.html#projects">Projects</a><a href="{pre}index.html#leadership">Leadership</a><a href="{pre}index.html#skills">Skills</a><a href="{pre}index.html#contact">Contact</a></nav></header>
<main>{body}</main><footer>{e(n['name'])} · IIT Jodhpur</footer></body></html>'''
def media(m, pre):
    return f'<figure><a href="{pre}assets/{m["file"]}"><img src="{pre}assets/{m["file"]}" alt="{e(m["alt"])}" loading="lazy"></a><figcaption>{fx(m["caption"])}</figcaption></figure>'
def vid(v, pre):
    return f'<figure><video controls preload="none" muted playsinline src="{pre}assets/{v["file"]}"></video><figcaption>{fx(v["caption"])}</figcaption></figure>'
DOCS = {'miura': [('Formulas, n×n', 'documents/miura_formulas_nxn.pdf'), ('Formulas, 2×2', 'documents/miura_formulas_2x2.pdf'), ('Formulas, 3×3', 'documents/miura_formulas_3x3.pdf'), ('Closure verification', 'documents/miura_closure_verification.pdf')]}
for pr in d['projects']:
    docs = [(os.path.basename(x).replace('_', ' ').replace('.pdf', ''), x) for x in pr.get('documents', [])] + DOCS.get(pr['id'], [])
    b = f'<a class="back" href="../index.html#projects">← All projects</a><h1>{fx(pr["title"])}</h1><p class="lead">{fx(pr["role"])}</p><p class="meta">{dates(pr["dates"])} · {e(", ".join(pr["tools"]))}</p><div class="col"><p>{fx(pr["summary"])}</p>'
    b += '<ul>' + ''.join(f'<li>{fx(x)}</li>' for x in pr['bullets']) + '</ul>'
    if 'table' in pr:
        t = pr['table']; b += '<div class="wrap"><table><tr>' + ''.join(f'<th>{e(h)}</th>' for h in t['header']) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{e(c)}</td>' for c in r) + '</tr>' for r in t['rows']) + '</table></div>'
    b += '</div>'
    if docs: b += '<p class="docs">' + ''.join(f'<a href="../assets/{u}">{e(l)} (PDF)</a>' for l, u in docs) + '</p>'
    if pr.get('media'): b += '<section><h2>Figures</h2><div class="grid">' + ''.join(media(m, '../') for m in pr['media']) + '</div></section>'
    if pr.get('videos'): b += '<section><h2>Animations</h2><div class="grid">' + ''.join(vid(v, '../') for v in pr['videos']) + '</div></section>'
    open(os.path.join(R, 'projects', pr['id'] + '.html'), 'w', encoding='utf8').write(page(pr['title'] + ' | ' + d['site']['name'], b, 1, 0))
a = d['about']; n = d['site']
b = f'<h1>{e(n["name"])}</h1><p class="lead">{e(n["tagline"])}. CPI {e(n["cpi"])}.</p>'
b += f'<section id="about"><h2>About</h2><div class="col"><p>{e(a["text"])}</p><ul>' + ''.join(f'<li>{e(x)}</li>' for x in a['interests']) + '</ul></div></section>'
b += '<section id="projects"><h2>Projects</h2><div class="list">' + ''.join(f'<a class="row" href="projects/{p["id"]}.html"><h3>{fx(p["title"])}</h3><p class="meta">{dates(p["dates"])} · {fx(p["role"])}</p><p class="sum">{fx(p["summary"])}</p></a>' for p in d['projects']) + '</div></section>'
b += '<section id="leadership"><h2>Leadership and activities</h2><div class="wrap"><table>' + ''.join(f'<tr><td><b>{fx(l["role"])}</b>, {fx(l["org"])}<br><span class="tags">{fx(l["text"])}</span></td><td style="white-space:nowrap">{dates(l["dates"])}</td></tr>' for l in d['leadership']) + '</table></div></section>'
b += '<section id="skills"><h2>Education and skills</h2><dl class="edu">' + ''.join(f'<dt>{e(x["what"])}<br><span class="tags">{e(x["score"])}</span></dt><dd>{e(x["year"]).replace(" - "," – ")}</dd>' for x in d['education']) + '</dl><div class="skills" style="margin-top:22px">' + ''.join(f'<b>{e(k)}</b><span>{e(v)}</span>' for k, v in d['skills'].items()) + '</div></section>'
c = d['contact']
b += f'<section id="contact"><h2>Contact</h2><p>{e(c["phone"])}<br><a href="mailto:{e(c["email"])}">{e(c["email"])}</a><br><a href="{e(c["linkedin"])}">linkedin.com/in/chittanoor-sriraghava</a></p><p class="docs">' + ''.join(f'<a href="{x["file"].replace("documents/","assets/documents/")}">{e(x["label"])} (PDF)</a>' for x in d['documents']) + '</p></section>'
open(os.path.join(R, 'index.html'), 'w', encoding='utf8').write(page(n['title'], b, 0, 1))
print('built', len(d['projects']) + 1, 'pages')
