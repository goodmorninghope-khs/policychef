"""data/talks.tsv → talks.html (특강 일지). 실행: python3 tools/build_talks.py"""
import datetime, html, os, re
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WD = "월화수목금토일"
GENERIC = {"특강", "강의", "출연", "연사", "강연", "초청 강연", "키노트", "워크숍 강의"}
esc = html.escape

rows = []
for line in open(os.path.join(ROOT, "data/talks.tsv"), encoding="utf-8"):
    line = line.rstrip("\n")
    if not line.strip() or line.startswith("#"):
        continue
    f = (line.split("\t") + [""] * 12)[:12]
    d, kind, host, aud, title, place, img, cap, quote, yt, deck, news = [x.strip() for x in f]
    if host == "주최 확인 중":
        host = ""
    p = [int(x) for x in d.split(".")]
    key = tuple(p + [0] * (3 - len(p)))
    wd = WD[datetime.date(*p).weekday()] if len(p) == 3 else ""
    md = f"{p[1]}.{p[2]}" if len(p) == 3 else f"{p[1]}월"
    if title in GENERIC and host:
        title, host = host, ""
    rows.append(dict(d=d, key=key, y=p[0], md=md, wd=wd,
                     kind=kind, host=host, aud=aud, title=title, place=place,
                     img=img, cap=cap, quote=quote, yt=yt, deck=deck, news=news))
rows.sort(key=lambda r: r["key"])
_seen = {}
for r in rows:
    base = "t" + "".join(f"{x:02d}" if i else str(x) for i, x in enumerate(r["key"]) if x)
    _seen[base] = _seen.get(base, 0) + 1
    r["aid"] = base if _seen[base] == 1 else f"{base}-{_seen[base]}"
years = OrderedDict()
for r in rows:
    years.setdefault(r["y"], []).append(r)

done = [r for r in rows if r["kind"] != "예정"]
photos = [r for r in rows if r["img"]]
maxn = max(sum(1 for r in v if r['kind']!='예정') for v in years.values())

def figure(r, cls=""):
    alt = r['cap'] or r['title']
    return (f'<figure class="tf {cls}"><img src="img/{esc(r["img"])}" alt="{esc(alt)}" loading="lazy">'
            f'<figcaption><b>{esc(r["d"])}</b> {esc(r["cap"] or r["title"])}</figcaption></figure>')

def item(r):
    meta = " · ".join(esc(x) for x in [r["host"], r["aud"], r["place"]] if x)
    badge = f'<span class="k{" soon" if r["kind"]=="예정" else ""}">{esc(r["kind"])}</span> '
    if r["quote"].startswith("말:"):
        q = f'<p class="q">“{esc(r["quote"][2:])}”</p>'
    elif r["quote"]:
        q = f'<p class="note">{esc(r["quote"])}</p>'
    else:
        q = ""
    if r["yt"]:
        meta += (" · " if meta else "") + f'<a class="yt" href="https://www.youtube.com/watch?v={esc(r["yt"])}" target="_blank" rel="noopener">▶ 영상</a>'
    if r["deck"]:
        meta += (" · " if meta else "") + f'<a class="deck" href="{esc(r["deck"])}" target="_blank" rel="noopener">강연 자료 ↗</a>'
    if r["news"]:
        meta += (" · " if meta else "") + f'<a class="deck" href="{esc(r["news"])}" target="_blank" rel="noopener">기사 ↗</a>'
    wd = f"<small>{r['wd']}</small>" if r["wd"] else ""
    return (f'<li class="t{" has-img" if r["img"] else ""}" id="{r["aid"]}"><div class="dt">{esc(r["md"])}{wd}</div>'
            f'<div><h3>{badge}{esc(r["title"])}</h3><p class="m">{meta}</p>{q}</div></li>')

