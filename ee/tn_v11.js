// NewLand v0.11.0 (gelé le 28 novembre 2026) — étage 2 : vérification de chaque candidate de l'étage 1 (v0.10.0 gelé, inchangé).
// Voir docs/v011/SPEC_v0.11.md. Dépend de TN (tn_lib.js : prepTM, prepOLI, classSWIR3, DEM, WBM) et de V10 (tn_v10.js).
// Entrée : une entité ponctuelle (centre de l'objet de l'étage 1) avec area_km2. Sortie : mesures ; le statut v0.11 est
// calculé hors Earth Engine (pipeline/js/tn_status_v11.js) à partir de ces mesures.
var V11 = {};
V11.version = '0.11.0';
V11.P = {
  s2Y0: 2022, s2Y1: 2025, s2SceneCloud: 70, s2Prob: 50, s2Max: 60,          // H1 : Sentinel-2 L1C, nuages s2cloudless
  wNdwi: 0.15, wNir: 0.12, iNdsi: 0.5, iNir: 0.25, iG: 0.3,                 // classes par scène (eau, glace, roche)
  everFrac: 0.2, everMin: 2, minObs: 2, rockMaj: 0.5, slopeMax: 10, zGuard: 100, // H2 : eau au moins 2 fois et 20 % des vues
  moatRock: 0.3, moatWater: 0.5,                                             // H2b (dev2) : douve = rarement roche ou surtout eau
  snapM: 150, ringM: 30, halfMin: 1500, halfK: 4,                           // H3 : composante à moins de 150 m du point
  histMax: 10, histCloud: 80, tolT1: 90, tolT2: 350, sizeLo: 0.3, sizeHi: 3.0, readMin: 0.8, absMax: 0.1, joinMin: 0.3,
  dateY0: 2016, dateMax: 12,
  rS: 0.12, rNdsi: 0.4, bRock: 0.2                                          // H7 (dev3) : roche SWIR, barrière basse non rocheuse
};
V11.EM = function () { return ee.ErrorMargin(1, 'projected'); };   // marge d'erreur en mètres de la projection
V11.HIST = [['R84', 1984, 1990, 'TM'], ['R91', 1991, 1995, 'TM'], ['R96', 1996, 2002, 'TM'], ['L03', 2003, 2007, 'TM'],
            ['L08', 2008, 2012, 'TM'], ['L13', 2013, 2017, 'OLI'], ['L18', 2018, 2021, 'OLI']];

// Sentinel-2 : eau, glace, roche par scène (pixels nuageux masqués), triées par nébulosité de scène
V11.s2 = function (win, months, y0, y1, nMax) {
  var d0 = ee.Date.fromYMD(y0, 1, 1), d1 = ee.Date.fromYMD(ee.Number(y1).add(1), 1, 1), mf = ee.Filter.calendarRange(months[0], months[1], 'month');
  var s2 = ee.ImageCollection('COPERNICUS/S2_HARMONIZED').filterBounds(win).filterDate(d0, d1).filter(mf)
    .filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', V11.P.s2SceneCloud)).sort('CLOUDY_PIXEL_PERCENTAGE').limit(nMax);
  var cp = ee.ImageCollection('COPERNICUS/S2_CLOUD_PROBABILITY').filterBounds(win).filterDate(d0, d1).filter(mf);
  var j = ee.Join.saveFirst('cp').apply(s2, cp, ee.Filter.equals({leftField: 'system:index', rightField: 'system:index'}));
  return ee.ImageCollection(j).map(function (im) {
    im = ee.Image(im);
    var prob = ee.Image(im.get('cp')).select('probability');
    var G = im.select('B3').divide(10000), N = im.select('B8').divide(10000), S = im.select('B11').divide(10000);
    var ndwi = G.subtract(N).divide(G.add(N)), ndsi = G.subtract(S).divide(G.add(S));
    var w = ndwi.gt(V11.P.wNdwi).and(N.lt(V11.P.wNir));
    var i = w.not().and(ndsi.gt(V11.P.iNdsi)).and(N.gt(V11.P.iNir)).and(G.gt(V11.P.iG));
    var r = w.not().and(i.not());
    // H7 (dev3) : roche au sens strict = brillante en infrarouge à ondes courtes et pas neigeuse ; la glace mouillée, les mares
    // de fonte, la neige et l'eau turbide restent sombres à 1,6 µm (classe r ci-dessus les comptait souvent comme roche)
    var rs = w.not().and(S.gt(V11.P.rS)).and(ndsi.lt(V11.P.rNdsi));
    return ee.Image.cat(w, i, r, ee.Image(1), rs).rename(['w', 'i', 'r', 'o', 'rs']).toByte()
      .updateMask(prob.lt(V11.P.s2Prob).and(im.select('B3').gt(0)))
      .set('system:time_start', im.get('system:time_start'));
  });
};

