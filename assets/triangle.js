// Interactive surplus triangle: drag the point, or focus it and use the arrow keys.
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var svg = $('triSvg'), shape = $('triShape'), dot = $('dot'), gx = $('gx'), gy = $('gy');
  // SVG coordinates: A = (pi*, 0), B = (W*, 0), C = (pi*, W* - pi*)
  var A = {x: 150, y: 340}, B = {x: 420, y: 340}, C = {x: 150, y: 70};
  var ORIGIN = {x: 60, y: 340};
  var PI = 0.35, W = 1; // total surplus W* = 1, uniform-monopoly profit pi* = 0.35
  var pos;

  function clamp(p) {
    var x = Math.max(A.x, Math.min(B.x, p.x));
    var y = Math.min(A.y, Math.max(C.y, p.y));
    if (y < C.y + (x - C.x) * (B.y - C.y) / (B.x - C.x)) { // beyond the efficient frontier
      var dx = B.x - C.x, dy = B.y - C.y;
      var t = ((x - C.x) * dx + (y - C.y) * dy) / (dx * dx + dy * dy);
      t = Math.max(0, Math.min(1, t));
      x = C.x + t * dx; y = C.y + t * dy;
    }
    return {x: x, y: y};
  }

  function line(el, x1, y1, x2, y2) {
    el.setAttribute('x1', x1); el.setAttribute('y1', y1);
    el.setAttribute('x2', x2); el.setAttribute('y2', y2);
  }

  function update(p) {
    pos = clamp(p);
    dot.setAttribute('cx', pos.x); dot.setAttribute('cy', pos.y);
    line(gx, pos.x, pos.y, pos.x, ORIGIN.y);
    line(gy, pos.x, pos.y, ORIGIN.x, pos.y);
    var ps = PI + (pos.x - A.x) / (B.x - A.x) * (W - PI);
    var cs = (A.y - pos.y) / (A.y - C.y) * (W - PI);
    var csShare = 100 - Math.round(100 * ps / (ps + cs));
    $('csVal').textContent = csShare + '%';
    $('psVal').textContent = (100 - csShare) + '%';
    dot.setAttribute('aria-valuenow', csShare);
    dot.setAttribute('aria-valuetext', 'Consumer surplus ' + csShare + '%, producer surplus ' + (100 - csShare) + '%');
  }

  function fromEvent(e) {
    var pt = svg.createSVGPoint();
    pt.x = e.clientX; pt.y = e.clientY;
    return pt.matrixTransform(svg.getScreenCTM().inverse());
  }

  var dragging = false;
  [shape, dot].forEach(function (el) {
    el.addEventListener('pointerdown', function (e) { dragging = true; e.preventDefault(); update(fromEvent(e)); });
  });
  window.addEventListener('pointermove', function (e) { if (dragging) update(fromEvent(e)); });
  ['pointerup', 'pointercancel'].forEach(function (t) { window.addEventListener(t, function () { dragging = false; }); });

  dot.addEventListener('keydown', function (e) {
    var d = {ArrowLeft: [-9, 0], ArrowRight: [9, 0], ArrowUp: [0, -9], ArrowDown: [0, 9]}[e.key];
    if (!d) return;
    e.preventDefault();
    update({x: pos.x + d[0], y: pos.y + d[1]});
  });

  update({x: 240, y: 200});
})();
