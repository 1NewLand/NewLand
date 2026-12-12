// NewLand v0.8.0 — dépistage des îles nouvelles (gelé le 14 novembre 2026 après deux tours de développement ; voir PROTOCOLE.md).
// Part de v0.7.0 (pipeline/ee/tn_v07.js, gelé) et corrige les défauts mesurés par sa validation et sa vérification
// (PROTOCOLE.md, 11 et 14 novembre 2026) :
//   E1 mer dynamique : la glace n'est « posée » que hors de la mer dynamique = eau du MNT (WBM) OU eau observée depuis 2013
//      (eau dans au moins 20 % des observations, et au moins 2, sur L13, L18 et 2022-2025). Le masque WBM (2011-2015)
//      comptait comme terre la mer couverte de glace sur d'anciennes langues flottantes (Zachariae Isstrøm, 79N).
//   E2 seconde emprise « roche seule » : les îles dont l'emprise D6 (terre + glace posée) se fond dans un glacier voisin
//      sont recherchées aussi avec la roche seule ; une île encore au contact d'un glacier (glace de glacier entre 5 et
//      50 % de l'anneau, mer >= 50 %) est classée « attenante » (île en formation), hors candidates.
//   E3 pont faible (glace persistante sur l'eau) seulement s'il rejoint la glace de 2000 (GIMP ou RGI 7) dans la fenêtre :
//      la banquise côtière ne relie plus une île ancienne.
//   E4 pont fort sans glace posée (roche seule) : signalé (« pont de roche »), statut hors candidates (artefact de chenal
//      ou genèse non glaciaire).
//   E7 scènes : la sélection (au plus 12 par an, les moins nuageuses, comme v0.7) est faite sur la cellule canonique de
//      30 km (grille EPSG:3413 alignée sur des multiples de 30 km) qui contient le centre de la région de calcul : une tuile,
//      une sous-tuile ou une fenêtre de vérification héritent de la même sélection (D8 rendait les comptes dépendants de
//      l'emprise de calcul). Un premier essai à 3 scènes par trace WRS et par an dépassait la mémoire au-delà de 75° N
//      (jusqu'à 38 traces et 145 scènes par an sur une fenêtre de 6 km) et a été abandonné le 14 novembre 2026.
// E5 (séparation vue à une époque historique, sinon « recente » ; tour 1) et E6 (roche jamais vue dans l'emprise avant 2022)
// sont appliqués par v08_status.py.
// Dépend de TN (tn_lib.js) pour classSWIR3, prepTM, prepOLI, DEM, WBM, ice2000.
var V8 = {};
V8.version = '0.8.0-dev';
V8.EPOCHS = [
  ['R84', 1984, 1990, 'TM'], ['R91', 1991, 1995, 'TM'], ['R96', 1996, 2002, 'TM'],
  ['L03', 2003, 2007, 'TM'], ['L08', 2008, 2012, 'TM'], ['L13', 2013, 2017, 'OLI'], ['L18', 2018, 2021, 'OLI'],
  ['F22', 2022, 2022, 'OLI'], ['F23', 2023, 2023, 'OLI'], ['F24', 2024, 2024, 'OLI'], ['F25', 2025, 2025, 'OLI']
];
V8.REF = ['R84', 'R91', 'R96'];
V8.FIN = ['F22', 'F23', 'F24', 'F25'];
V8.SEA = ['L13', 'L18', 'F22', 'F23', 'F24', 'F25'];
V8.P = {minN: 3, minNyear: 1, fltMin: 0.2, landFrac: 0.6, waterFrac: 0.5, iceFrac: 0.5, yearsFrac: 0.75, slopeMax: 10, zMax: 20,
        minKm2: 0.05, maxKm2: 2000, ringIn: 30, ringOut: 120, ringDetMin: 0.4, ringLandMax: 0.10, ringGlacMax: 0.05, ringSeaMin: 0.80,
        attGlacMax: 0.5, attSeaMin: 0.5, capYear: 12, cell: 30000, seaObsFrac: 0.2, seaObsMin: 2, iceLinkPx: 2};
