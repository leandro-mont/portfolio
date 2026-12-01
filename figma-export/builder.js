const fonts = await figma.listAvailableFontsAsync();
const has = (fam, st) => fonts.some(f => f.fontName.family === fam && f.fontName.style === st);
const qStyles = fonts.filter(f => f.fontName.family === 'Quicksand').map(f => f.fontName.style);
const W2S = { 300: ['Light'], 400: ['Regular'], 500: ['Medium'], 600: ['SemiBold', 'Semi Bold'], 700: ['Bold'] };
const fontFor = (f, w) => {
  if (f === 'H') return has('Shadows Into Light', 'Regular') ? { family: 'Shadows Into Light', style: 'Regular' } : { family: 'Inter', style: 'Regular' };
  if (qStyles.length) { for (const s of (W2S[w] || ['Regular'])) if (qStyles.includes(s)) return { family: 'Quicksand', style: s }; return { family: 'Quicksand', style: qStyles.includes('Regular') ? 'Regular' : qStyles[0] }; }
  return { family: 'Inter', style: w >= 700 ? 'Bold' : w >= 600 ? 'Semi Bold' : w >= 500 ? 'Medium' : 'Regular' };
};
const loaded = new Set();
const load = async fn => { const k = fn.family + fn.style; if (!loaded.has(k)) { await figma.loadFontAsync(fn); loaded.add(k); } };
const C = a => ({ r: a[0], g: a[1], b: a[2] });
const solid = a => ({ type: 'SOLID', color: C(a), opacity: a[3] });
const images = []; const warn = [];
const BASE = ARGS.base;
const hashes = {};
async function imgHash(src) {
  if (hashes[src]) return hashes[src];
  const res = await fetch(BASE + 'img/' + src.split('/').pop().replace(/\.[a-z]+$/, '.png'));
  if (!res.ok) throw new Error('fetch ' + res.status);
  const h = figma.createImage(new Uint8Array(await res.arrayBuffer())).hash; hashes[src] = h; return h;
}

let dotTile = figma.currentPage.findOne(n => n.name === 'dot-tile');
const mkTile = (size) => {
  const t = figma.createFrame(); t.name = 'dot-tile'; t.resize(size, size); t.fills = [];
  const e = figma.createEllipse(); e.resize(2.4, 2.4); e.x = size / 2 - 1.2; e.y = size / 2 - 1.2; e.fills = [{ type: 'SOLID', color: { r: 0.902, g: 0.882, b: 0.98 } }]; t.appendChild(e);
  t.x = -400; t.y = -400; return t;
};
if (!dotTile) dotTile = mkTile(24);
const pattern = (tile) => [{ type: 'PATTERN', sourceNodeId: tile.id, tileType: 'RECTANGULAR', scalingFactor: 1, spacing: { x: 0, y: 0 }, horizontalAlignment: 'START' }];
const setF = (node, base, extra) => { try { node.fills = base.concat(extra); } catch (e) { node.fills = base; warn.push('pattern: ' + e.message); } };

