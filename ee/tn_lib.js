// Inventaire mondial des terres nouvelles (1972-2025) - bibliotheque Earth Engine (JavaScript)
// Executee dans le Code Editor (code.earthengine.google.com), projet cellular-arbor-456819-f9.
// Version v0.2 (1er novembre 2026). Voir PROTOCOLE.md pour les definitions.

var TN = {};
TN.ROOT = 'projects/cellular-arbor-456819-f9/assets/tn';
TN.DEM = ee.ImageCollection('COPERNICUS/DEM/GLO30').select('DEM').mosaic().setDefaultProjection('EPSG:4326', null, 30);
var bit = function (img, b) { return img.bitwiseAnd(1 << b).neq(0); };

// ---------------- Pretraitement : bandes communes G, R, NIR, (SWIR) en reflectance TOA ----------------
var mkMSS = function (bands) {
  return function (img) {
    img = ee.Image(img);
    var toa = ee.Algorithms.Landsat.TOA(img);
    var qa = img.select('QA_PIXEL');
    var valid = bit(qa, 0).not().and(bit(qa, 3).not());           // remplissage, nuage
    return toa.select(bands, ['G', 'R', 'NIR']).updateMask(valid)
      .copyProperties(img, ['system:time_start', 'SUN_ELEVATION', 'SUN_AZIMUTH', 'COLLECTION_CATEGORY', 'CLOUD_COVER', 'system:index'])
      .set('sensor', 'MSS');
  };
};
TN.prepMSS123 = mkMSS(['B4', 'B5', 'B7']);   // Landsat 1-3 MSS
TN.prepMSS45 = mkMSS(['B1', 'B2', 'B4']);    // Landsat 4-5 MSS
TN.prepTM = function (img) {                 // TM / ETM+ T1_TOA
  img = ee.Image(img); var qa = img.select('QA_PIXEL');
  var valid = bit(qa, 0).not().and(bit(qa, 1).not()).and(bit(qa, 3).not()).and(bit(qa, 4).not());
  return img.select(['B2', 'B3', 'B4', 'B5'], ['G', 'R', 'NIR', 'SWIR']).updateMask(valid)
    .copyProperties(img, ['system:time_start', 'SUN_ELEVATION', 'SUN_AZIMUTH', 'COLLECTION_CATEGORY', 'CLOUD_COVER', 'system:index']).set('sensor', 'TM');
};
TN.prepOLI = function (img) {                // OLI 8/9 T1_TOA
  img = ee.Image(img); var qa = img.select('QA_PIXEL');
  var valid = bit(qa, 0).not().and(bit(qa, 1).not()).and(bit(qa, 2).not()).and(bit(qa, 3).not()).and(bit(qa, 4).not());
  return img.select(['B3', 'B4', 'B5', 'B6'], ['G', 'R', 'NIR', 'SWIR']).updateMask(valid)
    .copyProperties(img, ['system:time_start', 'SUN_ELEVATION', 'SUN_AZIMUTH', 'COLLECTION_CATEGORY', 'CLOUD_COVER', 'system:index']).set('sensor', 'OLI');
};

// ---------------- Collections ----------------
TN.colMSS = function (aoi, d0, d1, m0, m1) {
  var f = function (c, k) {
    return c.filterBounds(aoi).filterDate(d0, d1).filter(ee.Filter.calendarRange(m0, m1, 'month'))
      .filter(ee.Filter.notNull([k, 'SUN_ELEVATION']));          // scenes sans etalonnage exclues
  };
  var a = null, b = null;
  ['LM01', 'LM02', 'LM03'].forEach(function (s) { ['T1', 'T2'].forEach(function (t) { var x = f(ee.ImageCollection('LANDSAT/' + s + '/C02/' + t), 'RADIANCE_MULT_BAND_4'); a = a ? a.merge(x) : x; }); });
  ['LM04', 'LM05'].forEach(function (s) { ['T1', 'T2'].forEach(function (t) { var x = f(ee.ImageCollection('LANDSAT/' + s + '/C02/' + t), 'RADIANCE_MULT_BAND_1'); b = b ? b.merge(x) : x; }); });
  return a.map(TN.prepMSS123).merge(b.map(TN.prepMSS45));
};
TN.colTM = function (aoi, d0, d1, m0, m1) {
  var c = ee.ImageCollection('LANDSAT/LT05/C02/T1_TOA').merge(ee.ImageCollection('LANDSAT/LT04/C02/T1_TOA')).merge(ee.ImageCollection('LANDSAT/LE07/C02/T1_TOA'));
  return c.filterBounds(aoi).filterDate(d0, d1).filter(ee.Filter.calendarRange(m0, m1, 'month')).map(TN.prepTM);
};
TN.colOLI = function (aoi, d0, d1, m0, m1) {
  var c = ee.ImageCollection('LANDSAT/LC08/C02/T1_TOA').merge(ee.ImageCollection('LANDSAT/LC09/C02/T1_TOA'));
  return c.filterBounds(aoi).filterDate(d0, d1).filter(ee.Filter.calendarRange(m0, m1, 'month')).map(TN.prepOLI);
};

