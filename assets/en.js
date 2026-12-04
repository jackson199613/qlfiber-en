/* QL Metal Fiber · English website behaviour */
(function () {
  var d = document, w = window;

  // header shadow
  var hdr = d.getElementById('hdr');
  function onScroll() { if (hdr) hdr.classList.toggle('scrolled', w.scrollY > 8); }
  w.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // dropdowns: hover on desktop, tap toggles on touch
  d.querySelectorAll('.ni.has-drop > .nl, .ni.has-mega > .nl').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (matchMedia('(hover: none)').matches) {
        var li = a.parentNode;
        if (!li.classList.contains('open')) { e.preventDefault(); d.querySelectorAll('.ni.open').forEach(function (x) { x.classList.remove('open'); }); li.classList.add('open'); }
      }
    });
  });
  d.addEventListener('click', function (e) { if (!e.target.closest('.ni')) d.querySelectorAll('.ni.open').forEach(function (x) { x.classList.remove('open'); }); });

  // mobile menu
  var mnav = d.querySelector('.mnav'), burger = d.querySelector('.burger');
  function setMenu(open) { if (!mnav) return; mnav.hidden = !open; burger && burger.setAttribute('aria-expanded', open ? 'true' : 'false'); d.documentElement.style.overflow = open ? 'hidden' : ''; }
  burger && burger.addEventListener('click', function () { setMenu(true); });
  mnav && mnav.addEventListener('click', function (e) { if (e.target === mnav || e.target.closest('.mclose')) setMenu(false); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });

  // reveal on scroll
  var rv = d.querySelectorAll('.rv');
  if ('IntersectionObserver' in w) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); } }); }, { rootMargin: '0px 0px -8% 0px' });
    rv.forEach(function (el) { io.observe(el); });
  } else rv.forEach(function (el) { el.classList.add('in'); });

  // product filter (products overview)
  d.querySelectorAll('[data-filter]').forEach(function (bar) {
    var scope = d.querySelector(bar.getAttribute('data-filter'));
    bar.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      bar.querySelectorAll('button').forEach(function (x) { x.classList.toggle('on', x === b); x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      var v = b.getAttribute('data-v');
      scope.querySelectorAll('[data-line]').forEach(function (c) { c.hidden = !(v === 'all' || c.getAttribute('data-line') === v); if (!c.hidden) c.classList.add('in'); });
      if (history.replaceState) history.replaceState(null, '', v === 'all' ? location.pathname : '#' + v);
    });
    var h = location.hash.slice(1), pre = h && bar.querySelector('button[data-v="' + h + '"]');
    if (pre) pre.click();
  });

  // prefill product / document from the URL
  var q = new URLSearchParams(location.search);
  var prod = q.get('product'), doc = q.get('doc');
  d.querySelectorAll('form').forEach(function (f) {
    var msg = f.querySelector('textarea[name="message"]'), sel = f.querySelector('select[name="product"]'), inp = f.querySelector('input[name="product"]');
    if (prod) {
      if (inp) inp.value = prod;
      if (sel) { var hit = false; Array.prototype.forEach.call(sel.options, function (o) { if (o.text === prod) { o.selected = true; hit = true; } }); if (!hit) { var o = new Option(prod, prod, true, true); sel.add(o, 1); } }
      if (msg && !msg.value) msg.value = 'Product: ' + prod + '\n';
    }
    if (doc && msg && !msg.value) msg.value = 'Please send me: ' + doc + '\n';
  });
  if (q.get('sent') === '1') {
    var m = d.querySelector('.fmsg'); if (m) { m.hidden = false; m.textContent = 'Thank you — your message has been received. An engineer will reply within one working day.'; }
  }

  // forms: submit in place (Netlify Forms), fall back to an email draft if the post fails
  d.querySelectorAll('form[data-netlify]').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      if (!w.fetch || !w.FormData) return;
      e.preventDefault();
      var btn = f.querySelector('button[type="submit"]'), out = f.querySelector('.fmsg');
      var file = f.querySelector('input[type="file"]');
      if (file && file.files[0] && file.files[0].size > 8 * 1024 * 1024) { show('The attachment is larger than 8 MB — please send it by email instead.', true); return; }
      btn && (btn.disabled = true, btn.dataset.t = btn.innerHTML, btn.textContent = 'Sending…');
      fetch(f.getAttribute('action') || '/', { method: 'POST', body: new FormData(f) })
        .then(function (r) { if (!r.ok) throw r; show(f.getAttribute('name') === 'sample' ? 'Thank you — your sample request has been received. We will confirm the specification and shipping within one working day.' : 'Thank you — your enquiry has been received. An engineer will reply within one working day.'); f.reset(); })
        .catch(function () {
          var body = Array.prototype.map.call(f.querySelectorAll('input:not([type=hidden]):not([type=file]),select,textarea'), function (x) { return x.name && x.value ? x.name + ': ' + x.value : ''; }).filter(Boolean).join('\n');
          show('We could not send the form from this page. An email draft has opened — please send it, or write to hcq@jl-jiber.com.', true);
          location.href = 'mailto:hcq@jl-jiber.com?subject=' + encodeURIComponent('Website enquiry') + '&body=' + encodeURIComponent(body);
        })
        .then(function () { if (btn) { btn.disabled = false; btn.innerHTML = btn.dataset.t; } });
      function show(t, err) { if (!out) return; out.hidden = false; out.textContent = t; out.classList.toggle('err', !!err); }
    });
  });

  // corporate film: load the video only when asked
  d.querySelectorAll('.film').forEach(function (box) {
    var btn = box.querySelector('.play'); if (!btn) return;
    btn.addEventListener('click', function () {
      var v = d.createElement('video'); v.controls = true; v.autoplay = true; v.playsInline = true; v.poster = box.getAttribute('data-poster');
      v.src = box.getAttribute('data-src'); box.innerHTML = ''; box.appendChild(v);
    });
  });

  // site search
  var sbox = d.getElementById('sq'), sres = d.getElementById('sres'), idx = w.QL_INDEX;
  if (sbox && sres && idx) {
    function run() {
      var t = sbox.value.trim().toLowerCase(); sres.innerHTML = '';
      if (!t) return;
      var words = t.split(/\s+/), hits = idx.filter(function (x) { var s = (x.t + ' ' + x.d + ' ' + (x.k || '')).toLowerCase(); return words.every(function (k) { return s.indexOf(k) > -1; }); });
      d.getElementById('scount').textContent = hits.length + ' result' + (hits.length === 1 ? '' : 's') + ' for “' + sbox.value.trim() + '”';
      sres.innerHTML = hits.slice(0, 40).map(function (x) { return '<li><a href="' + x.u + '"><small>' + x.c + '</small><b>' + x.t + '</b><span>' + x.d + '</span></a></li>'; }).join('') || '<li class="note">No matches. Try another word, or <a href="contact.html#rfq">ask an engineer</a>.</li>';
    }
    sbox.addEventListener('input', run);
    var iq = q.get('q'); if (iq) { sbox.value = iq; run(); }
  }
})();
