// Draws the Catalogue's map of the walks (_includes/town-map.svg): Belgium as a grid of
// grey dots, and one circle per town where photographs were made.
// Run once from a folder holding world-atlas@2 and topojson-client:
//   npm i world-atlas@2 topojson-client && node scripts/town-map.js > _includes/town-map.svg
// Dot area follows the number of photographs (from the Geographic Location table).
const path = require('path');
const mods = process.env.NODE_PATH || 'node_modules';
const topo = require(path.join(mods, 'topojson-client'));
const world = require(path.join(mods, 'world-atlas/countries-10m.json'));

const W = 88, H = 89;                      // mm
const lon0 = 2.5, lon1 = 6.45, lat0 = 49.0, lat1 = 51.55;
const k = Math.cos(50.3 * Math.PI / 180);
const sx = W / ((lon1 - lon0) * k), sy = H / (lat1 - lat0), s = Math.min(sx, sy);
const X = lon => ((lon - lon0) * k * s).toFixed(2);
const Y = lat => ((lat1 - lat) * s).toFixed(2);

const towns = [ // name, lat, lon, photos, label dx, dy, anchor
  ['Antwerp', 51.2194, 4.4025, 21, 3.4, 1, 'start'],
  ['Brussels', 50.8503, 4.3517, 42, -4.4, 1, 'end'],
  ['Nivelles', 50.5980, 4.3290, 1, -1.6, 2.2, 'end'],
  ['Gembloux', 50.5615, 4.6986, 1, -1, -1.4, 'end'],
  ['Namur', 50.4674, 4.8720, 116, -5.8, 4.6, 'end'],
  ['Huy', 50.5186, 5.2400, 2, 0, 3.4, 'middle'],
  ['Waremme', 50.6976, 5.2546, 9, -2.2, -1.8, 'end'],
  ['Liège', 50.6326, 5.5797, 10, 2.2, 1, 'start'],
  ['Marche-en-Famenne', 50.2268, 5.3443, 2, -1.5, 3.4, 'end'],
  ['Marloie', 50.2080, 5.3020, 1, 1.2, 2.4, 'start'],
  ['Libramont', 49.9200, 5.3790, 8, -2.2, 2.6, 'end'],
  ['Bastogne', 50.0034, 5.7186, 48, 0, 6.6, 'middle'],
  ['Metz, France', 49.1193, 6.1757, 2, -1.8, 1, 'end'],
];

const polysOf = id => {
  const f = topo.feature(world, world.objects.countries).features.find(f => f.id === id);
  return f.geometry.type === 'Polygon' ? [f.geometry.coordinates] : f.geometry.coordinates;
};
const inRing = (lo, la, r) => { let c = false;
  for (let i = 0, j = r.length - 1; i < r.length; j = i++) {
    const [xi, yi] = r[i], [xj, yj] = r[j];
    if ((yi > la) !== (yj > la) && lo < (xj - xi) * (la - yi) / (yj - yi) + xi) c = !c; }
  return c; };
const be = polysOf('056');
const inBe = (lo, la) => be.some(p => inRing(lo, la, p[0]) && !p.slice(1).some(h => inRing(lo, la, h)));
const step = 1.5; // mm between grid dots
let grid = '';
for (let y = step / 2; y < H; y += step) for (let x = step / 2; x < W; x += step) {
  const lo = lon0 + x / (k * s), la = lat1 - y / s;
  if (inBe(lo, la)) grid += `M${x.toFixed(2)} ${y.toFixed(2)}h0`;
}

const r = n => (0.5 * Math.sqrt(n)).toFixed(2);
let out = `<svg class="town-map" viewBox="0 0 ${W} ${H}" width="${W}mm" height="${H}mm" role="img" aria-label="Map of Belgium with a dot for each town where photographs were made; Namur has the largest dot, then Bastogne, Brussels and Antwerp; Metz lies in France, to the south-east." xmlns="http://www.w3.org/2000/svg">
<path d="${grid}" class="tm-grid"/>
`;
for (const t of [...towns].sort((a, b) => b[3] - a[3]))
  out += `<circle cx="${X(t[2])}" cy="${Y(t[1])}" r="${r(t[3])}" class="tm-dot"/>\n`;
for (const t of towns)
  out += `<text x="${(+X(t[2]) + t[4]).toFixed(2)}" y="${(+Y(t[1]) + t[5]).toFixed(2)}" text-anchor="${t[6]}" class="tm-name">${t[0]}</text>\n`;
out += `</svg>\n`;
process.stdout.write(out);
