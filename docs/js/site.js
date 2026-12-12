// Mobile menu, active menu highlighting, and the gallery photo viewer.
(function () {
  var page = document.body.dataset.page;
  var links = document.querySelectorAll('.site-nav a');
  function setActive(name) {
    links.forEach(function (a) { a.classList.toggle('active', a.dataset.nav === name); });
  }

  // Mobile menu
  var toggle = document.querySelector('.menu-toggle');
  var nav = document.querySelector('.site-nav');
  toggle.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', open);
  });
  links.forEach(function (a) { a.addEventListener('click', function () { nav.classList.remove('open'); }); });

  // Highlight the menu item for the current page / section (Wix does this on scroll).
  if (page === 'home') {
    var sections = ['home', 'life', 'donations'].map(function (id) { return document.getElementById(id); });
    var onScroll = function () {
      var y = window.scrollY + window.innerHeight * 0.4;
      var current = 'home';
      sections.forEach(function (s) { if (s.offsetTop <= y) current = s.id; });
      if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2) current = 'donations';
      setActive(current);
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  } else {
    setActive(page);
  }

  // Gallery viewer
  var lb = document.querySelector('.lightbox');
  if (!lb) return;
  var tiles = Array.prototype.slice.call(document.querySelectorAll('.tile'));
  var img = lb.querySelector('.lb-stage img');
  var cap = lb.querySelector('.lb-caption');
  var index = 0;
  function show(i) {
    index = (i + tiles.length) % tiles.length;
    var t = tiles[index];
    img.src = t.dataset.full;
    img.alt = t.dataset.caption || 'Photo of Michael';
    cap.textContent = t.dataset.caption || '';
    lb.classList.toggle('has-caption', !!t.dataset.caption);
  }
  function open(i) { show(i); lb.classList.add('open'); document.body.style.overflow = 'hidden'; lb.querySelector('.lb-close').focus(); }
  function close() { lb.classList.remove('open'); document.body.style.overflow = ''; tiles[index].focus(); }
  tiles.forEach(function (t, i) { t.addEventListener('click', function () { open(i); }); });
  lb.querySelector('.lb-close').addEventListener('click', close);
  lb.querySelector('.lb-prev').addEventListener('click', function () { show(index - 1); });
  lb.querySelector('.lb-next').addEventListener('click', function () { show(index + 1); });
  document.addEventListener('keydown', function (e) {
    if (!lb.classList.contains('open')) return;
    if (e.key === 'Escape') close();
    if (e.key === 'ArrowLeft') show(index - 1);
    if (e.key === 'ArrowRight') show(index + 1);
  });
  // Swipe on phones
  var startX = null;
  lb.addEventListener('touchstart', function (e) { startX = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener('touchend', function (e) {
    if (startX === null) return;
    var dx = e.changedTouches[0].clientX - startX;
    if (Math.abs(dx) > 50) show(index + (dx < 0 ? 1 : -1));
    startX = null;
  });
})();