// Landsat (Tier 1 et Tier 2) : classes TN.classSWIR3 par scène, triées par nébulosité de scène
V11.landsat = function (win, y0, y1, sensor, months, nMax) {
  var ids = sensor === 'TM'
    ? ['LANDSAT/LT05/C02/T1_TOA', 'LANDSAT/LT04/C02/T1_TOA', 'LANDSAT/LE07/C02/T1_TOA', 'LANDSAT/LT05/C02/T2_TOA', 'LANDSAT/LT04/C02/T2_TOA', 'LANDSAT/LE07/C02/T2_TOA']
    : ['LANDSAT/LC08/C02/T1_TOA', 'LANDSAT/LC09/C02/T1_TOA', 'LANDSAT/LC08/C02/T2_TOA', 'LANDSAT/LC09/C02/T2_TOA'];
  var c = ee.ImageCollection(ids[0]);
  ids.slice(1).forEach(function (s) { c = c.merge(ee.ImageCollection(s)); });
  c = c.filterBounds(win).filterDate(ee.Date.fromYMD(y0, 1, 1), ee.Date.fromYMD(y1 + 1, 1, 1))
    .filter(ee.Filter.calendarRange(months[0], months[1], 'month')).filter(ee.Filter.lt('CLOUD_COVER', V11.P.histCloud))
    .map(function (im) {                       // fin d'été d'abord (moins de banquise), puis faible nébulosité
      var doy = ee.Date(im.get('system:time_start')).getRelative('day', 'year');
      var dd = doy.subtract(months[0] > months[1] ? 50 : 240).abs();
      return im.set('k11', ee.Number(im.get('CLOUD_COVER')).divide(100).add(dd.divide(60)));
    }).sort('k11').limit(nMax);
  var prep = sensor === 'TM' ? TN.prepTM : TN.prepOLI;
  return c.map(function (im) {
    var p = prep(im);
    return TN.classSWIR3(p).set('t2', ee.String(p.get('COLLECTION_CATEGORY')).compareTo('T2').eq(0), 'system:time_start', p.get('system:time_start'));
  });
};

