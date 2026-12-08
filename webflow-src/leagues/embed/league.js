/* Albatross League: builds the table, this week's fixtures and the latest results
   from the hidden CMS lists (.lg-team and .lg-fx). Win 3, draw 1, loss 0. */
(function () {
  function txt(s) { var d = document.createElement('div'); d.textContent = s == null ? '' : s; return d.innerHTML; }
  function num(v) { v = (v || '').trim(); return v === '' || isNaN(+v) ? null : +v; }
  function day(v) {
    var d = new Date(v);
    if (!v || isNaN(d)) return v || '';
    return d.toLocaleDateString('en-AU', { weekday: 'short', day: 'numeric', month: 'short', timeZone: 'Australia/Perth' });
  }
  function run() {
    var tableEl = document.getElementById('lg-table');
    if (!tableEl) return;
    var teams = {}, order = [];
    function team(n) {
      n = (n || '').trim();
      if (!n) return null;
      if (!teams[n]) { teams[n] = { name: n, p: 0, w: 0, d: 0, l: 0, f: 0, a: 0, pts: 0 }; order.push(n); }
      return teams[n];
    }
    document.querySelectorAll('.lg-team').forEach(function (el) { team(el.getAttribute('data-team')); });
    var fx = [];
    document.querySelectorAll('.lg-fx').forEach(function (el) {
      var f = { week: num(el.getAttribute('data-week')), date: el.getAttribute('data-date'),
        home: (el.getAttribute('data-home') || '').trim(), away: (el.getAttribute('data-away') || '').trim(),
        hs: num(el.getAttribute('data-hs')), as: num(el.getAttribute('data-as')) };
      if (f.week == null || !f.home || !f.away) return;
      f.played = f.hs != null && f.as != null;
      fx.push(f);
    });
    var latest = null, current = null;
    fx.forEach(function (f) {
      var h = team(f.home), a = team(f.away);
      if (!f.played) { if (current == null || f.week < current) current = f.week; return; }
      if (latest == null || f.week > latest) latest = f.week;
      h.p++; a.p++; h.f += f.hs; h.a += f.as; a.f += f.as; a.a += f.hs;
      if (f.hs > f.as) { h.w++; a.l++; h.pts += 3; }
      else if (f.hs < f.as) { a.w++; h.l++; a.pts += 3; }
      else { h.d++; a.d++; h.pts++; a.pts++; }
    });
    var rows = order.map(function (n) { return teams[n]; });
    rows.sort(function (x, y) {
      return y.pts - x.pts || (y.f - y.a) - (x.f - x.a) || y.f - x.f || y.w - x.w || x.name.localeCompare(y.name);
    });
    if (rows.length) {
      var h = '<table class="lt"><thead><tr><th class="lt-pos">#</th><th class="lt-team">Team</th><th>P</th><th class="lt-x">W</th><th class="lt-x">D</th><th class="lt-x">L</th><th>+/-</th><th class="lt-pts">Pts</th></tr></thead><tbody>';
      rows.forEach(function (t, i) {
        var diff = t.f - t.a;
        h += '<tr' + (i === 0 && t.p ? ' class="is-top"' : '') + '><td class="lt-pos">' + (i + 1) + '</td><td class="lt-team">' + txt(t.name) +
          '</td><td>' + t.p + '</td><td class="lt-x">' + t.w + '</td><td class="lt-x">' + t.d + '</td><td class="lt-x">' + t.l +
          '</td><td>' + (diff > 0 ? '+' : '') + diff + '</td><td class="lt-pts">' + t.pts + '</td></tr>';
      });
      tableEl.innerHTML = h + '</tbody></table>';
    }
    var upd = document.getElementById('lg-updated');
    if (upd) upd.textContent = latest != null ? 'After week ' + latest : 'Season starts soon';
    function list(week, el) {
      var items = fx.filter(function (f) { return f.week === week; });
      if (!el || !items.length) return items;
      el.innerHTML = items.map(function (f) {
        var mid = f.played ? '<span class="fx-score">' + f.hs + ' – ' + f.as + '</span>' : '<span class="fx-vs">v</span>';
        var hc = f.played && f.hs < f.as ? ' is-lost' : '', ac = f.played && f.as < f.hs ? ' is-lost' : '';
        return '<div class="fx"><div class="fx-team' + hc + '">' + txt(f.home) + '</div><div class="fx-mid">' + mid +
          '</div><div class="fx-team is-away' + ac + '">' + txt(f.away) + '</div></div>';
      }).join('');
      return items;
    }
    function set(id, s) { var el = document.getElementById(id); if (el) el.textContent = s; }
    if (current != null) {
      var now = list(current, document.getElementById('lg-fixtures'));
      set('lg-fixtures-title', 'Week ' + current + ' Fixtures');
      set('lg-fixtures-meta', now[0] && now[0].date ? day(now[0].date) : 'This week');
    } else if (fx.length) {
      set('lg-fixtures-title', 'Season Complete');
      set('lg-fixtures-meta', '');
      var fe = document.getElementById('lg-fixtures');
      if (fe) fe.innerHTML = '<p class="league-empty">Every match has been played. Congratulations to ' + txt(rows[0].name) + '!</p>';
    }
    var lastWeek = null;
    fx.forEach(function (f) { if (f.played && f.week !== current && (lastWeek == null || f.week > lastWeek)) lastWeek = f.week; });
    if (lastWeek != null) {
      var done = list(lastWeek, null).filter(function (f) { return f.played; });
      var re = document.getElementById('lg-results');
      fx = done; list(lastWeek, re);
      set('lg-results-title', 'Week ' + lastWeek + ' Results');
      set('lg-results-meta', done[0] && done[0].date ? day(done[0].date) : '');
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run();
})();
