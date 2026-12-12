// NewLand viewer — dated before/after images of every NewLand entry (Landsat since 1972, Sentinel-2 since 2016).
// Google Earth Engine Code Editor script, to be published as an Earth Engine App (see docs/README_MAP.md).
// The DATA line is written by tools/build.py from data/catalogue.csv: do not edit it by hand.
// Fields: [id, name, lat, lon, genesis, type, year_min, year_max, status, evidence, area_km2, first_report, check_images]
// check_images: the dated images used to confirm the entry (data/confirming_images.csv): [date, sensor, state, [Earth Engine asset ids]]

var DATA = __DATA__;
var VERSION = __VERSION__;
var MAP_URL = __MAP_URL__;

var COLORS = {G1: '2f6db5', G2: '2f6db5', G3: '2f6db5', G4: '2f6db5', G5: '8fbbe6', V: 'c0392b', S: 'b9863b', L: '3aa6a0', T: '7d5ba6', I: '7d5ba6', M: '555555'};
var GEN = {G1: 'marine-terminating glacier retreat', G2: 'lake-terminating glacier retreat', G3: 'land-terminating glacier retreat', G4: 'emerging nunatak',
  G5: 'ice-shelf break-up', V: 'volcanism', S: 'sedimentation', L: 'lake or closed-sea level fall', T: 'coseismic uplift', I: 'isostatic uplift', M: 'mud volcano'};
var TYPES = {island: 'island', attached_land: 'attached land', zone: 'zone of diffuse gain'};
var THIS_YEAR = new Date().getFullYear();

function rec(i) { var d = DATA[i]; return {id: d[0], name: d[1], lat: d[2], lon: d[3], g: d[4], type: d[5], y0: d[6], y1: d[7], st: d[8], ev: d[9], area: d[10], first: d[11], c: d[12] || []}; }
var ENTRIES = DATA.map(function (d, i) { return rec(i); });
function byId(id) { for (var i = 0; i < ENTRIES.length; i++) { if (ENTRIES[i].id === id) return ENTRIES[i]; } return null; }
function years(e) { if (e.y0 === null && e.y1 === null) return '?'; if (e.y0 !== null && e.y1 !== null && e.y0 !== e.y1) return e.y0 + '–' + e.y1; return String(e.y1 !== null ? e.y1 : e.y0); }

// ---------- imagery ----------
// Each source: collection ids, years covered, cloud property, bands and display range.
var SOURCES = [
  {name: 'Sentinel-2', ids: ['COPERNICUS/S2_HARMONIZED'], from: 2016, to: 2100, cloud: 'CLOUDY_PIXEL_PERCENTAGE', bands: ['B4', 'B3', 'B2'], scale: 0.0001, max: 0.32},
  {name: 'Landsat 8-9 OLI', ids: ['LANDSAT/LC08/C02/T1_TOA', 'LANDSAT/LC09/C02/T1_TOA'], from: 2013, to: 2100, cloud: 'CLOUD_COVER', bands: ['B4', 'B3', 'B2'], scale: 1, max: 0.32},
  {name: 'Landsat 5 TM', ids: ['LANDSAT/LT05/C02/T1_TOA'], from: 1984, to: 2011, cloud: 'CLOUD_COVER', bands: ['B3', 'B2', 'B1'], scale: 1, max: 0.32},
  {name: 'Landsat 7 ETM+', ids: ['LANDSAT/LE07/C02/T1_TOA'], from: 1999, to: 2013, cloud: 'CLOUD_COVER', bands: ['B3', 'B2', 'B1'], scale: 1, max: 0.32},
  {name: 'Landsat 4 TM', ids: ['LANDSAT/LT04/C02/T1_TOA'], from: 1982, to: 1993, cloud: 'CLOUD_COVER', bands: ['B3', 'B2', 'B1'], scale: 1, max: 0.32},
  {name: 'Landsat 1-3 MSS (false colour)', ids: ['LANDSAT/LM01/C02/T1', 'LANDSAT/LM02/C02/T1', 'LANDSAT/LM03/C02/T1'], from: 1972, to: 1983, cloud: 'CLOUD_COVER', bands: ['B6', 'B5', 'B4'], scale: 1, max: 140},
  {name: 'Landsat 4-5 MSS (false colour)', ids: ['LANDSAT/LM04/C02/T1', 'LANDSAT/LM05/C02/T1'], from: 1982, to: 1993, cloud: 'CLOUD_COVER', bands: ['B3', 'B2', 'B1'], scale: 1, max: 140}
];