// Mesures d'une candidate. f : entité ponctuelle avec area_km2 ; crs et months de V10 (G5).
V11.verify = function (f, crs, months) {
  f = ee.Feature(f);
  var P = V11.P, pt = f.geometry(), A0 = ee.Number(f.get('area_km2'));
  var half = A0.sqrt().multiply(1000 * P.halfK).max(P.halfMin);
  var win = pt.buffer(half, 1).bounds(V11.EM(), crs);
  var sc = ee.Number(ee.Algorithms.If(A0.lte(2), 10, 20));
  // H1-H2 : terre persistante 2022-2025 à 10 m (20 m au-delà de 2 km²)
  var col = V11.s2(win, months, P.s2Y0, P.s2Y1, P.s2Max);
  var n = ee.Image(ee.Algorithms.If(col.size().gt(0), col.sum(), ee.Image.constant([0, 0, 0, 0, 0]).rename(['w', 'i', 'r', 'o', 'rs'])));
  var nW = n.select('w').unmask(0), nR = n.select('r').unmask(0), nO = n.select('o').unmask(0), nRs = n.select('rs').unmask(0);
  // garde contre les ombres seulement au-dessus de 100 m : sous cette altitude, le MNT (2011-2015) garde souvent la glace
  // disparue depuis et sa pente (chenal de la pointe Biscoe, développement du 25 novembre)
  var waterOK = TN.DEM.unmask(0).lt(P.zGuard).or(ee.Terrain.slope(TN.DEM).lte(P.slopeMax)).or(TN.WBM.gt(0).unmask(0));
  // H2c (dev3) : dans l'empreinte glaciaire de 2000 (RGI 7, GIMP), le MNT 2011-2015 peut encore porter la glace disparue
  // depuis (au-dessus de 100 m) ; un pixel vu en eau dans au moins la moitié des vues y est de l'eau (TN-0119, 28 novembre)
  waterOK = waterOK.or(TN.ice2000().and(nW.gte(nO.multiply(P.moatWater))));
  // H2b (dev2) : un pixel de douve est vu en eau au moins deux fois et n'est pas surtout de la roche (glace de mer et mélange
  // de glace comptent, cou de flèche découvert à marée basse non) ; ou il est en eau dans au moins la moitié des vues
  var ever = nW.gte(P.everMin).and(nR.lt(nO.multiply(P.moatRock)).or(nW.gte(nO.multiply(P.moatWater)))).and(waterOK);
  var obs = nO.gte(P.minObs);
  var land = obs.and(ever.not());
  var rock = obs.and(nR.gte(nO.multiply(P.rockMaj)));
  // H7 (dev3), niveau B : barrière = eau au moins parfois, ou surface basse (sous 100 m ou masque d'eau du MNT) presque
  // jamais rocheuse au sens strict (banquise, mélange, langue flottante, eau turbide). Sert seulement à repêcher, pour la
  // vérification humaine, une île que le niveau strict rattache à la côte par de la glace ; jamais à la garder « nouvelle ».
  var lowNR = obs.and(nRs.lt(nO.multiply(P.bRock))).and(TN.DEM.unmask(0).lt(P.zGuard).or(TN.WBM.gt(0).unmask(0)));
  var barrier = obs.and(ever.or(lowNR));
  var landB = obs.and(barrier.not());
  var vec = land.selfMask().toByte().reduceToVectors({geometry: win, crs: crs, scale: sc, geometryType: 'polygon', eightConnected: true,
                                                     maxPixels: 1e9, tileScale: 4});
  // H3b (dev2) : rattachement à la composante la plus proche d'au moins 0,2 fois l'aire de l'étage 1, dans un rayon
  // max(150 m, 500 m x racine de l'aire) ; à défaut, toute composante à moins de 150 m
  var near = V11.snap(vec, pt, A0, crs);
  var base = {s2_n: col.size(), v11: V11.version};
  var found = near.size().gt(0);
  var lvB = {landB: landB, barrier: barrier, A0: A0};
  var out = ee.Dictionary(ee.Algorithms.If(found, V11.measure(ee.Feature(near.first()), pt, win, sc, crs, months, ever, obs, rock, lvB),
                                           {comp: 0}));
  return f.set(out.combine(ee.Dictionary(base)));
};

// H3b-H3c : composante la plus proche d'au moins 0,2 fois l'aire de l'étage 1 dans un rayon max(150 m ; 500 m x racine de
// l'aire), à défaut toute composante à moins de 150 m. H3c (dev3) : distance mesurée dans la projection de travail ; la
// distance géodésique d'Earth Engine renvoie 0 pour un polygone à trous dont un trou contient le point (île au milieu
// d'une baie bordée par une seule composante de côte), et la côte était choisie à la place de l'île (TN-0120, 28 novembre).
// Égalité de distance : l'aire la plus proche de celle de l'étage 1.
V11.snap = function (vec, pt, A0, crs) {
  var P = V11.P, em = V11.EM();
  var r0 = A0.sqrt().multiply(500).max(P.snapM);
  var comps = vec.filterBounds(pt.buffer(r0, 1)).map(function (v) {
    var a = v.geometry().area(1).divide(1e6), d = v.geometry(em, crs).distance(pt, em, crs);
    return v.set('d', d, 'a', a, 'k', d.add(a.divide(A0).log().abs().multiply(0.001)));
  });
  var bigC = comps.filter(ee.Filter.gte('a', A0.multiply(0.2)));
  return ee.FeatureCollection(ee.Algorithms.If(bigC.size().gt(0), bigC, comps.filter(ee.Filter.lte('d', P.snapM)))).sort('k');
};