// ---------------- Classification par scene (seuils etalonnes, voir calibration_pilote.json) ----------------
TN.TH = { swir: { wNdwi: 0.2, wNir: 0.12, iNdsi: 0.5, iNir: 0.25, iG: 0.3 }, mss: { wNdwi: 0.05, wNir: 0.08, iG: 0.45, iNir: 0.35 } };
TN.classSWIR3 = function (img) {
  img = ee.Image(img); var s = TN.TH.swir;
  var G = img.select('G'), N = img.select('NIR'), S = img.select('SWIR');
  var ndwi = G.subtract(N).divide(G.add(N)), ndsi = G.subtract(S).divide(G.add(S));
  var water = ndwi.gt(s.wNdwi).and(N.lt(s.wNir));
  var ice = water.not().and(ndsi.gt(s.iNdsi)).and(N.gt(s.iNir)).and(G.gt(s.iG));
  var land = water.not().and(ice.not());
  return ee.Image.cat(water, ice, land).rename(['w', 'i', 'l']).toUint8().updateMask(G.mask());
};
TN.classMSS3 = function (img) {
  img = ee.Image(img); var s = TN.TH.mss;
  var G = img.select('G'), N = img.select('NIR');
  var ndwi = G.subtract(N).divide(G.add(N));
  var water = ndwi.gt(s.wNdwi).and(N.lt(s.wNir));
  var ice = water.not().and(G.gt(s.iG)).and(N.gt(s.iNir));
  var land = water.not().and(ice.not());
  return ee.Image.cat(water, ice, land).rename(['w', 'i', 'l']).toUint8().updateMask(G.mask());
};

// ---------------- Periodes et composites (vote majoritaire) ----------------
TN.EPOCHS = [['E0', '1972-01-01', '1977-01-01'], ['E1', '1977-01-01', '1984-01-01'], ['E2', '1984-01-01', '1991-01-01'],
             ['E3', '1991-01-01', '2000-01-01'], ['E4', '2000-01-01', '2006-01-01'], ['E5', '2006-01-01', '2013-01-01'],
             ['E6', '2013-01-01', '2018-01-01'], ['E7', '2018-01-01', '2021-01-01'], ['E8', '2021-01-01', '2026-01-01']];
TN.colEpoch3 = function (aoi, k, m0, m1) {
  var e = TN.EPOCHS[k], d0 = e[1], d1 = e[2], parts = [];
  if (k <= 2) parts.push(TN.colMSS(aoi, d0, d1, m0, m1).map(TN.classMSS3));
  if (k >= 2 && k <= 5) parts.push(TN.colTM(aoi, d0, d1, m0, m1).map(TN.classSWIR3));
  if (k >= 6) parts.push(TN.colOLI(aoi, d0, d1, m0, m1).map(TN.classSWIR3));
  var c = parts[0]; for (var i = 1; i < parts.length; i++) c = c.merge(parts[i]); return c;
};
// classe : 0 indeterminee, 1 eau, 2 glace, 3 terre, 4 non-terre mixte (eau + glace)
TN.composite3 = function (col, minN, minFrac, strictLand) {
  var s = col.sum();
  var w = s.select('w').unmask(0), c = s.select('i').unmask(0), l = s.select('l').unmask(0);
  var n = w.add(c).add(l), nn = n.max(1);
  var fw = w.divide(nn), fc = c.divide(nn), fl = l.divide(nn);
  var cls = ee.Image(0).where(fw.add(fc).gte(minFrac), 4).where(fw.gte(minFrac), 1).where(fc.gte(minFrac), 2)
    .where(fl.gte(strictLand ? 0.75 : minFrac), 3);
  return cls.where(n.lt(minN), 0).toByte().rename('cls').addBands(n.min(255).toByte().rename('n'));
};
// code int32 = somme_k cls_k << 3k (k = 0..8)
TN.buildCode3 = function (aoi, m0, m1) {
  var code = ee.Image(0).toInt32(), ns = [];
  for (var k = 0; k < 9; k++) {
    var comp = TN.composite3(TN.colEpoch3(aoi, k, m0, m1), k <= 1 ? 2 : 3, 0.6, k === 8);
    code = code.bitwiseOr(comp.select('cls').toInt32().leftShift(3 * k));
    if (k <= 2 || k === 8) ns.push(comp.select('n').rename('n' + k));
  }
  var slope = ee.Terrain.slope(TN.DEM).unmask(0).round().toUint8().rename('slope');
  var dem = TN.DEM.unmask(0).round().toInt16().rename('dem');
  return code.rename('code').addBands(ee.Image.cat(ns)).addBands(dem).addBands(slope);
};

