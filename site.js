// 공통: 모바일 메뉴, 스크롤 등장
(()=>{
  const b=document.querySelector('.burger'), m=document.getElementById('mmenu');
  if(b&&m){
    const set=o=>{m.hidden=!o;b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'메뉴 닫기':'메뉴 열기')};
    b.addEventListener('click',()=>set(m.hidden));
    m.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>set(false)));
    document.addEventListener('keydown',e=>{if(e.key==='Escape')set(false)});
  }
  const els=document.querySelectorAll('.reveal');
  if(!els.length)return;
  if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches){els.forEach(e=>e.classList.add('visible'));return}
  document.documentElement.classList.add('js-reveal');
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('visible');io.unobserve(e.target)}}),{threshold:.06,rootMargin:'0px 0px -30px 0px'});
  els.forEach(e=>io.observe(e));
})();

// 첫 화면 사진 넘김: 5초마다 한 장(신년 카드 영상은 한 바퀴 14.4초), 움직임 줄이기 설정이면 멈춤. 다음 장만 미리 받는다
(()=>{
  const box=document.querySelector('.hero2-media'); if(!box)return;
  const imgs=[...box.querySelectorAll('.slides>*')], ticks=[...box.querySelectorAll('.ticks i')];
  const y=box.querySelector('.hero2-cap .y'), t=box.querySelector('.hero2-cap .t');
  if(imgs.length<2||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  const load=n=>{const im=imgs[n%imgs.length];if(im.dataset.src){im.src=im.dataset.src;delete im.dataset.src}};
  const film=e=>e.tagName==='VIDEO', dur=e=>film(e)?14400:5000;
  load(1);
  let i=0, timer;
  const show=n=>{
    imgs[i].classList.remove('on'); ticks[i]&&ticks[i].classList.replace('on','done');
    i=n%imgs.length;
    if(i===0)ticks.forEach(k=>k.classList.remove('done','on'));
    imgs[i].classList.add('on'); load(i+1);
    box.classList.toggle('is-ny',film(imgs[i])); imgs.filter(film).forEach(v=>{if(v===imgs[i]){v.currentTime=0;v.play().catch(()=>{})}else v.pause()});
    if(ticks[i]){ticks[i].classList.remove('done');void ticks[i].offsetWidth;ticks[i].classList.add('on')}
    y.textContent=imgs[i].dataset.y; t.textContent=imgs[i].dataset.cap;
  };
  let paused=false;
  const run=()=>{clearTimeout(timer);if(!paused)timer=setTimeout(()=>{show(i+1);run()},dur(imgs[i]))};
  document.addEventListener('visibilitychange',()=>document.hidden?clearTimeout(timer):run());
  const pb=box.querySelector('.slide-pause');
  if(pb){pb.hidden=false;pb.addEventListener('click',()=>{
    paused=!paused;box.classList.toggle('paused',paused);pb.setAttribute('aria-pressed',paused);
    pb.setAttribute('aria-label',paused?'사진 넘김 다시 시작':'사진 넘김 멈추기');
    if(film(imgs[i]))paused?imgs[i].pause():imgs[i].play().catch(()=>{});
    paused?clearTimeout(timer):run();
  })}
  run();
})();
