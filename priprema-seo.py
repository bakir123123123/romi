"""Pokrenuti tek nakon potvrde sadržaja: python priprema-seo.py https://vas-domen.me"""
from pathlib import Path
from urllib.parse import urlparse
from xml.sax.saxutils import escape
import re,sys
if len(sys.argv)!=2: raise SystemExit('Upotreba: python priprema-seo.py https://vas-domen.me')
base=sys.argv[1].rstrip('/'); u=urlparse(base)
if u.scheme not in ('http','https') or not u.netloc or u.query or u.fragment: raise SystemExit('Unesite potpun URL hosting lokacije bez upita ili fragmenta.')
p=Path(__file__).resolve().parent; pages=sorted(p.glob('*.html'))
for f in pages:
 s=f.read_text(encoding='utf-8'); s=re.sub(r'<link rel="canonical"[^>]*>','',s); s=re.sub(r'<meta property="og:url"[^>]*>','',s);s=re.sub(r'(<meta property="og:image" content=")[^"]*?(assets/img/[^\"]+)"',lambda m:m[1]+escape(base)+'/'+m[2]+'"',s); url=escape(base+'/'+f.name);s=s.replace('</head>',f'<link rel="canonical" href="{url}"><meta property="og:url" content="{url}"></head>');f.write_text(s,encoding='utf-8')
(p/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{escape(base+"/"+f.name)}</loc></url>\n' for f in pages)+'</urlset>\n',encoding='utf-8');(p/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n',encoding='utf-8');print('SEO datoteke pripremljene.')