bars = "".join(
    f'<a class="bar" href="#y{y}" style="--h:{max(6, round(sum(1 for r in v if r["kind"]!="예정") / maxn * 100))}%">'
    f'<span class="n">{sum(1 for r in v if r["kind"]!="예정")}</span><span class="b"></span><span class="yr">{str(y)[2:]}</span></a>'
    for y, v in years.items())

order = (
    "event/kosa-forum-2026.jpg", "event/semas-lecture-2026.jpg", "event/bangjeonghwan-lecture-2026.jpg", "talks/gwangju-seogu-2026.jpg",
    "talks/gwangju-kyungchong-2023.jpg", "life/lecture-daejeon-2017.jpg",
    "event/sodam-concert-2026.jpg", "talks/assembly-delivery-2024.jpg")
mosaic_pick = sorted([r for r in photos if r["img"] in order], key=lambda r: order.index(r["img"]))
mosaic = "".join(figure(r) for r in mosaic_pick)

sections = []
for y, v in years.items():
    ph = [r for r in v if r["img"]]
    strip = f'<div class="strip n{min(len(ph),3)}">{"".join(figure(r) for r in ph)}</div>' if ph else ""
    sections.append(
        f'<section class="yr-sec" id="y{y}"><header class="yh"><h2>{y}</h2>'
        f'<span>{sum(1 for r in v if r["kind"]!="예정")}자리{(" · 예정 " + str(sum(1 for r in v if r["kind"]=="예정"))) if any(r["kind"]=="예정" for r in v) else ""}</span></header>{strip}<ol class="tl">{"".join(item(r) for r in v)}</ol></section>')

nav_links = '<a href="index.html#road"><svg class="ni" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v18M12 5h6l2 2-2 2h-6M12 11H6l-2 2 2 2h6"/></svg><span>길</span></a><a href="index.html#ttam"><svg class="ni" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 6.5C10 5 7 4.5 3.5 5v13c3.5-.5 6.5 0 8.5 1.5 2-1.5 5-2 8.5-1.5V5C17 4.5 14 5 12 6.5z"/><path d="M12 6.5v13"/></svg><span>이야기</span></a><a href="talks.html" aria-current="page"><svg class="ni" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21M8.5 21h7"/></svg><span>특강 일지</span></a><a href="index.html#pillars"><svg class="ni" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="4.5" cy="12" r="1.8" fill="currentColor"/><path d="M8.5 12h4.5"/><rect x="15.5" y="7.5" width="6" height="9" rx="1.2"/></svg><span>점선면</span></a><a href="index.html#youtube"><svg class="ni" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10.5 9.2v5.6L15 12z" fill="currentColor"/></svg><span>영상</span></a><a href="index.html#contact" class="nl-cta"><svg class="ni" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="M4 7l8 6 8-6"/></svg><span>강연 문의</span></a>'

