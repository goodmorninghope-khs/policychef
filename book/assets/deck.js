// 쪽지 묶음 엔진: 가로 스크롤 + 아래 '세로 틈' 진행 막대 + #s3 주소
{
  const deck = document.querySelector('.deck');
  const slides = [...deck.querySelectorAll('.slide')];
  const tape = document.querySelector('.tape');
  const num = document.querySelector('.nav .num');
  const ttl = document.querySelector('.nav .ttl');
  const seen = new Set();
  let cur = 0;
  tape.innerHTML = slides.map((s, i) => `<button type="button" aria-label="${i + 1}번 쪽지로"></button>`).join('');
  const bars = [...tape.children];
  const go = (i, smooth = true) => {
    i = Math.max(0, Math.min(slides.length - 1, i));
    deck.scrollTo({ left: i * deck.clientWidth, behavior: smooth ? 'smooth' : 'auto' });
  };
  const mark = i => {
    cur = i; seen.add(i);
    slides.forEach((s, k) => s.classList.toggle('here', k === i));
    bars.forEach((b, k) => { b.classList.toggle('cur', k === i); b.classList.toggle('seen', seen.has(k)); });
    num.textContent = String(i + 1).padStart(2, '0') + ' / ' + slides.length;
    if (ttl) ttl.textContent = slides[i].dataset.t || '';
    const h = '#s' + (i + 1);
    if (location.hash !== h) history.replaceState(null, '', h);
    slides[i].dispatchEvent(new CustomEvent('enter'));
  };
  // 공통 부품: 숫자 올리기, 막대 채우기, 눌러 뒤집기, 단계 드러내기
  const won = n => n.toLocaleString('ko-KR');
  const countUp = el => { const to = +el.dataset.count, d = +(el.dataset.dec || 0), t0 = performance.now();
    const f = t => { const k = Math.min(1, (t - t0) / 1500), v = to * (1 - (1 - k) ** 3); el.textContent = d ? v.toFixed(d) : won(Math.round(v)); if (k < 1) requestAnimationFrame(f); }; requestAnimationFrame(f); };
  slides.forEach(s => s.addEventListener('enter', () => {
    s.querySelectorAll('[data-count]:not(.done)').forEach(el => { el.classList.add('done'); countUp(el); });
    s.querySelectorAll('.bar i[data-w]').forEach(i => i.style.width = i.dataset.w + '%');
  }));
  deck.addEventListener('click', e => {
    const t = e.target.closest('.tap'); if (t) t.classList.toggle('on');
    const b = e.target.closest('[data-step]'); if (!b) return;
    const box = document.querySelector(b.dataset.step), next = box.querySelector('.st:not(.on)');
    if (next) next.classList.add('on'); else box.querySelectorAll('.st').forEach(x => x.classList.remove('on'));
    const left = box.querySelectorAll('.st:not(.on)').length;
    b.dataset.label ??= b.textContent; b.textContent = left ? b.dataset.label : '처음부터';
  });
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) mark(slides.indexOf(e.target)); }), { root: deck, threshold: .6 });
  slides.forEach(s => io.observe(s));
  bars.forEach((b, i) => b.addEventListener('click', () => go(i)));
  document.querySelector('.prev').addEventListener('click', () => go(cur - 1));
  document.querySelector('.next').addEventListener('click', () => go(cur + 1));
  addEventListener('keydown', e => {
    if (e.target.closest('input,textarea')) return;
    if (e.key === 'ArrowRight' || e.key === 'PageDown') { e.preventDefault(); go(cur + 1); }
    if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); go(cur - 1); }
    if (e.key === 'f' || e.key === 'F') document.documentElement.requestFullscreen?.().catch(() => {});
  });
  const fromHash = () => { const m = /^#s(\d+)$/.exec(location.hash); if (m) go(+m[1] - 1, false); };
  addEventListener('hashchange', fromHash);
  addEventListener('resize', () => go(cur, false));
  fromHash(); if (!location.hash) mark(0);
}
