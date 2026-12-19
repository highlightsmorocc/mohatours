// Mohatours — menu, reveal animations, WhatsApp booking form
(function () {
  var burger = document.querySelector('.burger');
  var menu = document.getElementById('menu');
  if (burger && menu) {
    burger.addEventListener('click', function () {
      var open = menu.classList.toggle('open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    var closeMenu = function () { menu.classList.remove('open'); burger.setAttribute('aria-expanded', 'false'); };
    menu.addEventListener('click', function (e) { if (e.target.closest('a')) closeMenu(); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && menu.classList.contains('open')) { closeMenu(); burger.focus(); }
    });
  }

  var els = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { threshold: 0.12 });
    els.forEach(function (el) { io.observe(el); });
  } else { els.forEach(function (el) { el.classList.add('in'); }); }

  // Booking form -> opens WhatsApp with a ready message (no server needed)
  document.querySelectorAll('form[data-wa]').forEach(function (form) {
    // No past travel dates
    var d = form.querySelector('input[type="date"]');
    if (d) { var n = new Date(); d.min = new Date(n.getTime() - n.getTimezoneOffset() * 60000).toISOString().slice(0, 10); }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var hp = form.querySelector('.hp input');
      if (hp && hp.value) return; // honeypot
      var lines = [form.getAttribute('data-intro')];
      form.querySelectorAll('[data-label]').forEach(function (f) {
        if (f.value) lines.push(f.getAttribute('data-label') + ': ' + f.value);
      });
      var url = 'https://wa.me/' + form.getAttribute('data-wa') + '?text=' + encodeURIComponent(lines.join('\n'));
      // Open WhatsApp in a new tab; if the browser blocks it (common on mobile and in-app
      // browsers), open WhatsApp in this tab instead so the request is never lost.
      var w = window.open(url, '_blank');
      if (!w) { window.location.href = url; return; }
      try { w.opener = null; } catch (err) {}
      var thanks = form.getAttribute('data-thanks');
      if (thanks) setTimeout(function () { window.location.href = thanks; }, 400);
    });
  });
})();
