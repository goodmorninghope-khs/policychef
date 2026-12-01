"""data/decks.tsv → index.html 점선면 다섯 카드의 '강연 자료' 접시와 별 꼭짓점 크기.
새 강연 덱이 생기면 decks.tsv에 한 줄 더하고 실행: python3 tools/build_pillars.py"""
import os, re, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEYS = ['sotong', 'minsaeng', 'digital', 'global', 'leader']
SLOTS = 5
decks = {k: [] for k in KEYS}
for line in open(os.path.join(ROOT, 'data/decks.tsv'), encoding='utf-8'):
    if line.startswith('#') or not line.strip():
        continue
    d, title, place, keys, url = [x.strip() for x in line.rstrip('\n').split('\t')]
    for k in keys.split(','):
        decks[k.strip()].append((d, title, place, url))
p = os.path.join(ROOT, 'index.html')
h = open(p, encoding='utf-8').read()
e = html.escape
for k in KEYS:
    ds = sorted(decks[k], reverse=True)
    n = len(ds)
    dots = ''.join(f'<i class="{"f" if i < n else ""}"></i>' for i in range(max(SLOTS, n)))
    label = f'강연 자료 {n}' if n else '첫 접시를 기다립니다'
    items = ''.join(f'<a class="plate" href="{e(u)}" target="_blank" rel="noopener"><time>{e(d)}</time><span>{e(t)}<small>{e(pl)}</small></span></a>' for d, t, pl, u in ds)
    block = f'<!-- plates:{k} --><div class="plates"><div class="meter" aria-label="강연 자료 {n}개">{dots}<span>{label}</span></div>{items}</div><!-- /plates:{k} -->'
    h, c = re.subn(rf'<!-- plates:{k} -->.*?<!-- /plates:{k} -->', block, h, flags=re.S)
    assert c == 1, k
    r = 11 + min(n, SLOTS) * 2
    h, c = re.subn(rf'(<a href="archive.html#{k}" class="node" data-k="{k}"><circle [^>]*?) r="[\d.]+"', rf'\1 r="{r}"', h)
    assert c == 1, k
open(p, 'w', encoding='utf-8').write(h)
print({k: len(v) for k, v in decks.items()})