// ---------------- Domaine cotier glaciaire du Groenland (GIMP 2000) ----------------
TN.domainGreenland = function () {
  var gimp = ee.Image('OSU/GIMP/2000_ICE_OCEAN_MASK');
  var prj = ee.Projection('EPSG:3413').atScale(300);
  var ocean = gimp.select('ocean_mask').eq(1).reduceResolution(ee.Reducer.max(), true, 1024).reproject(prj);
  var ice = gimp.select('ice_mask').eq(1).reduceResolution(ee.Reducer.max(), true, 1024).reproject(prj);
  var land = ocean.not().and(ice.not());
  var d = function (m) { return m.fastDistanceTransform(128, 'pixels').sqrt().multiply(300).reproject(prj); };
  var dom = land.or(ice.and(d(ice.not()).lte(25000))).or(ocean.and(d(ice).lte(25000).or(d(land).lte(3000))));
  return dom.selfMask().rename('dom');
};

// ---------------- Pilote nord-ouest du Groenland (baie de Melville) ----------------
TN.AOI_CORE = ee.Geometry.Rectangle([-63.0, 74.4, -56.3, 76.5], null, false);
// Export.image.toAsset(TN.buildCode3(TN.AOI_CORE, 8, 9).updateMask(TN.domainGreenland()),
//   'tn_pilot_core_v3as', TN.ROOT + '/pilot_core_v3as', {'.default': 'sample'}, null, TN.AOI_CORE, 30, 'EPSG:3413', null, 1e11);

// ---------------- Eau devenue terre, 1984-2021 (JRC GSW 1.4, transition 3 = eau permanente perdue) ----------------
TN.gswLostVectors = function () {
  var gsw = ee.Image('JRC/GSW1_4/GlobalSurfaceWater');
  var lost = gsw.select('transition').eq(3).selfMask().rename('lost');
  var big = lost.updateMask(lost.connectedPixelCount(64, true).gte(56));
  var img = big.addBands(gsw.select('occurrence').unmask(0).rename('occ'));
  var tiles = [];
  for (var lon = -180; lon < 180; lon += 10) for (var lat = -60; lat < 80; lat += 10)
    tiles.push(ee.Feature(ee.Geometry.Rectangle([lon, lat, lon + 10, lat + 10], null, false), { tile: lon + '_' + lat }));
  return ee.FeatureCollection(tiles).map(function (t) {
    var v = img.reduceToVectors({ reducer: ee.Reducer.mean(), geometry: t.geometry(), scale: 30, crs: 'EPSG:4326', geometryType: 'polygon',
      eightConnected: true, labelProperty: 'lost', maxPixels: 1e13, tileScale: 8 });
    return v.map(function (f) { return f.set({ tile: t.get('tile') }); });
  }).flatten();
};

// ======================= v0.4 (1er novembre 2026, après le pilote) =======================

// ---------------- Eau devenue terre 1984-2021, v2 : fraction moyenne à 300 m ----------------
// L'agrégation par somme (v1) ne réunissait pas les pixels de 30 m (export « Table is empty »).
// v2 : moyenne du masque binaire « eau permanente perdue » (transition = 3) sur 300 m, multipliée
// par la surface du pixel ; segments = pixels de 300 m avec au moins 20 % d'eau perdue (8-connexes) ;
// entités gardées si au moins 0,1 km² d'eau perdue. Tuiles de 10° ; recollage aux bords en Python.
TN.gswLost300v2 = function () {
  var gsw = ee.Image('JRC/GSW1_4/GlobalSurfaceWater');
  var prj = ee.Projection('EPSG:4326').atScale(300);
  var lost = gsw.select('transition').eq(3).unmask(0).rename('lost');
  var frac = lost.reduceResolution({reducer: ee.Reducer.mean(), maxPixels: 1024}).reproject(prj).rename('frac');
  var area = frac.multiply(ee.Image.pixelArea()).divide(1e6).rename('a_km2');
  var seg = frac.gte(0.2).selfMask().rename('seg');
  var img = seg.addBands(area);
  var tiles = ee.FeatureCollection(ee.List.sequence(-180, 170, 10).map(function (lon) {
    return ee.List.sequence(-60, 70, 10).map(function (lat) {
      lon = ee.Number(lon); lat = ee.Number(lat);
      return ee.Feature(ee.Geometry.Rectangle([lon, lat, lon.add(10), lat.add(10)], null, false),
        {tile: lon.format('%d').cat('_').cat(lat.format('%d'))});
    });
  }).flatten());
  return tiles.map(function (t) {
    var v = img.reduceToVectors({reducer: ee.Reducer.sum().combine(ee.Reducer.count(), null, true), geometry: t.geometry(),
      scale: 300, crs: 'EPSG:4326', geometryType: 'polygon', eightConnected: true, labelProperty: 'seg', maxPixels: 1e13, tileScale: 4});
    return v.filter(ee.Filter.gte('sum', 0.1)).map(function (f) {
      return f.set({tile: t.get('tile'), lost_km2: f.get('sum'), n_px300: f.get('count')});
    });
  }).flatten();
};
// Export.table.toAsset(TN.gswLost300v2(), 'tn_gsw_lost_300m_v2', TN.ROOT + '/gsw_lost_300m_v2');