// H7 (dev3) : niveau B, calculé seulement quand le niveau strict ne voit pas d'île isolée
V11.levelB = function (pt, win, sc, crs, obs, lvB) {
  var P = V11.P, em = V11.EM();
  var vec = lvB.landB.selfMask().toByte().reduceToVectors({geometry: win, crs: crs, scale: sc, geometryType: 'polygon',
                                                           eightConnected: true, maxPixels: 1e9, tileScale: 4});
  var near = V11.snap(vec, pt, lvB.A0, crs);
  var meas = function (c) {
    var g = ee.Feature(c).geometry(em, crs);
    var touches = ee.Number(ee.Algorithms.If(g.containedIn(win.buffer(sc.multiply(-2), em, crs), em, crs), 0, 1));
    var ring = g.buffer(P.ringM, em, crs).difference(g, em, crs);
    var rr = ee.Image.cat(lvB.barrier.rename('b'), obs.rename('o')).reduceRegion({reducer: ee.Reducer.mean(), geometry: ring, scale: 10,
                                                                                 crs: crs, maxPixels: 1e9, tileScale: 4});
    return ee.Dictionary({compB: 1, areaB_km2: g.area(1).divide(1e6), touchesB: touches, ringB: rr.get('b'), ringB_obs: rr.get('o'),
                          latB: g.centroid(1).coordinates().get(1), lonB: g.centroid(1).coordinates().get(0)});
  };
  return ee.Dictionary(ee.Algorithms.If(near.size().gt(0), meas(near.first()), {compB: 0}));
};

V11.measure = function (comp, pt, win, sc, crs, months, ever, obs, rock, lvB) {
  var P = V11.P;
  var em = V11.EM();
  var g = comp.geometry(em, crs);
  var A = g.area(1).divide(1e6);
  var touches = ee.Number(ee.Algorithms.If(g.containedIn(win.buffer(sc.multiply(-2), em, crs), em, crs), 0, 1));
  var rockF = rock.rename('x').reduceRegion({reducer: ee.Reducer.mean(), geometry: g, scale: sc, crs: crs, maxPixels: 1e9, tileScale: 4}).get('x');
  var ring = g.buffer(P.ringM, em, crs).difference(g, em, crs);
  var rr = ee.Image.cat(ever.rename('e'), obs.rename('o')).reduceRegion({reducer: ee.Reducer.mean(), geometry: ring, scale: 10, crs: crs,
                                                                        maxPixels: 1e9, tileScale: 4});
  var basic = ee.Dictionary({comp: 1, area11_km2: A, touches: touches, rock_f: rockF, ring_ever: rr.get('e'), ring_obs: rr.get('o'),
                             lat11: g.centroid(1).coordinates().get(1), lon11: g.centroid(1).coordinates().get(0)});
  // L'histoire n'est lue que pour un objet isolé à 10 m (sinon il est écarté et la lecture coûterait pour rien)
  var re = ee.Number(ee.Algorithms.If(rr.get('e'), rr.get('e'), 0));
  var isolated = touches.eq(0).and(re.gte(0.5));
  var needB = touches.eq(1).or(re.lt(0.8));                 // le statut strict sera « rattachée » : niveau B
  var d1 = ee.Dictionary(ee.Algorithms.If(isolated, basic.combine(V11.history(g, A, win, crs, months, ring, em)), basic));
  return ee.Dictionary(ee.Algorithms.If(needB, d1.combine(V11.levelB(pt, win, sc, crs, obs, lvB)), d1));
};

