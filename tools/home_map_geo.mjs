// Builds tools/home_map_geo.json: the SVG paths for the home page's world map and its Japan map (w180).
// Map data: Natural Earth (public domain) through the world-atlas package (ISC). Not needed at run time:
// the generator reads the saved JSON. Re-run only to change the projection or the countries.
//   cd <scratch> && npm i world-atlas@2.0.2 d3-geo@3.1.1 topojson-client@3.1.0
//   NODE_PATH=<scratch>/node_modules node tools/home_map_geo.mjs
import { createRequire } from 'module';
import fs from 'fs';
const require = createRequire(import.meta.url);
const d3 = require('d3-geo');
const topo = require('topojson-client');
const w110 = require('world-atlas/countries-110m.json');
const w50 = require('world-atlas/countries-50m.json');

const cfg = JSON.parse(fs.readFileSync(new URL('./home_map_places.json', import.meta.url)));
const covered = new Set(cfg.countries.map(c => String(c.iso).padStart(3, '0')));

// ---- world ----
const all = topo.feature(w110, w110.objects.countries).features.filter(f => f.id !== '010'); // no Antarctica
const W = 1000;
const proj = d3.geoNaturalEarth1().rotate([-10, 0]);
proj.fitExtent([[4, 4], [W - 4, 520]], { type: 'FeatureCollection', features: all });
const path = d3.geoPath(proj).digits(1);
const bounds = path.bounds({ type: 'FeatureCollection', features: all });
const H = Math.ceil(bounds[1][1] + 4);
const rest = topo.merge(w110, w110.objects.countries.geometries.filter(g => g.id !== '010' && !covered.has(g.id)));
const world = { w: W, h: H, rest: path(rest), countries: {}, dots: {} };
for (const f of all) if (covered.has(f.id)) world.countries[f.id] = path(f);
for (const c of cfg.countries) {
  const [x, y] = proj([c.lon, c.lat]);
  world.dots[c.key] = [Math.round(x * 10) / 10, Math.round(y * 10) / 10];
}
// sea graticule outline (the projection's sphere), clipped to the map's height
world.sphere = path({ type: 'Sphere' });
// the latitude and longitude lines every 15 degrees (dawn look, 11 Dec 2026)
world.grat = path(d3.geoGraticule().step([15, 15])());

// ---- Japan ----
const jp50 = topo.feature(w50, w50.objects.countries).features.find(f => f.id === '392');
const near = topo.feature(w50, w50.objects.countries).features.filter(f => ['410', '408', '156', '643', '158'].includes(f.id));
const JW = 600, JH = 640;
const jproj = d3.geoMercator();
// the four main islands and their near islands, Okinawa goes in an inset
jproj.fitExtent([[20, 20], [JW - 20, JH - 20]], { type: 'MultiPoint', coordinates: [[129.4, 30.9], [145.9, 45.6]] });
jproj.clipExtent([[-500, -200], [JW + 500, JH + 200]]);
const jpath = d3.geoPath(jproj).digits(0);
const main = { type: 'Feature', geometry: { type: 'MultiPolygon', coordinates: jp50.geometry.coordinates.filter(p => {
  const lat = p[0].reduce((a, q) => a + q[1], 0) / p[0].length;
  return lat > 30 && d3.geoArea({ type: 'Polygon', coordinates: p }) > 2e-6;
}) } };
const okiPolys = { type: 'Feature', geometry: { type: 'MultiPolygon', coordinates: jp50.geometry.coordinates.filter(p => {
  const lat = p[0].reduce((a, q) => a + q[1], 0) / p[0].length, lon = p[0].reduce((a, q) => a + q[0], 0) / p[0].length;
  return lat < 28 && lat > 25.8 && lon > 126.5 && lon < 128.6;
}) } };
// inset: bottom-right box, in the Pacific
const IB = [[410, 450], [570, 610]];
const oproj = d3.geoMercator().fitExtent([[IB[0][0] + 14, IB[0][1] + 14], [IB[1][0] - 14, IB[1][1] - 14]], { type: 'MultiPoint', coordinates: [[126.6, 26.0], [128.4, 27.0]] });
const opath = d3.geoPath(oproj).digits(0);
const japan = { w: JW, h: JH, land: jpath(main), near: jpath({ type: 'FeatureCollection', features: near }), inset: IB, oki: opath(okiPolys), dots: {} };
for (const p of cfg.japan) {
  const pr = p.inset ? oproj : jproj;
  const [x, y] = pr([p.lon, p.lat]);
  japan.dots[p.key] = [Math.round(x * 10) / 10, Math.round(y * 10) / 10];
}
// where Japan sits on the world map (for the zoom)
const jb = path.bounds(jp50);
world.japanBox = jb.map(a => a.map(v => Math.round(v * 10) / 10));

fs.writeFileSync(new URL('./home_map_geo.json', import.meta.url), JSON.stringify({ world, japan }));
console.log('world', W, H, 'bytes', JSON.stringify(world).length, 'japan bytes', JSON.stringify(japan).length);
