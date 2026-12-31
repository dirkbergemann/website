// Publication filter. Without JavaScript the buttons stay hidden and every paper is listed.
(function () {
  var bar = document.querySelector('.filters');
  var cards = document.querySelector('.cards');
  var buttons = bar.querySelectorAll('button');
  var items = document.querySelectorAll('#publications [data-type]');
  bar.hidden = false;
  bar.addEventListener('click', function (e) {
    var button = e.target.closest('button');
    if (!button) return;
    var type = button.dataset.filter;
    buttons.forEach(function (b) { b.setAttribute('aria-pressed', String(b === button)); });
    items.forEach(function (item) { item.hidden = type !== 'all' && item.dataset.type !== type; });
    cards.hidden = !cards.querySelector('[data-type]:not([hidden])');
  });
})();