// Attributs pour la genèse provisoire, plus le pays (LSIB) :
TN.gswAttr = function (fc) {
  var lsib = ee.FeatureCollection('USDOS/LSIB_SIMPLE/2017');
  return TN.wlAttributes(fc).map(function (f) {
    var c = lsib.filterBounds(f.geometry()).first();
    return f.set('pays', ee.Algorithms.If(c, ee.Feature(c).get('country_na'), null));
  });
};

// ---------------- Îles nouvelles depuis 2000, v3 : domaine en cellules de 1° ----------------
// Le masque raster du domaine échouait (« Reprojection output too large »). Les cellules de 1° contenant
// un front de glacier RGI 7 (>= 0,5 km², marin/lacustre ou à moins de ~600 m d'eau GSW) sont
// exportées une fois (asset island_tiles) ; chaque cellule est traitée avec une marge de 0,03° et une
// île appartient à la cellule qui contient son centroïde.
TN.islandsCell = function (cell) {
  var bb = ee.List(ee.Geometry(cell.geometry()).bounds().coordinates().get(0));
  var p0 = ee.List(bb.get(0)), p2 = ee.List(bb.get(2));
  var lon0 = ee.Number(p0.get(0)), lat0 = ee.Number(p0.get(1));
  var lon1 = ee.Number(p2.get(0)), lat1 = ee.Number(p2.get(1));
  var regionX = ee.Geometry.Rectangle([lon0.subtract(0.03), lat0.subtract(0.015), lon1.add(0.03), lat1.add(0.015)], null, false);
  var wc = ee.ImageCollection('ESA/WorldCover/v200').first().select('Map');
  var water = wc.eq(80), valid = wc.neq(0);
  var seg = valid.and(water.not()).selfMask().rename('isl');
  var ice = TN.ice2000();
  var vec = seg.addBands(ice).addBands(wc.eq(70).rename('ice2021')).reduceToVectors({reducer: ee.Reducer.mean(), geometry: regionX,
    scale: 30, crs: 'EPSG:4326', geometryType: 'polygon', eightConnected: false, labelProperty: 'isl', maxPixels: 1e12, tileScale: 16});
  var cand = vec.map(function (f) {
    var g = f.geometry();
    var c = g.centroid(10).coordinates();
    return f.set({area_km2: g.area(10).divide(1e6), clon: c.get(0), clat: c.get(1)});
  }).filter(ee.Filter.gte('area_km2', 0.05)).filter(ee.Filter.lt('area_km2', 300)).filter(ee.Filter.lt('ice2021', 0.5))
    .filter(ee.Filter.gte('clon', lon0)).filter(ee.Filter.lt('clon', lon1))
    .filter(ee.Filter.gte('clat', lat0)).filter(ee.Filter.lt('clat', lat1));
  return cand.map(function (f) {
    var g = f.geometry();
    var ring = g.buffer(300, 10).difference(g, 10);
    var st = ice.addBands(water.rename('w')).reduceRegion({reducer: ee.Reducer.mean(), geometry: ring, scale: 30, maxPixels: 1e8, bestEffort: true});
    return f.set({ring_ice2000: st.get('ice2000'), ring_water2021: st.get('w'), in_ice2000: f.get('ice2000'), f_ice2021: f.get('ice2021'), cell: cell.get('tile')});
  }).filter(ee.Filter.gte('ring_water2021', 0.85))
    .filter(ee.Filter.or(ee.Filter.gte('ring_ice2000', 0.05), ee.Filter.gte('in_ice2000', 0.5)));
};
// Export.table.toAsset(ee.FeatureCollection(TN.ROOT + '/island_tiles').map(TN.islandsCell).flatten(), 'tn_islands_wc_v3', TN.ROOT + '/islands_wc_v3');

