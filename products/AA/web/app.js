/* Artasy - UI + the music and background sounds of the app (Web Audio) */
(() => {
  const $ = (s, r = document) => r.querySelector(s);

  /* ---------- Tunes and background sounds: the music and the sounds of the Artasy app ---------- */
  // Each tune is a piece of the app's music and each background sound a short recording (audio/*.mp3, cut by tools/build_audio.py).
  // (The app calls the tunes moods; the page never uses that word.)
  // A piece loops by laying its end, fading out, over its own start, fading in: `fade` is that overlap in seconds and `rho`
  // says how alike the two stretches are (it shapes the cross-fade so the loudness stays even).
  const TUNES = {
    cozy:   { label: 'Cozy',   sub: 'Soft piano',      title: 'Soft Piano Music Playlist',            by: '',              file: 'music-cozy',   fade: 3, rho: .5, ambient: 'rain',   desc: 'Soft piano, a warm blanket and nowhere to be.' },
    airy:   { label: 'Airy',   sub: 'Lofi beat',       title: 'New World Relaxing Lofi Music',        by: 'Clavier-Music', file: 'music-airy',   fade: 3, rho: .3, ambient: 'forest', desc: 'Light and open, like a window left ajar.' },
    dreamy: { label: 'Dreamy', sub: 'Nostalgic piano', title: 'Nostalgic Piano from Artasy Playlist', by: '',              file: 'music-dreamy', fade: 3, rho: .2, ambient: 'night',  desc: 'Floating somewhere between stars and daydreams.' },
    joyful: { label: 'Joyful', sub: 'Rain and beat',   title: 'Tell Me Why - Rain and Relaxing Beat', by: 'Clavier-Music', file: 'music-joyful', fade: 3, rho: .2, ambient: '',       desc: 'A little bounce in your step, with rain on the glass.' },
    calm:   { label: 'Calm',   sub: 'Ambient',         title: 'Peace of Mind Calm Ambient Music',     by: 'Clavier-Music', file: 'music-calm',   fade: 3, rho: .3, ambient: 'ocean',  desc: 'Slow breaths. Soft light on the water.' }
  };
  const AMBIENT = {
    night:  { label: 'Night',  file: 'amb-night',  fade: 2,   rho: 0, icon: '<path d="M9 25h12a4.6 4.6 0 0 0 .5-9.2A7 7 0 0 0 8.2 17.2 4 4 0 0 0 9 25z"/><path d="M24.5 4.5a5 5 0 1 0 4 7.4 4.6 4.6 0 0 1-4-7.4z"/>' },
    rain:   { label: 'Rain',   file: 'amb-rain',   fade: 2.5, rho: 0, icon: '<path d="M9 18h12a4.6 4.6 0 0 0 .5-9.2A7 7 0 0 0 8.2 10.2 4 4 0 0 0 9 18z"/><path d="M10.5 22l-1.2 3.5M16 22l-1.2 3.5M21.5 22l-1.2 3.5M13.3 27l-1 2.5M18.8 27l-1 2.5"/>' },
    forest: { label: 'Forest', file: 'amb-forest', fade: 2.5, rho: 0, icon: '<path d="M16 3.5l-6 9h3.5L8 20h16l-5.5-7.5H22z"/><path d="M16 20v7"/><path d="M6.5 13.5l-3.5 5.5h2.5L2.5 24.5h8"/><path d="M25.5 13.5l3.5 5.5h-2.5l3 5.5h-8"/>' },
    ocean:  { label: 'Ocean',  file: 'amb-ocean',  fade: 2.5, rho: 0, icon: '<path d="M3 17c2.7-3.3 5.3-3.3 8 0s5.3 3.3 8 0 5.3-3.3 8 0"/><path d="M3 23c2.7-3.3 5.3-3.3 8 0s5.3 3.3 8 0 5.3-3.3 8 0"/><path d="M6.5 13.5C8 8.5 13 6 18 7.5c-3 .4-4.7 2.6-4.5 5"/><circle cx="23.5" cy="9" r="1"/><circle cx="27" cy="12.5" r=".8"/>' }
  };

  /* ---------- Audio engine: decoded pieces, each looped with a cross-fade ---------- */
  const Sound = (() => {
    let ctx, master, playing = false;
    const buses = {}, vols = { music: .9, amb: .75 }, cache = new Map(), loops = {}, token = { music: 0, amb: 0 }, want = { music: null, amb: null };
    const gainOf = v => v * v;                               // the slider feels even when the volume follows its square
    const curves = rho => {                                  // cross-fade gains that keep the loudness even, whether the two stretches are alike (rho near 1) or not (near 0)
      const n = 128, up = new Float32Array(n), down = new Float32Array(n);
      for (let i = 0; i < n; i++) {
        const t = i / (n - 1), a = Math.sin(t * Math.PI / 2), b = Math.cos(t * Math.PI / 2), k = 1 / Math.sqrt(a * a + b * b + 2 * rho * a * b);
        up[i] = a * k; down[i] = b * k;
      }
      return { up, down };
    };

    function build() {
      ctx = new (window.AudioContext || window.webkitAudioContext)();
      master = ctx.createGain(); master.gain.value = 0; master.connect(ctx.destination);
      for (const k of ['music', 'amb']) { buses[k] = ctx.createGain(); buses[k].gain.value = gainOf(vols[k]); buses[k].connect(master); }
    }

    async function load(file) {                              // the latest decoded pieces are kept, so going back to a tune is instant
      if (cache.has(file)) { const b = cache.get(file); cache.delete(file); cache.set(file, b); return b; }
      const res = await fetch('audio/' + file + '.mp3');
      if (!res.ok) throw new Error('audio ' + res.status);
      const buf = await ctx.decodeAudioData(await res.arrayBuffer());
      cache.set(file, buf);
      while (cache.size > 4) cache.delete(cache.keys().next().value);
      return buf;
    }

    function makeLoop(buf, def, bus, fadeIn) {
      const dur = buf.duration, fade = Math.min(def.fade, dur / 3), step = dur - fade, cv = curves(def.rho || 0);
      const out = ctx.createGain(), srcs = new Set();
      let next = ctx.currentTime + .08, first = true, alive = true, timer = 0;
      out.connect(bus); out.gain.setValueAtTime(0, next); out.gain.linearRampToValueAtTime(1, next + fadeIn);
      const pass = t => {                                    // one run of the piece: it fades out over its last `fade` seconds while the next run fades in
        const s = ctx.createBufferSource(), g = ctx.createGain();
        s.buffer = buf; s.connect(g); g.connect(out);
        if (first) g.gain.setValueAtTime(1, t); else g.gain.setValueCurveAtTime(cv.up, t, fade);
        g.gain.setValueCurveAtTime(cv.down, t + dur - fade, fade);
        s.start(t); s.stop(t + dur + .05); srcs.add(s); s.onended = () => { srcs.delete(s); g.disconnect(); };
        first = false;
      };
      const pump = () => {
        if (!alive) return;
        while (next < ctx.currentTime + fade + 4) { pass(next); next += step; }
        timer = setTimeout(pump, 400);
      };
      pump();
      return {
        stop(secs) {
          alive = false; clearTimeout(timer);
          const t = ctx.currentTime; out.gain.cancelScheduledValues(t); out.gain.setValueAtTime(out.gain.value, t); out.gain.linearRampToValueAtTime(0, t + secs);
          srcs.forEach(s => { try { s.stop(t + secs + .05); } catch (_) { /* already over */ } });
          setTimeout(() => out.disconnect(), (secs + .3) * 1000);
        }
      };
    }

    function drop(kind) { token[kind]++; const old = loops[kind]; loops[kind] = null; if (old) old.stop(.05); }

    async function swap(kind, def) {                         // change the piece of one bus: the old one fades out, the new one fades in once it is ready
      const id = ++token[kind], old = loops[kind]; loops[kind] = null;
      if (old) old.stop(1.2);
      if (!def) return;
      const buf = await load(def.file);
      if (id !== token[kind] || !playing) return;            // something else was chosen meanwhile, or the sound was paused
      loops[kind] = makeLoop(buf, def, buses[kind], 1.2);
    }

    return {
      get playing() { return playing; },
      async start() {
        if (!ctx) build();
        const ready = ctx.resume(); playing = true;
        master.gain.setTargetAtTime(1, ctx.currentTime, .3);
        await ready;
        await Promise.all(['music', 'amb'].map(k => loops[k] || !want[k] ? 0 : swap(k, want[k])));
      },
      stop() {
        if (!ctx) return; playing = false;
        master.gain.setTargetAtTime(0, ctx.currentTime, .25);
        setTimeout(() => { if (!playing) ctx.suspend(); }, 1000);
      },
      choose(music, amb) {                                   // what should be heard: a tune and a background sound (or none)
        const jobs = [];
        for (const [k, def] of [['music', music], ['amb', amb]]) {
          if (want[k] === def) continue;
          want[k] = def;
          if (!ctx) continue;
          if (playing) jobs.push(swap(k, def)); else drop(k);
        }
        return Promise.all(jobs);
      },
      volume(kind, v) { vols[kind] = v; if (buses[kind]) buses[kind].gain.setTargetAtTime(gainOf(v), ctx.currentTime, .08); }
    };
  })();

  /* ---------- UI: tunes (discs), background sounds, volumes ---------- */
  const tunesEl = $('#tunes'), ambEl = $('#amb'), body = document.body;
  const nowDisc = $('#nowDisc'), nowTune = $('#nowTune'), nowTrack = $('#nowTrack'), tuneDesc = $('#tuneDesc');
  const dock = $('#dock'), dockLabel = $('#dockLabel'), playBtn = $('#playBtn');
  const fill = el => el.style.setProperty('--p', ((el.value - el.min) / (el.max - el.min) * 100) + '%');
  const state = { tune: 'calm', amb: 'ocean' };

  Object.entries(TUNES).forEach(([key, m]) => {
    const b = document.createElement('button'); b.type = 'button'; b.className = 'tune'; b.dataset.tune = key;
    b.innerHTML = `<span class="disc" data-m="${key}" aria-hidden="true"></span><span><b>${m.label}</b> <small>${m.sub}</small></span>`;
    b.addEventListener('click', () => pickTune(key, b));
    tunesEl.append(b, '\n');
  });
  Object.entries(AMBIENT).forEach(([key, a]) => {
    const b = document.createElement('button'); b.type = 'button'; b.className = 'amb-btn'; b.dataset.amb = key;
    b.innerHTML = `<svg viewBox="0 0 32 32" aria-hidden="true">${a.icon}</svg><span>${a.label}</span><i aria-hidden="true"></i>`;
    b.addEventListener('click', () => pickAmbient(state.amb === key ? '' : key, b));   // tap the one that plays to turn it off
    ambEl.append(b, '\n');
  });

  function paint() {                                         // show the choice: buttons and the track line (the colors of the page never change)
    const m = TUNES[state.tune];
    nowDisc.dataset.m = state.tune; nowTune.textContent = m.label;
    nowTrack.textContent = m.title + (m.by ? ' · ' + m.by : '');
    tuneDesc.textContent = m.desc;
    tunesEl.querySelectorAll('.tune').forEach(b => { const on = b.dataset.tune === state.tune; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    ambEl.querySelectorAll('.amb-btn').forEach(b => { const on = b.dataset.amb === state.amb; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    if (dock.classList.contains('on')) dockLabel.textContent = m.label + ' · tap to pause';
  }
  async function run(el, job) {                              // make the choice heard: start the sound if it is off, and show the button as busy until it is ready
    el.setAttribute('aria-busy', 'true');
    try { if (Sound.playing) await job(); else { job(); await toggle(true); } }
    catch (_) { tuneDesc.textContent = 'This sound did not load. Check your connection and try again.'; }
    finally { el.removeAttribute('aria-busy'); }
  }
  const ambDef = key => key ? AMBIENT[key] : null;
  async function pickTune(key, el) {
    state.tune = key; state.amb = TUNES[key].ambient;        // every tune comes with the sound that suits it; change it if you like
    paint();
    await run(el, () => Sound.choose(TUNES[key], ambDef(state.amb)));
  }
  async function pickAmbient(key, el) {
    state.amb = key; paint();
    await run(el, () => Sound.choose(TUNES[state.tune], ambDef(key)));
  }

  [[$('#vol-music'), 'music'], [$('#vol-amb'), 'amb']].forEach(([el, kind]) => {
    fill(el); Sound.volume(kind, +el.value);
    el.addEventListener('input', () => { fill(el); Sound.volume(kind, +el.value); });
  });

  /* ---------- Play / pause ---------- */
  async function toggle(forceOn) {
    const on = forceOn === undefined ? !Sound.playing : forceOn;
    dock.classList.toggle('on', on); playBtn.classList.toggle('playing', on); body.classList.toggle('sound-on', on);
    dockLabel.textContent = on ? TUNES[state.tune].label + ' · tap to pause' : 'Sound off';
    if (!on) { Sound.stop(); return; }
    try { await Sound.start(); } catch (_) { tuneDesc.textContent = 'This sound did not load. Check your connection and try again.'; }
  }
  dock.addEventListener('click', () => toggle());
  playBtn.addEventListener('click', () => toggle());
  Sound.choose(TUNES[state.tune], ambDef(state.amb));
  paint();

  /* ---------- Menu ---------- */
  const menu = $('#menu'), menuBtn = $('#menuBtn');
  const setMenu = open => {
    menu.classList.toggle('open', open); menu.setAttribute('aria-hidden', !open);
    menuBtn.setAttribute('aria-expanded', open);
  };
  menuBtn.addEventListener('click', () => setMenu(!menu.classList.contains('open')));
  menu.addEventListener('click', e => { if (e.target.tagName === 'A') setMenu(false); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') setMenu(false); });

  /* ---------- App links and the Download button ---------- */
  // The app answers any artasy.net link (iOS universal links, Android app links); /co/<id> is one collection.
  const APP = {
    appStore: 'https://apps.apple.com/us/app/artasy-cozy-coloring-book/id6744361460',
    play: 'https://play.google.com/store/apps/details?id=com.eup.artasy&hl=en',
    pkg: 'com.eup.artasy'
  };
  const OS = /Android/i.test(navigator.userAgent) ? 'android'
    : /iPhone|iPad|iPod/i.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1) ? 'ios' : 'desktop';
  // One "Download" button everywhere: iPhone/iPad go to the App Store, Android to Google Play, and on a computer
  // (no phone store to open) it shows a QR code: the phone that scans it is sent to its own store (get.html).
  const SMART = new URL('get.html', location.href).href;   // a phone that opens this address goes straight to its own store
  const DL_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v10m0 0l-4-4m4 4l4-4M5 19.5h14" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  const downloadBtn = (label = 'Start today’s page') => `<a class="store" data-dl href="${(OS === 'android' ? APP.play : APP.appStore).replace(/&/g, '&amp;')}" rel="noopener">${DL_ICON}<span>${label}</span></a>`;
  document.querySelectorAll('[data-stores]').forEach(el => { el.innerHTML = downloadBtn(el.dataset.label); });   // data-label: the words on that button (the first screen says "Pick a page")

  /* ---------- Small pop-up sheets (they can stack: closing one goes back to the one below) ---------- */
  const stack = [];
  const openSheet = (el, focusSel) => {
    stack.push({el, from: document.activeElement}); el.hidden = false; document.body.classList.add('lock');
    const f = $(focusSel, el); if (f) f.focus();
  };
  const closeSheet = () => {
    const top = stack.pop(); if (!top) return;
    top.el.hidden = true; if (!stack.length) document.body.classList.remove('lock');
    if (top.from && top.from.focus) top.from.focus();
  };
  document.addEventListener('click', e => {
    const top = stack[stack.length - 1]; if (!top) return;
    const x = e.target.closest('[data-close]');
    if (e.target === top.el || (x && top.el.contains(x))) closeSheet();
  });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') closeSheet(); });
  let qrLoading = null;                              // the QR library (vendor/qrcode.js) loads only when a computer asks for it
  const loadQR = () => qrLoading || (qrLoading = new Promise((ok, no) => {
    const s = document.createElement('script'); s.src = 'vendor/qrcode.js?v=1'; s.onload = ok; s.onerror = no; document.head.appendChild(s);
  }));
  async function showDownload() {
    openSheet($('#getApp'), '.sheet-x');
    const box = $('#qrBox');
    if (box.firstChild) return;
    try {
      await loadQR();
      const q = qrcode(0, 'M'); q.addData(SMART); q.make();
      box.innerHTML = q.createSvgTag({cellSize: 4, margin: 16, scalable: true}).replace(/fill="black"/g, 'fill="#2E2438"');
    } catch (_) { box.hidden = true; }                // no QR: the link below still works
  }
  $('#qrLink').textContent = SMART.replace(/^https?:\/\//, '');
  $('#qrCopy').addEventListener('click', async e => {
    const b = e.currentTarget, old = b.textContent;
    try { await navigator.clipboard.writeText(SMART); b.textContent = 'Copied ✓'; } catch (_) { b.textContent = 'Select the link and copy it'; }
    setTimeout(() => { b.textContent = old; }, 1800);
  });
  document.addEventListener('click', e => {          // computers: the Download button shows the QR code
    const a = e.target.closest('[data-dl]');
    if (!a || OS !== 'desktop' || e.button || e.metaKey || e.ctrlKey || e.shiftKey) return;
    e.preventDefault(); showDownload();
  });

  function openInApp(path) {                         // Android: opens the app on that page; Chrome sends people without the app to Google Play by itself
    location.href = 'intent://artasy.net' + path + '#Intent;scheme=https;package=' + APP.pkg + ';S.browser_fallback_url=' + encodeURIComponent(APP.play) + ';end';
    setTimeout(() => { if (!document.hidden && document.hasFocus()) location.href = APP.play; }, 2500);   // browsers that ignore intents (in-app browsers)
  }

  /* ---------- "Say hello" for artists: one friendly note, ready to send ---------- */
  const HELLO = {
    to: 'artasyteam@gmail.com',
    subject: 'Artist x Artasy | Collaboration',
    body: ['Hi Artasy team,', '',
      'I’m an artist and I’d like to talk about working together.', '',
      'My name or pen name:', 'Where to see my work (portfolio, Instagram, Behance...):', 'My style, in a few words:',
      'What I have in mind (a collection, a collab, something else?):', 'Anything you’d like to ask me:', '',
      'Thanks for your time.'].join('\r\n')
  };
  const helloQ = 'subject=' + encodeURIComponent(HELLO.subject) + '&body=' + encodeURIComponent(HELLO.body);
  const helloMail = 'mailto:' + HELLO.to + '?' + helloQ;
  const helloGmail = 'https://mail.google.com/mail/?view=cm&fs=1&to=' + HELLO.to + '&' + helloQ.replace('subject=', 'su=');
  const sayHello = $('#sayHello');
  if (sayHello) {
    sayHello.href = helloMail;
    $('#helloMail').href = helloMail; $('#helloGmail').href = helloGmail;
    sayHello.addEventListener('click', e => {
      if (e.button || e.metaKey || e.ctrlKey || e.shiftKey || OS !== 'desktop') return;   // phones go straight to their mail app
      e.preventDefault(); openSheet($('#hello'), '#helloGmail');
    });
    $('#helloCopy').addEventListener('click', async e => {
      const b = e.currentTarget, old = b.textContent;
      try { await navigator.clipboard.writeText(HELLO.to); b.textContent = 'Copied ✓'; } catch (_) { b.textContent = HELLO.to; }
      setTimeout(() => { b.textContent = old; }, 1800);
    });
  }

  /* ---------- Collections: tap one to read its story and see its pages ---------- */
  // Name, artist, story and pictures come from the Artasy admin: see collections-data.js and tools/build_collections.py.
  // /co/<id> is the app's own address for a collection (the app answers any artasy.net link).
  const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
  // A different order on every visit (and never the same collection first twice in a row), so each collection gets its turn at the front of the shelf.
  const COLLECTIONS = (window.ARTASY_COLLECTIONS || []).slice();
  for (let i = COLLECTIONS.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [COLLECTIONS[i], COLLECTIONS[j]] = [COLLECTIONS[j], COLLECTIONS[i]]; }
  try {
    if (COLLECTIONS.length > 1 && String(COLLECTIONS[0].id) === localStorage.getItem('artasy-first-collection')) {
      const j = 1 + Math.floor(Math.random() * (COLLECTIONS.length - 1)); [COLLECTIONS[0], COLLECTIONS[j]] = [COLLECTIONS[j], COLLECTIONS[0]];
    }
    if (COLLECTIONS.length) localStorage.setItem('artasy-first-collection', COLLECTIONS[0].id);
  } catch (_) { /* storage blocked: the order is still random */ }
  const shelf = $('#shelf'), cs = $('#collSheet');
  shelf.innerHTML = COLLECTIONS.map((c, i) => `<a class="coll" href="https://artasy.net/co/${c.id}" data-i="${i}" aria-label="${esc(c.name)}${c.artist ? ', by ' + esc(c.artist) : ''}: read the story and see the pictures"><div class="cover"><img src="img/col/b${c.id}-s.webp" alt="" loading="lazy" decoding="async" draggable="false"></div>
      <h4>${esc(c.name)}</h4>
      <span>${c.artist ? 'by ' + esc(c.artist) : 'An Artasy collection'}</span>
      <p>${esc(c.desc)}</p>
      <em class="go">See the story <i aria-hidden="true">→</i></em></a>`).join('\n');
  const picsEl = $('#csPics'), csScroll = $('.cs-scroll', cs), csImg = $('#csBanner');
  const picCols = n => {                           // pictures per row, so the rows come out even: 6 pictures give 3 + 3, 7 give 4 + 3, 9 give 3 + 3 + 3, 10 give 5 + 5, 12 give 4 + 4 + 4
    // (on a phone two big pictures fit a row; with an odd number one would stand alone on the last row, so three smaller ones are used: 5 give 3 + 2, 9 give 3 + 3 + 3)
    const w = picsEl.clientWidth || innerWidth, g = innerWidth < 640 ? 10 : 14, thumb = c => (w - (c - 1) * g) / c;
    let M = 2;
    for (let c = 3; c <= 5; c++) if (thumb(c) >= 96) M = c;               // as many a row as fit with pictures of at least 96 px
    let best = Math.min(n, M), bc = Infinity;
    for (let c = 2; c <= Math.min(n, M); c++) {                            // the smaller number wins a tie: bigger pictures
      const rows = Math.ceil(n / c), last = n - c * (rows - 1), s = thumb(c);
      const cost = (c - last) / c                                          // how short the last row is
        + (s > 240 ? (s - 240) / 240 * .6 : s < 120 ? (120 - s) / 120 * 1.2 : 0)   // pictures too big or too small
        + (rows > 1 && last === 1 ? .5 : 0);                               // one picture alone on the last row
      if (cost < bc - 1e-9) { bc = cost; best = c; }
    }
    return best;
  };
  let picsShown = 0;
  const layoutPics = () => { if (picsShown) picsEl.style.setProperty('--c', picCols(picsShown)); };
  addEventListener('resize', layoutPics);
  // Pulled down past the top there must be no white gap above the cover: the cover zooms in a little instead, then eases back.
  // Phones bounce by themselves (scrollTop goes below 0); on computers the bounce is stopped and the wheel / trackpad drives the zoom.
  let pull = 0, pullRaf = 0, pullT = 0;            // how far (px) the cover is being pulled at the top
  const stretch = () => {
    const over = Math.max(pull, -csScroll.scrollTop, 0);
    csImg.style.transform = over > .5 ? 'scale(' + (1 + over / Math.max(csImg.offsetHeight, 1)).toFixed(3) + ')' : '';
  };
  const relax = t => {                             // eases back in about half a second, whatever the screen's refresh rate
    const dt = Math.min(64, t - (pullT || t)); pullT = t;
    pull = pull < 1 ? 0 : pull * Math.exp(-dt / 150); stretch();
    pullRaf = pull ? requestAnimationFrame(relax) : (pullT = 0);
  };
  csScroll.addEventListener('scroll', stretch, { passive: true });
  csScroll.addEventListener('wheel', e => {
    if (csScroll.scrollTop > 0 || e.deltaY >= 0) return;
    e.preventDefault();                            // no bounce: it would show the white card behind the cover
    const dy = e.deltaMode === 1 ? e.deltaY * 16 : e.deltaMode === 2 ? e.deltaY * 400 : e.deltaY;
    pull = Math.min(130, pull - dy * .35);
    stretch(); if (!pullRaf) pullRaf = requestAnimationFrame(relax);
  }, { passive: false });
  function showCollection(c) {
    csImg.style.opacity = '0'; csImg.onload = csImg.onerror = () => { csImg.style.opacity = ''; };   // the cover of the collection before must not show while this one loads
    csImg.src = 'img/col/b' + c.id + '.webp'; csImg.alt = c.name;
    $('#csTitle').textContent = c.name;
    $('#csBy').textContent = c.artist ? 'by ' + c.artist : 'An Artasy collection';
    $('#csStory').textContent = c.desc;
    $('#csCount').textContent = c.pics.length + ' pages to color';
    $('#csPics').innerHTML = c.pics.map(([id, t]) => `<figure><img src="img/col/p/${id}.webp" alt="${esc(t)}" loading="lazy" decoding="async"><figcaption>${esc(t)}</figcaption></figure>`).join('\n');
    $('#csAbout').hidden = !c.bio;
    if (c.bio) { $('#csAboutName').textContent = 'About ' + c.artist; $('#csAboutBio').textContent = c.bio; }
    const cta = $('#csCta');
    cta.innerHTML = downloadBtn('Download');
    if (OS === 'android') $('[data-dl]', cta).addEventListener('click', e => { e.preventDefault(); openInApp('/co/' + c.id); });   // opens the app on this collection, Google Play if it is not installed
    pull = 0; stretch();
    openSheet(cs, '.sheet-x');
    csScroll.scrollTop = 0;                        // once it is shown (a hidden pop-up would keep the old scroll position, so the next collection started half way down)
    picsShown = c.pics.length; layoutPics();       // after the pop-up is open, so the width of the grid is known
  }
  shelf.addEventListener('click', e => {
    const a = e.target.closest('a.coll');
    if (!a || e.button || e.metaKey || e.ctrlKey || e.shiftKey) return;   // "open in a new tab" keeps working as usual
    e.preventDefault(); showCollection(COLLECTIONS[+a.dataset.i]);
  });
  window.ArtasyApp = { os: OS, collections: COLLECTIONS.length };

  /* ---------- Line art -> color slider ---------- */
  // The colored picture lies under the line art. The line art sits in a window that slides over it (two transforms, so nothing is laid out or repainted while it
  // moves) and that keeps the slider smooth. A drag, a tap or the mouse over the picture moves it, eased a little; a soft stop of a few pixels at both edges makes the
  // blank page (0) and the fully colored page (100) easy to reach. It sweeps once when it comes into view, to show that it moves, then rests: no loop runs while nobody touches it.
  const BA = [['ba-xmas', 'A cozy living room with a bunny reading, a bear coloring and a sleeping cat']];
  $('#baRow').innerHTML = BA.map(([f, alt]) => `<figure class="ba" style="--pos:50%">
    <img class="ba-color" src="img/${f}-color.jpg" alt="${alt}, colored" decoding="async">
    <div class="ba-cut"><img src="img/${f}-line.jpg" alt="${alt}, line art" decoding="async"></div>
    <div class="ba-rail" aria-hidden="true"><span class="knob"></span></div>
    <input type="range" min="0" max="100" value="50" aria-label="Reveal color: ${alt}"></figure>`).join('');
  document.querySelectorAll('.ba').forEach(f => {
    const r = $('input', f), still = matchMedia('(prefers-reduced-motion: reduce)');
    let cur = 50, goal = 50, raf = 0, down = false, sweep = [];
    const show = v => { f.style.setProperty('--pos', v.toFixed(2) + '%'); r.value = Math.round(v); };
    const tick = () => {
      cur += (goal - cur) * .2;
      if (Math.abs(goal - cur) < .05) cur = goal;
      show(cur);
      raf = cur === goal ? 0 : requestAnimationFrame(tick);
    };
    const go = v => {
      goal = Math.max(0, Math.min(100, v));
      if (still.matches) { cur = goal; show(cur); } else if (!raf) raf = requestAnimationFrame(tick);
    };
    const stopSweep = () => { sweep.forEach(clearTimeout); sweep = []; };
    const fromX = x => { const b = f.getBoundingClientRect(), m = Math.min(24, b.width * .06); return (x - b.left - m) / (b.width - 2 * m) * 100; };
    f.addEventListener('pointerdown', e => { if (e.button) return; stopSweep(); down = true; f.setPointerCapture(e.pointerId); go(fromX(e.clientX)); });
    f.addEventListener('pointermove', e => { if (down || e.pointerType === 'mouse') { stopSweep(); go(fromX(e.clientX)); } });   // the mouse over the picture follows too
    const up = () => { down = false; };
    f.addEventListener('pointerup', up); f.addEventListener('pointercancel', up);
    f.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse' && !down) { if (goal < 15) go(0); else if (goal > 85) go(100); } });   // leaving near an edge settles on it: fully blank or fully colored
    r.addEventListener('input', () => { stopSweep(); go(+r.value); });                                                          // keyboards and screen readers
    if (!still.matches) new IntersectionObserver(([e], io) => {
      if (!e.isIntersecting) return;
      io.disconnect();
      sweep = [24, 76, 50].map((v, i) => setTimeout(() => go(v), 500 + i * 1200));
    }, { threshold: .6 }).observe(f);
  });

  /* ---------- Your diary: a week of pages, one for each day of the week, ending with today's ---------- */
  // Every weekday has its own page (real Artasy pages colored with real palettes, img/diary/, made by tools/build_diary.py): Monday always has the desk lamp,
  // Sunday the nap. The week is the visitor's own, by their clock and time zone: the six days before today, finished, and today's page, blank, so the diary
  // always ends today. Each finished page blooms in color by itself when it comes on screen; today's page colors itself when the visitor taps it.
  // Indexed by Date.getDay() (Sunday is 0): [page id, what the day was about, what the picture shows]
  const WEEK = [
    ['1940180001', 'a slow nap', 'A bear napping on a sofa by a window, with tea and books on the table'],                  // Sun
    ['1940140001', 'desk lamp on', 'A bear in headphones drawing at a desk under a lamp'],                                    // Mon
    ['2910360001', 'cocoa break', 'A mug of cocoa with marshmallows'],                                                      // Tue
    ['1980130001', 'bubble bath', 'A bear and a bunny in a bubble bath with a little duck'],                                 // Wed
    ['1830060001', 'by the fire', 'A bear reading by the fireplace with a cat and a tree'],                                  // Thu
    ['1980040001', 'blanket fort', 'A fort of patchwork blankets with a bear, a bunny and a lantern inside'],                // Fri
    ['1940130001', 'baking day', 'Two bears in chef hats with a tray of cookies in the oven']                                // Sat
  ];
  const daysEl = $('#days');
  if (daysEl) {
    const now = new Date(), back = k => { const d = new Date(now); d.setDate(now.getDate() - k); return d; };
    const weekday = d => d.toLocaleDateString('en-US', { weekday: 'short' }), date = d => d.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
    daysEl.innerHTML = [6, 5, 4, 3, 2, 1, 0].map(k => {
      const d = back(k), [id, note, alt] = WEEK[d.getDay()];
      const imgs = `<img class="d-line" src="img/diary/${id}-line.webp" alt="" loading="lazy" decoding="async"><img class="d-color" src="img/diary/${id}.webp" alt="${k ? esc(alt) : ''}" loading="lazy" decoding="async">`;
      return k
        ? `<figure class="day"><div class="day-pic">${imgs}</div>
        <figcaption><b>${weekday(d)}</b> <span>${date(d)} · ${note}</span></figcaption></figure>`
        : `<figure class="day today"><button type="button" class="day-pic" aria-pressed="false" aria-label="Color today’s page: ${esc(alt)}">${imgs}<span class="day-hint" aria-hidden="true">Color it</span></button>
        <figcaption><b>${weekday(d)} <i>Today</i></b> <span>${date(d)} · ${note}</span></figcaption></figure>`;
    }).join('\n');
    // Nothing pops in: the pictures start loading a screen ahead, and a page blooms (class "bloom", see style.css) only once its pictures are decoded and the card is on
    // screen, a moment after it has faded in. Cards that arrive together (wide screens) bloom left to right; on a phone each one blooms as it is swiped into view.
    const pics = [...daysEl.querySelectorAll('img')];
    const ready = card => Promise.race([Promise.all([...card.querySelectorAll('img')].map(im => im.decode().catch(() => {}))), new Promise(r => setTimeout(r, 6000))]);
    new IntersectionObserver(([e], io) => { if (e.isIntersecting) { io.disconnect(); pics.forEach(im => { im.loading = 'eager'; }); } }, { rootMargin: '1600px 0px' }).observe(daysEl);
    const watch = new IntersectionObserver(entries => entries.filter(e => e.isIntersecting).forEach((e, n) => {
      watch.unobserve(e.target);
      ready(e.target).then(() => setTimeout(() => e.target.classList.add('bloom'), 450 + n * 260));
    }), { threshold: .35 });                         // a third of a card on screen is enough: at the end of a phone's strip the card next to today's is cut by the edge
    daysEl.querySelectorAll('.day:not(.today)').forEach(card => watch.observe(card));
    const mine = $('.today .day-pic', daysEl);       // today's page waits blank; a tap colors it the same way
    if (mine) mine.addEventListener('click', () => {
      const card = mine.closest('.day');
      if (card.classList.contains('bloom')) return;
      mine.setAttribute('aria-pressed', 'true');
      ready(card).then(() => card.classList.add('bloom'));
    });
  }

  // click / tap the logo of the first screen to watch it being written again
  const mark = $('.hero-mark');
  if (mark) mark.addEventListener('click', () => window.ArtasyInk && window.ArtasyInk.write());

  /* ---------- Colors & brushes: palette rings from the app + a few brush looks ---------- */
  (() => {
    const card = $('#studioCard'); if (!card) return;
    // palette names and swatches as they appear in the app (read around the ring), plus how each palette
    // paints the picture: sky, cloud, tree, big log, field, clearing, hat, hat band A/B, pompom, fur, inner ear,
    // scarf A/B, sweater, cuffs, mittens, marshmallow, stick, log seat, log end, flame outer/inner, firewood
    const PALETTES = [
      ['Rustic Autumn', ['#982e25', '#ad481e', '#bc6c27', '#e29f37', '#e6d9ac', '#a1d0be', '#429195', '#265d71', '#031219'],
        ['#e8a23c', '#fff3d6', '#9a3a24', '#b5522a', '#3f9a93', '#a8d8c2', '#c0392b', '#f0b13e', '#fff0cf', '#fff3d6', '#fff1d2', '#f3a98a', '#265d71', '#3f9a93', '#d9812b', '#982e25', '#265d71', '#fffaf0', '#8a3d1f', '#b5522a', '#efbe7e', '#ffc83d', '#ef5a24', '#8c3a1f']],
      ['Basic', ['#977cb3', '#69bcc4', '#d0956d', '#a35e57', '#d76b69', '#e19259', '#eac56a', '#8fb270', '#569b7e', '#356b54'],
        ['#7fcdd6', '#fff9ee', '#a8604f', '#d79b6f', '#86b85f', '#f2d27b', '#e0605e', '#f2c968', '#fff9ee', '#fff9ee', '#fff6e6', '#f4a9a9', '#356b54', '#569b7e', '#977cb3', '#e19259', '#d76b69', '#fffaf0', '#a35e57', '#b86f58', '#f0c99f', '#ffc83d', '#ef5a24', '#a35e57']],
      ['Garden Pop', ['#8d5b74', '#7d5786', '#61838f', '#668452', '#b0a85d', '#c65188', '#994d97', '#51b1d9', '#74b756', '#947851'],
        ['#59b9e3', '#ffffff', '#8e6f48', '#9c7a52', '#6fbc50', '#d8d97a', '#d4559a', '#994d97', '#fbe9f4', '#ffffff', '#fff5f0', '#f59ac0', '#51b1d9', '#8fd0ee', '#8d4fa6', '#d4559a', '#51b1d9', '#fffafa', '#947851', '#8d6a45', '#e0c68f', '#ffc83d', '#ef5a24', '#7b5a3a']],
      ['Velvet Dermis', ['#588f8a', '#68abb1', '#e95e5b', '#ec8a72', '#6a425a', '#884e67', '#de6578', '#e28482', '#eaa797'],
        ['#f5a085', '#ffe9dc', '#6a425a', '#884e67', '#4f9c96', '#f4c0a8', '#e95e5b', '#eaa797', '#ffe9dc', '#ffe9dc', '#fff0e6', '#de6578', '#68abb1', '#4f9c96', '#de6578', '#6a425a', '#68abb1', '#fff7f0', '#6a425a', '#884e67', '#e3a99c', '#ffc83d', '#ef4a2a', '#6a425a']],
      ['Aurora', ['#4f0c3f', '#e93aef', '#eb3f95', '#83f6fb', '#2a648a', '#61d1f6', '#891a69', '#54b4c4', '#77e6c6', '#f0c870'],
        ['#2f6fa0', '#83f6fb', '#891a69', '#5e1650', '#54b4c4', '#77e6c6', '#eb3f95', '#e93aef', '#ffe6fa', '#ffffff', '#fff3fb', '#ff8fc6', '#61d1f6', '#2a648a', '#891a69', '#e93aef', '#61d1f6', '#ffffff', '#891a69', '#5e1650', '#f0c870', '#ffc83d', '#ef5a24', '#4f0c3f']],
      // the next six come from the app's store screenshots (palettes.json of the ASO showcase); they have no hand-made map, so autoRoles() paints the picture for them
      ['Forest Bloom', ['#d0b9d2', '#d6a1da', '#c67bb6', '#c864a4', '#9c527d', '#78a389', '#578146', '#476322', '#2f4b2d', '#19310d']],
      ['Skin', ['#3f2f2b', '#5f4439', '#815e4f', '#a27264', '#c2947e', '#deb374', '#dba487', '#fcb79c', '#ffceb3', '#f4e9b4']],
      ['Green Leaf', ['#fefc8e', '#f5f557', '#cfd736', '#b2d834', '#8fcb13', '#62c11c', '#3a9b27', '#277513', '#01602b', '#024c1f']],
      ['Moonlit', ['#74a4ea', '#6280c5', '#5067cb', '#4047b2', '#d2cbf3', '#b8b2e3', '#a4a8ee', '#8863e2', '#dcfbff', '#b1d7f3']],
      ['Macaroon', ['#fdd4c9', '#fd94b2', '#d9b0d5', '#8b9fd2', '#83c7ef', '#49deda', '#75c5b1', '#8de6f5', '#bce3d9', '#f3e1e7']],
      ['Phoenix Dawn', ['#822817', '#ed2b0a', '#ee5909', '#ffa116', '#ffd71c', '#b41332', '#b44d0f', '#f01d7a', '#f12551', '#a62083']]
    ];
    // the app's brushes and its tool, then its textures, in the order of its brush picker. Every stroke is the app's own preview, cut out of a screenshot
    // (tools/build_brushes.py) and painted in the palette. [name, key, note, where the stroke runs in the 600 x 220 canvas (x from, x to, y from, y to),
    // how dark and how light its color may get, 'xy' when the palette also runs from top to bottom]
    const BRUSHES = [
      ['Ball Pen', 'ball', 'A crisp, steady line, like your favorite pen.', 9, 585, 55, 164, 0, .82],
      ['Brush', 'brush', 'A classic paintbrush: you can see every bristle.', 39, 552, 19, 203, 0, .84],
      ['Pencil', 'pencil', 'Sketchy lines for the tiny details.', 12, 583, 59, 160, 0, .82],
      ['Watercolor', 'water', 'Colors bleed into each other, just like on wet paper.', 92, 500, 17, 197, 0, .95, 'xy'],
      ['Spray', 'spray', 'Speckled color from a can, one tap at a time.', 75, 530, 31, 193, 0, .88],
      ['Soft Brush', 'soft', 'Smooth, blurry edges that blend like a cloud.', 19, 578, 20, 198, 0, .88],
      ['Airbrush', 'air', 'A fine, misty spray for dreamy gradients.', 38, 554, 19, 193, 0, .88],
      ['Light Pen', 'light', 'A line that glows softly in the dark.', 57, 542, 16, 196, .46, .62],
      ['Starlight', 'star', 'A little sparkle wherever you draw.', 20, 577, 10, 211, .74, .95],
      ['Splatter', 'splat', 'Flick a few playful drops of paint.', 57, 529, 21, 190, 0, .7],
      ['Pastel', 'pastel', 'Chalky and cozy, with a little grain.', 34, 559, 25, 193, 0, .86],
      ['Grain', 'grain', 'A little paper grain for a hand-made feel.', 84, 513, 16, 201, 0, .88],
      ['Autograph', 'sign', 'A flowing, signature-style line with a little flourish.', 67, 520, 11, 211, 0, .72],
      ['Bucket', 'bucket', 'Tap a space and fill it with color in one go.', 0, 600, 0, 220, 0, .86]
    ];
    const PATS = [                                   // same order as the thumbnails in img/brush/swatches.webp
      ['Halloween', 'p-halloween', 'Playful skulls and bones for spooky season.', 36, 569, 18, 204, 0, .7],
      ['Polka Dot', 'p-dot', 'A cheerful field of tiny dots.', 115, 473, 6, 212, 0, .74],
      ['Polka Heart', 'p-heart', 'Little hearts wherever you go.', 135, 468, 16, 210, 0, .74],
      ['Cloudy Waves', 'p-wave', 'Japanese waves, ripple after ripple.', 145, 450, 12, 209, 0, .66],
      ['Flowers', 'p-flower', 'A whole garden of blooms, petal after petal.', 155, 442, 8, 200, 0, .72],
      ['Straight Woodgrain', 'p-wood', 'Warm wood, straight with the grain.', 139, 459, 8, 207, 0, .6],
      ['Cross Woodgrain', 'p-cross', 'Rich wood with a cross grain.', 111, 489, 16, 208, 0, .6],
      ['Inky Stripes', 'p-stripe', 'Bold, inky stripes with wobbly edges.', 153, 443, 13, 208, 0, .82],
      ['Linen Grid', 'p-grid', 'A hand-drawn grid, like a sketchbook page.', 168, 430, 15, 205, 0, .66],
      ['Floral Dots', 'p-floral', 'Tiny flowers and dots, sprinkled everywhere.', 113, 484, 8, 199, 0, .68],
      ['Ribbon Bows', 'p-bow', 'Sweet little bows in neat rows.', 186, 412, 10, 209, 0, .72],
      ['Midnight Ink', 'p-ink', 'A flutter of bats on a midnight sky.', 74, 510, 14, 198, 0, .62],
      ['Snowflake', 'p-snow', 'Soft snowflakes drifting down.', 151, 456, 14, 203, 0, .72]
    ];
    const ALL = BRUSHES.concat(PATS);
    const PATH = 'M30 143C110 26 197 216 300 121S487 33 570 114';   // a plain stroke, only drawn when a picture does not load
    const lum = h => { const n = parseInt(h.slice(1), 16); return .2126 * (n >> 16) + .7152 * ((n >> 8) & 255) + .0722 * (n & 255); };
    const sat = h => { const n = parseInt(h.slice(1), 16), r = n >> 16, g = (n >> 8) & 255, b = n & 255; return Math.max(r, g, b) - Math.min(r, g, b); };
    let pal = 0, brush = 'water', seen = false, near = false;

    // palette rings (top half of the app's color wheel)
    const ring = cols => {
      const cx = 65, cy = 66, r0 = 34, r1 = 62, n = cols.length, at = (r, a) => [cx + r * Math.cos(a), cy + r * Math.sin(a)];
      return cols.map((c, i) => {
        const a0 = Math.PI + Math.PI * i / n, a1 = Math.PI + Math.PI * (i + 1) / n;
        const [x0, y0] = at(r1, a0), [x1, y1] = at(r1, a1), [x2, y2] = at(r0, a1), [x3, y3] = at(r0, a0);
        return `<path fill="${c}" d="M${x0.toFixed(1)} ${y0.toFixed(1)}A${r1} ${r1} 0 0 1 ${x1.toFixed(1)} ${y1.toFixed(1)}L${x2.toFixed(1)} ${y2.toFixed(1)}A${r0} ${r0} 0 0 0 ${x3.toFixed(1)} ${y3.toFixed(1)}Z"/>`;
      }).join('');
    };
    const palRow = $('#palRow');
    const fadeEdges = () => {                        // a soft edge on the side that has more palettes behind it, so a narrow window shows that the row scrolls
      const max = palRow.scrollWidth - palRow.clientWidth, x = palRow.scrollLeft;
      palRow.dataset.fade = max <= 1 ? 'none' : x <= 1 ? 'right' : x >= max - 1 ? 'left' : 'both';
    };
    palRow.addEventListener('scroll', fadeEdges, { passive: true });
    new ResizeObserver(fadeEdges).observe(palRow);
    PALETTES.forEach(([name, cols], i) => {
      const b = document.createElement('button'); b.type = 'button'; b.className = 'pal';
      b.innerHTML = `<svg viewBox="0 0 130 70" aria-hidden="true">${ring(cols)}</svg><span>${name}</span>`;
      b.addEventListener('click', () => { pal = i; apply(true); });
      palRow.append(b, '\n');
    });
    const brushRow = $('#brushRow'), patRow = $('#patRow');
    const addChip = (row, [name, key], thumb) => {   // a texture's chip carries its thumbnail from the app (one sprite, in the order of PATS)
      const b = document.createElement('button'); b.type = 'button'; b.className = 'chip'; b.dataset.k = key;
      b.innerHTML = (thumb < 0 ? '' : `<span class="sw" style="background-position:${(thumb / (PATS.length - 1) * 100).toFixed(2)}% 0" aria-hidden="true"></span>`) + name;
      b.addEventListener('click', () => { brush = key; apply(true); });
      row.append(b, '\n');
    };
    BRUSHES.forEach(b => addChip(brushRow, b, -1));
    PATS.forEach((b, i) => addChip(patRow, b, i));
    const showTab = pats => {                        // brushes and textures share one spot so the section stays inside one screen
      $('#tabBrushes').setAttribute('aria-selected', !pats); $('#tabPats').setAttribute('aria-selected', pats);
      brushRow.hidden = pats; patRow.hidden = !pats;
    };
    $('#tabBrushes').addEventListener('click', () => showTab(false));
    $('#tabPats').addEventListener('click', () => showTab(true));

    // ---- the stroke: the app's own picture of it (a mask) over the colors of the palette ----
    const demo = $('#strokeDemo');
    const tone = (h, lo, hi) => {                    // the same hue, kept between a darkest and a lightest lightness so the stroke stays readable on white
      const [l, c, hue] = toLch(hex(h)), k = Math.min(hi, Math.max(lo, l));
      return k === l ? h : toHex(fromLch(k, c, hue));
    };
    const ready = {};                                // key -> promise: did its picture load (it is fetched the first time the brush is chosen)
    const load = key => ready[key] || (ready[key] = new Promise(done => {
      const im = new Image(); im.onload = () => done(true); im.onerror = () => { delete ready[key]; done(false); }; im.src = 'img/brush/' + key + '.webp';
    }));
    const still = matchMedia('(prefers-reduced-motion: reduce)');
    let drawn = 0, raf = 0;                          // the drawing that counts now, and the reveal in progress
    function drawStroke(animate) {
      if (!near) return;                             // nothing is fetched before the section is close
      const id = ++drawn; cancelAnimationFrame(raf);
      const [, key, , x0, x1, y0, y1, lo, hi, dir] = ALL.find(b => b[1] === brush), bucket = key === 'bucket';
      const gcols = PALETTES[pal][1].filter(col => lum(col) > 45).map(col => tone(col, lo, hi));   // leave out near-black swatches so the stroke stays bright
      const neon = [...gcols].sort((a, b) => sat(b) - sat(a))[0];
      const stops = gcols.map((col, i) => `<stop offset="${(i / (gcols.length - 1)).toFixed(3)}" stop-color="${col}"/>`).join('');
      const run = dir === 'xy' ? `x1="${x0}" y1="${y0}" x2="${x1}" y2="${y1}"` : `x1="${x0}" y1="0" x2="${x1}" y2="0"`;
      const w0 = Math.max(0, x0 - 30), w1 = Math.min(600, x1 + 30);
      const draw = ok => {
        if (id !== drawn) return;                    // another brush or palette was chosen while the picture was loading
        const fly = animate && !still.matches;
        const body = bucket ? `<rect width="600" height="220" rx="22" fill="${neon}"/>`
          : ok ? '<rect width="600" height="220" fill="url(#sg)" mask="url(#mk)"/>'
          : `<path d="${PATH}" fill="none" stroke="url(#sg)" stroke-width="22" stroke-linecap="round"/>`;
        demo.innerHTML = `<defs>
          <linearGradient id="sg" gradientUnits="userSpaceOnUse" ${run}>${stops}</linearGradient>
          ${ok && !bucket ? `<mask id="mk" maskUnits="userSpaceOnUse" x="0" y="0" width="600" height="220"><image href="img/brush/${key}.webp" width="600" height="220" preserveAspectRatio="none"/></mask>` : ''}
          ${fly ? `<linearGradient id="wg" gradientUnits="userSpaceOnUse" x1="${w0}" y1="0" x2="${w1}" y2="0"><stop id="w1" offset="0" stop-color="#fff"/><stop id="w2" offset="0" stop-color="#000"/></linearGradient>
          <mask id="rv" maskUnits="userSpaceOnUse" x="0" y="0" width="600" height="220">${bucket ? '<circle id="wc" cx="300" cy="110" r="0" fill="#fff"/>' : '<rect width="600" height="220" fill="url(#wg)"/>'}</mask>` : ''}
        </defs><g id="stk"${fly ? ' mask="url(#rv)"' : ''}>${body}</g>`;
        if (!fly) return;
        const a = demo.querySelector('#w1'), b = demo.querySelector('#w2'), c = demo.querySelector('#wc'), t0 = performance.now();
        const step = now => {                        // the stroke is drawn from its first to its last pixel (the bucket spreads from the middle)
          const k = Math.min(1, (now - t0) / 1150), p = k * k * (3 - 2 * k);
          if (c) c.setAttribute('r', (p * 330).toFixed(1));
          else { const f = p * 1.14 - .14; a.setAttribute('offset', Math.max(0, f).toFixed(3)); b.setAttribute('offset', Math.min(1, Math.max(0, f + .14)).toFixed(3)); }
          if (k < 1) raf = requestAnimationFrame(step); else demo.querySelector('#stk').removeAttribute('mask');
        };
        raf = requestAnimationFrame(step);
      };
      (bucket ? Promise.resolve(true) : load(key)).then(draw);
    }

    // ---- the Artasy coloring page, painted with the chosen palette ----
    const art = $('#art'), cA = $('#artA'), cB = $('#artB');
    let roles = null, fadeTimer = 0;
    const hex = h => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];

    // ---- a palette with no hand-made map is painted automatically: every part takes the hue and chroma of one of the palette's
    // own swatches and the lightness it needs (the bunny stays light, the tree dark), and neighbouring parts are kept apart ----
    const lin = v => (v /= 255) <= .04045 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4);
    const gam = v => 255 * Math.min(1, Math.max(0, v <= .0031308 ? 12.92 * v : 1.055 * Math.pow(v, 1 / 2.4) - .055));
    const toLab = ([R, G, B]) => {                   // OKLab: equal steps look equally different
      const r = lin(R), g = lin(G), b = lin(B);
      const l = Math.cbrt(.4122214708 * r + .5363325363 * g + .0514459929 * b), m = Math.cbrt(.2119034982 * r + .6806995451 * g + .1073969566 * b), s = Math.cbrt(.0883024619 * r + .2817188376 * g + .6299787005 * b);
      return [.2104542553 * l + .793617785 * m - .0040720468 * s, 1.9779984951 * l - 2.428592205 * m + .4505937099 * s, .0259040371 * l + .7827717662 * m - .808675766 * s];
    };
    const fromLab = (L, a, b) => {
      const l = Math.pow(L + .3963377774 * a + .2158037573 * b, 3), m = Math.pow(L - .1055613458 * a - .0638541728 * b, 3), s = Math.pow(L - .0894841775 * a - 1.291485548 * b, 3);
      return [gam(4.0767416621 * l - 3.3077115913 * m + .2309699292 * s), gam(-1.2684380046 * l + 2.6097574011 * m - .3413193965 * s), gam(-.0041960863 * l - .7034186147 * m + 1.707614701 * s)];
    };
    const toLch = rgb => { const [L, a, b] = toLab(rgb); return [L, Math.hypot(a, b), (Math.atan2(b, a) * 180 / Math.PI + 360) % 360]; };
    const fromLch = (L, C, H) => {                   // this lightness / chroma / hue, with the chroma reduced until it fits in sRGB
      for (let k = 0; k < 24; k++, C *= .93) {
        const a = C * Math.cos(H * Math.PI / 180), b = C * Math.sin(H * Math.PI / 180), rgb = fromLab(L, a, b), back = toLab(rgb);
        if (Math.abs(back[1] - a) + Math.abs(back[2] - b) < .004) return rgb;
      }
      return fromLab(L, 0, 0);
    };
    const dE = (p, q) => Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]);
    const angDiff = (a, b) => { const d = Math.abs(a - b) % 360; return Math.min(d, 360 - d); };
    const toHex = rgb => '#' + rgb.map(v => Math.round(Math.max(0, Math.min(255, v))).toString(16).padStart(2, '0')).join('');
    const PAPER = { 1: [.972, .03], 8: [.968, .026], 9: [.975, .024], 10: [.972, .02], 17: [.99, .012] };   // cloud, hat band B, pompom, fur, marshmallow: almost white, tinted by the palette
    const FLAMES = { 21: [255, 200, 61], 22: [239, 90, 36] };                                                // the fire stays fire-coloured in every palette
    // part -> [rank in the palette (0 darkest .. 1 lightest), lightness it needs, hue it likes (deg, -1 = any), how much it cares, wants vivid, chroma factor, chroma cap, wants calm]
    const SPEC = {
      0: [.88, .74, 235, 1.1, 0, .95, .17, .1],      // sky
      2: [.20, .50, 45, .5, 0, .9, .15, .12],        // tree
      3: [.40, .55, 40, .5, 0, .9, .15, .12],        // big log
      4: [.70, .69, 140, 1.4, 0, .92, .18, .15],     // field
      5: [1, .86, 85, .3, 0, .8, .14, .12],          // clearing
      6: [.55, .63, 15, .5, 1, 1, 9, 0],             // hat
      7: [.75, .73, 90, .3, .8, .92, 9, 0],          // hat band A
      11: [.90, .77, 10, .8, .3, .8, 9, 0],          // inner ear
      12: [.60, .63, -1, 0, .8, .92, 9, 0],          // scarf A
      13: [.70, .64, -1, 0, .8, .92, 9, 0],          // scarf B
      14: [.42, .59, -1, 0, .8, .9, 9, 0],           // sweater
      15: [.46, .59, -1, 0, .8, .92, 9, 0],          // cuffs
      16: [.70, .67, -1, 0, .6, .85, 9, 0],          // mittens
      18: [.22, .50, 40, .5, 0, .8, 9, 0],           // stick
      19: [.30, .51, 35, .5, .2, .8, 9, 0],          // log seat
      20: [1, .83, 60, .4, 0, .62, 9, 0],            // log end
      23: [.08, .45, 35, .5, 0, .8, 9, 0]            // firewood
    };
    const BIG = [0, 2, 4, 5];                        // the large areas should not share a colour even when they do not touch
    const BLEND = .7;                                // how far a swatch is pulled towards the lightness its part needs
    let REGION = null;                               // area of every part and the length of its border with every other part, measured once from the role map
    const region = () => {
      if (REGION) return REGION;
      const w = cA.width, h = cA.height, area = new Array(24).fill(0), adj = new Float32Array(576);
      const touch = (a, b) => { if (b !== a && b < 24) { adj[a * 24 + b]++; adj[b * 24 + a]++; } };
      for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
        const a = roles[y * w + x]; if (a > 23) continue;
        area[a]++;
        if (x + 1 < w) touch(a, roles[y * w + x + 1]);
        if (y + 1 < h) touch(a, roles[(y + 1) * w + x]);
      }
      return (REGION = { area, adj });
    };
    function autoRoles(sw) {                         // the 24 colours of the picture for a palette given as swatches
      const { area, adj } = region(), n = sw.length;
      const lc = sw.map(h => toLch(hex(h))), Ls = lc.map(c => c[0]), lo = Math.min(...Ls), hi = Math.max(...Ls), cmax = Math.max(...lc.map(c => c[1])) || 1;
      const rank = Ls.map(l => hi > lo ? (l - lo) / (hi - lo) : .5), [, pc, ph] = lc[Ls.indexOf(hi)];
      const fixed = {}, fixedLab = {};
      for (const k in PAPER) fixed[k] = fromLch(PAPER[k][0], Math.min(pc, PAPER[k][1]), ph);
      for (const k in FLAMES) fixed[k] = FLAMES[k];
      for (const k in fixed) fixedLab[k] = toLab(fixed[k]);
      const parts = Object.keys(SPEC).map(Number), col = {}, lab = {};
      parts.forEach(r => {                           // the colour each swatch would give each part
        const sp = SPEC[r];
        col[r] = lc.map(([L, C, H]) => fromLch(L + BLEND * (sp[1] - L), Math.min(C * sp[5], sp[6]), H));
        lab[r] = col[r].map(toLab);
      });
      const pick = {}, use = new Array(n).fill(0);
      const cost = (r, s) => {
        const sp = SPEC[r], [, C, H] = lc[s];
        let c = 3 * Math.pow(rank[s] - Math.min(sp[0], 1), 2);
        if (sp[2] >= 0) c += .45 * sp[3] * (angDiff(H, sp[2]) / 180) * Math.min(1, C / .07);
        c += .35 * sp[4] * (1 - C / cmax) + .35 * sp[7] * (C / cmax) + .1 * Math.max(0, use[s] - 1);
        for (let nb = 0; nb < 24; nb++) {            // touching parts must look different
          const w = adj[r * 24 + nb]; if (w < 30) continue;
          const other = fixedLab[nb] || (pick[nb] !== undefined ? lab[nb][pick[nb]] : null); if (!other) continue;
          const d = dE(lab[r][s], other), dm = .1 + .05 * Math.min(1, w / 500);
          if (d < dm) c += 2 * Math.pow((dm - d) / dm, 2) * Math.min(1, w / 160);
        }
        if (BIG.includes(r)) for (const o of BIG) if (o !== r && pick[o] !== undefined) {
          const d = dE(lab[r][s], lab[o][pick[o]]); if (d < .1) c += .9 * Math.pow((.1 - d) / .1, 2);
        }
        return c;
      };
      const choose = r => { let best = 0, bc = Infinity; for (let s = 0; s < n; s++) { const c = cost(r, s); if (c < bc) { bc = c; best = s; } } return best; };
      const order = parts.slice().sort((a, b) => area[b] - area[a]);   // the big parts choose first
      order.forEach(r => { pick[r] = choose(r); use[pick[r]]++; });
      for (let sweep = 0; sweep < 4; sweep++) order.forEach(r => { use[pick[r]]--; pick[r] = choose(r); use[pick[r]]++; });
      return Array.from({ length: 24 }, (_, i) => toHex(fixed[i] || col[i][pick[i]]));
    }
    const rolesOf = i => PALETTES[i][2] || (PALETTES[i][2] = autoRoles(PALETTES[i][1]));

    function paint(cv) {                             // role map -> flat colors, plus warm firelight near the campfire
      const w = cv.width, h = cv.height, x = cv.getContext('2d'), im = x.createImageData(w, h), d = im.data;
      const rgb = rolesOf(pal).map(hex);
      for (let i = 0; i < roles.length; i++) {
        const r = roles[i]; if (r > 23) continue;      // 255 = outside the frame: stays transparent
        const c = rgb[r], o = i * 4; d[o] = c[0]; d[o + 1] = c[1]; d[o + 2] = c[2]; d[o + 3] = 255;
      }
      x.putImageData(im, 0, 0);
      x.globalCompositeOperation = 'source-atop';
      const fx = w * .667, fy = h * .74, g = x.createRadialGradient(fx, fy, 0, fx, fy, w * .46);
      g.addColorStop(0, 'rgba(255,196,90,.5)'); g.addColorStop(.55, 'rgba(255,170,70,.16)'); g.addColorStop(1, 'rgba(255,170,70,0)');
      x.fillStyle = g; x.fillRect(0, 0, w, h); x.globalCompositeOperation = 'source-over';
    }
    function showPic(animate) {
      if (!roles) return;
      clearTimeout(fadeTimer);
      const xa = cA.getContext('2d');
      if (cB.style.opacity === '1') { xa.clearRect(0, 0, cA.width, cA.height); xa.drawImage(cB, 0, 0); }   // finish a fade in progress
      cB.style.transition = 'none'; cB.style.opacity = '0';
      if (!animate) { xa.clearRect(0, 0, cA.width, cA.height); paint(cA); return; }
      paint(cB); void cB.offsetWidth;
      cB.style.transition = 'opacity .6s ease'; cB.style.opacity = '1';
      fadeTimer = setTimeout(() => { xa.clearRect(0, 0, cA.width, cA.height); xa.drawImage(cB, 0, 0); cB.style.transition = 'none'; cB.style.opacity = '0'; }, 650);
    }
    function loadPic() {                             // the role map (a tiny image) says which part of the picture is which
      const im = new Image();
      im.onload = () => {
        const c = document.createElement('canvas'); c.width = im.naturalWidth; c.height = im.naturalHeight;
        const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(im, 0, 0);
        const d = x.getImageData(0, 0, c.width, c.height).data; roles = new Uint8Array(c.width * c.height);
        for (let i = 0; i < roles.length; i++) roles[i] = d[i * 4];
        cA.width = cB.width = c.width; cA.height = cB.height = c.height; showPic(false); art.classList.add('ready');
      };
      im.src = 'img/pic-roles.png';
    }

    function apply(animate) {
      palRow.querySelectorAll('.pal').forEach((b, i) => b.setAttribute('aria-pressed', i === pal));
      card.querySelectorAll('.chip').forEach(b => b.setAttribute('aria-pressed', b.dataset.k === brush));
      $('#studioNote').textContent = ALL.find(b => b[1] === brush)[2];
      showPic(animate);
      drawStroke(animate);
    }
    apply(false);
    new IntersectionObserver(([e], io) => { if (e.isIntersecting) { io.disconnect(); near = true; loadPic(); drawStroke(false); } }, { rootMargin: '700px 0px' }).observe(card);
    new IntersectionObserver(([e], io) => { if (e.isIntersecting && !seen) { seen = true; drawStroke(true); io.disconnect(); } }, { threshold: .35 }).observe(card);
  })();

  /* ---------- Scroll reveal ---------- */
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .15 });
  document.querySelectorAll('.reveal').forEach(el => io.observe(el));

  /* header turns light while it is over a quiet (dark) page: the first screen, the diary, the sounds and the footer */
  const topBar = $('#top');
  const dark = new Set();
  const darkIo = new IntersectionObserver(es => {
    es.forEach(e => e.isIntersecting ? dark.add(e.target) : dark.delete(e.target));
    topBar.classList.toggle('light', dark.size > 0);
  }, { rootMargin: '-6px 0px -92% 0px' });
  document.querySelectorAll('[data-dark]').forEach(el => darkIo.observe(el));

  /* the header (logo + main links) is hidden over the first screen and fades in while the next section comes up, then stays; its logo takes you back to the top */
  const hbPaint = () => {
    const H = innerHeight, p = Math.min(1, Math.max(0, (Math.max(scrollY, 0) - H * .2) / (H * .6)));
    topBar.style.setProperty('--hb', p.toFixed(3));
    topBar.classList.toggle('on', p > .05);
  };
  let hbQueued = false;
  addEventListener('scroll', () => { if (!hbQueued) { hbQueued = true; requestAnimationFrame(() => { hbQueued = false; hbPaint(); }); } }, { passive: true });
  addEventListener('resize', hbPaint);
  hbPaint();
  $('#barLogo').addEventListener('click', e => {
    if (e.button || e.metaKey || e.ctrlKey || e.shiftKey) return;
    e.preventDefault(); scrollTo({ top: 0, behavior: 'smooth' });
  });
})();