V11.history = function (g, A, win, crs, months, ring, em) {
  var P = V11.P;
  // Historique par époque (H4-H5)
  var scH = ee.Number(ee.Algorithms.If(A.lte(0.9), 30, ee.Algorithms.If(A.lte(3.6), 60, ee.Algorithms.If(A.lte(14), 120,
            ee.Algorithms.If(A.lte(58), 240, 480)))));      // 30 m jusqu'à 0,9 km² : chenaux de 50 à 100 m lisibles
  var nPx = A.multiply(1e6).divide(scH.pow(2));
  var lo = nPx.multiply(P.sizeLo).max(2).floor(), hi = nPx.multiply(P.sizeHi).min(1023).ceil();
  var mxS = ee.Number(2).pow(hi.add(1).log().divide(Math.log(2)).ceil()).max(64).min(1024).int();   // voisinage minimal
  var hist = V11.HIST.map(function (e) {
    var sc_ = V11.landsat(win, e[1], e[2], e[3], months, P.histMax).map(function (im) {
      im = ee.Image(im);
      var t2 = ee.Number(im.get('t2'));
      var S = g.buffer(ee.Number(ee.Algorithms.If(t2, P.tolT2, P.tolT1)), em, crs);
      var nw = im.select('i').or(im.select('l')).unmask(0);
      var valid = im.select('w').mask();
      var nwR = ee.Image(ee.Algorithms.If(scH.gt(30),
        nw.updateMask(valid).reduceResolution({reducer: ee.Reducer.mean(), maxPixels: 1024}).reproject({crs: crs, scale: scH}).gte(0.5),
        nw.updateMask(valid).reproject({crs: crs, scale: 30})));
      // découpe : un grand ensemble (côte, glacier) garde bien plus de mxS pixels dans S élargi ; coût borné
      var clipR = ee.Number(mxS).sqrt().multiply(scH).multiply(2).max(1500);
      var cnt = nwR.clip(S.buffer(clipR, em, crs)).selfMask().connectedPixelCount(mxS, true);
      var small = cnt.gte(lo).and(cnt.lte(hi)).unmask(0);
      var big = cnt.gte(mxS).unmask(0);
      var r = ee.Image.cat(small.rename('s'), big.rename('b'), nwR.unmask(0).rename('n'))
        .reduceRegion({reducer: ee.Reducer.max().combine(ee.Reducer.mean(), null, true), geometry: S, scale: scH, crs: crs, maxPixels: 1e8, tileScale: 4});
      var v = valid.rename('v').reduceRegion({reducer: ee.Reducer.mean(), geometry: S, scale: 30, crs: crs, maxPixels: 1e8, tileScale: 4}).get('v');
      var vN = ee.Number(ee.Algorithms.If(v, v, 0));
      var st = ee.String(ee.Algorithms.If(vN.lt(P.readMin), 'nd',
        ee.Algorithms.If(ee.Number(r.get('s_max')).gt(0), 'iso',
        ee.Algorithms.If(ee.Number(r.get('n_mean')).lt(P.absMax), 'abs',
        ee.Algorithms.If(ee.Number(r.get('b_mean')).gte(P.joinMin), 'join', 'mix')))));
      return ee.Feature(null, {st: st, t: im.get('system:time_start'), t2: t2});
    });
    var fc = ee.FeatureCollection(sc_);
    var cnt = function (s) { return fc.filter(ee.Filter.eq('st', s)).size(); };
    return ee.String(e[0] + ':').cat(ee.List([cnt('iso'), cnt('join'), cnt('abs'), cnt('mix'), cnt('nd')]).join(','));
  });
  // Datation annuelle Sentinel-2 (H6) : l'objet est isolé une année si une scène claire montre l'anneau en eau
  var years = ee.List.sequence(P.dateY0, P.s2Y1);
  var annual = years.map(function (y) {
    y = ee.Number(y).int();
    var c = V11.s2(ring.bounds(em, crs), months, y, y, P.dateMax);
    var st = c.map(function (im) {
      var r2 = ee.Image(im).select(['w', 'o']).unmask(0).reduceRegion({reducer: ee.Reducer.mean(), geometry: ring, scale: 10, crs: crs,
                                                                     maxPixels: 1e8, tileScale: 4});
      var ok = ee.Number(r2.get('o')).gte(0.8);
      var iso = ok.and(ee.Number(r2.get('w')).gte(ee.Number(r2.get('o')).multiply(0.8)));
      return ee.Feature(null, {ok: ok, iso: iso});
    });
    var fc = ee.FeatureCollection(st);
    return ee.String(y.format('%d')).cat(':').cat(fc.filter(ee.Filter.eq('iso', 1)).size().format('%d')).cat(',')
      .cat(fc.filter(ee.Filter.eq('ok', 1)).size().format('%d'));
  });
  return ee.Dictionary({hist: ee.List(hist).join(';'), annual: annual.join(';'), scale_hist: scH});
};
