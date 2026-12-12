// NewLand v0.7 — dépistage des îles nouvelles entièrement dans Earth Engine (vecteurs, pas de raster téléchargé).
// Corrige les défauts mis en évidence par le test indépendant v0.6.1 (PROTOCOLE.md, 9 novembre 2026) :
//   D1 archive TM 1984-1990 trop mince   -> référence = première époque lisible parmi R84 (1984-1990), R91 (1991-1995), R96 (1996-2002)
//   D2 glace de glacier / mélange en référence -> glace « reliante » seulement si posée (hors eau du MNT) ou dans le masque 2000,
//                                              ou jamais vue ouverte sur toutes les époques de référence ; sinon « incertaine »
//   D3 mélange pris pour de l'eau à la fin  -> mer = eau dominante (>= 75 % des années lisibles), le mélange n'est plus de la mer
//   D4 débris sur la glace pris pour terre  -> terre = terre dans >= 75 % des années lisibles 2022-2025 (persistance annuelle)
//   D5 statut forcé                        -> état « à vérifier » quand la référence est ambiguë ; chaque île porte son état par époque
// Corrections du développement v0.7 (10 novembre 2026, tuiles de développement seulement) :
//   D6 île coupée par sa propre calotte (île Warming manquée) -> l'emprise = terre OU glace hors de l'eau du MNT (glace posée) ;
//      un nunatak ou un rocher de marge se fond alors dans le glacier voisin et sort du filtre (bord de tuile ou > 2000 km²)
//   D7 datation déplacée par un contact transitoire (banquise, mélange) -> fixée par v07_status.py (la séparation est la
//      première époque isolée après laquelle l'île n'est plus jamais reliée par de la terre ou de la glace posée)
//   D8 coût : 12 scènes par an au plus (les moins nuageuses) ; tileScale 16 pour la vectorisation (mémoire, tuile C47)
//   D9 genèse : fraction de roche de l'emprise à la référence (fl) pour distinguer l'île dégagée de la glace de l'île détachée
//   D10 rattachement de référence par connexité (pont de terrain jusqu'au bord d'une fenêtre) au lieu d'une part d'anneau :
//      l'île Kap Deichmann n'était reliée que par une langue de glace étroite (quelques % de l'anneau)
// Dépend de TN (tn_lib.js) pour classSWIR3, prepTM, prepOLI, DEM, WBM, ice2000.
var V7 = {};
V7.version = '0.7.0';
V7.EPOCHS = [
  // [clé, année début, année fin, capteurs]
  ['R84', 1984, 1990, 'TM'], ['R91', 1991, 1995, 'TM'], ['R96', 1996, 2002, 'TM'],
  ['L03', 2003, 2007, 'TM'], ['L08', 2008, 2012, 'TM'], ['L13', 2013, 2017, 'OLI'], ['L18', 2018, 2021, 'OLI'],
  ['F22', 2022, 2022, 'OLI'], ['F23', 2023, 2023, 'OLI'], ['F24', 2024, 2024, 'OLI'], ['F25', 2025, 2025, 'OLI']
];
V7.REF = ['R84', 'R91', 'R96'];
V7.FIN = ['F22', 'F23', 'F24', 'F25'];
V7.P = {minN: 3, minNyear: 1, fltMin: 0.2, landFrac: 0.6, waterFrac: 0.5, iceFrac: 0.5, yearsFrac: 0.75, slopeMax: 10, zMax: 20,
        minKm2: 0.05, maxKm2: 2000, ringIn: 30, ringOut: 120, ringDetMin: 0.4, ringLandMax: 0.10, ringGlacMax: 0.05, ringSeaMin: 0.80,
        bornMax: 0.2, joinedMin: 0.2, capYear: 12};