function season(lat) {               // high summer near the poles (less snow and sea ice), whole year elsewhere
  if (lat >= 60) return [7, 9];
  if (lat >= 50) return [6, 9];
  if (lat <= -60) return [1, 3];
  if (lat <= -50) return [12, 3];      // calendarRange wraps from December to March
  return [1, 12];
}
function collection(src, year, geom, months) {
  var col = ee.ImageCollection(src.ids[0]);
  for (var i = 1; i < src.ids.length; i++) col = col.merge(ee.ImageCollection(src.ids[i]));
  return col.filterBounds(geom).filterDate(ee.Date.fromYMD(year, 1, 1), ee.Date.fromYMD(year + 1, 1, 1))
    .filter(ee.Filter.calendarRange(months[0], months[1], 'month')).sort(src.cloud);
}
// The exact scenes used for the NewLand check, shown with the same bands and stretch as on the website.
var STATES = {under_ice: 'under the glacier ice', in_contact: 'in contact with the ice', island: 'surrounded by water', absent: 'no land yet',
  present: 'land present', new_coast: 'new land along the coast', nearly_isolated: 'almost isolated', nearly_gone: 'almost gone'};
function checkVisual(assets) {
  var a = assets[0], bands = ['B3', 'B2', 'B1'], scale = 1, max = 0.32;
  if (a.indexOf('S2_HARMONIZED') >= 0) { bands = ['B4', 'B3', 'B2']; scale = 0.0001; }
  else if (/LM0[123]/.test(a)) { bands = ['B6', 'B5', 'B4']; max = 140; }
  else if (/LM0[45]/.test(a)) { bands = ['B3', 'B2', 'B1']; max = 140; }
  else if (/LC0[89]/.test(a)) { bands = ['B4', 'B3', 'B2']; }
  return ee.ImageCollection(assets.map(function (id) { return ee.Image(id).resample('bilinear'); })).mosaic()
    .select(bands).multiply(scale).visualize({min: 0, max: max, gamma: 1.15});
}
// Try the sources for that year, in the summer then over the whole year, and call back with the first image found.
function findImage(year, lat, geom, done) {
  var tries = [];
  SOURCES.forEach(function (s) { if (year >= s.from && year <= s.to) { tries.push([s, season(lat)]); } });
  SOURCES.forEach(function (s) { if (year >= s.from && year <= s.to && season(lat)[0] !== 1) { tries.push([s, [1, 12]]); } });
  var k = 0;
  function next() {
    if (k >= tries.length) { done(null); return; }
    var s = tries[k][0], m = tries[k][1]; k++;
    var col = collection(s, year, geom, m);
    col.size().evaluate(function (n, err) {
      if (err || !n) { next(); return; }
      var img = ee.Image(col.first());
      ee.Dictionary({date: ee.Date(img.get('system:time_start')).format('YYYY-MM-dd'), cloud: img.get(s.cloud), id: img.get('system:index')}).evaluate(function (info) {
        done({src: s, image: img, info: info || {}});
      });
    });
  }
  next();
}
function visual(found) {
  var s = found.src;
  return found.image.select(s.bands).multiply(s.scale).visualize({min: 0, max: s.max, gamma: 1.15});
}

// ---------- user interface ----------
var leftMap = ui.Map(), rightMap = ui.Map();
[leftMap, rightMap].forEach(function (m) { m.setOptions('SATELLITE'); m.setControlVisibility({layerList: false, fullscreenControl: false, mapTypeControl: false}); });
var linker = ui.Map.Linker([leftMap, rightMap]);
var split = ui.SplitPanel({firstPanel: leftMap, secondPanel: rightMap, orientation: 'horizontal', wipe: true, style: {stretch: 'both'}});
var labL = ui.Label('', {position: 'top-left', fontWeight: 'bold', backgroundColor: 'rgba(11,74,111,0.85)', color: 'white', padding: '4px 8px'});
var labR = ui.Label('', {position: 'top-right', fontWeight: 'bold', backgroundColor: 'rgba(11,74,111,0.85)', color: 'white', padding: '4px 8px'});
leftMap.add(labL); rightMap.add(labR);

