/* =========================================================
   TERNAH — shared site script
   ========================================================= */
document.documentElement.classList.remove('no-js');

/* ---- header border once scrolled ---- */
const hdr = document.getElementById('hdr');
function updateHeader(){ if(hdr) hdr.classList.toggle('scrolled', window.scrollY > 8); }
window.addEventListener('scroll', updateHeader, {passive:true});
updateHeader();

/* ---- mobile menu ---- */
const burger = document.getElementById('burger');
const navlinks = document.getElementById('navlinks');
if(burger && navlinks){
  const setOpen = open => {
    navlinks.classList.toggle('open', open);
    burger.setAttribute('aria-expanded', String(open));
  };
  burger.addEventListener('click', ()=> setOpen(!navlinks.classList.contains('open')));
  navlinks.querySelectorAll('a').forEach(a=> a.addEventListener('click', ()=> setOpen(false)));
  document.addEventListener('click', e=>{
    if(!burger.contains(e.target) && !navlinks.contains(e.target)) setOpen(false);
  });
  document.addEventListener('keydown', e=>{ if(e.key === 'Escape') setOpen(false); });
}

/* ---- mark active nav link (by data-page on <body>) ---- */
(function(){
  const page = document.body.dataset.page;
  document.querySelectorAll('.navlinks a[data-nav]').forEach(a=>{
    a.classList.toggle('active', a.dataset.nav === page);
  });
})();

/* ---- scroll reveal ---- */
(function(){
  const els = document.querySelectorAll('.reveal');
  if(!els.length) return;
  if(!('IntersectionObserver' in window)){ els.forEach(el=>el.classList.add('in')); return; }
  const io = new IntersectionObserver(entries=>{
    entries.forEach(en=>{ if(en.isIntersecting){ en.target.classList.add('in'); io.unobserve(en.target); } });
  },{threshold:.12, rootMargin:'0px 0px -8% 0px'});
  els.forEach(el=>io.observe(el));
})();

