#!/usr/bin/env python3
"""Verify legal-copy preservation and the deployable static-site contract (stdlib only)."""
import difflib
import hashlib
import json
import re
import subprocess
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ROOT=Path(__file__).resolve().parents[2]
BASE='d2b094ce7df8f2eb196d3bccdd7d7daedd832b1a'
PAGES=['index.html','zh/index.html','support.html','privacy.html','terms.html']

class Page(HTMLParser):
    def __init__(self,text):
        super().__init__(convert_charrefs=True)
        self.tags=[]
        self.feed(text)
    def handle_starttag(self,tag,attrs):
        self.tags.append((tag,dict(attrs)))

def text(html):
    return ' '.join(unescape(re.sub('<[^>]+>',' ',html)).split())

def original(name):
    return subprocess.check_output(['git','show',f'{BASE}:{name}'],cwd=ROOT,text=True)

def legal_body(html):
    start=html.index('<h1>')
    end=html.index('<footer',start) if '<footer' in html[start:] else html.index('</main>',start)
    return text(html[start:end])

results={'baselineCommit':BASE,'legal':{},'pages':{}}
for name in ['privacy.html','terms.html']:
    before=legal_body(original(name))
    after=legal_body((ROOT/name).read_text())
    (ROOT/'docs/review'/f'{name[:-5]}-body-before.txt').write_text(before+'\n')
    (ROOT/'docs/review'/f'{name[:-5]}-body-after.txt').write_text(after+'\n')
    diff=''.join(difflib.unified_diff([before+'\n'],[after+'\n'],fromfile='before',tofile='after'))
    (ROOT/'docs/review'/f'{name[:-5]}-body.diff').write_text(diff)
    assert before==after,f'{name}: legal text changed'
    results['legal'][name]={'unchanged':True,'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(after.encode()).hexdigest(),'comparison':'Remove HTML tags and collapse whitespace; document h1 through Contact, excluding navigation and footer'}

old_answers=re.findall(r'<h3>(.*?)</h3>\s*<p>(.*?)</p>',original('support.html'),re.S)[:8]
new_support=(ROOT/'support.html').read_text()
for question,answer in old_answers:
    assert text(question) in text(new_support),question
    assert text(answer) in text(new_support),question
en=new_support[new_support.index('id="en"'):new_support.index('id="zh"')]
zh=new_support[new_support.index('id="zh"'):]
for section, action, retry in [(en,'Play my recording','Privacy & Voice → Record again'),
                               (zh,'回听我的录音','隐私与声音 → 重新录音')]:
    assert section.count('<h3>') == 9, 'Expected eight original answers plus the 1.1 recording answer'
    assert action in text(section) and retry in text(section)
results['support']={'englishAnswersRetained':8,'answersPerLanguage':9,'recordingHelp':'1.1'}

assets=json.loads((ROOT/'docs/review/asset-provenance.json').read_text())['assets']
records={item['language']:item for item in assets if item['asset']=='record'}
for lang, page, duration in [('en','index.html','65 seconds'),('zh','zh/index.html','65 秒')]:
    html=(ROOT/page).read_text()
    assert '30–40' not in html and '1.0.1' not in html
    assert duration in html.split('<section class="hero">')[1].split('</section>')[0]
    assert duration in html.split('<section class="section faq-section">')[1].split('</section>')[0]
    tags=Page(html).tags
    meta={a.get('name',a.get('property')):a.get('content') for t,a in tags if t=='meta'}
    assert duration in meta['description'] and meta['description']==meta['og:description']
    img=next(a for t,a in tags if t=='img' and 'record-' in a.get('src',''))
    assert img['alt'] and img['src'].endswith(f'record-{lang}-480.webp?v=1.1')
    outputs=records[lang]['outputs']
    assert {o['width'] for o in outputs}=={240,480}
    for item in outputs:
        file=item['file']
        assert f"{file}?v=1.1 {item['width']}w" in img['srcset']
        raw=(ROOT/'assets/images'/file).read_bytes()
        assert raw[8:12]==b'WEBP' and hashlib.sha256(raw).hexdigest()==item['sha256']
results['recording']={'version':'1.1','languages':sorted(records),'verifiedImages':4}

for name in PAGES:
    html=(ROOT/name).read_text()
    page=Page(html)
    tags=page.tags
    html_tag=next(a for t,a in tags if t=='html')
    assert html_tag.get('lang') in ['en','zh-Hans']
    meta={a.get('name',a.get('property')):a.get('content') for t,a in tags if t=='meta'}
    assert len(meta['description'])>35
    assert meta['apple-itunes-app']=='app-id=6794554194, affiliate-data=pt=129105824&ct=web_banner'
    assert all(meta.get('og:'+key) for key in ['title','description','image','url'])
    assert meta['og:image:width']=='1200' and meta['og:image:height']=='630'
    assert not any(t in ['script','iframe','object','embed'] for t,a in tags)
    assert not html.lstrip().startswith('---')
    links=[]
    for tag,a in tags:
        if tag=='img':
            assert 'alt' in a and 'width' in a and 'height' in a
        for attr in ['src','href']:
            value=a.get(attr)
            if not value: continue
            url=urlsplit(value)
            if url.scheme or url.netloc:
                if attr=='src': assert url.scheme=='data',f'External resource: {value}'
                continue
            local=(ROOT/name).parent/url.path
            if not url.path: local=ROOT/name
            if local.is_dir(): local=local/'index.html'
            assert local.is_file(),f'{name}: broken {value}'
            if tag=='a' and url.fragment:
                dest=local.read_text()
                assert f'id="{url.fragment}"' in dest,f'Broken anchor {name}: {value}'
            links.append(value)
    downloads=[a['href'] for t,a in tags if t=='a' and 'apps.apple.com' in a.get('href','')]
    for value in downloads:
        url=urlsplit(value)
        assert url.path=='/app/apple-store/id6794554194'
        assert parse_qs(url.query)=={'pt':['129105824'],'ct':['web_site_zh' if name=='zh/index.html' else 'web_site'],'mt':['8']}
    if name in ['index.html','zh/index.html']:
        assert len(downloads)==2
        alternates={a.get('hreflang') for t,a in tags if t=='link' and a.get('rel')=='alternate'}
        assert {'en','zh-Hans','x-default'}<=alternates
        assert len(re.findall('<details>',html))==4
        assert not re.search(r'(S\$|US\$|\$\d|14\.98|9\.99)',text(html))
        assert html.count('loading="lazy"')==4
    results['pages'][name]={'internalLinksChecked':len(links),'downloadLinks':len(downloads),'smartAppBanner':True,'openGraph':True,'externalPageResources':0}
css=(ROOT/'styles.css').read_text()
assert '@font-face' not in css and '@import' not in css and 'url(' not in css
assert 'prefers-reduced-motion' in css and ':focus-visible' in css
results['runtime']={'javascriptFiles':0,'thirdPartyResources':0,'cookiesOrStorageCode':False,'buildStepRequired':False}
(ROOT/'docs/review/static-checks.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(results,ensure_ascii=False,indent=2))