function gradPaint(g) {
  const a = g.a * Math.PI / 180; const dx = Math.sin(a), dy = -Math.cos(a); const L = Math.abs(dx) + Math.abs(dy);
  const t = [[dx / L, dy / L, 0.5 - (dx * 0.5 + dy * 0.5) / L], [-dy / L, dx / L, 0.5 - (-dy * 0.5 + dx * 0.5) / L]];
  return { type: 'GRADIENT_LINEAR', gradientTransform: t, gradientStops: g.s.map(s => ({ position: s[1], color: s[0] ? { r: s[0][0], g: s[0][1], b: s[0][2], a: s[0][3] } : { r: 1, g: 1, b: 1, a: 0 } })) };
}
function place(node, n) {
  if (n.rot) {
    const th = n.rot * Math.PI / 180, c = Math.cos(th), s = Math.sin(th);
    const tx = n.cx - (c * n.w / 2 - s * n.h / 2), ty = n.cy - (s * n.w / 2 + c * n.h / 2);
    node.relativeTransform = [[c, -s, tx], [s, c, ty]];
  } else { node.x = n.x; node.y = n.y; }
}
function decorate(f, n) {
  const fills = [];
  if (n.bg) fills.push(solid(n.bg));
  if (n.g) fills.push(gradPaint(n.g));
  f.fills = fills;
  if (n.dots) { const t = mkTile(n.dots); setF(f, fills, pattern(t)); }
  if (n.bw) {
    f.strokes = [solid(n.bc)]; f.strokeAlign = 'INSIDE';
    const [t, r, b, l] = n.bw;
    if (t === r && r === b && b === l) f.strokeWeight = t; else { f.strokeTopWeight = t; f.strokeRightWeight = r; f.strokeBottomWeight = b; f.strokeLeftWeight = l; }
    if (n.dash) f.dashPattern = [6, 4];
  }
  if (n.r) { f.topLeftRadius = Math.min(n.r[0], n.h / 2, n.w / 2); f.topRightRadius = Math.min(n.r[1], n.h / 2, n.w / 2); f.bottomRightRadius = Math.min(n.r[2], n.h / 2, n.w / 2); f.bottomLeftRadius = Math.min(n.r[3], n.h / 2, n.w / 2); }
  const fx = [];
  if (n.sh) fx.push({ type: 'DROP_SHADOW', color: { r: n.sh.c[0], g: n.sh.c[1], b: n.sh.c[2], a: n.sh.c[3] }, offset: { x: n.sh.x, y: n.sh.y }, radius: n.sh.b, spread: n.sh.sp, visible: true, blendMode: 'NORMAL' });
  if (n.bl) fx.push({ type: 'BACKGROUND_BLUR', radius: n.bl, visible: true });
  if (fx.length) f.effects = fx;
  if (n.op) f.opacity = n.op;
}
const TN = { 'T': null };
async function build(n, parent) {
  if (n.t === 'F') {
    const f = figma.createFrame(); f.name = n.n || 'frame'; f.resize(Math.max(n.w, 0.01), Math.max(n.h, 0.01));
    f.clipsContent = !!n.clip; decorate(f, n); parent.appendChild(f); place(f, n);
    for (const k of n.k || []) await build(k, f);
    const kids = f.children;
    if (kids.length === 1 && kids[0].type === 'TEXT' && kids[0].textAutoResize === 'WIDTH_AND_HEIGHT' && n.w < 400 && !n.rot) {
      const t = kids[0]; const pl = Math.max(0, t.x), pt = Math.max(0, t.y), pr = Math.max(0, n.w - t.x - t.width), pb = Math.max(0, n.h - t.y - t.height);
      f.layoutMode = 'HORIZONTAL'; f.primaryAxisSizingMode = 'AUTO'; f.counterAxisSizingMode = 'AUTO'; f.counterAxisAlignItems = 'CENTER';
      f.paddingLeft = Math.round(pl); f.paddingRight = Math.round(Math.max(pr, pl > 0 ? pl : 0)); f.paddingTop = Math.round(pt); f.paddingBottom = Math.round(pb);
    }
    return f;
  }
  if (n.t === 'T') {
    const t = figma.createText();
    const first = n.rs[0];
    const fn0 = fontFor(first[2], first[3]); await load(fn0); t.fontName = fn0;
    t.characters = n.ch;
    for (const r of n.rs) {
      const fn = fontFor(r[2], r[3]); await load(fn);
      t.setRangeFontName(r[0], r[1], fn); t.setRangeFontSize(r[0], r[1], r[4]);
      t.setRangeFills(r[0], r[1], [solid(r[5])]);
      if (r[6]) t.setRangeTextDecoration(r[0], r[1], 'UNDERLINE');
      if (r[8]) t.setRangeLetterSpacing(r[0], r[1], { unit: 'PIXELS', value: r[8] });
    }
    t.lineHeight = { unit: 'PIXELS', value: n.lh };
    t.textAlignHorizontal = { L: 'LEFT', C: 'CENTER', R: 'RIGHT' }[n.al];
    parent.appendChild(t);
    if (n.auto) { t.textAutoResize = 'WIDTH_AND_HEIGHT'; } else { t.resize(n.w, Math.max(n.h, 1)); t.textAutoResize = 'HEIGHT'; }
    t.name = n.ch.slice(0, 40);
    if (n.rot) { n.w = t.width; n.h = t.height; }
    else if (n.auto && n.al === 'C') { n = Object.assign({}, n, { x: n.x + (n.w - t.width) / 2 }); }
    place(t, n);
    return t;
  }
  if (n.t === 'I') {
    const r = figma.createRectangle(); r.name = n.src.split('/').pop(); r.resize(n.w, n.h);
    try { r.fills = [{ type: 'IMAGE', scaleMode: 'FILL', imageHash: await imgHash(n.src) }]; } catch (e) { r.fills = [{ type: 'SOLID', color: { r: 0.93, g: 0.92, b: 0.98 } }]; warn.push('img ' + n.src + ' ' + e.message); }
    if (n.r) r.cornerRadius = n.r[0];
    if (n.op) r.opacity = n.op;
    if (n.mask) {
      const m = n.mask;
      const svg = figma.createNodeFromSvg(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="${m.vb}" width="${m.vb.split(' ')[2]}" height="${m.vb.split(' ')[3]}"><path d="${m.d}" fill="#000"/></svg>`);
      const v = svg.findOne(x => x.type === 'VECTOR');
      parent.appendChild(v); svg.remove();
      v.resize(m.w, m.h); v.x = m.x; v.y = m.y; v.name = 'Máscara da foto';
      parent.appendChild(r); place(r, n);
      v.isMask = true;
      const g = figma.group([v, r], parent); g.name = 'Foto (máscara)';
    } else { parent.appendChild(r); place(r, n); }
    images.push([r.id, n.src]);
    return r;
  }
  if (n.t === 'S') {
    try { const s = figma.createNodeFromSvg(n.svg); s.name = 'ícone'; parent.appendChild(s); s.resize(n.w, n.h); s.x = n.x; s.y = n.y; } catch (e) { warn.push('svg ' + e.message); }
  }
}

async function buildPage(D, NAME, POS) {
const right = figma.currentPage.children.filter(c => c.name !== 'dot-tile').reduce((e, c) => Math.max(e, c.x + c.width), -120);
const page = figma.createFrame(); page.name = NAME; page.resize(D.w, D.h);
page.x = POS !== null ? POS : right + 120; page.y = 0;
setF(page, [{ type: 'SOLID', color: { r: 1, g: 1, b: 1 } }], pattern(dotTile));
page.clipsContent = true;
// soft glows (as on the site background)
const glow = (cx, cy, w, h, col, op) => { const g = figma.createEllipse(); g.name = 'brilho'; g.resize(w, h); g.x = cx - w / 2; g.y = cy - h / 2; g.fills = [{ type: 'GRADIENT_RADIAL', gradientTransform: [[1, 0, 0], [0, 1, 0]], gradientStops: [{ position: 0, color: { r: col[0], g: col[1], b: col[2], a: op } }, { position: 0.7, color: { r: col[0], g: col[1], b: col[2], a: 0 } }] }]; page.appendChild(g); g.locked = true; };
glow(D.w * 0.15, -128, 1920, 1152, [0.486, 0.361, 1], 0.10);
glow(D.w * 0.95, 320, 1600, 960, [0.655, 0.545, 0.98], 0.08);
for (const k of D.k) await build(k, page);
return page.id;
}
const PAGES = ARGS.pages;
const out = [];
for (const [name, file, pos] of PAGES) {
  const res = await fetch(BASE + file + '.json');
  if (!res.ok) return { error: 'fetch ' + res.status, done: out };
  const D = JSON.parse(await res.text());
  out.push(await buildPage(D, name, pos));
}

return { pages: out, images, warn: warn.slice(0, 8), fonts: [...loaded] };
