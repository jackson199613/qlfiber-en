
(function () {
  var d = document;
  var hdr = d.getElementById('hdr');
  if (hdr) {
    var onScroll = function () {
      hdr.classList.toggle('solid', scrollY > 10);
      var t = d.getElementById('toTop');
      if (t) t.classList.toggle('show', scrollY > 600);
    };
    addEventListener('scroll', onScroll, { passive: true }); onScroll();
  }
  var burger = d.getElementById('burger'), menu = d.getElementById('menu');
  if (burger && menu) burger.addEventListener('click', function () {
    var open = menu.classList.toggle('open');
    burger.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  
  d.querySelectorAll('.mi .mx').forEach(function (b) {
    b.addEventListener('click', function (e) { e.preventDefault(); b.parentNode.classList.toggle('open'); });
  });
  var sBtn = d.getElementById('searchBtn'), sBox = d.getElementById('search'), sX = d.getElementById('searchX'), q = d.getElementById('q');
  if (sBtn && sBox) {
    sBtn.addEventListener('click', function () { sBox.hidden = !sBox.hidden; if (!sBox.hidden && q) q.focus(); });
    if (sX) sX.addEventListener('click', function () { sBox.hidden = true; });
    if (q) q.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' && q.value.trim()) location.href = 'search.html?q=' + encodeURIComponent(q.value.trim());
    });
  }
  var top = d.getElementById('toTop');
  if (top) top.addEventListener('click', function () { scrollTo({ top: 0, behavior: 'smooth' }); });

  
  var rv = d.querySelectorAll('.rv');
  if (rv.length) {
    if (!('IntersectionObserver' in window)) { rv.forEach(function (e) { e.classList.add('in'); }); }
    else {
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
      }, { rootMargin: '0px 0px -8% 0px', threshold: .05 });
      rv.forEach(function (e) { io.observe(e); });
    }
  }
  
  d.querySelectorAll('.qa button').forEach(function (b) {
    b.addEventListener('click', function () {
      var qa = b.closest('.qa'); var open = qa.classList.toggle('open');
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });
  
  d.querySelectorAll('[data-player]').forEach(function (p) {
    var v = p.querySelector('video'), c = p.querySelector('.cover');
    if (!v || !c) return;
    c.addEventListener('click', function () {
      p.classList.add('playing');
      v.preload = 'auto';
      var r = v.play();
      if (r && r.catch) r.catch(function () {});
    });
    v.addEventListener('ended', function () { p.classList.remove('playing'); });
  });

  
  document.querySelectorAll('.sq').forEach(function (el) {
    el.addEventListener('click', function (e) {
      if (!window.matchMedia('(hover: none)').matches) return;   
      var pop = el.querySelector('.pop');
      if (!pop) return;
      if (el.tagName === 'A') return;                            
      e.preventDefault();
      document.querySelectorAll('.sq.on').forEach(function (o) { if (o !== el) o.classList.remove('on'); });
      el.classList.toggle('on');
    });
  });
  document.addEventListener('click', function (e) {
    if (!e.target.closest('.sq')) document.querySelectorAll('.sq.on').forEach(function (o) { o.classList.remove('on'); });
  });

  
  d.querySelectorAll('.vidbox video[data-src]').forEach(function (v) {
    var src = v.getAttribute('data-src');
    if (!src) return;
    v.src = src; v.preload = 'metadata';
    v.closest('.vidbox').classList.add('on');
  });

  
  d.querySelectorAll('.foldbtn[data-fold]').forEach(function (b) {
    var t = d.getElementById(b.getAttribute('data-fold'));
    if (!t) { b.hidden = true; return; }
    var rows = t.querySelectorAll('tbody tr').length;
    if (rows <= 8) { b.hidden = true; return; }
    b.addEventListener('click', function () {
      var on = t.classList.toggle('open');
      b.textContent = on ? b.getAttribute('data-less') : b.getAttribute('data-more');
    });
  });

  
  d.querySelectorAll('[data-filter]').forEach(function (bar) {
    var items = d.querySelectorAll(bar.getAttribute('data-filter'));
    bar.querySelectorAll('button').forEach(function (btn) {
      btn.addEventListener('click', function () {
        bar.querySelectorAll('button').forEach(function (x) { x.classList.remove('on'); });
        btn.classList.add('on');
        var v = btn.getAttribute('data-v');
        items.forEach(function (it) {
          var tag = it.getAttribute('data-tag') || '';
          it.hidden = !(v === 'all' || tag.split('|').indexOf(v) > -1);
        });
      });
    });
  });
})();
