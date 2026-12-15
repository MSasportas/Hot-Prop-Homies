/* Runs in the page. Visually hidden text (.sr, .vh) is skipped: it is for screen readers and clipped by design. Returns one entry per problem found on the rendered view: any ellipsis, clipped or sideways-scrolling text,
   a line cut by an overflow:hidden ancestor, a word split across two lines (a break after a hyphen between two letters is allowed; a record like 2-3 or a number like 1-800 is not), a pill left on a different line from the number after it, text inside a tile's padding, or the page scrolling sideways. */
() => {
  const out = [];
  const root = document.documentElement;
  const SLACK = 1;
  const label = (el) => el.tagName.toLowerCase() + (typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\s+/).join('.') : '');
  const where = (el) => [el, el.parentElement, el.parentElement && el.parentElement.parentElement].filter(Boolean).map(label).join(' < ');
  const clipsX = (cs) => cs.overflowX !== 'visible';
  const clipsY = (cs) => cs.overflowY !== 'visible';
  const scrolls = (v) => v === 'auto' || v === 'scroll';
  const add = (kind, el, detail) => out.push({ kind: kind, where: where(el), text: (el.textContent || '').trim().slice(0, 40), detail: detail || '' });

  if (root.scrollWidth > root.clientWidth) {
    const wide = Array.from(document.querySelectorAll('body *')).map((el) => ({ el: el, r: el.getBoundingClientRect() })).filter((x) => x.r.right > root.clientWidth).sort((a, b) => b.r.right - a.r.right).slice(0, 6)
      .map((x) => where(x.el) + ' R=' + x.r.right.toFixed(1) + ' W=' + x.r.width.toFixed(1) + ' pos=' + getComputedStyle(x.el).position + ' "' + (x.el.textContent || '').trim().slice(0, 30) + '"').join(' | ');
    out.push({ kind: 'page-scrolls-sideways', where: 'html', text: '', detail: root.scrollWidth + '>' + root.clientWidth + ' WIDEST: ' + wide });
  }

  for (const el of document.querySelectorAll('#app *, #tabs *, #trk-sheet *, #trk-toast *, #trk-bar *')) {
    if (el.closest('.sr, .vh, [hidden]')) continue;
    const cs = getComputedStyle(el), box = el.getBoundingClientRect();
    if (cs.display === 'none' || cs.visibility === 'hidden' || (!box.width && !box.height) || el.tagName === 'IMG') continue;  /* a photo holds no words, and its border makes it read as clipped while it loads */
    const own = Array.from(el.childNodes).filter((n) => n.nodeType === 3).map((n) => n.textContent).join('');
    const text = (el.textContent || '').trim();

    if (cs.textOverflow === 'ellipsis') add('text-overflow-ellipsis', el);
    if (own.indexOf('…') >= 0) add('ellipsis-character', el);
    if (cs.webkitLineClamp !== 'none' && cs.webkitLineClamp) add('line-clamp', el);

    if (clipsX(cs) && !scrolls(cs.overflowX) && el.scrollWidth > el.clientWidth + SLACK) add('clipped-sideways', el, el.scrollWidth + '>' + el.clientWidth);
    if (clipsY(cs) && !scrolls(cs.overflowY) && el.scrollHeight > el.clientHeight + SLACK) add('clipped-below', el, el.scrollHeight + '>' + el.clientHeight);
    if (scrolls(cs.overflowX) && el.scrollWidth > el.clientWidth + SLACK) add('scrolls-sideways', el, el.scrollWidth + '>' + el.clientWidth);
    if (!el.children.length && text && box.right > root.clientWidth + SLACK) add('text-past-the-screen-edge', el);

    if (!el.children.length && text) {
      const range = document.createRange();
      range.selectNodeContents(el);
      const rect = range.getBoundingClientRect();
      for (let a = el.parentElement; a && a.id !== 'app' && a.id !== 'trk-sheet'; a = a.parentElement) {
        const ac = getComputedStyle(a), ar = a.getBoundingClientRect();
        if (clipsX(ac) && !scrolls(ac.overflowX) && (rect.right > ar.right + SLACK || rect.left < ar.left - SLACK)) { add('text-cut-by-parent-sideways', el, label(a)); break; }
        if (clipsY(ac) && !scrolls(ac.overflowY) && ar.height > 0 && (rect.bottom > ar.bottom + SLACK || rect.top < ar.top - SLACK)) { add('text-cut-by-parent-below', el, label(a)); break; }
      }
    }
  }

  for (const pill of document.querySelectorAll('#app .sp-badge, #app .ptag, #app .lc-pill, #app .tagx.conf, #app .mine, #trk-sheet .sp-badge')) {
    if (pill.closest('[hidden]') || getComputedStyle(pill).display === 'none') continue;
    let next = pill.nextSibling;
    while (next && next.nodeType === 3 && !next.textContent.trim()) next = next.nextSibling;
    if (!next || !/^\s*[+-]?\d/.test(next.textContent)) continue;
    const range = document.createRange();
    range.selectNodeContents(next);
    const first = range.getClientRects()[0], at = pill.getBoundingClientRect();
    if (first && first.width && Math.abs(first.top + first.height / 2 - (at.top + at.height / 2)) > at.height) add('pill-split-from-its-number', pill, next.textContent.trim().slice(0, 12));
  }
  for (const el of document.querySelectorAll('#app .tile *, #app .pcard *, #trk-sheet .tile *')) {
    if (el.children.length || !el.textContent.trim() || el.closest('[hidden]')) continue;
    const tile = el.closest('.tile, .pcard'), tcs = getComputedStyle(tile), range = document.createRange();
    range.selectNodeContents(el);
    const inner = tile.getBoundingClientRect().right - parseFloat(tcs.borderRightWidth) - parseFloat(tcs.paddingRight);
    if (range.getBoundingClientRect().right > inner + SLACK) add('text-in-the-card-padding', el, Math.round(range.getBoundingClientRect().right) + '>' + Math.round(inner));
  }
  for (const rootEl of [document.getElementById('app'), document.getElementById('trk-sheet'), document.getElementById('trk-toast')].filter(Boolean)) {
    const walker = document.createTreeWalker(rootEl, NodeFilter.SHOW_TEXT);
    for (let n = walker.nextNode(); n; n = walker.nextNode()) {
      const el = n.parentElement;
      if (!el || el.closest('.sr, .vh, [hidden]')) continue;
      const cs = getComputedStyle(el);
      if (cs.display === 'none' || cs.visibility === 'hidden') continue;
      const re = /\S{3,}/g;
      for (let m = re.exec(n.textContent); m; m = re.exec(n.textContent)) {
        let split = false;
        for (let i = 1; i < m[0].length && !split; i++) {
          const before = document.createRange(), after = document.createRange();
          before.setStart(n, m.index + i - 1); before.setEnd(n, m.index + i);
          after.setStart(n, m.index + i); after.setEnd(n, m.index + i + 1);
          const a = before.getClientRects()[0], b = after.getClientRects()[0];
          const hyphenBetweenLetters = m[0][i - 1] === '-' && /[A-Za-z]/.test(m[0][i - 2] || '') && /[A-Za-z]/.test(m[0][i]);
          split = !!(a && b && Math.abs(a.top - b.top) > a.height / 2 && !hyphenBetweenLetters);
        }
        if (split) out.push({ kind: 'word-split-across-lines', where: where(el), text: m[0], detail: '' });
      }
    }
  }
  return out;
}
