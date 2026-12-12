// NewLand v0.11.0 (gelé le 28 novembre 2026) — statut des candidates après l'étage 2 (mesures de V11.verify, pipeline/ee/tn_v11.js).
// Voir docs/v011/SPEC_v0.11.md (statut v0.11).
window.TNS11 = (function () {
  const EP = [['R84', 1984, 1990], ['R91', 1991, 1995], ['R96', 1996, 2002], ['L03', 2003, 2007], ['L08', 2008, 2012],
    ['L13', 2013, 2017], ['L18', 2018, 2021]];
  const P = {ringEver: 0.8, ringObs: 0.8, rockMin: 0.05, minKm2: 0.05, nRef: 3};
  // « R84:iso,join,abs,mix,nd;... » -> états d'époque (H5)
  function epochs(hist) {
    return String(hist || '').split(';').filter(x => x.indexOf(':') > 0).map(p => {
      const [k, v] = p.split(':');
      const [i, j, a, m] = v.split(',').map(Number);
      let s;
      if (i > 0) s = 'iso';
      else if (j + a + m === 0) s = 'nd';
      else if (j >= a && j >= m) s = 'join';
      else if (a >= m) s = 'abs';
      else s = 'mix';
      return [k, s, i + j + a + m];
    });
  }
  // « 2016:iso,ok;... » -> première année d'isolement continu (années lisibles), ou null
  function annualSep(annual) {
    const ys = String(annual || '').split(';').filter(x => x.indexOf(':') > 0).map(p => {
      const [y, v] = p.split(':'); const [i, o] = v.split(',').map(Number); return [Number(y), i, o];
    }).filter(x => x[2] > 0);
    if (!ys.length) return null;
    let y0 = null;
    for (let k = ys.length - 1; k >= 0; k--) { if (ys[k][1] > 0) y0 = ys[k][0]; else break; }
    return y0 === null ? null : {year: y0, first: ys[0][0], all: y0 === ys[0][0]};
  }
  // « 2016:iso,ok;... » -> [[année, nIso, nOk], ...]
  function years(annual) {
    return String(annual || '').split(';').filter(x => x.indexOf(':') > 0).map(p => {
      const [y, v] = p.split(':'); const [i, o] = v.split(',').map(Number); return [Number(y), i, o];
    });
  }
  // H6b (dev3) : Sentinel-2 voit l'objet isolé la plupart du temps pendant une époque où Landsat (30 m), lisible, ne le
  // voit jamais isolé : le chenal est plus étroit que ce que Landsat résout, ses « liaisons » ne prouvent rien.
  function conflict(r) {
    const H = String(r.hist || '').split(';').filter(x => x.indexOf(':') > 0).map(p => p.split(':')[1].split(',').map(Number));
    const Y = years(r.annual);
    for (let i = 0; i < EP.length && i < H.length; i++) {
      if (EP[i][2] < 2016) continue;
      let sI = 0, sO = 0;
      Y.forEach(y => { if (y[0] >= Math.max(EP[i][1], 2016) && y[0] <= EP[i][2]) { sI += y[1]; sO += y[2]; } });
      const [li, lj, la, lm] = H[i];
      if (sO >= 2 && sI >= 0.5 * sO && li === 0 && lj + la + lm >= 2) return true;
    }
    return false;
  }
  // H7 (dev3) : niveau B isolé (île séparée de la côte par de la glace basse ou de l'eau turbide, jamais vue en eau)
  function levelB(r) {
    return Number(r.compB) === 1 && Number(r.touchesB) === 0 && Number(r.ringB) >= P.ringEver && Number(r.ringB_obs) >= P.ringObs &&
      Number(r.areaB_km2) >= P.minKm2;
  }
  function attached(r, out) {
    if (levelB(r)) { out.cls = 'a_verifier'; out.motif = 'isolee_niveau_B'; return out; }
    out.motif = 'rattachee'; return out;
  }
  function status(r) {
    const out = {cls: 'ecartee', motif: '', genese: '', sep: '', etats: ''};
    if (!r || !Number(r.comp)) { out.motif = 'pas_de_terre'; return out; }
    if (Number(r.touches)) return attached(r, out);
    if (Number(r.ring_obs) < P.ringObs) { out.cls = 'a_verifier'; out.motif = 'anneau_illisible'; return out; }
    if (Number(r.ring_ever) < P.ringEver) return attached(r, out);
    if (Number(r.area11_km2) < P.minKm2) { out.cls = 'hors_produit'; out.motif = 'moins_de_0.05_km2'; return out; }
    const E = epochs(r.hist), st = E.map(e => e[1]);
    // Sentinel-2 (10 m) l'emporte sur Landsat pour les années 2016-2021 : une année isolée rend l'époque isolée
    const isoY = new Set(String(r.annual || '').split(';').filter(x => x.indexOf(':') > 0).map(p => p.split(':'))
      .filter(p => Number(p[1].split(',')[0]) > 0).map(p => Number(p[0])));
    for (let i = 0; i < st.length; i++) {
      for (let y = Math.max(EP[i][1], 2016); y <= EP[i][2]; y++) if (isoY.has(y)) { st[i] = 'iso'; break; }
    }
    out.etats = st.join(',');
    let ref = null;
    for (let i = 0; i < P.nRef; i++) if (st[i] && st[i] !== 'nd') { ref = i; break; }
    if (ref === null) { out.cls = 'a_verifier'; out.motif = 'reference_illisible'; return out; }
    if (st[ref] === 'iso') {                         // île à la référence : préexistante, sauf réapparition possible
      let k = ref + 1; while (k < st.length && st[k] !== 'join') k++;
      let k2 = k + 1; while (k2 < st.length && st[k2] !== 'iso') k2++;
      if (k < st.length && k2 < st.length) { out.cls = 'a_verifier'; out.motif = 'reapparition_possible'; out.etats = st.join(','); return out; }
      out.motif = 'preexistante'; return out;
    }
    if (st[ref] === 'mix') { out.cls = 'a_verifier'; out.motif = 'reference_melange'; return out; }
    // référence faible : moins de trois scènes lisibles et isolement dès l'époque lisible suivante (banquise possible)
    if (E[ref][2] < 3) {
      let k = ref + 1; while (k < st.length && st[k] === 'nd') k++;
      if (k < st.length && k <= 2 && st[k] === 'iso') { out.cls = 'a_verifier'; out.motif = 'reference_faible'; return out; }
    }
    let first = -1;
    for (let i = ref + 1; i < st.length; i++) if (st[i] === 'iso') { first = i; break; }
    if (first >= 0) {                                  // après la première isolation, les liaisons ne doivent pas dominer
      let nJ = 0, nI = 0;
      for (let i = first + 1; i < st.length; i++) { if (st[i] === 'join' || st[i] === 'abs') nJ++; else if (st[i] === 'iso') nI++; }
      if (nJ > nI) { out.cls = 'a_verifier'; out.motif = 'incoherente'; return out; }
    }
    if (Number(r.rock_f) < P.rockMin) { out.cls = 'a_verifier'; out.motif = 'sans_roche'; return out; }
    if (conflict(r)) { out.cls = 'a_verifier'; out.motif = 'chenal_sous_landsat'; return out; }
    out.cls = 'nouvelle';
    out.genese = st[ref] === 'abs' ? 'nee' : 'revelee';
    const lim = first >= 0 ? first : st.length;
    let last = ref;
    for (let i = ref; i < lim; i++) if (st[i] === 'join' || st[i] === 'abs' || st[i] === 'mix') last = i;
    let y0 = EP[last][1], y1 = first >= 0 ? EP[first][2] : 2025;
    const a = annualSep(r.annual);
    if (y1 >= 2016 && a) {
      if (a.all) y1 = Math.min(y1, a.year);            // isolée dès la première année Sentinel-2 lisible : borne
      else { y0 = Math.max(y0, a.year - 1); y1 = a.year; }
    }
    out.sep = y0 + '-' + y1;
    return out;
  }
  return {EP, P, epochs, annualSep, years, conflict, levelB, status};
})();
