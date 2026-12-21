/* Renser fanen Vurdering i arbeidsboka til indikatorlisten i data/.
   Samme logikk som scripts/lag_indikatordata.py. Brukes av oppdater/index.html. */
(function (root) {
  const TYPEMAP = {
    'Global (FN)': 'global', 'Tematisk (UNESCO)': 'tematisk',
    'Global, nasjonal variant (gjenbruk)': 'variant', 'Nasjonal indikator': 'nasjonal',
    'Nasjonalt forslag – ikke laget': 'forslag', 'Henvisning til annen indikator': 'henvisning'
  };
  const FELT = ['id','mal','delmal','type','navn','navn_en','status','publisert','publisert_dato','metadata','annex2026','fn_samsvar','kvalitetsklasse','produsent','ssb_seksjon','custodian','unsd_kode','lenke','nokkel','unik','forhold','pub_ssb','pub_global','pub_nasjonal','meta_global','meta_nasjonal','tbl','strategisk','utv_primar','utv_sekundar','evaluering','ford_tid','ford_geo','ford_gruppe','initiativ'];
  const TBL = [['tbl_m', 'Menneske'], ['tbl_mi', 'Miljø'], ['tbl_o', 'Økonomi']];
  const s = v => (v === null || v === undefined || v === '') ? null : String(v).replace(/\r\n/g, '\n').trim();
  const norm = h => String(h == null ? '' : h).replace(/\r\n/g, '\n').replace(/\n\([\s\S]*\)$/, '').trim();
  function dato(v) { const m = /(\d{2})\.(\d{2})\.(\d{4})/.exec(String(v == null ? '' : v)); return m ? `${m[3]}-${m[2]}-${m[1]}` : null; }
  function publink(v) {
    for (const u of String(v == null ? '' : v).match(/https?:\/\/\S+/g) || []) {
      if (u.includes('ssb.no') && !u.includes('sharepoint')) return u.replace(/[).,]+$/, '');
    }
    return null;
  }
  const janei = v => ({ Ja: 'ja', Nei: 'nei' })[s(v)] || null;
  function metaflagg(v, side) { const m = new RegExp(side + ':\\s*([01])').exec(String(v == null ? '' : v)); return m ? (m[1] === '1' ? 'ja' : 'nei') : null; }
  // Versjon og dato fra fanen Veiledning: «… versjon 3.4 (18.12.2026) …»
  function versjon(rader) {
    for (const r of (rader || []).slice(0, 3)) {
      const m = /versjon\s+([\d.]+)\s*\((\d{2}\.\d{2}\.\d{4})\)/.exec(String(r && r[0] != null ? r[0] : ''));
      if (m) return [m[1], m[2]];
    }
    return [null, null];
  }
  const KOL = { id: 'Indikatornr.', mal: 'SDG-mål', delmal: 'Delmål', type: 'Indikatortype',
    forhold: 'Forhold til global indikator', nokkel: 'Tellenøkkel', unik: 'Telles som unik',
    annex: 'I Statistical Annex 2026', unsd: 'UNSD-kode', lenker: 'Lenker', pub_ssb: 'Publiseringsstatus ssb.no',
    pub_global: 'Publisert som global', pub_nasjonal: 'Publisert som nasjonal',
    navn_sdg: 'Indikatornavn norsk (ssb.no/sdg)', meta_intern: 'Metadata (intern oversikt)',
    samsvar: 'Samsvar med gjeldende FN-liste', produsent: 'Nasjonal produsent', seksjon: 'SSB-seksjon',
    custodian: 'Custodian agency', navn_sp: 'Indikatornavn norsk (SharePoint)', kvalitet: 'Kvalitetsklasse',
    tbl_m: 'TBL: Menneske', tbl_mi: 'TBL: Miljø', tbl_o: 'TBL: Økonomi', strategisk: 'Strategisk prioritering',
    utv_primar: 'Utviklingsområde (primær)', utv_sekundar: 'Utviklingsområde (sekundær)', evaluering: 'Evaluering',
    ford_tid: 'Fordeling: tidsintervall', ford_geo: 'Fordeling: laveste geografiske nivå',
    ford_gruppe: 'Fordeling: sosioøkonomisk gruppe', initiativ: 'Politiske initiativ (via delmål)' };
  // rader: array av arrays, som XLSX.utils.sheet_to_json(ws, {header:1, defval:null}).
  // Kolonnene finnes etter navn i overskriftsraden (kolonne A = «Løpenr.»), så de kan flyttes.
  function rens(rader, datoTekst, versjonTekst) {
    const hi = rader.findIndex(r => r && String(r[0] == null ? '' : r[0]).startsWith('Løpenr'));
    if (hi < 0) return { data: { meta: {}, indikatorer: [] }, feil: ['Fant ikke overskriftsraden (kolonne A = «Løpenr.»).'] };
    const H = rader[hi].map(norm), C = {};
    for (const [k, navn] of Object.entries(KOL)) { const j = H.findIndex(h => h === navn || h.startsWith(navn)); C[k] = j < 0 ? null : j; }
    C.navn = H.indexOf('Indikatornavn'); C.publisert = H.indexOf('Publisert'); C.metadata = H.indexOf('Metadata');
    const g = (r, k) => (C[k] == null || C[k] < 0 || C[k] >= r.length) ? null : r[C[k]];
    const inds = [], forslag = {}, feil = [];
    for (let m = 1; m <= 17; m++) forslag[String(m)] = 0;
    let forslagRader = 0, henv = 0; const fklasse = { '1': 0, '2': 0, '3': 0, ingen: 0 };
    rader.slice(hi + 1).forEach((r, n) => {
      if (!r || r[0] == null || (g(r, 'mal') == null && g(r, 'navn') == null)) return;
      const t = TYPEMAP[s(g(r, 'type'))];
      if (!t) { feil.push(`Rad ${n + hi + 2}: ukjent type «${g(r, 'type')}»`); return; }
      const mal = parseInt(g(r, 'mal'), 10);
      const uv = g(r, 'unik'), unik = typeof uv === 'number' ? Math.trunc(uv) : null;
      if (t === 'forslag') { forslagRader++; if (unik === 1) { forslag[String(mal)]++; const fq = g(r, 'kvalitet'); fklasse[typeof fq === 'number' ? String(Math.trunc(fq)) : 'ingen']++; } return; }
      if (t === 'henvisning') { henv++; return; }
      const pubSsb = s(g(r, 'pub_ssb')), mi = g(r, 'meta_intern');
      const metaG = metaflagg(mi, 'Global'), metaN = metaflagg(mi, 'Nasjonal');
      const glob = t === 'global' || t === 'tematisk';
      const pub = pubSsb == null ? null : (pubSsb === 'Ikke publisert' ? 'nei' : 'ja');
      const metadata = glob ? metaG : metaN;
      let st;
      if (pub === 'ja') st = metadata === 'ja' ? 'pub_meta' : metadata === 'nei' ? 'pub_nometa' : 'pub_ukjent';
      else if (pub === 'nei') st = 'ikke_pub';
      else st = 'ukjent';
      const q = g(r, 'kvalitet'), sek = s(g(r, 'seksjon')), navn = s(g(r, 'navn'));
      inds.push({
        id: s(g(r, 'id')) || '', mal, delmal: s(g(r, 'delmal')), type: t,
        navn: glob ? (s(g(r, 'navn_sdg')) || s(g(r, 'navn_sp')) || navn) : navn, navn_en: glob ? navn : null,
        status: st, publisert: pub, publisert_dato: dato(g(r, 'publisert')), metadata,
        annex2026: { 'Ja': 'ja', 'Nei': 'nei', 'Ja (via 15.a.1)': 'ja' }[s(g(r, 'annex'))] || null,
        fn_samsvar: s(g(r, 'samsvar')), kvalitetsklasse: typeof q === 'number' ? Math.trunc(q) : null,
        produsent: s(g(r, 'produsent')), ssb_seksjon: sek === 'N/A' ? null : sek,
        custodian: s(g(r, 'custodian')), unsd_kode: s(g(r, 'unsd')), lenke: t !== 'global' ? publink(g(r, 'lenker')) : null,
        nokkel: s(g(r, 'nokkel')), unik, forhold: s(g(r, 'forhold')), pub_ssb: pubSsb,
        pub_global: janei(g(r, 'pub_global')), pub_nasjonal: janei(g(r, 'pub_nasjonal')),
        meta_global: metaG, meta_nasjonal: metaN,
        tbl: TBL.filter(([k]) => s(g(r, k))).map(x => x[1]).join('; ') || null,
        strategisk: s(g(r, 'strategisk')), utv_primar: s(g(r, 'utv_primar')), utv_sekundar: s(g(r, 'utv_sekundar')),
        evaluering: s(g(r, 'evaluering')), ford_tid: s(g(r, 'ford_tid')), ford_geo: s(g(r, 'ford_geo')),
        ford_gruppe: s(g(r, 'ford_gruppe')), initiativ: s(g(r, 'initiativ'))
      });
    });
    const metaObj = { kilde: versjonTekst ? `Bærekraftsindikatorer – all informasjon, versjon ${versjonTekst} (${datoTekst}), fanen Vurdering` : `Bærekraftsindikatorer – all informasjon (arbeidsbok, ${datoTekst}), fanen Vurdering`,
      dato: datoTekst, versjon: versjonTekst || null, forslag_per_mal: forslag, forslag_klasse: fklasse, forslag_rader: forslagRader, henvisninger: henv };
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
  const api = { rens, tillegg, tilCsv, versjon, FELT };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.Rens = api;
})(typeof window !== 'undefined' ? window : this);