var panel = ui.Panel({style: {width: '340px', padding: '10px 12px'}});
var title = ui.Label('NewLand viewer', {fontSize: '22px', fontWeight: 'bold', margin: '4px 0 2px 0'});
var intro = ui.Label('Land that appeared naturally since 1972. For the entries that NewLand checked on dated images, the two maps open on the very scenes used for the check; for the others, and for any years you choose, the least cloudy summer scenes are shown. Drag the bar on the map to compare. Version ' + VERSION + '.', {fontSize: '12px', color: '555555'});
var items = ENTRIES.map(function (e) { return {label: e.id + ' · ' + (e.name || 'unnamed') + ' (' + years(e) + ')' + (e.st === 'retracted' ? ' [retracted]' : ''), value: e.id}; });
var select = ui.Select({items: items, placeholder: 'Choose an entry', style: {stretch: 'horizontal'}});
var info = ui.Label('', {whiteSpace: 'pre-wrap', fontSize: '13px'});
var mapLink = ui.Label('', {fontSize: '13px'});
var y0box = ui.Textbox({placeholder: 'before', style: {width: '90px'}}), y1box = ui.Textbox({placeholder: 'after', style: {width: '90px'}});
var latest = ui.Checkbox('Right map: latest summer instead', false);
var showBtn = ui.Button('Show these years');
var checkBtn = ui.Button({label: 'Back to the images used for the check', style: {shown: false}});
var mode = 'check';
var statusLab = ui.Label('', {fontSize: '12px', color: '555555', whiteSpace: 'pre-wrap'});
panel.add(title).add(intro).add(select).add(info).add(mapLink)
  .add(ui.Panel([ui.Label('Before', {margin: '8px 4px 0 0'}), y0box, ui.Label('After', {margin: '8px 4px 0 8px'}), y1box], ui.Panel.Layout.flow('horizontal')))
  .add(latest).add(showBtn).add(checkBtn).add(statusLab)
  .add(ui.Label('Images: Landsat courtesy of USGS; Sentinel-2 contains modified Copernicus Sentinel data. Data: NewLand, CC BY 4.0.', {fontSize: '11px', color: '777777'}));

ui.root.clear();
ui.root.setLayout(ui.Panel.Layout.flow('horizontal'));
ui.root.add(panel); ui.root.add(split);

// All entries as coloured points on both maps.
var fc = ee.FeatureCollection(ENTRIES.map(function (e) {
  return ee.Feature(ee.Geometry.Point([e.lon, e.lat]), {style: {color: e.st === 'retracted' ? '999999' : (e.first ? '000000' : 'ffffff'), fillColor: (e.st === 'retracted' ? 'bbbbbb' : COLORS[e.g] || '2f6db5') + 'dd', pointSize: 5, width: e.first ? 2 : 1}});
}));
var pointsLayer = fc.style({styleProperty: 'style'});

