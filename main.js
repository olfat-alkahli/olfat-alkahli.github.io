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
  var form = $('.cform:not(.steps)');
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

/* ===================================================================== v4 interactions */
(function () {
  'use strict';
  var doc = document.documentElement, rtl = doc.dir === 'rtl';
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = matchMedia('(hover: hover) and (pointer: fine)').matches;
  function $(s, c) { return (c || document).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); }
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }

  // ---------- sound (WebAudio, off by default)
  var actx = null, soundOn = store('ok-sound') === '1';
  function blip(freq, dur, vol) {
    if (!soundOn) return;
    try {
      actx = actx || new (window.AudioContext || window.webkitAudioContext)();
      var o = actx.createOscillator(), g = actx.createGain(), t = actx.currentTime;
      o.type = 'sine'; o.frequency.setValueAtTime(freq, t); o.frequency.exponentialRampToValueAtTime(freq * 1.5, t + dur);
      g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol || .05, t + .01); g.gain.exponentialRampToValueAtTime(.0001, t + dur);
      o.connect(g); g.connect(actx.destination); o.start(t); o.stop(t + dur + .02);
    } catch (e) {}
  }
  var sb = $('.sound-btn');
  if (sb) {
    sb.setAttribute('aria-pressed', soundOn);
    sb.addEventListener('click', function () { soundOn = !soundOn; store('ok-sound', soundOn ? '1' : '0'); sb.setAttribute('aria-pressed', soundOn); blip(660, .12, .06); });
  }
  if (fine) {
    $$('.wk, .tab, .btn, .g-bar, .cloud li, .f-type, .st-media').forEach(function (el) { el.addEventListener('mouseenter', function () { blip(880, .06, .025); }); });
  }
  document.addEventListener('click', function (e) { if (e.target.closest('button, a')) blip(520, .09, .04); });

  // ---------- theme toggle with circular reveal
  var tb = $('.theme-btn');
  if (tb) tb.addEventListener('click', function (e) {
    var go = function () { var d = doc.classList.toggle('dark'); store('ok-theme', d ? 'dark' : 'light'); };
    if (!document.startViewTransition || reduce) return go();
    doc.style.setProperty('--tx0', e.clientX + 'px'); doc.style.setProperty('--ty0', e.clientY + 'px');
    doc.classList.add('theme-anim');
    var vt = document.startViewTransition(go);
    vt.finished.finally(function () { doc.classList.remove('theme-anim'); });
  });

  // ---------- toast
  var toastEl;
  function toast(msg) {
    if (!toastEl) { toastEl = document.createElement('div'); toastEl.className = 'toast'; toastEl.setAttribute('role', 'status'); document.body.appendChild(toastEl); }
    toastEl.textContent = msg; toastEl.classList.add('show');
    clearTimeout(toastEl._t); toastEl._t = setTimeout(function () { toastEl.classList.remove('show'); }, 2200);
  }

  // ---------- share boxes
  document.addEventListener('click', function (e) {
    var c = e.target.closest('.sh-copy'); if (!c) return;
    var box = c.closest('.share'), url = box.dataset.url, title = box.dataset.title;
    if (navigator.share && !fine) { navigator.share({ title: title, url: url }).catch(function () {}); return; }
    (navigator.clipboard ? navigator.clipboard.writeText(url) : Promise.reject()).then(function () {
      c.classList.add('ok'); toast(c.dataset.ok); setTimeout(function () { c.classList.remove('ok'); }, 1500);
    }).catch(function () { prompt('', url); });
  });

  // ---------- story: pinned horizontal scroll
  var story = $('.story'), track = $('.st-track'), slides = $$('.st-slide'), dots = $$('.st-dots i'), sbar = $('.st-bar');
  function pinnedMode() { return story && innerWidth > 820 && fine && !reduce; }
  function storyTick() {
    if (!story) return;
    if (!pinnedMode()) { track.style.removeProperty('--tx'); return; }
    var r = story.getBoundingClientRect(), total = story.offsetHeight - innerHeight;
    var p = Math.max(0, Math.min(1, -r.top / total)), n = slides.length, pos = p * (n - 1);
    track.style.setProperty('--tx', (rtl ? 1 : -1) * pos * innerWidth + 'px');
    if (sbar) sbar.style.setProperty('--p', p.toFixed(4));
    slides.forEach(function (s, i) {
      var d = i - pos, ad = Math.min(1, Math.abs(d));
      s.style.setProperty('--par', (d * 120).toFixed(1));
      s.style.setProperty('--rot', ((rtl ? -1 : 1) * d * 14).toFixed(2));
      s.style.setProperty('--sc', (1 - ad * .12).toFixed(3));
      s.style.setProperty('--op', (1 - ad * 1.2).toFixed(3));
    });
    var cur = Math.round(pos);
    dots.forEach(function (d, i) { d.classList.toggle('on', i === cur); });
  }
  if (story) {
    window.addEventListener('scroll', storyTick, { passive: true }); window.addEventListener('resize', storyTick); storyTick();
    dots.forEach(function (d, i) { d.addEventListener('click', function () {
      if (!pinnedMode()) return slides[i].scrollIntoView({ behavior: 'smooth', inline: 'center', block: 'nearest' });
      var total = story.offsetHeight - innerHeight; scrollTo({ top: story.offsetTop + total * i / (slides.length - 1), behavior: 'smooth' });
    }); });
    if (!pinnedMode()) {
      track.addEventListener('scroll', function () {
        var w = slides[0].offsetWidth + 14, i = Math.round(Math.abs(track.scrollLeft) / w);
        dots.forEach(function (d, k) { d.classList.toggle('on', k === i); });
      }, { passive: true });
      if (dots[0]) dots[0].classList.add('on');
    }
  }

  // ---------- quick view
  var qv = $('.qv'), dataEl = $('#works-data'), works = dataEl ? JSON.parse(dataEl.textContent) : [], qi = 0, lastFocus;
  function fill(i, anim) {
    var d = works[i]; if (!d) return; qi = i;
    var set = function () {
      qv.style.setProperty('--c', d.color);
      $('.qv-media img', qv).src = d.full; $('.qv-media img', qv).alt = d.title; $('.qv-media', qv).scrollTop = 0;
      var cat = $('.qv-cat', qv); cat.textContent = d.catname; cat.style.background = d.color;
      $('#qv-title').textContent = d.title; $('.qv-src', qv).textContent = d.src; $('.qv-role', qv).textContent = d.role;
      $('.qv-desc', qv).textContent = d.desc; $('.qv-full', qv).href = d.href; $('.qv-orig', qv).href = d.url;
      $('.qv-count', qv).textContent = String(i + 1).padStart(2, '0') + ' / ' + String(works.length).padStart(2, '0');
      var sh = $('.share', qv); sh.dataset.url = d.share; sh.dataset.title = d.title;
      $('.sh-x', sh).href = 'https://twitter.com/intent/tweet?url=' + encodeURIComponent(d.share) + '&text=' + encodeURIComponent(d.title);
      $('.sh-in', sh).href = 'https://www.linkedin.com/sharing/share-offsite/?url=' + encodeURIComponent(d.share);
      $('.sh-wa', sh).href = 'https://wa.me/?text=' + encodeURIComponent(d.title + ' ' + d.share);
    };
    if (anim && !reduce) { qv.classList.add('swap'); setTimeout(function () { set(); qv.classList.remove('swap'); }, 220); } else set();
  }
  function openQV(id) {
    var i = works.findIndex(function (w) { return w.img === id; }); if (i < 0 || !qv) return false;
    lastFocus = document.activeElement; fill(i); qv.hidden = false; document.body.style.overflow = 'hidden';
    requestAnimationFrame(function () { qv.classList.add('open'); $('.qv-x', qv).focus(); }); blip(440, .2, .05);
    return true;
  }
  function closeQV() {
    qv.classList.remove('open'); document.body.style.overflow = '';
    setTimeout(function () { qv.hidden = true; if (lastFocus) lastFocus.focus(); }, 380);
  }
  function step(dir) { fill((qi + dir + works.length) % works.length, true); }
  if (qv) {
    document.addEventListener('click', function (e) {
      var t = e.target.closest('.qv-open, .bento .wk'); if (!t) return;
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.button === 1) return;
      if (openQV(t.dataset.w)) e.preventDefault();
    });
    $$('[data-close]', qv).forEach(function (b) { b.addEventListener('click', closeQV); });
    $('.qv-prev', qv).addEventListener('click', function () { step(-1); });
    $('.qv-next', qv).addEventListener('click', function () { step(1); });
    document.addEventListener('keydown', function (e) {
      if (qv.hidden) return;
      if (e.key === 'Escape') closeQV();
      if (e.key === 'ArrowRight') step(rtl ? -1 : 1);
      if (e.key === 'ArrowLeft') step(rtl ? 1 : -1);
      if (e.key === 'Tab') { var f = $$('button, a[href]', qv).filter(function (x) { return x.offsetParent; }); if (!f.length) return;
        if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
        else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); } }
    });
    var sx = null;
    qv.addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
    qv.addEventListener('touchend', function (e) { if (sx === null) return; var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 60) step((dx < 0 ? 1 : -1) * (rtl ? -1 : 1)); sx = null; });
  }

  // ---------- career: gantt + journey
  var bars = $$('.g-bar'), details = $$('.g-detail');
  function showJob(j) {
    bars.forEach(function (b) { b.classList.toggle('on', b.dataset.j === j); });
    details.forEach(function (d) { d.hidden = d.dataset.j !== j; });
  }
  bars.forEach(function (b) { b.addEventListener('click', function () { showJob(b.dataset.j); }); if (fine) b.addEventListener('mouseenter', function () { showJob(b.dataset.j); }); });
  if (bars.length) showJob(bars[bars.length - 1].dataset.j);
  var jr = $('.journey'), path = jr && $('.j-path', jr), plane = jr && $('.j-plane', jr);
  if (path && plane) {
    var L = path.getTotalLength(), t0 = null;
    var place = function (u) {
      var a = path.getPointAtLength(u * L), b = path.getPointAtLength(Math.min(L, u * L + 1)), c = path.getPointAtLength(Math.max(0, u * L - 1));
      var ang = Math.atan2(b.y - c.y, b.x - c.x) * 180 / Math.PI;
      plane.setAttribute('transform', 'translate(' + a.x + ' ' + a.y + ') rotate(' + (ang + 180) + ')');
    };
    place(reduce ? .5 : 0);
    if (!reduce) (function fly(ts) {
      if (jr.classList.contains('in')) {
        if (!t0) t0 = ts + 900;
        var k = Math.max(0, (ts - t0) / 5200) % 1.25, u = Math.min(1, k), e2 = u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2;
        place(e2); plane.style.opacity = k > 1.12 ? 0 : 1;
      }
      requestAnimationFrame(fly);
    })(0);
  }

  // ---------- skill cloud: repel from pointer
  var cloudEl = $('.cloud');
  if (cloudEl && fine && !reduce) {
    var items = $$('li', cloudEl);
    cloudEl.addEventListener('mousemove', function (e) {
      items.forEach(function (li) {
        var r = li.getBoundingClientRect(), cx = r.left + r.width / 2, cy = r.top + r.height / 2, dx = cx - e.clientX, dy = cy - e.clientY, d = Math.sqrt(dx * dx + dy * dy) || 1;
        var f = Math.max(0, 1 - d / 160) * 26;
        li.style.setProperty('--mx', (dx / d * f).toFixed(1) + 'px'); li.style.setProperty('--my', (dy / d * f).toFixed(1) + 'px');
      });
    });
    cloudEl.addEventListener('mouseleave', function () { items.forEach(function (li) { li.style.setProperty('--mx', '0px'); li.style.setProperty('--my', '0px'); }); });
  }
  if (cloudEl && 'IntersectionObserver' in window && !reduce) {
    $$('li', cloudEl).forEach(function (li, i) { li.style.opacity = 0; li.style.transform = 'scale(.4)'; });
    new IntersectionObserver(function (es, o) {
      if (!es[0].isIntersecting) return; o.disconnect();
      $$('li', cloudEl).forEach(function (li, i) { setTimeout(function () { li.style.transition = 'opacity .5s, transform .6s cubic-bezier(.2,1.5,.4,1), translate .35s, background .3s, color .3s'; li.style.opacity = 1; li.style.transform = ''; }, i * 60); });
    }, { threshold: .3 }).observe(cloudEl);
  }

  // ---------- multi-step form
  var form = $('.cform.steps');
  if (form) {
    var steps = $$('.f-step', form), prog = $$('.f-prog li', form), cur = 0;
    var bBack = $('.f-back', form), bNext = $('.f-next', form), bSend = $('.f-send', form), st = $('.fstatus', form);
    function go(i, back) {
      steps[cur].classList.remove('on', 'back'); cur = i;
      steps[cur].classList.add('on'); steps[cur].classList.toggle('back', !!back);
      prog.forEach(function (p, k) { p.classList.toggle('on', k === cur); p.classList.toggle('done', k < cur); });
      bBack.hidden = cur === 0; bNext.hidden = cur === steps.length - 1; bSend.hidden = cur !== steps.length - 1;
      var f = $('input:not([type=radio]), textarea', steps[cur]); if (f && cur > 0) setTimeout(function () { f.focus(); }, 300);
    }
    function valid() {
      var s = steps[cur], ok = true;
      if (cur === 0 && !$('input[type=radio]:checked', s)) ok = false;
      $$('input:not([type=radio]), textarea', s).forEach(function (x) { var v = x.checkValidity() && x.value.trim(); x.classList.toggle('invalid', !v); if (!v) ok = false; });
      if (!ok) { s.classList.remove('shake'); void s.offsetWidth; s.classList.add('shake'); blip(220, .15, .05); }
      return ok;
    }
    bNext.addEventListener('click', function () { if (valid()) go(cur + 1); });
    bBack.addEventListener('click', function () { go(cur - 1, true); });
    $$('.f-type input', form).forEach(function (r) { r.addEventListener('change', function () { setTimeout(function () { if (cur === 0) go(1); }, 350); }); });
    form.addEventListener('keydown', function (e) { if (e.key === 'Enter' && e.target.tagName === 'INPUT' && cur < steps.length - 1) { e.preventDefault(); bNext.click(); } });
    form.addEventListener('submit', function (e) {
      e.preventDefault(); e.stopImmediatePropagation();
      if (!valid()) return;
      bSend.disabled = true;
      fetch(form.action.replace('formsubmit.co/', 'formsubmit.co/ajax/'), { method: 'POST', headers: { 'Accept': 'application/json' }, body: new FormData(form) })
        .then(function (r) { return r.json(); }).then(function (d) {
          var ok = d && (d.success === true || d.success === 'true');
          if (ok) { form.innerHTML = '<div class="f-done"><div class="check">✓</div><p>' + form.dataset.ok + '</p></div>'; blip(780, .3, .06); }
          else st.textContent = form.dataset.err;
        }).catch(function () { st.textContent = form.dataset.err; }).finally(function () { bSend.disabled = false; });
    }, true);
  }
})();

// hide the floating WhatsApp button while the hero is on screen (mobile CSS only)
(function () {
  var wa = document.querySelector('.wa-float');
  if (!wa || !document.querySelector('.hero')) return;
  function sync() { wa.classList.toggle('is-top', window.scrollY < 240); }
  window.addEventListener('scroll', sync, { passive: true });
  sync();
})();
