#!/usr/bin/env python3
"""Static validator for standalone lesson HTML files."""
from __future__ import annotations
import argparse
from html.parser import HTMLParser
from pathlib import Path
import re, sys, subprocess, tempfile

class Parser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=[]; self.hrefs=[]; self.scripts=[]; self._in_script=False; self._script=[]
    def handle_starttag(self, tag, attrs):
        d=dict(attrs)
        if 'id' in d: self.ids.append(d['id'])
        if tag=='a' and d.get('href','').startswith('#'): self.hrefs.append(d['href'][1:])
        if tag=='script' and not d.get('src'):
            self._in_script=True; self._script=[]
    def handle_data(self, data):
        if self._in_script: self._script.append(data)
    def handle_endtag(self, tag):
        if tag=='script' and self._in_script:
            self.scripts.append(''.join(self._script)); self._in_script=False

def validate(path: Path) -> int:
    text=path.read_text(encoding='utf-8')
    p=Parser(); p.feed(text)
    errors=[]; warnings=[]
    duplicates=sorted({x for x in p.ids if p.ids.count(x)>1})
    if duplicates: errors.append('Duplicate IDs: '+', '.join(duplicates))
    missing=sorted({x for x in p.hrefs if x and x not in set(p.ids)})
    if missing: errors.append('Missing internal link targets: '+', '.join(missing))
    if '<meta name="viewport"' not in text and "<meta name='viewport'" not in text:
        warnings.append('No viewport meta tag found.')
    if not re.search(r'@media\s*\(', text): warnings.append('No responsive @media rule found.')
    if p.scripts:
        node=shutil_which('node')
        if node:
            for i,script in enumerate(p.scripts,1):
                with tempfile.NamedTemporaryFile('w',suffix='.js',delete=False,encoding='utf-8') as f:
                    f.write(script); tmp=f.name
                cp=subprocess.run([node,'--check',tmp],capture_output=True,text=True)
                Path(tmp).unlink(missing_ok=True)
                if cp.returncode: errors.append(f'JavaScript block {i}: '+(cp.stderr.strip() or 'syntax error'))
        else: warnings.append('Node is unavailable; JavaScript syntax was not checked.')
    print(f'File: {path}')
    print(f'IDs: {len(p.ids)} | internal links: {len(p.hrefs)} | inline scripts: {len(p.scripts)}')
    for w in warnings: print('WARNING:',w)
    for e in errors: print('ERROR:',e)
    if errors:
        print('RESULT: FAIL'); return 1
    print('RESULT: PASS'); return 0

def shutil_which(cmd):
    import shutil
    return shutil.which(cmd)

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('files',nargs='+',type=Path); args=ap.parse_args()
    sys.exit(max(validate(p) for p in args.files))