// ---------------- Vérification visuelle : paires d'images avec le contour de l'entité ----------------
TN.filmEntryPoly = async function (e) {
  var pt = ee.Geometry.Point([e.lon, e.lat]);
  var region = pt.buffer(e.km * 1000).bounds();
  var outline = e.poly
    ? ee.Image().byte().paint(ee.FeatureCollection([ee.Feature(ee.Geometry.Polygon([e.poly], null, false))]), 1, 1).visualize({palette: ['ffff00']})
    : ee.Image().byte().paint(ee.FeatureCollection([ee.Feature(pt.buffer(120))]), 1, 2).visualize({palette: ['ff00ff']});
  var frames = e.spans.map(function (s) { var b = TN.frame2(pt, region, s[0], s[1], e.m0, e.m1); return b.blend(outline).clip(region).set('label', b.get('label')); });
  var ic = ee.ImageCollection.fromImages(frames);
  var url = await new Promise(function (res) { ic.getFilmstripThumbURL({dimensions: 300, region: region, format: 'png'}, function (u, err) { res(err ? 'ERR ' + err : u); }); });
  var labels = await new Promise(function (res) { ic.aggregate_array('label').evaluate(function (v, err) { res(err ? String(err) : v); }); });
  return {url: url, labels: labels};
};

// Attributs des îles : région RGI 7 du glacier le plus proche (20 km) et pays (LSIB, 30 km).
TN.islandsAttr = function (f) {
  var rgi = ee.FeatureCollection('projects/sat-io/open-datasets/RGI/RGI_VECTOR_MERGED_V7');
  var lsib = ee.FeatureCollection('USDOS/LSIB_SIMPLE/2017');
  var g = f.geometry();
  var r = rgi.filterBounds(g.buffer(20000, 100)).first();
  var c = lsib.filterBounds(g.buffer(30000, 100)).first();
  return f.set({o1region: ee.Algorithms.If(r, ee.Feature(r).get('o1region'), null), pays: ee.Algorithms.If(c, ee.Feature(c).get('country_na'), null)});
};
// Export.table.toAsset(ee.FeatureCollection(TN.ROOT + '/island_tiles').map(TN.islandsCell).flatten().map(TN.islandsAttr),
//   'tn_islands_wc_v3', TN.ROOT + '/islands_wc_v3');

// ---------------- Correctif v0.4.1 (2 novembre 2026) ----------------
// TN.ice2000 masquait tout hors du Groenland : unmask(0) garde l'empreinte de GIMP. Avec unmask(0, false),
// l'empreinte n'est plus bornée et les contours RGI 7 comptent partout. La première exécution mondiale
// (islands_wc_v3) n'est donc valable que pour les cellules entièrement dans l'empreinte GIMP ; les 1 626 autres
// sont recalculées (islands_wc_v4_hors_gimp).
TN.ice2000 = function () {
  var rgi = ee.FeatureCollection('projects/sat-io/open-datasets/RGI/RGI_VECTOR_MERGED_V7');
  var rgiImg = ee.Image(0).byte().paint(rgi, 1);
  var gimp = ee.Image('OSU/GIMP/2000_ICE_OCEAN_MASK').select('ice_mask').eq(1).unmask(0, false);
  return rgiImg.or(gimp).rename('ice2000');
};
// var gimpFoot = ee.Image('OSU/GIMP/2000_ICE_OCEAN_MASK').geometry();
// var rerun = ee.FeatureCollection(TN.ROOT + '/island_tiles').filter(ee.Filter.isContained({leftField: '.geo', rightValue: gimpFoot}).not());
// Export.table.toAsset(rerun.map(TN.islandsCell).flatten().map(TN.islandsAttr), 'tn_islands_wc_v4_horsGIMP', TN.ROOT + '/islands_wc_v4_hors_gimp');

