// NewLand — check a candidate site on dated images (Google Earth Engine Code Editor).
// Paste into https://code.earthengine.google.com, set the three values below, press Run.
// For each period it shows the least-cloudy summer scenes covering the site (false colour: NIR, red, green;
// water dark, ice and snow white, bare ground grey-brown, vegetation red) and prints their dates and scene IDs.
// Use it to bracket the appearance of a land (last image without it, first image with it) before editing the catalogue.

var LON = -58.70;      // longitude of the candidate (decimal degrees)
var LAT = 75.60;       // latitude
var HALF_KM = 3;       // half-size of the box to inspect (km)
var MONTHS = LAT >= 70 || LAT <= -70 ? [8, 9] : (LAT >= 0 ? [7, 9] : [1, 3]);   // late summer of the hemisphere

var pt = ee.Geometry.Point([LON, LAT]);
var box = pt.buffer(HALF_KM * 1000).bounds();
Map.centerObject(box, 13);

function landsat(ids, bands, toa, y0, y1) {
  var c = null;
  ids.forEach(function (id) { var x = ee.ImageCollection(id); c = c ? c.merge(x) : x; });
  c = c.filterBounds(box).filterDate(ee.Date.fromYMD(y0, 1, 1), ee.Date.fromYMD(y1 + 1, 1, 1))
       .filter(ee.Filter.calendarRange(MONTHS[0], MONTHS[1], 'month'));
  return c.map(function (img) {
    var r = toa ? ee.Algorithms.Landsat.TOA(img) : img;
    var cloud = img.select('QA_PIXEL').bitwiseAnd(1 << 3).neq(0)
      .reduceRegion({reducer: ee.Reducer.mean(), geometry: box, scale: 60, bestEffort: true}).get('QA_PIXEL');
    return r.select(bands).visualize({min: 0, max: 0.5, gamma: 1.3})
      .set({cloud: cloud, id: img.get('LANDSAT_PRODUCT_ID'), date: ee.Date(img.get('system:time_start')).format('YYYY-MM-dd')});
  });
}
function sentinel2(y0, y1) {
  return ee.ImageCollection('COPERNICUS/S2_HARMONIZED').filterBounds(box)
    .filterDate(ee.Date.fromYMD(y0, 1, 1), ee.Date.fromYMD(y1 + 1, 1, 1))
    .filter(ee.Filter.calendarRange(MONTHS[0], MONTHS[1], 'month')).filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', 60))
    .map(function (img) {
      return img.select(['B8', 'B4', 'B3']).divide(10000).visualize({min: 0, max: 0.5, gamma: 1.3})
        .set({cloud: ee.Number(img.get('CLOUDY_PIXEL_PERCENTAGE')).divide(100), id: img.get('PRODUCT_ID'),
              date: ee.Date(img.get('system:time_start')).format('YYYY-MM-dd')});
    });
}
var periods = [
  ['MSS 1972-1976', landsat(['LANDSAT/LM01/C02/T1', 'LANDSAT/LM01/C02/T2', 'LANDSAT/LM02/C02/T1', 'LANDSAT/LM02/C02/T2'], ['B7', 'B5', 'B4'], true, 1972, 1976)],
  ['TM 1984-1990', landsat(['LANDSAT/LT05/C02/T1_TOA', 'LANDSAT/LT05/C02/T2_TOA', 'LANDSAT/LT04/C02/T1_TOA'], ['B4', 'B3', 'B2'], false, 1984, 1990)],
  ['ETM+ 1999-2003', landsat(['LANDSAT/LE07/C02/T1_TOA', 'LANDSAT/LE07/C02/T2_TOA'], ['B4', 'B3', 'B2'], false, 1999, 2003)],
  ['OLI 2013-2017', landsat(['LANDSAT/LC08/C02/T1_TOA', 'LANDSAT/LC08/C02/T2_TOA'], ['B5', 'B4', 'B3'], false, 2013, 2017)],
  ['Sentinel-2 2022-now', sentinel2(2022, 2030)]
];
periods.forEach(function (p, k) {
  var col = p[1].filter(ee.Filter.notNull(['cloud'])).sort('cloud');
  col.size().evaluate(function (n) {
    if (!n) { print(p[0] + ': no image'); return; }
    var best = ee.Image(col.first());
    Map.addLayer(best, {}, p[0] + ' (least cloudy)', k === periods.length - 1);
    print(p[0], col.limit(5).aggregate_array('date'), col.limit(5).aggregate_array('id'));
  });
});
Map.addLayer(ee.Image().byte().paint(ee.FeatureCollection([ee.Feature(pt.buffer(150))]), 1, 2), {palette: ['ff00ff']}, 'candidate');
