/* Dr. Kim's Lab — interface behaviours.
   Theme, archive filtering, command search, TOC scroll-spy, copy actions. */
(function () {
  'use strict';

  var $ = function (sel, scope) { return (scope || document).querySelector(sel); };
  var $$ = function (sel, scope) { return Array.prototype.slice.call((scope || document).querySelectorAll(sel)); };
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------------------------------------------------------------- theme */
  var root = document.documentElement;
  var themeBtn = $('[data-theme-toggle]');
  var themeMeta = $$('meta[name="theme-color"]');

  function applyTheme(theme, remember) {
    root.setAttribute('data-theme', theme);
    if (remember) { try { localStorage.setItem('dkl-theme', theme); } catch (e) {} }
    themeMeta.forEach(function (m) {
      m.setAttribute('content', theme === 'dark' ? '#0D0D10' : '#FBFAF7');
    });
    if (themeBtn) {
      themeBtn.setAttribute('aria-label', theme === 'dark' ? 'Switch to light theme' : 'Switch to dark theme');
      themeBtn.setAttribute('title', theme === 'dark' ? 'Light theme' : 'Dark theme');
    }
  }
  applyTheme(root.getAttribute('data-theme') || 'light', false);
  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      applyTheme(next, true);
    });
  }
  if (window.matchMedia) {
    var mq = window.matchMedia('(prefers-color-scheme: dark)');
    var onChange = function (e) {
      var stored = null;
      try { stored = localStorage.getItem('dkl-theme'); } catch (err) {}
      if (!stored) { applyTheme(e.matches ? 'dark' : 'light', false); }
    };
    if (mq.addEventListener) { mq.addEventListener('change', onChange); }
    else if (mq.addListener) { mq.addListener(onChange); }
  }

  /* --------------------------------------------------------- sticky header */
  var head = $('#site-head');
  if (head) {
    var onStuck = function () {
      if (window.scrollY > 8) { head.classList.add('is-stuck'); }
      else { head.classList.remove('is-stuck'); }
    };
    window.addEventListener('scroll', onStuck, { passive: true });
    onStuck();
  }

  /* ------------------------------------------------------ reading progress */
  var progress = $('#progress');
  var tocBar = $('#toc-bar');
  var tocPct = $('#toc-pct');
  var articleProse = $('#prose');

  function updateProgress() {
    var doc = document.documentElement;
    var max = doc.scrollHeight - doc.clientHeight;
    var ratio = max > 0 ? doc.scrollTop / max : 0;
    ratio = Math.max(0, Math.min(1, ratio));
    if (progress) { progress.style.width = (ratio * 100).toFixed(2) + '%'; }
    if (articleProse && (tocBar || tocPct)) {
      var rect = articleProse.getBoundingClientRect();
      var span = articleProse.offsetHeight - window.innerHeight * 0.35;
      var local = span > 0 ? (-rect.top + window.innerHeight * 0.35) / span : (rect.top < 0 ? 1 : 0);
      local = Math.max(0, Math.min(1, local));
      if (tocBar) { tocBar.style.width = (local * 100).toFixed(1) + '%'; }
      if (tocPct) { tocPct.textContent = Math.round(local * 100) + '%'; }
    }
  }
  var progressTick = false;
  window.addEventListener('scroll', function () {
    if (progressTick) { return; }
    progressTick = true;
    window.requestAnimationFrame(function () { updateProgress(); progressTick = false; });
  }, { passive: true });
  window.addEventListener('resize', updateProgress);
  updateProgress();

  /* -------------------------------------------------------- TOC scroll-spy */
  var tocList = $('.toc-rail .toc-list');
  var headings = $$('#prose h2[id]');
  if (tocList && headings.length) {
    var links = $$('a', tocList);
    var setActive = function (id) {
      links.forEach(function (a) {
        var li = a.parentElement;
        var on = a.getAttribute('href') === '#' + id;
        li.classList.toggle('is-active', on);
        if (on) { a.setAttribute('aria-current', 'true'); } else { a.removeAttribute('aria-current'); }
      });
    };
    var spy = function () {
      var offset = (head ? head.offsetHeight : 64) + 120;
      var current = headings[0].id;
      for (var i = 0; i < headings.length; i++) {
        if (headings[i].getBoundingClientRect().top <= offset) { current = headings[i].id; }
        else { break; }
      }
      setActive(current);
    };
    var spyTick = false;
    window.addEventListener('scroll', function () {
      if (spyTick) { return; }
      spyTick = true;
      window.requestAnimationFrame(function () { spy(); spyTick = false; });
    }, { passive: true });
    spy();
  }

  /* mobile TOC closes after a jump */
  $$('.toc-mobile a').forEach(function (a) {
    a.addEventListener('click', function () {
      var d = a.closest('details');
      if (d) { d.open = false; }
    });
  });

  /* ------------------------------------------------------------- copy util */
  function legacyCopy(text) {
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed';
    ta.style.top = '-1000px';
    document.body.appendChild(ta);
    ta.select();
    var ok = false;
    try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
    document.body.removeChild(ta);
    return ok;
  }

  function copyText(text) {
    return new Promise(function (resolve) {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(function () { resolve(true); },
          function () { resolve(legacyCopy(text)); });
      } else {
        resolve(legacyCopy(text));
      }
    });
  }

  /* copy buttons on code and prompt blocks */
  $$('.code-block .copy').forEach(function (btn) {
    var label = btn.querySelector('span') || btn;
    var original = label.textContent;
    btn.addEventListener('click', function () {
      var block = btn.closest('.code-block');
      var code = block ? block.querySelector('code') : null;
      if (!code) { return; }
      copyText(code.innerText).then(function (ok) {
        btn.setAttribute('data-state', ok ? 'copied' : 'error');
        label.textContent = ok ? 'Copied' : 'Press Ctrl+C';
        window.clearTimeout(btn._t);
        btn._t = window.setTimeout(function () {
          btn.removeAttribute('data-state');
          label.textContent = original;
        }, 1900);
      });
    });
  });

  /* copy link / copy feed url */
  $$('[data-copy-link]').forEach(function (btn) {
    var tip = btn.querySelector('.tip');
    btn.addEventListener('click', function () {
      copyText(window.location.href).then(function (ok) {
        if (tip) { tip.textContent = ok ? 'Copied' : 'Copy failed'; }
        btn.setAttribute('data-copied', 'true');
        window.setTimeout(function () {
          btn.removeAttribute('data-copied');
          if (tip) { tip.textContent = 'Copy link'; }
        }, 1800);
      });
    });
  });
  $$('[data-copy-feed]').forEach(function (btn) {
    var label = btn.querySelector('span') || btn;
    var original = label.textContent;
    btn.addEventListener('click', function () {
      copyText(btn.getAttribute('data-copy-feed')).then(function (ok) {
        label.textContent = ok ? 'Feed URL copied' : 'Copy failed';
        window.setTimeout(function () { label.textContent = original; }, 2000);
      });
    });
  });

  /* ---------------------------------------------------------- archive filter */
  var cards = $$('#cards .card');
  var pills = $$('[data-filter]');
  var quick = $('#filter-q');
  var empty = $('#empty-state');
  var status = $('#filter-status');
  var activeFilter = 'all';
  var query = '';

  function applyFilter() {
    if (!cards.length) { return; }
    var q = query.trim().toLowerCase();
    var shown = 0;
    cards.forEach(function (card) {
      var catOk = activeFilter === 'all' || card.getAttribute('data-cat') === activeFilter;
      var textOk = !q || (card.getAttribute('data-text') || '').indexOf(q) !== -1;
      var on = catOk && textOk;
      card.classList.toggle('is-hidden', !on);
      if (on) { shown++; }
    });
    pills.forEach(function (p) {
      var isAll = p.getAttribute('data-filter') === 'all';
      var on = isAll ? (activeFilter === 'all') : (p.getAttribute('data-filter') === activeFilter);
      p.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    if (empty) { empty.hidden = shown !== 0; }
    if (status) {
      if (q || activeFilter !== 'all') {
        var bits = [];
        bits.push(shown + (shown === 1 ? ' note' : ' notes'));
        if (activeFilter !== 'all') {
          var label = '';
          pills.forEach(function (p) {
            if (p.getAttribute('data-filter') === activeFilter) { label = p.firstChild.textContent.trim(); }
          });
          bits.push('in ' + label);
        }
        if (q) { bits.push('matching “' + query.trim() + '”'); }
        status.textContent = bits.join(' ');
        status.hidden = false;
      } else {
        status.hidden = true;
      }
    }
  }

  pills.forEach(function (p) {
    p.addEventListener('click', function () {
      activeFilter = p.getAttribute('data-filter');
      applyFilter();
    });
  });
  $$('[data-filter-reset]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      activeFilter = 'all';
      query = '';
      if (quick) { quick.value = ''; }
      applyFilter();
    });
  });
  if (quick) {
    quick.addEventListener('input', function () { query = quick.value; applyFilter(); });
    quick.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { quick.value = ''; query = ''; applyFilter(); quick.blur(); }
    });
  }

  /* ------------------------------------------------------------- search UI */
  var overlay = $('#search');
  var indexEl = $('#search-index');
  var input = $('#search-input');
  var resultsEl = $('#search-results');
  var countEl = $('#search-count');
  var INDEX = [];
  try { INDEX = JSON.parse(indexEl.textContent || '[]'); } catch (e) { INDEX = []; }
  var selected = -1;
  var lastFocus = null;

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c];
    });
  }
  function escapeRe(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }
  function highlight(text, q) {
    if (!q) { return esc(text); }
    var re = new RegExp('(' + escapeRe(q) + ')', 'ig');
    return esc(text).replace(re, '<mark>$1</mark>');
  }

  function score(item, q) {
    var t = (item.t + ' ' + item.d + ' ' + item.k + ' ' + item.c).toLowerCase();
    if (t.indexOf(q) === -1) { return -1; }
    var s = 0;
    if (item.t.toLowerCase().indexOf(q) !== -1) { s += 6; }
    if (item.k.toLowerCase().indexOf(q) !== -1) { s += 3; }
    if (item.c.toLowerCase().indexOf(q) !== -1) { s += 2; }
    if (item.d.toLowerCase().indexOf(q) !== -1) { s += 1; }
    return s;
  }

  function render(q) {
    if (!resultsEl) { return; }
    var query2 = q.trim().toLowerCase();
    var list = INDEX.map(function (it) { return { it: it, s: query2 ? score(it, query2) : 1 }; })
      .filter(function (x) { return x.s > 0; })
      .sort(function (a, b) { return b.s - a.s; })
      .slice(0, 8)
      .map(function (x) { return x.it; });

    selected = list.length ? 0 : -1;
    resultsEl.innerHTML = '';

    if (!list.length) {
      resultsEl.innerHTML = '<div class="search-empty"><b>Nothing in the notebook</b>No note matches “' +
        esc(q.trim()) + '”. Try a broader word, or browse the archive.</div>';
      if (countEl) { countEl.textContent = '0 results'; }
      return;
    }

    list.forEach(function (it, i) {
      var a = document.createElement('a');
      a.className = 'search-row';
      a.href = it.u;
      a.setAttribute('role', 'option');
      a.setAttribute('aria-selected', i === 0 ? 'true' : 'false');
      a.setAttribute('data-cat', it.s);
      a.innerHTML =
        '<span class="search-row-cat">' + esc(it.c) + '</span>' +
        '<span class="search-row-title">' + highlight(it.t, q.trim()) + '</span>' +
        '<span class="search-row-deck">' + highlight(it.d, q.trim()) + '</span>' +
        '<span class="search-row-meta">' + esc(it.m) + ' · ' + it.r + ' min</span>';
      resultsEl.appendChild(a);
    });
    if (countEl) {
      countEl.textContent = list.length + (list.length === 1 ? ' result' : ' results');
    }
  }

  function openSearch() {
    if (!overlay) { return; }
    lastFocus = document.activeElement;
    overlay.hidden = false;
    document.body.style.overflow = 'hidden';
    if (input) {
      input.value = '';
      render('');
      window.setTimeout(function () { input.focus(); }, 20);
    }
  }
  function closeSearch() {
    if (!overlay || overlay.hidden) { return; }
    overlay.hidden = true;
    document.body.style.overflow = '';
    if (lastFocus && lastFocus.focus) { lastFocus.focus(); }
  }

  $$('[data-search-open]').forEach(function (b) { b.addEventListener('click', openSearch); });
  $$('[data-search-close]').forEach(function (b) { b.addEventListener('click', closeSearch); });

  if (input) {
    input.addEventListener('input', function () { render(input.value); });
    input.addEventListener('keydown', function (e) {
      var rows = $$('.search-row', resultsEl);
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
        e.preventDefault();
        if (!rows.length) { return; }
        selected = e.key === 'ArrowDown'
          ? (selected + 1) % rows.length
          : (selected - 1 + rows.length) % rows.length;
        rows.forEach(function (r, i) { r.setAttribute('aria-selected', i === selected ? 'true' : 'false'); });
        rows[selected].scrollIntoView({ block: 'nearest' });
      } else if (e.key === 'Enter') {
        if (rows.length && selected > -1) {
          e.preventDefault();
          window.location.href = rows[selected].getAttribute('href');
        }
      } else if (e.key === 'Escape') {
        e.preventDefault();
        closeSearch();
      }
    });
  }

  document.addEventListener('keydown', function (e) {
    var tag = (document.activeElement && document.activeElement.tagName) || '';
    var typing = tag === 'INPUT' || tag === 'TEXTAREA' || document.activeElement.isContentEditable;
    if ((e.key === 'k' || e.key === 'K') && (e.metaKey || e.ctrlKey)) {
      e.preventDefault();
      if (overlay && overlay.hidden) { openSearch(); } else { closeSearch(); }
    } else if (e.key === '/' && !typing && !e.metaKey && !e.ctrlKey) {
      if (overlay && overlay.hidden) { e.preventDefault(); openSearch(); }
    } else if (e.key === 'Escape' && overlay && !overlay.hidden) {
      closeSearch();
    }
  });

  /* --------------------------------------------- in-page anchors offset */
  $$('a[href^="#"]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      var id = a.getAttribute('href');
      if (id.length < 2) { return; }
      var target = document.getElementById(id.slice(1));
      if (!target) { return; }
      e.preventDefault();
      var offset = (head ? head.offsetHeight : 64) + 16;
      var top = target.getBoundingClientRect().top + window.scrollY - offset;
      window.scrollTo({ top: top, behavior: reduceMotion ? 'auto' : 'smooth' });
      history.replaceState(null, '', id);
      if (target.hasAttribute('tabindex')) { target.focus(); }
    });
  });
})();
