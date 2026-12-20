// The worktable: 128 pages of one version, cut from one picture (16 x 8 pages).
// changes[version][page-1]: 0 = same as before, -1 = changed, n = was page n in the version before.
(function () {
  var data = JSON.parse(document.getElementById('data').textContent);
  var sheet = document.getElementById('sheet'), only = document.getElementById('only');
  var order = data.versions.slice().reverse(), current = null, pages = [];
  var calm = matchMedia('(prefers-reduced-motion: reduce)');

  for (var s = 0; s < 64; s++) {
    var spread = document.createElement('div'); spread.className = 'spread';
    // the first pair is the open cover: back (128) and front (1)
    [s * 2 || 128, s * 2 + 1].forEach(function (n) {
      var el = document.createElement('div');
      el.className = 'page';
      el.style.backgroundPosition = ((n - 1) % 16) / 15 * 100 + '% ' + Math.floor((n - 1) / 16) / 7 * 100 + '%';
      pages[n] = el;
      spread.appendChild(el);
    });
    sheet.appendChild(spread);
  }

  function plural(n, one, many) { return n + ' ' + (n === 1 ? one : many); }
  function ranges(list) {
    var out = [], i = 0;
    while (i < list.length) {
      var j = i; while (list[j + 1] === list[j] + 1) j++;
      out.push(j > i + 1 ? list[i] + '–' + list[j] : list.slice(i, j + 1).join(', ')); i = j + 1;
    }
    return out.join(', ');
  }

  function show(v, first) {
    var before = current, c = data.changes[v], info = order.find(function (x) { return x.v === v; });
    var at = order.indexOf(info), start = at === 0;
    current = v;
    var img = new Image();
    img.onload = function () {
      if (current !== v) return;
      var changed = [], moved = 0;
      pages.forEach(function (el, n) {
        el.style.backgroundImage = 'url("' + data.images[v] + '")';
        el.classList.remove('slide'); el.style.transform = '';
        el.classList.toggle('changed', c[n - 1] === -1); el.classList.toggle('moved', c[n - 1] > 0);
        el.title = 'Page ' + n + (c[n - 1] > 0 ? ', was page ' + c[n - 1] : c[n - 1] === -1 ? ', changed' : '');
        if (c[n - 1] === -1) changed.push(n); if (c[n - 1] > 0) moved++;
      });
      var same = 128 - changed.length - moved;
      document.getElementById('said').textContent = v + ', ' + info.date + '. ' + info.title + '. ' + (start ? 'The first version on the table.' :
        changed.length + moved === 0 ? 'All 128 pages are the same as in ' + order[at - 1].v + '.' :
        'Compared with ' + order[at - 1].v + ': ' + plural(changed.length, 'page', 'pages') + ' changed, ' + (moved ? moved + ' moved, ' : '') + same + ' stayed.');
      document.getElementById('pages').textContent = changed.length ? 'Changed: pages ' + ranges(changed) + '.' : '';
      // Pages that moved slide from their old place, when stepping from one version to the next.
      if (!first && !calm.matches && moved && before === order[at - 1].v) {
        var box = pages.map(function (el) { return el.getBoundingClientRect(); });
        pages.forEach(function (el, n) {
          var o = c[n - 1]; if (o > 0) el.style.transform = 'translate(' + (box[o].left - box[n].left) + 'px,' + (box[o].top - box[n].top) + 'px)';
        });
        sheet.offsetWidth;
        pages.forEach(function (el, n) { if (c[n - 1] > 0) { el.classList.add('slide'); el.style.transform = ''; } });
      }
    };
    img.src = data.images[v];
  }

  order.forEach(function (x, i) {
    var l = document.createElement('label'), r = document.createElement('input'), t = document.createElement('span');
    r.type = 'radio'; r.name = 'version'; r.value = x.v; r.checked = i === order.length - 1; t.textContent = x.v;
    r.addEventListener('change', function () { show(x.v); });
    l.appendChild(r); l.appendChild(t); document.getElementById('picker').appendChild(l);
  });
  only.addEventListener('change', function () { sheet.classList.toggle('only', only.checked); });
  show(order[order.length - 1].v, true);
})();
