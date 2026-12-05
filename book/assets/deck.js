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
