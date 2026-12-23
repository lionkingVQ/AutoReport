/* Dump of every Artasy collection (name, description, banner, pictures, artist) from the admin, as plain text.
 * How to use: sign in to https://admin.artasy.net, open /collections, paste this into the browser console (F12 > Console).
 * The page turns into one block of text: copy it into data/admin_collections.txt, then run: python tools/build_collections.py
 * Read-only: it only does GET requests. Lines: C|id|order|name|cover|banner|description  P|id|picture ids  A|id|name|collection ids|bio|avatar|signature */
(async () => {
  const get = async (u, json) => { const r = await fetch(u, {credentials: 'same-origin', headers: json ? {Accept: 'application/json'} : {}}); if (!r.ok) throw new Error(u + ' ' + r.status); return json ? r.json() : r.text(); };
  const parse = h => new DOMParser().parseFromString(h, 'text/html');
  const base = u => (u || '').split('?')[0].split('/').pop();
  const clean = s => String(s || '').replace(/\s+/g, ' ').trim();
  const pool = async (items, n, fn) => { const out = new Array(items.length); let i = 0; await Promise.all(Array.from({length: n}, async () => { while (i < items.length) { const k = i++; out[k] = await fn(items[k]); } })); return out; };
  const ids = [];
  for (const p of [1, 2, 3]) {
    parse(await get('/collections?page=' + p)).querySelectorAll('table tbody a[href$="/edit"]').forEach(a => { const m = (a.getAttribute('href') || '').match(/collections\/(\d+)\/edit/); if (m && !ids.includes(+m[1])) ids.push(+m[1]); });
  }
  const cols = await pool(ids, 5, async id => {
    const f = [...parse(await get('/collections/' + id + '/edit')).forms].find(x => x.querySelector('[name=name]'));
    const v = n => (f.querySelector('[name=' + n + ']') || {}).value || '';
    const pj = await get('/collections/' + id + '/pictures', true);
    return {id, index: +v('index'), name: v('name'), image: v('image'), banner: v('banner'), desc: v('description'), pics: pj.pictures.map(p => p.id)};
  });
  const ad = parse(await get('/artists'));
  const imgs = {};
  ad.querySelectorAll('table tbody tr').forEach(tr => { const k = tr.children[0] && tr.children[0].textContent.trim(); if (k) imgs[k] = [...tr.querySelectorAll('img')].map(i => base(i.src)); });
  const aids = [...new Set([...ad.querySelectorAll('table tbody a[href*="/artists/"]')].map(a => (a.getAttribute('href') || '').match(/artists\/(\d+)/)).filter(Boolean).map(m => +m[1]))];
  const artists = await pool(aids, 4, async id => {
    const f = [...parse(await get('/artists/' + id + '/edit')).forms].find(x => x.querySelector('[name=name]'));
    return {id, name: f.querySelector('[name=name]').value.trim(), bio: (f.querySelector('[name=bio]') || {}).value || '', cols: [...f.querySelectorAll('[name="collection_ids[]"]')].filter(c => c.checked).map(c => +c.value), imgs: imgs[id] || []};
  });
  const lines = [];
  cols.sort((a, b) => a.index - b.index || a.id - b.id).forEach(c => lines.push(['C', c.id, c.index, clean(c.name), base(c.image), base(c.banner), clean(c.desc)].join('|')));
  cols.forEach(c => lines.push(['P', c.id, c.pics.join(',')].join('|')));
  artists.forEach(a => lines.push(['A', a.id, clean(a.name), a.cols.join(','), clean(a.bio), a.imgs[0] || '', a.imgs[1] || ''].join('|')));
  const txt = lines.join('\n');
  document.body.innerHTML = '<pre style="white-space:pre-wrap;font:11px monospace;padding:12px">' + txt.replace(/&/g, '&amp;').replace(/</g, '&lt;') + '</pre>';
})();
