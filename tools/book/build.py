# tools/book/src/chNN.html → book/chNN/index.html  (머리말·아래 막대·엔진을 감싼다)
import re, sys, pathlib
root = pathlib.Path(__file__).parent
out_root = root.parents[1] / 'book'  # policychef/tools/book → policychef/book
HEAD = '''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} — 소상공인을 버린 AI</title>
<meta property="og:title" content="{title} — 소상공인을 버린 AI">
<meta property="og:image" content="https://policychef.vercel.app/img/fb-book-cover.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;900&family=Noto+Serif+KR:wght@500;700&family=Yeon+Sung&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/deck.css">
</head>
<body>
<main class="deck" aria-label="{title} 쪽지 묶음">
'''
FOOT = '''</main>
<nav class="nav" aria-label="쪽지 넘기기">
  <a class="home" href="../index.html">목록</a><span class="num"></span><span class="ttl"></span>
  <button class="arr prev" type="button" aria-label="이전">←</button>
  <div class="tape"></div>
  <button class="arr next" type="button" aria-label="다음">→</button>
</nav>
<script src="../assets/deck.js"></script>
<script>
{{
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const won = n => n.toLocaleString('ko-KR');
{script}
}}
</script>
</body>
</html>
'''
for src in sorted((root / 'src').glob('*.html')) if len(sys.argv) < 2 else [root / 'src' / a for a in sys.argv[1:]]:
    t = src.read_text()
    title = re.search(r'<!--title:(.*?)-->', t).group(1).strip()
    body, _, script = t.partition('<!--script-->')
    body = re.sub(r'<!--title:.*?-->\n?', '', body)
    out = out_root / src.stem / 'index.html'; out.parent.mkdir(exist_ok=True)
    out.write_text(HEAD.format(title=title) + body + FOOT.format(script=script.strip()))
    print('built', out.relative_to(out_root), len(re.findall(r'<section class="slide', body)), 'slides')