// ---------------- Vérification visuelle v2 (4 novembre 2026) : séries datées multi-capteurs ----------------
// Images NIR-R-G de jour (élévation solaire > 10°), triées par nébulosité locale (bit nuage QA_PIXEL sur la zone)
// et couverture complète de la zone (>= 97 %). Capteurs : MSS13 (Landsat 1-3), MSS45, TM (Landsat 4, 5, 7), OLI (8, 9), S2 (Sentinel-2 L1C).
// Utilisé pour les candidates du pilote (validation/controle_candidats_pilote.csv) ; planches dans validation/sheet_cand_*.png.
TN.col4 = function (sensor, region, y0, y1, m0, m1) {
  var d0 = ee.Date.fromYMD(y0, 1, 1), d1 = ee.Date.fromYMD(y1 + 1, 1, 1);
  var mf = ee.Filter.calendarRange(m0, m1, 'month');
  var lcLS = function (img) {
    return ee.Number(img.select('QA_PIXEL').bitwiseAnd(1 << 3).neq(0).reduceRegion({reducer: ee.Reducer.mean(), geometry: region, scale: 120, maxPixels: 1e8, bestEffort: true}).get('QA_PIXEL'));
  };
  var props = ['system:time_start', 'CLOUD_COVER', 'COLLECTION_CATEGORY', 'SPACECRAFT_ID', 'SUN_ELEVATION'];
  var mk = function (ids, bands, toa) {
    var c = null;
    ids.forEach(function (id) { var x = ee.ImageCollection(id); c = c ? c.merge(x) : x; });
    c = c.filterBounds(region).filterDate(d0, d1).filter(mf).filter(ee.Filter.gt('SUN_ELEVATION', 10));
    return c.map(function (img) {
      img = ee.Image(img);
      var r = toa ? ee.Algorithms.Landsat.TOA(img) : img;
      var lab = ee.String(ee.Date(img.get('system:time_start')).format('YYYY-MM-dd')).cat(' ').cat(ee.String(img.get('SPACECRAFT_ID')).replace('LANDSAT_', 'L')).cat(' ').cat(ee.String(img.get('COLLECTION_CATEGORY')));
      return r.select(bands).visualize({min: 0, max: 0.5, gamma: 1.3}).copyProperties(img, props).set({lc: lcLS(img), label: lab});
    });
  };
  var col;
  if (sensor === 'MSS13') col = mk(['LANDSAT/LM01/C02/T1', 'LANDSAT/LM01/C02/T2', 'LANDSAT/LM02/C02/T1', 'LANDSAT/LM02/C02/T2', 'LANDSAT/LM03/C02/T1', 'LANDSAT/LM03/C02/T2'], ['B7', 'B5', 'B4'], true);
  if (sensor === 'MSS45') col = mk(['LANDSAT/LM04/C02/T1', 'LANDSAT/LM04/C02/T2', 'LANDSAT/LM05/C02/T1', 'LANDSAT/LM05/C02/T2'], ['B4', 'B2', 'B1'], true);
  if (sensor === 'TM') col = mk(['LANDSAT/LT04/C02/T1_TOA', 'LANDSAT/LT04/C02/T2_TOA', 'LANDSAT/LT05/C02/T1_TOA', 'LANDSAT/LT05/C02/T2_TOA', 'LANDSAT/LE07/C02/T1_TOA', 'LANDSAT/LE07/C02/T2_TOA'], ['B4', 'B3', 'B2'], false);
  if (sensor === 'OLI') col = mk(['LANDSAT/LC08/C02/T1_TOA', 'LANDSAT/LC08/C02/T2_TOA', 'LANDSAT/LC09/C02/T1_TOA', 'LANDSAT/LC09/C02/T2_TOA'], ['B5', 'B4', 'B3'], false);
  if (sensor === 'S2') col = ee.ImageCollection('COPERNICUS/S2_HARMONIZED').filterBounds(region).filterDate(d0, d1).filter(mf)
      .filter(ee.Filter.lt('MEAN_SOLAR_ZENITH_ANGLE', 78)).filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', 60))
      .map(function (img) {
        var lab = ee.String(ee.Date(img.get('system:time_start')).format('YYYY-MM-dd')).cat(' S2 ').cat(ee.Number(img.get('CLOUDY_PIXEL_PERCENTAGE')).format('%.0f')).cat('%');
        return img.select(['B8', 'B4', 'B3']).divide(10000).visualize({min: 0, max: 0.5, gamma: 1.3}).set({lc: ee.Number(img.get('CLOUDY_PIXEL_PERCENTAGE')).divide(100), label: lab, 'system:time_start': img.get('system:time_start')});
      });
  return col.map(function (v) {
    v = ee.Image(v);
    var cov = ee.Number(v.select(0).mask().gt(0).unmask(0).reduceRegion({reducer: ee.Reducer.mean(), geometry: region, scale: 120, maxPixels: 1e8, bestEffort: true}).values().get(0));
    var dark = ee.Number(v.select(0).eq(0).unmask(1).reduceRegion({reducer: ee.Reducer.mean(), geometry: region, scale: 120, maxPixels: 1e8, bestEffort: true}).values().get(0));
    return v.set({cov: cov, lc2: ee.Number(ee.Algorithms.If(v.get('lc'), v.get('lc'), 0)).add(dark)});
  }).filter(ee.Filter.gte('cov', 0.97));
};
TN.pick4 = function (col, r) {   // r-ième image la plus claire, ou une vignette magenta « aucune image »
  var s = col.sort('lc2');
  var blank = ee.Image.constant([90, 0, 90]).rename(['vis-red', 'vis-green', 'vis-blue']).toUint8().set('label', 'aucune image');
  return ee.Image(ee.Algorithms.If(s.size().gt(r), ee.Image(s.toList(r + 1).get(r)), blank));
};
// c = {lon, lat, km, poly} ; specs = [[capteur, année0, année1, mois0, mois1, rang, contour 0/1], ...]
TN.film4 = function (c, specs) {
  var pt = ee.Geometry.Point([c.lon, c.lat]);
  var region = pt.buffer(c.km * 1000).bounds();
  var outline = ee.Image().byte().paint(ee.FeatureCollection([ee.Feature(ee.Geometry.Polygon([c.poly], null, false))]), 1, 1).visualize({palette: ['ffff00']});
  var frames = specs.map(function (s) {
    var img = TN.pick4(TN.col4(s[0], region, s[1], s[2], s[3], s[4]), s[5]);
    var v = ee.Image(img).select(['vis-red', 'vis-green', 'vis-blue']);
    return (s[6] ? v.blend(outline) : v).clip(region).set('label', ee.Image(img).get('label'));
  });
  return {ic: ee.ImageCollection.fromImages(frames), region: region};   // puis ic.getFilmstripThumbURL({dimensions, region, format: 'png'})
};