// E7 : cellule canonique de sélection des scènes et collection (au plus capYear scènes par an sur la cellule)
V8.cell = function (region) {
  var c = ee.List(region.centroid(ee.ErrorMargin(1), 'EPSG:3413').transform('EPSG:3413', 1).coordinates());
  var X = ee.Number(c.get(0)).divide(V8.P.cell).floor().multiply(V8.P.cell), Y = ee.Number(c.get(1)).divide(V8.P.cell).floor().multiply(V8.P.cell);
  return ee.Geometry.Rectangle(ee.List([X, Y, X.add(V8.P.cell), Y.add(V8.P.cell)]), 'EPSG:3413', false);
};
V8.col = function (sel, y0, y1, sensor, m0) {
  var d0 = ee.Date.fromYMD(y0, 1, 1), d1 = ee.Date.fromYMD(y1 + 1, 1, 1);
  var c = sensor === 'TM'
    ? ee.ImageCollection('LANDSAT/LT05/C02/T1_TOA').merge(ee.ImageCollection('LANDSAT/LT04/C02/T1_TOA')).merge(ee.ImageCollection('LANDSAT/LE07/C02/T1_TOA'))
    : ee.ImageCollection('LANDSAT/LC08/C02/T1_TOA').merge(ee.ImageCollection('LANDSAT/LC09/C02/T1_TOA'));
  c = c.filterBounds(sel).filterDate(d0, d1).filter(ee.Filter.calendarRange(m0, 9, 'month')).filter(ee.Filter.lt('CLOUD_COVER', 60))
       .sort('CLOUD_COVER').limit(V8.P.capYear * (y1 - y0 + 1));
  return c.map(sensor === 'TM' ? TN.prepTM : TN.prepOLI).map(TN.classSWIR3);
};
V8.counts = function (region, key, m0, sel) {
  var e = V8.EPOCHS.filter(function (x) { return x[0] === key; })[0];
  var col = V8.col(sel || region, e[1], e[2], e[3], m0);
  var s = ee.Image(ee.Algorithms.If(col.size().gt(0), col.sum(), ee.Image.constant([0, 0, 0]).rename(['w', 'i', 'l'])));
  return ee.Image.cat(s.select('w').unmask(0), s.select('i').unmask(0), s.select('l').unmask(0)).rename(['w', 'i', 'l']).toInt16();
};
// Classe d'une époque (inchangée) : 0 indéterminé, 1 eau, 2 glace, 3 terre, 4 mélange eau-glace ; ombres (R1) -> 0
V8.cls = function (cnt, minN, aux) {
  var w = cnt.select('w'), i = cnt.select('i'), l = cnt.select('l'), n = w.add(i).add(l), nn = n.max(1);
  var c = ee.Image(4).where(w.divide(nn).gte(V8.P.waterFrac), 1).where(i.divide(nn).gte(V8.P.iceFrac), 2).where(l.divide(nn).gte(V8.P.landFrac), 3)
    .where(n.lt(minN), 0);
  var suspect = aux.select('slope').gt(V8.P.slopeMax).and(aux.select('wbm').not())
    .or(aux.select('dem').gt(V8.P.zMax).and(aux.select('wbm').not()).and(aux.select('ice00').not()));
  return c.where(suspect.and(c.eq(1).or(c.eq(4))), 0).rename('c').toByte();
};
V8.aux = function () {
  var wbm = TN.WBM.gt(0).unmask(0).rename('wbm');
  var dem = TN.DEM.unmask(0).rename('dem');
  var slope = ee.Terrain.slope(TN.DEM).unmask(0).rename('slope');
  return ee.Image.cat(wbm, dem, slope, TN.ice2000().rename('ice00'));
};
V8.layers = function (region, m0) {
  var aux = V8.aux();
  var C = {}, N = {}, sel = V8.cell(region);
  V8.EPOCHS.forEach(function (e) {
    var cnt = V8.counts(region, e[0], m0, sel);
    C[e[0]] = V8.cls(cnt, e[0].charAt(0) === 'F' ? V8.P.minNyear : V8.P.minN, aux);
    N[e[0]] = cnt;
  });
  // E1 : mer dynamique
  var wS = ee.Image(0), nS = ee.Image(0);
  V8.SEA.forEach(function (k) { wS = wS.add(N[k].select('w')); nS = nS.add(N[k].reduce('sum')); });
  var seaObs = wS.gte(V8.P.seaObsMin).and(wS.gte(nS.multiply(V8.P.seaObsFrac)));
  var sea = aux.select('wbm').or(seaObs).rename('sea');
  // Fin (D3, D4 inchangés)
  var yd = ee.Image(0), yl = ee.Image(0), yw = ee.Image(0), yi = ee.Image(0);
  V8.FIN.forEach(function (k) { var c = C[k]; yd = yd.add(c.gt(0)); yl = yl.add(c.eq(3)); yw = yw.add(c.eq(1)); yi = yi.add(c.eq(2)); });
  var need = yd.multiply(V8.P.yearsFrac).ceil().max(2);
  var nw8 = ee.Image(0), ni8 = ee.Image(0), nl8 = ee.Image(0);
  V8.FIN.forEach(function (k) { nw8 = nw8.add(N[k].select('w')); ni8 = ni8.add(N[k].select('i')); nl8 = nl8.add(N[k].select('l')); });
  var n8 = nw8.add(ni8).add(nl8);
  var yearsOK = yd.gte(2);
  var landF = yl.gte(need).and(yearsOK).or(yearsOK.not().and(n8.gte(3)).and(nl8.gte(n8.multiply(0.75))));
  var seaF = yw.gte(need).and(yearsOK).or(yearsOK.not().and(n8.gte(3)).and(nw8.gte(n8.multiply(0.5))));
  var groundedIce = ni8.gte(n8.multiply(0.5)).and(nw8.eq(0)).and(n8.gte(2)).and(sea.not());          // E1
  var iceF = landF.not().and(seaF.not()).and(yi.gte(1).or(ni8.gte(n8.multiply(0.5))));
  return {C: C, N: N, aux: aux, sea: sea, landF: landF, seaF: seaF, iceF: iceF, groundedIce: groundedIce, yd: yd, pers: yearsOK,
          fltF: iceF.and(nw8.gte(n8.multiply(V8.P.fltMin)))};
};
// Îles d'une région (EPSG:3413, rectangle [x0, y0, x1, y1] en mètres ; noyau = rectangle intérieur).
// opts : {scale, ringIn, ringOut, minKm2, rockPass (défaut vrai)}.
V8.islands = function (rect, core, m0, opts) {
  opts = opts || {};
  var crs = 'EPSG:3413', SC = opts.scale || 30, RIN = opts.ringIn || V8.P.ringIn, ROUT = opts.ringOut || V8.P.ringOut;
  var MINK = opts.minKm2 || V8.P.minKm2, M = 3 * SC, rockPass = opts.rockPass !== false;
  var region = ee.Geometry.Rectangle(rect, crs, false);
  var coreG = ee.Geometry.Rectangle(core, crs, false);
  var L = V8.layers(region, m0);
  var sea = L.sea;
  var inner = ee.Geometry.Rectangle([rect[0] + M, rect[1] + M, rect[2] - M, rect[3] - M], crs, false);
  var vectorize = function (img, pass) {
    var v = img.selfMask().rename('f').reduceToVectors({geometry: region, crs: crs, scale: SC, geometryType: 'polygon', eightConnected: true,
                                                         maxPixels: 1e9, tileScale: 16});
    return v.map(function (f) {
      var g = f.geometry(ee.ErrorMargin(1), crs);
      var a = g.area(ee.ErrorMargin(1), crs);
      return f.set({area_km2: a.divide(1e6), pass: pass, touches: ee.Algorithms.If(g.containedIn(inner, ee.ErrorMargin(1), crs), 0, 1),
                    incore: ee.Algorithms.If(g.centroid(ee.ErrorMargin(1), crs).containedIn(coreG, ee.ErrorMargin(1), crs), 1, 0)});
    }).filter(ee.Filter.and(ee.Filter.gte('area_km2', MINK), ee.Filter.lte('area_km2', V8.P.maxKm2), ee.Filter.eq('touches', 0), ee.Filter.eq('incore', 1)));
  };
  // D6 avec E1 : terre + glace posée hors mer dynamique
  var footA = L.landF.or(L.groundedIce).or(L.iceF.and(sea.not()));
  var vec = vectorize(footA, 'A');
  if (rockPass) {
    // E2 : roche seule, limitée aux polygones qui touchent la mer dynamique (côtiers)
    var vB = vectorize(L.landF, 'B');
    var coast = sea.focal_max({radius: 2 * SC, units: 'meters'}).rename('coast');
    vB = coast.reduceRegions({collection: vB, reducer: ee.Reducer.max().setOutputs(['coast']), scale: SC, crs: crs, tileScale: 4})
      .filter(ee.Filter.gt('coast', 0));
    vec = vec.merge(vB);
  }
  // Anneau de la fin : eau libre, glace mobile ou ambiguë sur la mer dynamique, glace de glacier hors mer dynamique, terre
  var floatF = L.fltF.and(sea), ambF = L.iceF.and(sea).and(L.fltF.not()), glacF = L.iceF.and(sea.not());
  var ringImg = ee.Image.cat(L.seaF.rename('sea'), L.landF.rename('land'), floatF.rename('flt'), ambF.rename('amb'), glacF.rename('glac'),
                             L.seaF.or(L.landF).or(L.iceF).rename('det'), L.pers.rename('pers')).toFloat();
  vec = vec.map(function (f) {
    var g = f.geometry(ee.ErrorMargin(1), crs);
    var em = ee.ErrorMargin(10, 'projected');
    var ring = g.buffer(ROUT, em, crs).difference(g.buffer(RIN, em, crs), em, crs);
    var r = ringImg.reduceRegion({reducer: ee.Reducer.mean(), geometry: ring, scale: SC, crs: crs, maxPixels: 1e8, tileScale: 4});
    return f.set({ring: ring, r_sea: r.get('sea'), r_land: r.get('land'), r_flt: r.get('flt'), r_amb: r.get('amb'), r_glac: r.get('glac'), r_det: r.get('det')});
  });
  var isl = vec.filter(ee.Filter.gte('r_det', V8.P.ringDetMin)).map(function (f) {
    var det = ee.Number(f.get('r_det')).max(1e-6);
    return f.set({f_sea: ee.Number(f.get('r_sea')).add(ee.Number(f.get('r_flt'))).add(ee.Number(f.get('r_amb'))).divide(det),
                  f_open: ee.Number(f.get('r_sea')).divide(det), f_amb: ee.Number(f.get('r_amb')).divide(det),
                  f_land: ee.Number(f.get('r_land')).divide(det), f_glac: ee.Number(f.get('r_glac')).divide(det)});
  });
  // Île (A ou B) ou île attenante (B seulement, E2)
  var islF = ee.Filter.and(ee.Filter.lte('f_land', V8.P.ringLandMax), ee.Filter.lte('f_glac', V8.P.ringGlacMax), ee.Filter.gte('f_sea', V8.P.ringSeaMin));
  var attF = ee.Filter.and(ee.Filter.eq('pass', 'B'), ee.Filter.lte('f_land', V8.P.ringLandMax), ee.Filter.gt('f_glac', V8.P.ringGlacMax),
                           ee.Filter.lte('f_glac', V8.P.attGlacMax), ee.Filter.gte('f_sea', V8.P.attSeaMin));
  isl = isl.filter(ee.Filter.or(islF, attF)).map(function (f) {
    var ok = ee.Number(f.get('f_land')).lte(V8.P.ringLandMax).and(ee.Number(f.get('f_glac')).lte(V8.P.ringGlacMax))
      .and(ee.Number(f.get('f_sea')).gte(V8.P.ringSeaMin));
    return f.set('attached', ee.Algorithms.If(ok, 0, 1));
  });
  // États par époque (D5) avec E1 : glace posée = hors mer dynamique (ou dans la glace de 2000 aux époques de référence)
  var aux = L.aux;
  var epochImg = function (k) {
    var c = L.C[k], w = L.N[k].select('w'), n = L.N[k].reduce('sum').max(1);
    var early = (k === 'R84' || k === 'R91' || k === 'R96');
    var icey = c.eq(2).or(c.eq(4));
    var ground = sea.not().or(early ? aux.select('ice00') : ee.Image(0));
    var conn = c.eq(2).and(ground);
    var flt = icey.and(ground.not()).and(w.divide(n).gte(V8.P.fltMin));
    var unc = icey.and(ground.not()).and(w.divide(n).lt(V8.P.fltMin));
    var terr = c.eq(3).or(conn);
    return ee.Image.cat(terr.rename(k + '_t'), conn.rename(k + '_c'), c.eq(1).or(flt).rename(k + '_w'), unc.rename(k + '_u'), c.gt(0).rename(k + '_d'),
                        c.eq(3).rename(k + '_l')).toFloat();
  };
  var eps = V8.EPOCHS.filter(function (e) { return e[0].charAt(0) !== 'F'; }).map(function (e) { return e[0]; });
  var stack = ee.Image.cat(eps.map(epochImg)).addBands(aux.select('wbm').toFloat().rename('wbm')).addBands(sea.toFloat().rename('seadyn'))
    .addBands(L.pers.toFloat().rename('pers'));
  var ice00 = aux.select('ice00');
  isl = isl.map(function (f) {
    var g = f.geometry(ee.ErrorMargin(1), crs), ring = ee.Geometry(f.get('ring'));
    var inside = stack.reduceRegion({reducer: ee.Reducer.mean(), geometry: g, scale: SC, crs: crs, maxPixels: 1e8, tileScale: 4});
    var around = stack.reduceRegion({reducer: ee.Reducer.mean(), geometry: ring, scale: SC, crs: crs, maxPixels: 1e8, tileScale: 4});
    var r2 = function (x) { return ee.Number(x).format('%.2f'); };
    var states = eps.map(function (k) {
      return ee.String(k + ':').cat(ee.List([inside.get(k + '_d'), inside.get(k + '_t'), around.get(k + '_d'), around.get(k + '_t'),
                                             around.get(k + '_c'), around.get(k + '_u'), around.get(k + '_w'), inside.get(k + '_l')]).map(r2).join(','));
    });
    // D10 + E3 + E4 : ponts aux époques de référence. s = pont fort (roche ou glace posée jusqu'au bord de la fenêtre) ;
    // i = ce pont fort contient de la glace posée (au moins iceLinkPx pixels) ; w = pont faible (avec la glace persistante
    // sur l'eau) qui atteint le bord ET rejoint la glace de 2000.
    var em = ee.ErrorMargin(10, 'projected');
    var W = ee.Number(f.get('area_km2')).sqrt().multiply(500).max(1000);
    var win = g.buffer(W, em, crs).bounds(em, crs);
    var winIn = win.buffer(-2 * SC, em, crs);
    // 0.8.0-dev, tour 1 : la glace d'un pont est cherchée hors de l'emprise de l'île (élargie de 2 pixels) ; sinon la calotte
    // propre de l'île suffisait à valider le pont (E3) ou à le compter comme « avec glace » (E4).
    var gIn = g.buffer(2 * SC, em, crs);
    var outside = function (v) { return v.geometry(em).difference(gIn, em, crs); };
    var num = function (x) { return ee.Number(ee.Algorithms.If(x, x, 0)); };
    var comps = function (img) {
      return img.gt(0).selfMask().reduceToVectors({geometry: win, crs: crs, scale: SC, geometryType: 'polygon', eightConnected: true,
                                                   maxPixels: 1e8, tileScale: 4}).filterBounds(g);
    };
    var reaches = function (v) {
      return ee.Algorithms.If(v.size().gt(0), ee.Algorithms.If(v.geometry(em).containedIn(winIn, em, crs), 0, 1), 0);
    };
    var bridges = V8.REF.map(function (k) {
      var t = stack.select(k + '_t'), u = stack.select(k + '_u'), cI = stack.select(k + '_c');
      var vs = comps(t), vw = comps(t.add(u));
      var s = ee.Number(reaches(vs));
      var nIce = num(ee.Algorithms.If(vs.size().gt(0),
        cI.reduceRegion({reducer: ee.Reducer.sum(), geometry: outside(vs), scale: SC, crs: crs, maxPixels: 1e8, tileScale: 4}).get(k + '_c'), 0));
      var i = s.and(ee.Number(nIce).gte(V8.P.iceLinkPx));
      var glacW = num(ee.Algorithms.If(vw.size().gt(0),
        ice00.reduceRegion({reducer: ee.Reducer.max(), geometry: outside(vw), scale: SC, crs: crs, maxPixels: 1e8, tileScale: 4}).get('ice00'), 0));
      var w = ee.Number(reaches(vw)).and(glacW.gt(0));
      return ee.String(k + ':').cat(s.format('%d')).cat(',').cat(i.format('%d')).cat(',').cat(w.format('%d'));
    });
    return f.set({states: ee.List(states), bridges: ee.List(bridges).join(';'), f_wbm: inside.get('wbm'), f_seadyn: inside.get('seadyn'),
                  pers: inside.get('pers')});
  });
  return isl.map(function (f) {
    var c = ee.Geometry(f.geometry(ee.ErrorMargin(1), crs)).centroid(ee.ErrorMargin(1), crs).transform('EPSG:4326', 1);
    return ee.Feature(f.geometry(ee.ErrorMargin(1), crs).simplify(SC / 2, crs), {
      area_km2: f.get('area_km2'), pass: f.get('pass'), attached: f.get('attached'), f_sea: f.get('f_sea'), f_open: f.get('f_open'),
      f_amb: f.get('f_amb'), f_land: f.get('f_land'), f_glac: f.get('f_glac'), r_det: f.get('r_det'),
      states: ee.List(f.get('states')).join(';'), bridges: f.get('bridges'), f_wbm: f.get('f_wbm'), f_seadyn: f.get('f_seadyn'), pers: f.get('pers'),
      lon: c.coordinates().get(0), lat: c.coordinates().get(1)});
  });
};
V8.EPOCH_KEYS = V8.EPOCHS.filter(function (e) { return e[0].charAt(0) !== 'F'; }).map(function (e) { return e[0]; });