/* ---- facts strip: numbers count up the first time they come into view ---- */
(function(){
  const nums = [...document.querySelectorAll('.facts strong')].filter(el => /^\d+$/.test(el.textContent.trim()));
  if(!nums.length || !('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const run = el => {
    const end = +el.textContent, start = performance.now(), dur = 1100;
    const step = now => {
      const k = Math.min(1, (now - start) / dur);
      el.textContent = Math.round(end * (1 - Math.pow(1 - k, 3)));
      if(k < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  const io = new IntersectionObserver(entries => entries.forEach(en => {
    if(en.isIntersecting){ run(en.target); io.unobserve(en.target); }
  }), {threshold:.6});
  nums.forEach(el => io.observe(el));
})();

/* ---- contact form: inline validation, honeypot, endpoint or email fallback ---- */
(function(){
  const form = document.getElementById('contactForm');
  if(!form) return;
  const out = document.getElementById('formMsg');
  const btn = document.getElementById('sendBtn');

  // "Book a demo" links arrive as contact.html?product=<key>
  const product = new URLSearchParams(location.search).get('product');
  if(product){
    form.product.value = product;
    form.need.value = 'demo';
    const names = JSON.parse(form.dataset.products || '{}');
    const label = names[product] || product.replace(/-/g,' ').replace(/\b\w/g, c=>c.toUpperCase());
    if(!form.message.value) form.message.value = `I'd like a demo of ${label}.`;
  }

  const rules = {
    name:    v => v ? '' : 'Please enter your name.',
    email:   v => !v ? 'Please enter your email.' : (/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v) ? '' : 'That email address looks incomplete.'),
    need:    v => v ? '' : 'Please choose what you need.',
    message: v => v ? '' : 'Please tell us a little about what you need.',
  };
  function check(name){
    const el = form.elements[name];
    const msg = rules[name](el.value.trim());
    const wrap = el.closest('.field');
    wrap.classList.toggle('invalid', !!msg);
    el.setAttribute('aria-invalid', msg ? 'true' : 'false');
    document.getElementById(name + '_err').textContent = msg;
    return !msg;
  }
  Object.keys(rules).forEach(n=>{
    const el = form.elements[n];
    el.addEventListener('blur', ()=> { if(el.value.trim()) check(n); });
    el.addEventListener(el.tagName === 'SELECT' ? 'change' : 'input', ()=> { if(el.closest('.field').classList.contains('invalid')) check(n); });
  });

  function show(text, kind){ out.className = kind; out.textContent = text; }

  form.addEventListener('submit', async e=>{
    e.preventDefault();
    const bad = Object.keys(rules).filter(n=> !check(n));
    if(bad.length){ form.elements[bad[0]].focus(); show('Please fix the highlighted fields.', 'bad'); return; }
    if(form.website.value){ show('Thanks — your message has been sent.', 'ok'); form.reset(); return; } // bot

    const v = n => (form.elements[n]?.value || '').trim(); // the home page form has no phone or organisation
    const endpoint = form.getAttribute('action');
    if(endpoint){
      btn.disabled = true;
      show('Sending…', '');
      try{
        const res = await fetch(endpoint, {method:'POST', body:new FormData(form), headers:{'Accept':'application/json'}});
        if(!res.ok) throw new Error(res.status);
        form.reset();
        show(`Thanks, ${v('name') || 'we have it'}. Your message has been sent and we'll reply within one working day.`, 'ok');
      }catch(err){
        show(`Sorry, that didn't go through. Please email ${form.dataset.email} or message us on WhatsApp.`, 'bad');
      }finally{ btn.disabled = false; }
      return;
    }
    // No endpoint configured: open the visitor's email app pre-filled.
    const subject = encodeURIComponent(`New project enquiry from ${v('name')}`);
    const body = encodeURIComponent(
      `Name: ${v('name')}\nEmail: ${v('email')}\nPhone: ${v('phone') || '-'}\nOrganisation: ${v('organisation') || '-'}` +
      `\nNeeds: ${form.need.selectedOptions[0].text}` +
      `${form.product.value ? `\nProduct: ${form.product.value}` : ''}\n\n${v('message')}`);
    show('Your email app should open with the message ready to send. If it does not, email us directly at ' + form.dataset.email + '.', 'ok');
    window.location.href = `mailto:${form.dataset.email}?subject=${subject}&body=${body}`;
  });
})();

/* ---- articles used to open as pop-ups at insights.html#<slug>; send old links to the article page ---- */
(function(){
  const slug = location.hash.slice(1);
  const card = slug && document.querySelector(`[data-slug="${CSS.escape(slug)}"]`);
  if(card) location.replace(card.getAttribute('href'));
})();

/* ---- solutions filter pills ---- */
(function(){
  const bar = document.getElementById('solFilter');
  const grid = document.getElementById('solGrid');
  if(!bar || !grid) return;
  const pills = bar.querySelectorAll('.pill');
  const cards = grid.querySelectorAll('.card[data-filter]');
  pills.forEach(pill=>{
    pill.addEventListener('click', ()=>{
      pills.forEach(p=>{ p.classList.toggle('active', p === pill); p.setAttribute('aria-pressed', String(p === pill)); });
      const filter = pill.dataset.filter;
      cards.forEach(card=>{
        const match = filter === 'all' || card.dataset.filter === filter;
        card.style.transition = 'opacity .3s, transform .3s';
        card.style.opacity = match ? '1' : '0.3';
        card.style.pointerEvents = match ? '' : 'none';
      });
      if(filter !== 'all'){
        const target = grid.querySelector(`.card[data-filter="${filter}"]`);
        if(target){
          target.classList.remove('card-highlight'); void target.offsetWidth; target.classList.add('card-highlight');
          target.scrollIntoView({behavior:'smooth', block:'center'});
        }
      }
    });
  });
})();

/* ---- hero product switcher: tabs, arrow keys, gentle auto-advance ---- */
(function(){
  const root = document.getElementById('showcase');
  if(!root) return;
  const tabs = [...root.querySelectorAll('[role=tab]')];
  const panels = tabs.map(t => document.getElementById(t.getAttribute('aria-controls')));
  let current = 0, auto = !matchMedia('(prefers-reduced-motion: reduce)').matches, paused = false, timer;

  function select(i, focus){
    current = (i + tabs.length) % tabs.length;
    tabs.forEach((t, k) => {
      const on = k === current;
      t.setAttribute('aria-selected', String(on));
      t.tabIndex = on ? 0 : -1;
      panels[k].hidden = !on;
    });
    if(focus) tabs[current].focus();
    schedule();
  }
  function schedule(){
    clearTimeout(timer);
    const running = auto && !paused;
    root.classList.toggle('auto', running);
    if(running){
      // restart the progress line under the active tab so it matches the timer
      const t = tabs[current]; t.classList.remove('tick'); void t.offsetWidth; t.classList.add('tick');
      timer = setTimeout(() => select(current + 1), 9000);  // slides carry a brief, so give time to read it
    }
  }
  function stop(){ auto = false; clearTimeout(timer); root.classList.remove('auto'); }

  tabs.forEach((t, i) => t.addEventListener('click', () => { stop(); select(i); }));
  root.querySelector('[role=tablist]').addEventListener('keydown', e => {
    const moves = {ArrowRight: current + 1, ArrowLeft: current - 1, Home: 0, End: tabs.length - 1};
    if(e.key in moves){ e.preventDefault(); stop(); select(moves[e.key], true); }
  });
  root.addEventListener('mouseenter', () => { paused = true; clearTimeout(timer); });
  root.addEventListener('mouseleave', () => { paused = false; schedule(); });
  root.addEventListener('focusin', () => { paused = true; clearTimeout(timer); });
  root.addEventListener('focusout', e => { if(!root.contains(e.relatedTarget)){ paused = false; schedule(); } });
  schedule();
})();

/* ---- annual navbar greetings and New Year fireworks ---- */
(function(){
  const header = document.getElementById('hdr');
  const nav = header && header.querySelector('.nav');
  const cta = nav && nav.querySelector(':scope > .btn-primary');
  if(!nav || !cta) return;

  const dateParts = new Intl.DateTimeFormat('en-GB', {
    timeZone: 'Africa/Kampala', year: 'numeric', month: 'numeric', day: 'numeric'
  }).formatToParts(new Date()).reduce((parts, part) => {
    if(part.type !== 'literal') parts[part.type] = Number(part.value);
    return parts;
  }, {});

  const month = dateParts.month;
  const day = dateParts.day;
  const year = dateParts.year;
  const season = month === 12 && day >= 24 ? 'christmas'
    : month === 1 && day <= 21 ? 'new-year' : '';
  if(!season) return;

  const greetingText = season === 'christmas' ? 'Merry Christmas' : `Happy New Year ${year}`;
  const actions = document.createElement('div');
  actions.className = `seasonal-nav-actions season-${season}`;
  const greeting = document.createElement('span');
  greeting.className = 'seasonal-nav-greeting';
  greeting.textContent = greetingText;
  nav.insertBefore(actions, cta);
  actions.append(greeting, cta);

  const navlinks = nav.querySelector('#navlinks');
  const mobileCta = navlinks && navlinks.querySelector('.nav-cta-m');
  if(mobileCta){
    const mobileGreeting = document.createElement('span');
    mobileGreeting.className = 'seasonal-mobile-greeting';
    mobileGreeting.textContent = greetingText;
    navlinks.insertBefore(mobileGreeting, mobileCta);
  }

  if(season === 'christmas'){
    const tree = new Image();
    tree.className = 'seasonal-nav-tree';
    tree.alt = 'Christmas tree with a gold star and warm lights';
    tree.decoding = 'async';
    tree.onload = () => nav.insertBefore(tree, actions.nextSibling);
    tree.src = 'assets/img/art/christmas-tree.png';
  }

  if(season !== 'new-year' || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const canvas = document.createElement('canvas');
  canvas.className = 'seasonal-nav-fireworks';
  canvas.setAttribute('aria-hidden', 'true');
  nav.prepend(canvas);
  const ctx = canvas.getContext('2d');
  if(!ctx) return;

  let width = 0;
  let height = 0;
  let frame = 0;
  let nextLaunch = 0;
  let rockets = [];
  let sparks = [];
  const colors = ['#FFD166', '#93C5FD', '#FFFFFF', '#FDBA74'];
  const random = (min, max) => min + Math.random() * (max - min);

  function resize(){
    const bounds = canvas.getBoundingClientRect();
    const ratio = Math.min(window.devicePixelRatio || 1, 1.5);
    width = bounds.width;
    height = bounds.height;
    canvas.width = Math.round(width * ratio);
    canvas.height = Math.round(height * ratio);
    ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
  }

  function launch(){
    const x = random(width * .1, width * .9);
    rockets.push({x, y:height * .62, target:random(height * .08, height * .35), speed:random(1.2, 2), color:colors[Math.floor(Math.random() * colors.length)]});
  }

  function burst(x, y, color){
    const count = Math.round(random(16, 24));
    for(let i = 0; i < count; i++){
      const angle = Math.random() * Math.PI * 2;
      const speed = random(.7, 2.2);
      sparks.push({x, y, vx:Math.cos(angle) * speed, vy:Math.sin(angle) * speed, life:random(26, 42), age:0, radius:random(.8, 1.6), color});
    }
  }

  function animate(now){
    ctx.clearRect(0, 0, width, height);
    if(now >= nextLaunch && width && height){
      launch();
      nextLaunch = now + random(880, 1500);
    }

    rockets = rockets.filter(rocket => {
      rocket.y -= rocket.speed;
      ctx.beginPath();
      ctx.fillStyle = rocket.color;
      ctx.shadowColor = rocket.color;
      ctx.shadowBlur = 6;
      ctx.arc(rocket.x, rocket.y, 1.3, 0, Math.PI * 2);
      ctx.fill();
      ctx.shadowBlur = 0;
      if(rocket.y <= rocket.target){
        burst(rocket.x, rocket.y, rocket.color);
        return false;
      }
      return true;
    });

    sparks = sparks.filter(spark => {
      spark.age++;
      spark.x += spark.vx;
      spark.y += spark.vy;
      spark.vx *= .985;
      spark.vy = spark.vy * .985 + .012;
      ctx.globalAlpha = Math.max(0, 1 - spark.age / spark.life);
      ctx.fillStyle = spark.color;
      ctx.beginPath();
      ctx.arc(spark.x, spark.y, spark.radius, 0, Math.PI * 2);
      ctx.fill();
      ctx.globalAlpha = 1;
      return spark.age < spark.life;
    });
    frame = requestAnimationFrame(animate);
  }

  resize();
  window.addEventListener('resize', resize, {passive:true});
  frame = requestAnimationFrame(animate);
  document.addEventListener('visibilitychange', () => {
    if(document.hidden){
      cancelAnimationFrame(frame);
      frame = 0;
    } else if(!frame){
      frame = requestAnimationFrame(animate);
    }
  });
})();