V7.col = function (region, y0, y1, sensor, m0) {
  var d0 = ee.Date.fromYMD(y0, 1, 1), d1 = ee.Date.fromYMD(y1 + 1, 1, 1);
  var c = sensor === 'TM'
    ? ee.ImageCollection('LANDSAT/LT05/C02/T1_TOA').merge(ee.ImageCollection('LANDSAT/LT04/C02/T1_TOA')).merge(ee.ImageCollection('LANDSAT/LE07/C02/T1_TOA'))
    : ee.ImageCollection('LANDSAT/LC08/C02/T1_TOA').merge(ee.ImageCollection('LANDSAT/LC09/C02/T1_TOA'));
  c = c.filterBounds(region).filterDate(d0, d1).filter(ee.Filter.calendarRange(m0, 9, 'month')).filter(ee.Filter.lt('CLOUD_COVER', 60))
       .sort('CLOUD_COVER').limit(V7.P.capYear * (y1 - y0 + 1));
  return c.map(sensor === 'TM' ? TN.prepTM : TN.prepOLI).map(TN.classSWIR3);
};
// Comptes par époque : bandes w, i, l (nombre d'observations eau, glace, terre)
V7.counts = function (region, key, m0) {
  var e = V7.EPOCHS.filter(function (x) { return x[0] === key; })[0];
  // 0.7.0-1 : une époque sans aucune scène donne des comptes nuls (au lieu d'une image sans bande qui faisait échouer la tuile)
  var col = V7.col(region, e[1], e[2], e[3], m0);
  var s = ee.Image(ee.Algorithms.If(col.size().gt(0), col.sum(), ee.Image.constant([0, 0, 0]).rename(['w', 'i', 'l'])));
  return ee.Image.cat(s.select('w').unmask(0), s.select('i').unmask(0), s.select('l').unmask(0)).rename(['w', 'i', 'l']).toInt16();
};
// Classe d'une époque : 0 indéterminé, 1 eau, 2 glace, 3 terre, 4 mélange eau-glace ; ombres (R1) -> 0
V7.cls = function (cnt, minN, aux) {
  var w = cnt.select('w'), i = cnt.select('i'), l = cnt.select('l'), n = w.add(i).add(l), nn = n.max(1);
  var c = ee.Image(4).where(w.divide(nn).gte(V7.P.waterFrac), 1).where(i.divide(nn).gte(V7.P.iceFrac), 2).where(l.divide(nn).gte(V7.P.landFrac), 3)
    .where(n.lt(minN), 0);
  var suspect = aux.select('slope').gt(V7.P.slopeMax).and(aux.select('wbm').not())
    .or(aux.select('dem').gt(V7.P.zMax).and(aux.select('wbm').not()).and(aux.select('ice00').not()));
  return c.where(suspect.and(c.eq(1).or(c.eq(4))), 0).rename('c').toByte();
};
V7.aux = function () {
  var wbm = TN.WBM.gt(0).unmask(0).rename('wbm');
  var dem = TN.DEM.unmask(0).rename('dem');
  var slope = ee.Terrain.slope(TN.DEM).unmask(0).rename('slope');
  return ee.Image.cat(wbm, dem, slope, TN.ice2000().rename('ice00'));
};
// Couches d'une tuile : classes par époque + couches dérivées de la fin (persistance annuelle) + glace de référence
V7.layers = function (region, m0) {
  var aux = V7.aux();
  var C = {}, N = {};
  V7.EPOCHS.forEach(function (e) {
    var cnt = V7.counts(region, e[0], m0);
    C[e[0]] = V7.cls(cnt, e[0].charAt(0) === 'F' ? V7.P.minNyear : V7.P.minN, aux);
    N[e[0]] = cnt;
  });
  // Fin : années lisibles, années terre, années eau (D3, D4)
  var yd = ee.Image(0), yl = ee.Image(0), yw = ee.Image(0), yi = ee.Image(0);
  V7.FIN.forEach(function (k) { var c = C[k]; yd = yd.add(c.gt(0)); yl = yl.add(c.eq(3)); yw = yw.add(c.eq(1)); yi = yi.add(c.eq(2)); });
  var need = yd.multiply(V7.P.yearsFrac).ceil().max(2);
  var nw8 = ee.Image(0), ni8 = ee.Image(0), nl8 = ee.Image(0);
  V7.FIN.forEach(function (k) { nw8 = nw8.add(N[k].select('w')); ni8 = ni8.add(N[k].select('i')); nl8 = nl8.add(N[k].select('l')); });
  var n8 = nw8.add(ni8).add(nl8);
  // D4 : persistance annuelle quand au moins 2 années sont lisibles ; sinon composite 2022-2025 (persistance non vérifiée, pers = 0)
  var yearsOK = yd.gte(2);
  var landF = yl.gte(need).and(yearsOK).or(yearsOK.not().and(n8.gte(3)).and(nl8.gte(n8.multiply(0.75))));
  var seaF = yw.gte(need).and(yearsOK).or(yearsOK.not().and(n8.gte(3)).and(nw8.gte(n8.multiply(0.5))));
  var pers = yearsOK;
  var groundedIce = ni8.gte(n8.multiply(0.5)).and(nw8.eq(0)).and(n8.gte(2)).and(aux.select('wbm').not());   // calotte posée (R5)
  var iceF = landF.not().and(seaF.not()).and(yi.gte(1).or(ni8.gte(n8.multiply(0.5))));
  // Référence : glace reliante (D2) = posée (hors eau du MNT) ou dans le masque 2000, ou jamais vue ouverte sur R84-R96 avec >= 3 obs
  var nwR = N.R84.select('w').add(N.R91.select('w')).add(N.R96.select('w'));
  var nR = N.R84.reduce('sum').add(N.R91.reduce('sum')).add(N.R96.reduce('sum'));
  var iceSure = aux.select('wbm').not().or(aux.select('ice00')).or(nwR.eq(0).and(nR.gte(3)));
  return {C: C, N: N, aux: aux, landF: landF, seaF: seaF, iceF: iceF, groundedIce: groundedIce, iceSure: iceSure, yd: yd, pers: pers,
          fltF: iceF.and(nw8.gte(n8.multiply(V7.P.fltMin)))};
};
// Îles candidates d'une tuile (EPSG:3413, rectangle [x0, y0, x1, y1] en mètres, noyau = rectangle intérieur).
// opts (passe des grandes îles) : {scale: 90, ringIn: 90, ringOut: 360, minKm2: 5} ; défaut : 30 m, anneau 30-120 m, 0,05 km².
V7.islands = function (rect, core, m0, opts) {
  opts = opts || {};
  var crs = 'EPSG:3413', SC = opts.scale || 30, RIN = opts.ringIn || V7.P.ringIn, ROUT = opts.ringOut || V7.P.ringOut;
  var MINK = opts.minKm2 || V7.P.minKm2, M = 3 * SC;
  var region = ee.Geometry.Rectangle(rect, crs, false);
  var coreG = ee.Geometry.Rectangle(core, crs, false);
  var L = V7.layers(region, m0);
  // D6 : l'emprise comprend la glace posée de l'île (hors eau du MNT) ; la glace sur l'eau du MNT reste dans l'anneau
  var foot = L.landF.or(L.groundedIce).or(L.iceF.and(L.aux.select('wbm').not())).selfMask().rename('f');
  var vec = foot.reduceToVectors({geometry: region, crs: crs, scale: SC, geometryType: 'polygon', eightConnected: true, maxPixels: 1e9, tileScale: 16});
  var inner = ee.Geometry.Rectangle([rect[0] + M, rect[1] + M, rect[2] - M, rect[3] - M], crs, false);
  vec = vec.map(function (f) {
    var g = f.geometry(ee.ErrorMargin(1), crs);
    var a = g.area(ee.ErrorMargin(1), crs);
    return f.set({area_km2: a.divide(1e6), touches: ee.Algorithms.If(g.containedIn(inner, ee.ErrorMargin(1), crs), 0, 1),
                  incore: ee.Algorithms.If(g.centroid(ee.ErrorMargin(1), crs).containedIn(coreG, ee.ErrorMargin(1), crs), 1, 0)});
  }).filter(ee.Filter.and(ee.Filter.gte('area_km2', MINK), ee.Filter.lte('area_km2', V7.P.maxKm2), ee.Filter.eq('touches', 0), ee.Filter.eq('incore', 1)));
  // Anneau de la fin (D3) : eau libre, glace flottante (sur l'eau du MNT), glace de glacier (hors eau du MNT), terre, indéterminé.
  // Une île peut être entourée de glace flottante (banquise, mélange) mais pas toucher un glacier.
  var wbm = L.aux.select('wbm');
  var floatF = L.fltF.and(wbm), ambF = L.iceF.and(wbm).and(L.fltF.not()), glacF = L.iceF.and(wbm.not());
  var ringImg = ee.Image.cat(L.seaF.rename('sea'), L.landF.rename('land'), floatF.rename('flt'), ambF.rename('amb'), glacF.rename('glac'),
                             L.seaF.or(L.landF).or(L.iceF).rename('det'), L.pers.rename('pers')).toFloat();
  vec = vec.map(function (f) {
    var g = f.geometry(ee.ErrorMargin(1), crs);
    var em = ee.ErrorMargin(10, 'projected');
    var ring = g.buffer(ROUT, em, crs).difference(g.buffer(RIN, em, crs), em, crs);
    var r = ringImg.reduceRegion({reducer: ee.Reducer.mean(), geometry: ring, scale: SC, crs: crs, maxPixels: 1e8, tileScale: 4});
    return f.set({ring: ring, r_sea: r.get('sea'), r_land: r.get('land'), r_flt: r.get('flt'), r_amb: r.get('amb'), r_glac: r.get('glac'), r_det: r.get('det')});
  });
  var isl = vec.filter(ee.Filter.gte('r_det', V7.P.ringDetMin)).map(function (f) {
    var det = ee.Number(f.get('r_det')).max(1e-6);
    return f.set({f_sea: ee.Number(f.get('r_sea')).add(ee.Number(f.get('r_flt'))).add(ee.Number(f.get('r_amb'))).divide(det),
                  f_open: ee.Number(f.get('r_sea')).divide(det), f_amb: ee.Number(f.get('r_amb')).divide(det),
                  f_land: ee.Number(f.get('r_land')).divide(det), f_glac: ee.Number(f.get('r_glac')).divide(det)});
  }).filter(ee.Filter.and(ee.Filter.lte('f_land', V7.P.ringLandMax), ee.Filter.lte('f_glac', V7.P.ringGlacMax), ee.Filter.gte('f_sea', V7.P.ringSeaMin)));
  // État par époque (D5) : absente, reliée, isolée, ambiguë, sans données
  var aux = L.aux;
  var epochImg = function (k) {
    var c = L.C[k], w = L.N[k].select('w'), n = L.N[k].reduce('sum').max(1);
    var early = (k === 'R84' || k === 'R91' || k === 'R96');
    var icey = c.eq(2).or(c.eq(4));
    var ground = aux.select('wbm').not().or(early ? aux.select('ice00') : ee.Image(0));
    var conn = c.eq(2).and(ground);                                          // glace posée : relie
    var flt = icey.and(ground.not()).and(w.divide(n).gte(V7.P.fltMin));      // glace mobile (vue ouverte >= 20 %) : mer
    var unc = icey.and(ground.not()).and(w.divide(n).lt(V7.P.fltMin));       // glace persistante sur l'eau : langue ou banquise, ambiguë
    var terr = c.eq(3).or(conn);
    return ee.Image.cat(terr.rename(k + '_t'), conn.rename(k + '_c'), c.eq(1).or(flt).rename(k + '_w'), unc.rename(k + '_u'), c.gt(0).rename(k + '_d'),
                        c.eq(3).rename(k + '_l')).toFloat();
  };
  var eps = V7.EPOCHS.filter(function (e) { return e[0].charAt(0) !== 'F'; }).map(function (e) { return e[0]; });
  var stack = ee.Image.cat(eps.map(epochImg)).addBands(aux.select('wbm').toFloat().rename('wbm')).addBands(L.pers.toFloat().rename('pers'));
  isl = isl.map(function (f) {
    var g = f.geometry(ee.ErrorMargin(1), crs), ring = ee.Geometry(f.get('ring'));
    var inside = stack.reduceRegion({reducer: ee.Reducer.mean(), geometry: g, scale: SC, crs: crs, maxPixels: 1e8, tileScale: 4});
    var around = stack.reduceRegion({reducer: ee.Reducer.mean(), geometry: ring, scale: SC, crs: crs, maxPixels: 1e8, tileScale: 4});
    // Fractions par époque (emprise : lisible, terrain ; anneau : lisible, terrain, glace posée, glace ambiguë, eau ou glace mobile ;
    // emprise : roche (D9)).
    // Les états (abs, join, contact, iso, mix, nd) sont tirés de ces fractions par v07_status.py.
    var r2 = function (x) { return ee.Number(x).format('%.2f'); };
    var states = eps.map(function (k) {
      return ee.String(k + ':').cat(ee.List([inside.get(k + '_d'), inside.get(k + '_t'), around.get(k + '_d'), around.get(k + '_t'),
                                             around.get(k + '_c'), around.get(k + '_u'), around.get(k + '_w'), inside.get(k + '_l')]).map(r2).join(','));
    });
    // D10 : pont vers la terre ferme aux époques de référence. Les polygones de terrain (roche ou glace posée : pont fort ;
    // + glace persistante sur l'eau : pont faible) qui touchent l'île sont vectorisés dans une fenêtre autour d'elle ;
    // l'île était reliée si l'un d'eux atteint le bord de la fenêtre (un isthme ou une langue étroite suffit, quelle que
    // soit sa part de l'anneau).
    var em = ee.ErrorMargin(10, 'projected');
    var W = ee.Number(f.get('area_km2')).sqrt().multiply(500).max(1000);
    var win = g.buffer(W, em, crs).bounds(em, crs);
    var winIn = win.buffer(-2 * SC, em, crs);
    var bridge = function (img) {
      var v = img.gt(0).selfMask().reduceToVectors({geometry: win, crs: crs, scale: SC, geometryType: 'polygon', eightConnected: true,
                                                     maxPixels: 1e8, tileScale: 4}).filterBounds(g);
      return ee.Algorithms.If(v.size().gt(0), ee.Algorithms.If(v.geometry(em).containedIn(winIn, em, crs), 0, 1), 0);
    };
    var bridges = V7.REF.map(function (k) {
      var t = stack.select(k + '_t'), u = stack.select(k + '_u');
      return ee.String(k + ':').cat(ee.Number(bridge(t)).format('%d')).cat(',').cat(ee.Number(bridge(t.add(u))).format('%d'));
    });
    return f.set({states: ee.List(states), bridges: ee.List(bridges).join(';'), f_wbm: inside.get('wbm'), pers: inside.get('pers')});
  });
  return isl.map(function (f) {
    var c = ee.Geometry(f.geometry(ee.ErrorMargin(1), crs)).centroid(ee.ErrorMargin(1), crs).transform('EPSG:4326', 1);
    return ee.Feature(f.geometry(ee.ErrorMargin(1), crs).simplify(SC / 2, crs), {
      area_km2: f.get('area_km2'), f_sea: f.get('f_sea'), f_open: f.get('f_open'), f_amb: f.get('f_amb'), f_land: f.get('f_land'), f_glac: f.get('f_glac'), r_det: f.get('r_det'),
      states: ee.List(f.get('states')).join(';'), bridges: f.get('bridges'), f_wbm: f.get('f_wbm'), pers: f.get('pers'),
      lon: c.coordinates().get(0), lat: c.coordinates().get(1)});
  });
};
// Statut final à partir des états par époque (côté client ou Python) :
//   référence = première époque lisible parmi R84, R91, R96 ; abs -> née, join -> révélée, iso -> préexistante, amb -> à vérifier ;
//   aucune époque de référence lisible -> référence indéterminée (candidate si une époque ultérieure est abs ou join).
//   Datation : dernière époque abs/join avant la première époque iso suivie seulement d'époques iso (ou nd).
V7.EPOCH_KEYS = V7.EPOCHS.filter(function (e) { return e[0].charAt(0) !== 'F'; }).map(function (e) { return e[0]; });
