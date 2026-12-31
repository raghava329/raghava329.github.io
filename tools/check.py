"""Check generated local links, image references and CSP-compatible markup."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
R = Path(__file__).resolve().parent.parent
class Reader(HTMLParser):
 def __init__(self):
  super().__init__(convert_charrefs=True); self.refs=[]; self.ids=set(); self.meta=False
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a: self.ids.add(a['id'])
  for k,v in attrs:
   assert k!='style' and not k.startswith('on'), (tag,k)
   if k in ('href','src'): self.refs.append(v)
  if tag=='script': assert a.get('src'), 'Inline script'
  if tag=='meta' and a.get('http-equiv','').lower()=='content-security-policy':
   self.meta=True
   assert "'unsafe-inline'" not in a['content'] and "'unsafe-eval'" not in a['content']
pages={}
for path in [R/'index.html',*sorted((R/'projects').glob('*.html'))]:
 parser=Reader();parser.feed(path.read_text());assert parser.meta,path
 assert 'main-content' in parser.ids,path
 pages[path]=parser
for path,parser in pages.items():
 for ref in parser.refs:
  url=urlsplit(ref)
  if url.scheme:
   assert url.scheme in ('https','mailto'),(path,ref)
   continue
  assert not url.netloc,(path,ref)
  target=(path.parent/unquote(url.path)).resolve() if url.path else path
  assert target.is_relative_to(R) and target.is_file(),(path,ref)
  if url.fragment and target.suffix=='.html':assert url.fragment in pages[target].ids,(path,ref)
 print('PASS',path.relative_to(R))
print(f'PASS: {len(pages)} pages; all local references and anchors exist, no inline scripts/styles/event handlers.')
