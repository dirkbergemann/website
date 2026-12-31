// Topic, type and search filters for publications.html and the front page. Without JavaScript the tools stay hidden and every paper is listed.
// A topic can be linked to directly, for example publications.html#auctions.
(function () {
  var tools = document.querySelector('.pub-tools');
  var topics = tools.querySelectorAll('[data-topic]');
  var entries = document.querySelectorAll('#list .entry');
  var groups = document.querySelectorAll('#list .year-group');
  var q = document.getElementById('q');
  var type = document.getElementById('type');
  var count = document.getElementById('count');
  var none = document.getElementById('none');
  var topic = 'all';
  function plain(s) { return s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/’/g, "'").toLowerCase(); }
  entries.forEach(function (el) { el.text = plain(el.textContent); });

  function show() {
    var phrase = plain(q.value).trim().match(/^"(.+)"$/); // a search in quotation marks matches the exact phrase
    var words = phrase ? [phrase[1]] : plain(q.value).split(/\s+/).filter(Boolean);
    var n = 0;
    entries.forEach(function (el) {
      var ok = (topic === 'all' || el.dataset.topics.split(' ').indexOf(topic) >= 0) &&
        (type.value === 'all' || el.dataset.type.split(' ').indexOf(type.value) >= 0) &&
        words.every(function (w) { return el.text.indexOf(w) >= 0; });
      el.hidden = !ok;
      if (ok) n++;
    });
    groups.forEach(function (g) { g.hidden = !g.querySelector('.entry:not([hidden])'); });
    topics.forEach(function (a) {
      if (a.dataset.topic === topic) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
    });
    count.textContent = n + (n === 1 ? ' entry' : ' entries');
    none.hidden = n > 0;
  }
  function pick(name) {
    if (!tools.querySelector('[data-topic="' + CSS.escape(name) + '"]')) return;
    topic = name;
    show();
  }
  tools.querySelector('.topics').addEventListener('click', function (e) {
    var a = e.target.closest('[data-topic]');
    if (!a) return;
    e.preventDefault();
    history.replaceState(null, '', '#' + a.dataset.topic);
    pick(a.dataset.topic);
  });
  window.addEventListener('hashchange', function () { pick(location.hash.slice(1)); });
  q.addEventListener('input', show);
  type.addEventListener('change', show);
  q.value = new URLSearchParams(location.search).get('q') || ''; // for example publications.html?q="Stephen Morris"
  tools.hidden = false;
  show();
  pick(location.hash.slice(1));
})();