// ======================= v0.5 (4 novembre 2026) =======================
// Recette des deux composites du pilote (asset pilot_core_bf2), reconstituée et vérifiée pixel à pixel
// (classes E2/E8 et nombres d'observations n2/n8 identiques à 100 % sur deux fenêtres de contrôle).
TN.WBM = ee.ImageCollection('COPERNICUS/DEM/GLO30').select('WBM').mosaic().setDefaultProjection('EPSG:4326', null, 30);
TN.col2 = function (region, m0, m1) {   // référence : TM/ETM+ T1 TOA 1984-1990, couverture nuageuse < 40 %
  return TN.colTM(region, '1984-01-01', '1991-01-01', m0, m1).filter(ee.Filter.lt('CLOUD_COVER', 40)).sort('CLOUD_COVER').limit(120);
};
TN.col8 = function (region, m0, m1) {   // fin : OLI T1 TOA 2022-2025, les 120 scènes les moins nuageuses
  return TN.colOLI(region, '2022-01-01', '2026-01-01', m0, m1).sort('CLOUD_COVER').limit(120);
};
TN.bfCode = function (region, m0, m1) {
  var k2 = TN.composite3(TN.col2(region, m0, m1).map(TN.classSWIR3), 3, 0.6, false), k8 = TN.composite3(TN.col8(region, m0, m1).map(TN.classSWIR3), 3, 0.6, true);
  var code = k2.select('cls').toInt32().leftShift(6).bitwiseOr(k8.select('cls').toInt32().leftShift(24));
  return code.rename('code').addBands(k2.select('n').rename('n2')).addBands(k8.select('n').rename('n8'));
};
// Bande principale (int32) : bits 0-5 n8 (plafond 63), 6-8 E2, 9-20 MNT (m, 0-4095), 24-26 E8, 27-30 n2 (plafond 15)
TN.mainPacked = function (region, m0, m1) {
  var b = TN.bfCode(region, m0, m1);
  var dem = TN.DEM.unmask(0).round().max(0).min(4095).toInt32();
  return b.select('n8').min(63).toInt32().bitwiseOr(b.select('code').bitwiseAnd((7 << 6) | (7 << 24)))
    .bitwiseOr(dem.leftShift(9)).bitwiseOr(b.select('n2').min(15).toInt32().leftShift(27)).rename('main').toInt32();
};
// Bande auxiliaire v0.5 (int32) : bits 0-6 pente (degrés), 7 eau du MNT (WBM), 8 glace vers 2000 (GIMP ou RGI 7),
// 9-14 observations EAU à la référence, 15-20 observations valides à la référence, 21-26 observations GLACE à la référence
TN.auxV05 = function (region, m0, m1, slopeImg) {
  var s = TN.col2(region, m0, m1).map(TN.classSWIR3).sum();
  var w2 = s.select('w').unmask(0), i2 = s.select('i').unmask(0), n2 = w2.add(i2).add(s.select('l').unmask(0));
  var slope = (slopeImg || ee.Terrain.slope(TN.DEM)).unmask(0).round().min(90).toInt32();
  return slope.bitwiseOr(TN.WBM.gt(0).unmask(0).toInt32().leftShift(7)).bitwiseOr(TN.ice2000().toInt32().leftShift(8))
    .bitwiseOr(w2.min(63).toInt32().leftShift(9)).bitwiseOr(n2.min(63).toInt32().leftShift(15)).bitwiseOr(i2.min(63).toInt32().leftShift(21)).rename('aux').toInt32();
};
// Pilote : TN.auxV05(TN.AOI_CORE, 8, 9, ee.Image(TN.ROOT + '/pilot_core_bf2').select('slope')), exporté en EPSG:3413 à 30 m sur la grille du pilote.
// Fenêtres indépendantes : TN.mainPacked(fenêtre, m0, 9).addBands(TN.auxV05(fenêtre, m0, 9)), m0 = 8 au-delà de 70° N, 7 sinon.
// Vignettes de lecture en aveugle : TN.col4 / TN.pick4 (TM 1984-1990 rangs 0 et 1, S2 2022-2025 rangs 0 et 1), carré de 1,5 km en EPSG:3413.