var current = null;
function setLayers(map, imgLayer, marker) {
  map.layers().reset([]);
  if (imgLayer) map.layers().add(imgLayer);
  map.layers().add(ui.Map.Layer(pointsLayer, {}, 'NewLand entries'));
  if (marker) map.layers().add(marker);
}
function markerFor(e) {
  var r = Math.max(350, Math.sqrt(e.area || 0.05) * 700);
  return ui.Map.Layer(ee.Image().byte().paint(ee.FeatureCollection([ee.Feature(ee.Geometry.Point([e.lon, e.lat]).buffer(r))]), 1, 2).visualize({palette: ['ff7f2a']}), {}, 'Selected');
}
function redraw() { if (current) draw(current); }
function show(e) {
  current = e;
  ui.url.set('id', e.id);
  var geom = ee.Geometry.Point([e.lon, e.lat]);
  var zoom = e.type === 'zone' ? 9 : (e.area > 500 ? 8 : e.area > 20 ? 10 : e.area > 2 ? 12 : 13);
  // Put the entry a little above the middle, so that the swipe handle does not hide it.
  var dLat = 150 * 156543.03 * Math.cos(e.lat * Math.PI / 180) / Math.pow(2, zoom) / 111320;
  leftMap.setCenter(e.lon, e.lat - dLat, zoom); rightMap.setCenter(e.lon, e.lat - dLat, zoom);
  info.setValue(e.id + ' · ' + (e.name || 'unnamed') + '\n' + (TYPES[e.type] || e.type) + ', ' + (GEN[e.g] || e.g) + '\nEmerged: ' + years(e) + ' · status: ' + e.st + ' · evidence: ' + e.ev + (e.area ? ' · ' + e.area + ' km²' : '') + (e.first ? '\nFirst reported by NewLand' : ''));
  if (MAP_URL) { mapLink.setValue('Open the full record in the NewLand map'); mapLink.setUrl(MAP_URL + '#' + e.id); } else { mapLink.setValue(''); }
  var yb, ya;
  if (e.y0 !== null && e.y0 === e.y1) { yb = e.y0 - 1; ya = e.y1; }   // one-year events: the year before against the year itself
  else { yb = e.y0 !== null ? e.y0 : (e.y1 !== null ? e.y1 - 1 : 1990); ya = e.y1 !== null ? e.y1 : THIS_YEAR - 1; }
  yb = Math.max(1972, yb); ya = Math.min(Math.max(ya, yb + 1), THIS_YEAR);
  if (e.c.length > 1) { yb = parseInt(e.c[0][0], 10); ya = parseInt(e.c[e.c.length - 1][0], 10); }
  else if (e.c.length === 1) { ya = parseInt(e.c[0][0], 10); yb = Math.min(yb, ya - 1); }
  y0box.setValue(String(yb)); y1box.setValue(String(ya));
  mode = 'check'; checkBtn.style().set('shown', false);
  draw(e);
}
function draw(e) {   // each map gets its own ring layer: a layer can belong to one map only
  var geom = ee.Geometry.Point([e.lon, e.lat]);
  var yb = parseInt(y0box.getValue(), 10), ya = latest.getValue() ? THIS_YEAR - 1 : parseInt(y1box.getValue(), 10);
  statusLab.setValue('Looking for images…');
  var ringL = markerFor(e), ringR = markerFor(e);
  labL.setValue('Before: ' + yb + ' …'); labR.setValue('After: ' + ya + ' …');
  setLayers(leftMap, null, ringL); setLayers(rightMap, null, ringR);
  var pending = 2, msg = ['', ''];
  function finish() { pending--; if (pending === 0) statusLab.setValue(msg.join('\n') + '\nThe point marks the catalogue position; the orange ring helps to find small islands.'); }
  var useCheck = mode === 'check' && e.c.length > 0;
  function exact(img, map, ring, lab, side, k) {
    setLayers(map, ui.Map.Layer(checkVisual(img[3]), {}, side), ring);
    lab.setValue(side + ' · ' + img[0] + ' · ' + img[1] + ' (check image)');
    msg[k] = (k ? 'Right: ' : 'Left: ') + img[1] + ', ' + img[0] + ', ' + (STATES[img[2]] || img[2]) + ' (image used for the NewLand check; ' + img[3].map(function (a) { return a.split('/').pop(); }).join(', ') + ')';
    finish();
  }
  if (useCheck) {
    exact(e.c[e.c.length - 1], rightMap, ringR, labR, 'After', 1);
    if (e.c.length > 1) { exact(e.c[0], leftMap, ringL, labL, 'Before', 0); return; }
  }
  findImage(yb, e.lat, geom, function (f) {
    if (current !== e) return;
    if (f) { setLayers(leftMap, ui.Map.Layer(visual(f), {}, 'Before'), ringL); labL.setValue('Before · ' + f.info.date + ' · ' + f.src.name); msg[0] = 'Left: ' + f.src.name + ', ' + f.info.date + ' (' + f.info.id + ')'; }
    else { labL.setValue('Before · no image in ' + yb); msg[0] = 'Left: no image found in ' + yb + ' (try another year).'; }
    finish();
  });
  if (useCheck) return;
  findImage(ya, e.lat, geom, function (f) {
    if (current !== e) return;
    if (f) { setLayers(rightMap, ui.Map.Layer(visual(f), {}, 'After'), ringR); labR.setValue('After · ' + f.info.date + ' · ' + f.src.name); msg[1] = 'Right: ' + f.src.name + ', ' + f.info.date + ' (' + f.info.id + ')'; }
    else { labR.setValue('After · no image in ' + ya); msg[1] = 'Right: no image found in ' + ya + ' (try another year).'; }
    finish();
  });
}
function nearest(lon, lat) {
  var best = null, bd = 1e9;
  ENTRIES.forEach(function (e) {
    var dx = (e.lon - lon) * Math.cos(lat * Math.PI / 180), dy = e.lat - lat, d = Math.sqrt(dx * dx + dy * dy);
    if (d < bd) { bd = d; best = e; }
  });
  return bd < 0.3 ? best : null;
}
select.onChange(function (id) { var e = byId(id); if (e) show(e); });
showBtn.onClick(function () { mode = 'auto'; if (current && current.c.length) checkBtn.style().set('shown', true); redraw(); });
checkBtn.onClick(function () { if (current) show(current); });
latest.onChange(function () { mode = 'auto'; if (current && current.c.length) checkBtn.style().set('shown', true); redraw(); });
[leftMap, rightMap].forEach(function (m) { m.onClick(function (c) { var e = nearest(c.lon, c.lat); if (e) select.setValue(e.id); }); });

var start = byId(ui.url.get('id', 'TN-0124')) || byId('TN-0124') || ENTRIES[0];
ui.util.setTimeout(function () { select.setValue(start.id); }, 500);   // after the maps are drawn; triggers show()
