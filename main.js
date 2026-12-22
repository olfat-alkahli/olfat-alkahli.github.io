(function () {
  'use strict';
  var doc = document.documentElement;
  doc.classList.add('js');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var rtl = doc.dir === 'rtl';
  function $(s, c) { return (c || document).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); }

  // ---------- loader (first page of the session only)
  var seen = false;
  try { seen = sessionStorage.getItem('ok-seen') === '1'; sessionStorage.setItem('ok-seen', '1'); } catch (e) {}
  if (seen || reduce) { doc.classList.add('no-loader', 'is-loaded'); }
  else {
    var done = function () { setTimeout(function () { doc.classList.add('is-loaded'); }, 900); };
    if (document.readyState === 'complete') done(); else window.addEventListener('load', done);
    setTimeout(function () { doc.classList.add('is-loaded'); }, 3500); // safety
  }

  // ---------- header, progress, back-to-top
  var hdr = $('.hdr'), bar = $('.progress'), top = $('.totop'), lastY = 0;
  var fixedHdr = hdr && hdr.classList.contains('is-fixed');
  function onScroll() {
    var y = window.scrollY, max = document.documentElement.scrollHeight - innerHeight, p = max > 0 ? y / max : 0;
    if (!fixedHdr) hdr.classList.toggle('is-solid', y > 40);
    hdr.classList.toggle('is-hidden', y > 500 && y > lastY + 4 && !$('.nav.is-open'));
    if (y < lastY - 4 || y < 500) hdr.classList.remove('is-hidden');
    lastY = y;
    if (bar) bar.style.setProperty('--p', p.toFixed(4));
    if (top) { top.style.setProperty('--p', p.toFixed(4)); top.classList.toggle('show', y > 600); }
    timeline();
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  if (top) top.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); });

  // ---------- mobile menu
  var burger = $('.burger'), nav = $('.nav');
  if (burger) {
    burger.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      burger.setAttribute('aria-expanded', open); hdr.classList.add('is-solid');
    });
    nav.addEventListener('click', function (e) { if (e.target.tagName === 'A') { nav.classList.remove('is-open'); burger.setAttribute('aria-expanded', false); } });
  }

  // ---------- active nav link
  var links = $$('.nav a[href^="#"]');
  if (links.length && 'IntersectionObserver' in window) {
    var secIO = new IntersectionObserver(function (es) {
      es.forEach(function (en) {
        if (en.isIntersecting) links.forEach(function (a) { a.classList.toggle('is-active', a.getAttribute('href') === '#' + en.target.id); });
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    links.forEach(function (a) { var s = document.getElementById(a.getAttribute('href').slice(1)); if (s) secIO.observe(s); });
  }

  // ---------- hero slideshow
  var slides = $$('.slide'), si = 0;
  if (slides.length) {
    slides[0].classList.add('is-on');
    if (!reduce && slides.length > 1) setInterval(function () {
      slides[si].classList.remove('is-on'); si = (si + 1) % slides.length;
      void slides[si].offsetWidth; slides[si].classList.add('is-on');
    }, 6500);
  }

  // ---------- rotating roles
  var rots = $$('.rot-item'), ri = 0;
  if (rots.length > 1 && !reduce) setInterval(function () {
    var cur = rots[ri]; cur.classList.remove('is-on'); cur.classList.add('is-out');
    setTimeout(function () { cur.classList.remove('is-out'); }, 650);
    ri = (ri + 1) % rots.length; rots[ri].classList.add('is-on');
  }, 2600);

  // ---------- particles (hero + contact)
  function particles(cv) {
    var ctx = cv.getContext('2d'), pts = [], W, H, run = false, raf, dpr = Math.min(devicePixelRatio || 1, 2);
    var soft = cv.classList.contains('soft'), mouse = { x: -999, y: -999 };
    function size() {
      W = cv.offsetWidth; H = cv.offsetHeight; cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      var n = Math.round(Math.min(70, W * H / 18000)); pts = [];
      for (var i = 0; i < n; i++) pts.push({ x: Math.random() * W, y: Math.random() * H, vx: (Math.random() - .5) * .35, vy: (Math.random() - .5) * .35, r: Math.random() * 1.8 + .6 });
    }
    function draw() {
      ctx.clearRect(0, 0, W, H);
      for (var i = 0; i < pts.length; i++) {
        var p = pts[i]; p.x += p.vx; p.y += p.vy;
        if (p.x < 0 || p.x > W) p.vx *= -1; if (p.y < 0 || p.y > H) p.vy *= -1;
        var dx = p.x - mouse.x, dy = p.y - mouse.y, d = Math.sqrt(dx * dx + dy * dy);
        if (d < 120) { p.x += dx / d * 1.2; p.y += dy / d * 1.2; }
        ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 6.283); ctx.fillStyle = 'rgba(227,199,126,' + (soft ? .35 : .7) + ')'; ctx.fill();
        for (var j = i + 1; j < pts.length; j++) {
          var q = pts[j], ex = p.x - q.x, ey = p.y - q.y, e2 = ex * ex + ey * ey;
          if (e2 < 12000) { ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(q.x, q.y); ctx.strokeStyle = 'rgba(227,199,126,' + ((1 - e2 / 12000) * (soft ? .12 : .22)) + ')'; ctx.lineWidth = .7; ctx.stroke(); }
        }
      }
      raf = requestAnimationFrame(draw);
    }
    size(); window.addEventListener('resize', size);
    cv.parentNode.addEventListener('mousemove', function (e) { var r = cv.getBoundingClientRect(); mouse.x = e.clientX - r.left; mouse.y = e.clientY - r.top; });
    cv.parentNode.addEventListener('mouseleave', function () { mouse.x = mouse.y = -999; });
    new IntersectionObserver(function (es) {
      if (es[0].isIntersecting && !run) { run = true; draw(); } else if (!es[0].isIntersecting && run) { run = false; cancelAnimationFrame(raf); }
    }).observe(cv);
  }
  if (!reduce && 'IntersectionObserver' in window) $$('canvas.particles').forEach(particles);

  // ---------- reveal on scroll
  var rv = $$('.rv, .chips.pop');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { var tg = en.target; tg.classList.add('in'); io.unobserve(tg); setTimeout(function () { tg.style.transitionDelay = ''; }, 1400); if (en.target.dataset.count !== undefined) count(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    rv.forEach(function (el, i) { if (!el.style.transitionDelay && (el.classList.contains('card') || el.classList.contains('wk'))) el.style.transitionDelay = (i % 4) * 90 + 'ms'; io.observe(el); });
    $$('[data-count]').forEach(function (el) { io.observe(el); });
  } else { rv.forEach(function (el) { el.classList.add('in'); }); }

  // ---------- count-up stats
  function count(el) {
    var raw = el.dataset.count, m = raw.match(/^(\D*)(\d+)(\D*)$/);
    if (!m || reduce) return;
    var end = +m[2], t0 = null, dur = 1400;
    function step(ts) {
      if (!t0) t0 = ts; var k = Math.min(1, (ts - t0) / dur), v = Math.round(end * (1 - Math.pow(1 - k, 3)));
      el.textContent = m[1] + v + m[3]; if (k < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }

  // ---------- timeline fill
  var tl = $('.timeline');
  function timeline() {
    if (!tl) return;
    var r = tl.getBoundingClientRect(), k = (innerHeight * .75 - r.top) / r.height;
    tl.style.setProperty('--tl', Math.max(0, Math.min(1, k)).toFixed(3));
  }
  onScroll();

  // ---------- portfolio filter with sliding ink + FLIP
  var tabsBox = $('.tabs'), tabs = $$('.tab'), cards = $$('.bento .wk'), bento = $('.bento'), desc = $('.wk-desc'), ink = $('.tab-ink');
  function moveInk(t) {
    if (!ink) return;
    ink.style.left = t.offsetLeft + 'px'; ink.style.top = t.offsetTop + 'px';
    ink.style.width = t.offsetWidth + 'px'; ink.style.height = t.offsetHeight + 'px';
    ink.style.setProperty('--ink-c', getComputedStyle(t).getPropertyValue('--c') || '');
  }
  if (tabsBox && ink) { tabsBox.classList.add('has-ink'); moveInk($('.tab.is-on')); window.addEventListener('resize', function () { moveInk($('.tab.is-on')); }); }
  tabs.forEach(function (t) {
    t.addEventListener('click', function () {
      tabs.forEach(function (x) { x.classList.toggle('is-on', x === t); x.setAttribute('aria-pressed', x === t); });
      moveInk(t);
      if (bento) bento.classList.toggle('is-filtered', t.dataset.f !== 'all');
      if (desc) { desc.classList.add('swap'); setTimeout(function () { desc.textContent = t.dataset.desc; desc.classList.remove('swap'); }, 250); }
      var f = t.dataset.f, first = new Map();
      cards.forEach(function (c) { first.set(c, c.getBoundingClientRect()); });
      cards.forEach(function (c) { c.classList.toggle('is-hidden', f !== 'all' && c.dataset.cat !== f); c.classList.add('in'); });
      if (reduce || !cards[0].animate) return;
      cards.forEach(function (c, i) {
        if (c.classList.contains('is-hidden')) return;
        var a = first.get(c), b = c.getBoundingClientRect();
        if (a.width === 0) { c.animate([{ opacity: 0, transform: 'scale(.85) translateY(20px)' }, { opacity: 1, transform: 'none' }], { duration: 500, delay: i * 40, easing: 'cubic-bezier(.2,.8,.2,1)', fill: 'backwards' }); }
        else { var dx = a.left - b.left, dy = a.top - b.top; if (dx || dy) c.animate([{ transform: 'translate(' + dx + 'px,' + dy + 'px)' }, { transform: 'none' }], { duration: 550, easing: 'cubic-bezier(.2,.8,.2,1)' }); }
      });
    });
  });

  // ---------- tilt + glare on cards, tilt on portrait, magnetic buttons
  if (fine && !reduce) {
    $$('.card, .wk').forEach(function (c) {
      c.addEventListener('mousemove', function (e) {
        var r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
        c.classList.add('tilt');
        c.style.transform = 'translateY(-6px) rotateX(' + ((.5 - y) * 7).toFixed(2) + 'deg) rotateY(' + ((x - .5) * 10).toFixed(2) + 'deg)';
        c.style.setProperty('--gx', x * 100 + '%'); c.style.setProperty('--gy', y * 100 + '%');
      });
      c.addEventListener('mouseleave', function () { c.style.transform = ''; c.classList.remove('tilt'); });
    });
    var pt = $('.portrait-tilt'), hero = $('.hero');
    if (pt && hero) hero.addEventListener('mousemove', function (e) {
      var x = e.clientX / innerWidth - .5, y = e.clientY / innerHeight - .5;
      pt.style.setProperty('--rx', (x * 14).toFixed(2) + 'deg'); pt.style.setProperty('--ry', (-y * 14).toFixed(2) + 'deg');
    });
    $$('.mag').forEach(function (b) {
      b.addEventListener('mousemove', function (e) {
        var r = b.getBoundingClientRect(); b.style.transform = 'translate(' + ((e.clientX - r.left - r.width / 2) * .25) + 'px,' + ((e.clientY - r.top - r.height / 2) * .35) + 'px)';
      });
      b.addEventListener('mouseleave', function () { b.style.transform = ''; });
    });
    // cursor follower
    var cur = $('.cursor'), cx = 0, cy = 0, tx = 0, ty = 0;
    if (cur) {
      window.addEventListener('mousemove', function (e) { tx = e.clientX; ty = e.clientY; cur.classList.add('on'); });
      document.addEventListener('mouseleave', function () { cur.classList.remove('on'); });
      $$('a, button, .card, .wk').forEach(function (el) {
        el.addEventListener('mouseenter', function () { cur.classList.add('big'); });
        el.addEventListener('mouseleave', function () { cur.classList.remove('big'); });
      });
      (function loop() { cx += (tx - cx) * .2; cy += (ty - cy) * .2; cur.style.transform = 'translate(' + cx + 'px,' + cy + 'px)'; requestAnimationFrame(loop); })();
    }
  }

  // ---------- lightbox (work pages)
  var lb = $('.lightbox'), zb = $('.zoom-btn');
  if (lb && zb) {
    var open = function () { lb.hidden = false; requestAnimationFrame(function () { lb.classList.add('open'); }); $('.lb-close', lb).focus(); };
    var close = function () { lb.classList.remove('open'); setTimeout(function () { lb.hidden = true; zb.focus(); }, 350); };
    zb.addEventListener('click', open);
    lb.addEventListener('click', close);
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !lb.hidden) close(); });
  }

  // ---------- contact form (FormSubmit AJAX)
  var form = $('.cform');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var st = $('.fstatus', form), btn = $('button', form);
    btn.disabled = true;
    fetch(form.action.replace('formsubmit.co/', 'formsubmit.co/ajax/'), {
      method: 'POST', headers: { 'Accept': 'application/json' }, body: new FormData(form)
    }).then(function (r) { return r.json(); }).then(function (d) {
      var ok = d && (d.success === true || d.success === 'true');
      st.textContent = ok ? form.dataset.ok : form.dataset.err; if (ok) form.reset();
    }).catch(function () { st.textContent = form.dataset.err; }).finally(function () { btn.disabled = false; });
  });

  var yr = $('.yr'); if (yr) yr.textContent = new Date().getFullYear();
})();