first, last = rows[0]["y"], rows[-1]["y"]
page = f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="정책셰프 김현성 특강 일지. {first}년부터 공무원·소상공인·학부모·학생 앞에서 나눈 {len(done)}번의 강연·토론 기록.">
<meta property="og:title" content="특강 일지 · 정책셰프 김현성">
<meta property="og:description" content="{first}–{last}, 테이블 건너편에서 시작한 {len(done)}번의 이야기.">
<meta property="og:image" content="https://policychef.vercel.app/img/event/bangjeonghwan-lecture-2026.jpg">
<meta property="og:url" content="https://policychef.vercel.app/talks.html">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://policychef.vercel.app/talks.html">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<title>특강 일지 · 정책셰프 김현성</title>
<style>html{{color-scheme:light}}body{{margin:0}}img{{max-width:100%}}[hidden]{{display:none!important}}</style>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@400;600;800&family=Noto+Sans+KR:wght@400;500;600;700&family=IBM+Plex+Mono:wght@500&display=swap">
<link rel="stylesheet" href="style.css">
<style>
.lg-head{{padding-block:56px 20px;display:grid;gap:14px}}
.lg-head h1{{font-family:var(--display);font-weight:800;font-size:clamp(40px,8vw,84px);margin:0;line-height:1;letter-spacing:-.04em}}
.lg-head p{{margin:0;color:var(--ink-soft);max-width:58ch;font-size:17px;line-height:1.7;word-break:keep-all}}
.stats{{display:flex;flex-wrap:wrap;gap:8px 28px;font-family:var(--mono);font-size:13px;color:var(--ink-soft)}}
.stats b{{font-family:var(--display);font-size:30px;color:var(--ink);margin-right:4px}}
.mosaic{{display:grid;grid-template-columns:repeat(6,1fr);grid-auto-rows:140px;gap:6px;margin:28px 0 8px}}
.mosaic .tf{{margin:0;position:relative;overflow:hidden;grid-column:span 2}}
.mosaic .tf:nth-child(1){{grid-column:span 4;grid-row:span 2}}
.mosaic .tf:nth-child(2){{grid-row:span 2}}
.mosaic .tf img{{width:100%;height:100%;object-fit:cover;display:block}}
.mosaic figcaption{{position:absolute;inset:auto 0 0 0;padding:18px 10px 8px;font-size:12px;color:#fff;background:linear-gradient(transparent,rgba(0,0,0,.65));word-break:keep-all}}
.bars{{display:flex;align-items:flex-end;gap:6px;height:150px;margin:36px 0 0;padding-bottom:4px;border-bottom:1px solid var(--rule)}}
.bar{{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%;text-decoration:none;color:var(--ink-soft)}}
.bar .b{{width:100%;height:var(--h);background:var(--teal);opacity:.8;border-radius:3px 3px 0 0}}
.bar:hover .b{{opacity:1;background:var(--coral)}}
.bar .n{{font-family:var(--mono);font-size:12px;margin-bottom:4px;color:var(--ink)}}
.bar .yr{{font-family:var(--mono);font-size:11px;margin-top:6px;position:relative;top:22px;height:0}}
.bars-note{{font-size:12px;color:var(--ink-soft);margin:30px 0 0}}
.yr-sec{{padding-top:56px;scroll-margin-top:24px}}
.yh{{display:flex;align-items:baseline;justify-content:space-between;border-bottom:2px solid var(--ink);padding-bottom:8px;margin-bottom:18px}}
.yh h2{{margin:0;font-family:var(--display);font-weight:800;font-size:clamp(48px,9vw,96px);line-height:.9;letter-spacing:-.05em}}
.yh span{{font-family:var(--mono);font-size:13px;color:var(--ink-soft)}}
.strip{{display:grid;gap:8px;margin-bottom:14px}}
.strip.n2{{grid-template-columns:1fr 1fr}} .strip.n3{{grid-template-columns:repeat(3,1fr)}}
.strip .tf{{margin:0}}
.strip .tf img{{width:100%;aspect-ratio:16/10;object-fit:cover;display:block;background:var(--paper-2)}}
.strip.n1 .tf img{{aspect-ratio:2/1}}
.strip figcaption{{font-size:13px;color:var(--ink-soft);padding-top:6px;word-break:keep-all}}
.strip figcaption b{{font-family:var(--mono);font-weight:500;color:var(--ink);margin-right:4px}}
.tl{{list-style:none;margin:0;padding:0}}
.t{{display:grid;grid-template-columns:72px 1fr;gap:4px 18px;padding:13px 0;border-bottom:1px solid var(--rule)}}
.t{{scroll-margin-top:80px}}
.t:target{{background:var(--paper-2)}}
.t .dt{{font-family:var(--mono);font-size:14px;color:var(--ink);font-variant-numeric:tabular-nums;padding-top:2px}}
.t .dt small{{display:block;font-size:11px;color:var(--ink-soft)}}
.t h3{{margin:0;font-size:16px;font-weight:600;line-height:1.55;word-break:keep-all}}
.t .k{{display:inline-block;font-size:11px;font-weight:600;color:var(--teal);border:1px solid currentColor;border-radius:999px;padding:0 7px;margin-right:8px;vertical-align:2px;line-height:18px}}
.t .k.soon{{color:#fff;background:var(--coral);border-color:var(--coral)}}
.t .m{{margin:3px 0 0;font-size:13px;color:var(--ink-soft);word-break:keep-all}}

.t .yt{{color:var(--coral);font-weight:600;text-decoration:none;white-space:nowrap}}
.t .note{{margin:6px 0 0;font-size:14px;color:var(--ink-soft)}}
.t .q{{margin:6px 0 0;font-family:var(--display);font-size:16px;color:var(--ink)}}
.t.has-img .dt::after{{content:"●";display:block;font-size:8px;color:var(--coral);margin-top:4px}}
.lg-note{{margin:56px 0 0;padding:18px 20px;background:var(--paper-2);font-size:14px;line-height:1.7;color:var(--ink-soft);word-break:keep-all}}
@media (max-width:720px){{.mosaic{{grid-template-columns:1fr 1fr;grid-auto-rows:120px}}.mosaic .tf,.mosaic .tf:nth-child(2){{grid-column:span 1;grid-row:span 1}}.mosaic .tf:nth-child(1){{grid-column:span 2;grid-row:span 2}}
.strip.n2,.strip.n3{{grid-template-columns:1fr 1fr}}.t{{grid-template-columns:56px 1fr}}.bars{{gap:3px}}}}
</style>
</head>
<body>
<nav class="topnav" aria-label="섹션">
  <div class="wrap navin">
    <a class="brand" href="index.html"><span class="b-pre">정책셰프 </span>김현성<i>.</i></a>
    <div class="links">{nav_links}</div>
    <a class="nav-cta" href="index.html#contact">강연 문의 →</a>
    <button class="burger" type="button" aria-label="메뉴 열기" aria-expanded="false" aria-controls="mmenu"><span></span></button>
  </div>
  <div class="mmenu" id="mmenu" hidden>
    {nav_links}<a class="cta" href="index.html#contact">강연 문의 →</a>
  </div>
</nav>

<div class="wrap">
<header class="lg-head">
  <div class="studio">특강 일지 · {first}–{last}</div>
  <h1>말하러 간 자리들</h1>
  <p>서울시청 교육장에서 산림청 수목원, 국회 간담회실, 광주 조찬포럼, 골목 사장님들의 아카데미와 학부모 교실까지. 공무원, 사장님, 학부모, 학생 앞에서 나눈 이야기를 날짜순으로 적었습니다.</p>
  <div class="stats"><span><b>{len(done)}</b>자리</span><span><b>{len(years)}</b>해</span><span><b>{len(photos)}</b>장면</span></div>
</header>

<div class="mosaic">{mosaic}</div>

<div class="bars" aria-label="해마다 강연 수">{bars}</div>
<p class="bars-note">해마다 선 자리 수. 막대를 누르면 그해로 갑니다. 2020–2025년은 기관 메일을 쓰던 때라 기록이 덜 모였습니다.</p>

{"".join(sections)}

<p class="lg-note">메일, 강의안, 현장 사진을 맞춰 정리한 기록입니다. 날짜를 확인 중인 자리는 달까지만 적었고, 빠진 자리는 페이스북 기록으로 계속 채워 갑니다. <span style="color:var(--coral)">●</span> 표시는 현장 사진이 있는 자리입니다.</p>
</div>

<footer>
  <div class="sig">뜻과 땀으로 짓는 <em>때</em></div>
  <p>뜻땀때 스튜디오 · © 2026 김현성</p>
</footer>
<script src="site.js"></script>
</body>
</html>
"""
open(os.path.join(ROOT, "talks.html"), "w", encoding="utf-8").write(page)
print("talks.html", len(rows), "rows", len(done), "done", len(photos), "photos", list(years.keys()))
