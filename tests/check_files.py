from pathlib import Path
from html.parser import HTMLParser
class Links(HTMLParser):
    def __init__(self): super().__init__(); self.files=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=='link' and a.get('rel')=='stylesheet': self.files.append(a['href'])
root=Path(__file__).resolve().parents[1]
p=Links();p.feed((root/'index.html').read_text())
assert p.files and all((root/f).is_file() for f in p.files)
assert 'display: grid' in (root/'styles.css').read_text()
print('PASS: local stylesheet references and exercise presence (not visual validation)')