// ======================= v0.6 (8 novembre 2026) =======================
// Bande aux6 (int32) : bits 0-6 w8, 7-13 i8, 14-20 l8 = observations EAU, GLACE, TERRE scène par scène sur les scènes
// du composite final (TN.col8 : OLI 2022-2025, les 120 moins nuageuses) ; bit 21 océan du MNT (WBM = 1) ;
// bit 22 à moins de 1 km de l'océan du MNT (pixels côtiers, critère d'évaluabilité du test).
TN.aux6 = function (region, m0, m1) {
  var s = TN.col8(region, m0, m1).map(TN.classSWIR3).sum();
  var w8 = s.select('w').unmask(0), i8 = s.select('i').unmask(0), l8 = s.select('l').unmask(0);
  var ocean = TN.WBM.eq(1).unmask(0);
  var coast = ocean.focalMax({radius: 1000, units: 'meters'});
  return w8.min(127).toInt32().bitwiseOr(i8.min(127).toInt32().leftShift(7)).bitwiseOr(l8.min(127).toInt32().leftShift(14))
    .bitwiseOr(ocean.toInt32().leftShift(21)).bitwiseOr(coast.toInt32().leftShift(22)).rename('aux6').toInt32();
};
// Fenêtres v0.5 (développement) : région = ee.Geometry.Polygon([coins de la fenêtre], null, false), comme en v0.5 ;
// exporter TN.aux6(région, m0, 9) sur la même grille EPSG:3413 que la bande principale.
// Pilote : TN.aux6(TN.AOI_CORE, 8, 9) sur la grille du pilote (EPSG:3413, 30 m).

// Base de sondage du test indépendant v0.6 (PROTOCOLE.md) : fractions par cellule de 10 km (EPSG:3413, coins
// multiples de 10 km), calculées à 150 m : fr = glace vers 2000 à moins de 1 km de l'océan du MNT ; rt = glace vers 2000
// sur l'océan du MNT (recul) ; gl = cellule à moins de 20 km du Groenland (LSIB). Export par tuiles de 40 x 40 cellules.
TN.frameV06 = function () {
  var p150 = ee.Projection('EPSG:3413').atScale(150), p10k = ee.Projection('EPSG:3413').atScale(10000);
  var ocean = TN.WBM.unmask(0).reproject(p150).eq(1);
  var near = ocean.focalMax({radius: 1000, units: 'meters'});
  var ice = TN.ice2000().reproject(p150);
  var both = ice.and(near).rename('fr').addBands(ice.and(ocean).rename('rt')).toFloat().reproject(p150);
  var agg = both.reduceResolution({reducer: ee.Reducer.mean(), maxPixels: 5000}).reproject(p10k);
  var glfc = ee.FeatureCollection('USDOS/LSIB_SIMPLE/2017').filter(ee.Filter.eq('country_na', 'Greenland'));
  var gl10 = ee.Image(0).byte().paint(glfc, 1).reproject(ee.Projection('EPSG:3413').atScale(1000))
    .reduceResolution({reducer: ee.Reducer.max(), maxPixels: 200}).reproject(p10k);
  return agg.addBands(gl10.focalMax({radius: 2, kernelType: 'square', units: 'pixels'}).reproject(p10k).rename('gl').toFloat());
};
