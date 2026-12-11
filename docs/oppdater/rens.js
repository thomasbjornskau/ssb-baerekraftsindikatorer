/* Renser fanen Vurdering i arbeidsboka til indikatorlisten i data/.
   Samme logikk som scripts/lag_indikatordata.py. Brukes av oppdater/index.html. */
(function (root) {
  const TYPEMAP = {
    'Global (FN)': 'global', 'Tematisk (UNESCO)': 'tematisk',
    'Global, nasjonal variant (gjenbruk)': 'variant', 'Nasjonal indikator': 'nasjonal',
    'Nasjonalt forslag – ikke laget': 'forslag', 'Henvisning til annen indikator': 'henvisning'
  };
  const FELT = ['id','mal','delmal','type','navn','navn_en','status','publisert','publisert_dato','metadata','annex2026','fn_samsvar','kvalitetsklasse','produsent','ssb_seksjon','custodian','unsd_kode','lenke'];
  const ci = L => { let n = 0; for (const c of L) n = n * 26 + (c.charCodeAt(0) - 64); return n - 1; };
  const s = v => (v === null || v === undefined || v === '') ? null : String(v).replace(/\r\n/g, '\n').trim();
  function dato(v) { const m = /(\d{2})\.(\d{2})\.(\d{4})/.exec(String(v == null ? '' : v)); return m ? `${m[3]}-${m[2]}-${m[1]}` : null; }
  function publink(v) {
    for (const u of String(v == null ? '' : v).match(/https?:\/\/\S+/g) || []) {
      if (u.includes('ssb.no') && !u.includes('sharepoint')) return u.replace(/[).,]+$/, '');
    }
    return null;
  }
  function aa(r, k) {
    for (const l of String(r[ci('AA')] == null ? '' : r[ci('AA')]).split('\n')) {
      if (l.startsWith(k + ':')) return l.slice(l.indexOf(':') + 1).trim();
    }
    return null;
  }
  // rader: array av arrays (rad 1 = indeks 0), som XLSX.utils.sheet_to_json(ws, {header:1, defval:null})
  function rens(rader, datoTekst) {
    const rows = rader.slice(2).filter(r => r && r[0] != null && (r[1] != null || r[5] != null));
    const inds = [], forslag = {}, feil = [];
    for (let g = 1; g <= 17; g++) forslag[String(g)] = 0;
    let henv = 0;
    rows.forEach((r, n) => {
      const t = TYPEMAP[r[ci('G')]];
      if (!t) { feil.push(`Rad ${n + 3}: ukjent type «${r[ci('G')]}»`); return; }
      const goal = parseInt(r[ci('B')], 10);
      if (t === 'forslag') { forslag[String(goal)]++; return; }
      if (t === 'henvisning') { henv++; return; }
      const pubraw = s(r[ci('P')]), meta = s(r[ci('Q')]);
      let pub, metadata;
      if (t === 'global' || t === 'tematisk') {
        const p = aa(r, 'Publisert ssb.no');
        pub = p === 'Ja' ? 'ja' : (p && p.startsWith('Delvis')) ? 'delvis' : p === 'Nei' ? 'nei' : null;
        metadata = null;
      } else if (t === 'variant') {
        pub = 'ja'; metadata = { Ja: 'ja', Nei: 'nei' }[meta] || null;
      } else {
        pub = pubraw && pubraw.startsWith('Ja') ? 'ja' : (pubraw ? 'nei' : null);
        if (pub === null && s(r[ci('O')]) && String(r[ci('O')]).startsWith('Ja')) pub = 'klargjort';
        metadata = { Ja: 'ja', Nei: 'nei' }[meta] || null;
      }
      let st;
      if (pub === 'ja' || pub === 'delvis') st = metadata === 'ja' ? 'pub_meta' : metadata === 'nei' ? 'pub_nometa' : 'pub_ukjent';
      else if (pub === 'nei' || pub === 'klargjort') st = 'ikke_pub';
      else st = 'ukjent';
      const q = r[ci('AQ')];
      const nameNo = (t === 'global' || t === 'tematisk') ? s(r[ci('Y')]) : s(r[ci('F')]);
      const sek = s(r[ci('V')]);
      inds.push({
        id: s(r[ci('D')]) || '', mal: goal, delmal: s(r[ci('C')]), type: t,
        navn: nameNo || s(r[ci('F')]), navn_en: (t === 'global' || t === 'tematisk') ? s(r[ci('F')]) : null,
        status: st, publisert: pub, publisert_dato: dato(pubraw), metadata: metadata,
        annex2026: { 'Ja': 'ja', 'Nei': 'nei', 'Ja (via 15.a.1)': 'ja' }[s(r[ci('H')])] || null,
        fn_samsvar: s(r[ci('T')]), kvalitetsklasse: typeof q === 'number' ? Math.trunc(q) : null,
        produsent: s(r[ci('U')]), ssb_seksjon: sek === 'N/A' ? null : sek,
        custodian: s(r[ci('X')]), unsd_kode: s(r[ci('J')]), lenke: t !== 'global' ? publink(r[ci('R')]) : null
      });
    });
    const metaObj = { kilde: `Bærekraftsindikatorer – all informasjon (arbeidsbok, ${datoTekst}), fanen Vurdering`, dato: datoTekst, forslag_per_mal: forslag, henvisninger: henv };
    return { data: { meta: metaObj, indikatorer: inds }, feil };
  }

  // Tilleggsark: regjeringens vurdering (Meld. St. 35), strategiske prioriteringer og KS' anbefalte indikatorer.
  // ark: { status, prio, ks } med rader som i rens(). Manglende ark gir tomme lister.
  const liste = v => String(v == null ? '' : v).split(',').map(x => x.trim()).filter(Boolean);
  function tillegg(ark) {
    const delmal = [], prioriteringer = [], ks = [];
    (ark.status || []).slice(4).forEach(r => {
      if (!r || !s(r[2])) return;
      delmal.push({ mal: parseInt(r[0], 10), delmal: s(r[2]), tekst: s(r[3]), maloppnaelse: s(r[5]), utvikling: s(r[6]),
        vurdering: s(r[7]), side: r[8] == null ? null : String(r[8]) });
    });
    (ark.prio || []).slice(4).forEach(r => {
      if (!r || !s(r[0])) return;
      prioriteringer.push({ kilde: s(r[0]), niva: s(r[1]), tema: s(r[2]), delomrade: s(r[3]), tekst: s(r[4]),
        omfang: s(r[5]), mal: liste(r[6]).map(x => parseInt(x, 10)).filter(x => x >= 1 && x <= 17),
        delmal: liste(r[7]), side: r[8] == null ? null : String(r[8]), sprak: s(r[9]) });
    });
    (ark.ks || []).slice(4).forEach(r => {
      if (!r || !s(r[0]) || s(r[0]) === 'Kilde:') return;
      ks.push({ navn: s(r[0]), sett: s(r[1]), delmal: liste(r[11] || r[3]), fn_indikatorer: liste(r[12]),
        tbl: s(r[4]), tidsintervall: s(r[7]), niva: s(r[8]), kvalitet: s(r[9]), kilde: s(r[10]), merknad: s(r[13]) });
    });
    return { delmal, prioriteringer, ks };
  }
  function tilCsv(inds) {
    const q = v => { if (v === null || v === undefined) return ''; const t = String(v); return /[",\r\n]/.test(t) ? '"' + t.replace(/"/g, '""') + '"' : t; };
    return [FELT.join(',')].concat(inds.map(i => FELT.map(f => q(i[f])).join(','))).join('\r\n') + '\r\n';
  }
  const api = { rens, tillegg, tilCsv, FELT };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.Rens = api;
})(typeof window !== 'undefined' ? window : this);
