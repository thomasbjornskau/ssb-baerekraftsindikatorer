"""Lager data/indikatorer.csv og data/indikatorer.json fra arbeidsboka.

Bruk: python3 scripts/lag_indikatordata.py <arbeidsbok.xlsx> <utmappe> [dato, f.eks. 18.12.2026]

Kolonnene i fanen Vurdering finnes etter navn, ikke etter bokstav, så skriptet
tåler at kolonner flyttes. Overskriftsraden er raden der kolonne A er «Løpenr.».
Dato og versjon leses fra fanen Veiledning hvis de ikke er oppgitt.
Samme logikk som docs/oppdater/rens.js.
"""
import openpyxl, json, re, csv, sys, collections, datetime

TYPEMAP = {'Global (FN)': 'global', 'Tematisk (UNESCO)': 'tematisk',
           'Global, nasjonal variant (gjenbruk)': 'variant', 'Nasjonal indikator': 'nasjonal',
           'Nasjonalt forslag – ikke laget': 'forslag', 'Henvisning til annen indikator': 'henvisning'}
FELT = ['id', 'mal', 'delmal', 'type', 'navn', 'navn_en', 'status', 'publisert', 'publisert_dato', 'metadata',
        'annex2026', 'fn_samsvar', 'kvalitetsklasse', 'produsent', 'ssb_seksjon', 'custodian', 'unsd_kode', 'lenke',
        'nokkel', 'unik', 'forhold', 'pub_ssb', 'pub_global', 'pub_nasjonal', 'meta_global', 'meta_nasjonal',
        'tbl', 'strategisk', 'utv_primar', 'utv_sekundar', 'evaluering', 'ford_tid', 'ford_geo', 'ford_gruppe', 'initiativ']
TBL = [('tbl_m', 'Menneske'), ('tbl_mi', 'Miljø'), ('tbl_o', 'Økonomi')]


def s(v):
    return None if v in (None, '') else str(v).replace('\r\n', '\n').strip()


def norm(h):
    # Fjerner eventuell engelsk tittel i parentes på egen linje (eldre versjoner)
    return re.sub(r'\n\(.*\)$', '', str(h or ''), flags=re.S).strip()


def dato(v):
    m = re.search(r'(\d{2})\.(\d{2})\.(\d{4})', str(v or ''))
    return f'{m.group(3)}-{m.group(2)}-{m.group(1)}' if m else None


def publink(v):
    for u in re.findall(r'https?://\S+', str(v or '')):
        if 'ssb.no' in u and 'sharepoint' not in u:
            return u.rstrip(').,')
    return None


def janei(v):
    return {'Ja': 'ja', 'Nei': 'nei'}.get(s(v))


def metaflagg(v, side):
    m = re.search(side + r':\s*([01])', str(v or ''))
    return None if not m else ('ja' if m.group(1) == '1' else 'nei')


def liste(v):
    return [x.strip() for x in str(v if v is not None else '').split(',') if x.strip()]


def versjon(rader):
    for r in rader[:3]:
        m = re.search(r'versjon\s+([\d.]+)\s*\((\d{2}\.\d{2}\.\d{4})\)', str(r[0] or ''))
        if m:
            return m.group(1), m.group(2)
    return None, None


def rens(rader, dato_tekst=None, versjon_tekst=None):
    hi = next(i for i, r in enumerate(rader) if r and str(r[0] or '').startswith('Løpenr'))
    H = [norm(h) for h in rader[hi]]

    def col(navn):
        for j, h in enumerate(H):
            if h == navn or h.startswith(navn):
                return j
        return None
    C = {k: col(v) for k, v in {
        'id': 'Indikatornr.', 'mal': 'SDG-mål', 'delmal': 'Delmål', 'navn': 'Indikatornavn', 'type': 'Indikatortype',
        'forhold': 'Forhold til global indikator', 'nokkel': 'Tellenøkkel', 'unik': 'Telles som unik',
        'annex': 'I Statistical Annex 2026', 'unsd': 'UNSD-kode', 'klargjort': 'Klargjort', 'publisert': 'Publisert',
        'metadata': 'Metadata', 'lenker': 'Lenker', 'pub_ssb': 'Publiseringsstatus ssb.no',
        'pub_global': 'Publisert som global', 'pub_nasjonal': 'Publisert som nasjonal',
        'navn_sdg': 'Indikatornavn norsk (ssb.no/sdg)', 'meta_intern': 'Metadata (intern oversikt)',
        'samsvar': 'Samsvar med gjeldende FN-liste', 'produsent': 'Nasjonal produsent', 'seksjon': 'SSB-seksjon',
        'custodian': 'Custodian agency', 'navn_sp': 'Indikatornavn norsk (SharePoint)',
        'kvalitet': 'Kvalitetsklasse', 'tbl_m': 'TBL: Menneske', 'tbl_mi': 'TBL: Miljø', 'tbl_o': 'TBL: Økonomi',
        'strategisk': 'Strategisk prioritering', 'utv_primar': 'Utviklingsområde (primær)',
        'utv_sekundar': 'Utviklingsområde (sekundær)', 'evaluering': 'Evaluering', 'ford_tid': 'Fordeling: tidsintervall',
        'ford_geo': 'Fordeling: laveste geografiske nivå', 'ford_gruppe': 'Fordeling: sosioøkonomisk gruppe',
        'initiativ': 'Politiske initiativ (via delmål)'}.items()}
    # «Indikatornavn» og «Publisert» må treffe eksakt, ikke «Indikatornavn norsk …» eller «Publisert som …»
    C['navn'] = H.index('Indikatornavn'); C['publisert'] = H.index('Publisert'); C['metadata'] = H.index('Metadata')
    g = lambda r, k: r[C[k]] if C.get(k) is not None and C[k] < len(r) else None

    inds, feil = [], []
    forslag = {str(m): 0 for m in range(1, 18)}
    forslag_rader = henv = 0
    fklasse = {'1': 0, '2': 0, '3': 0, 'ingen': 0}
    for n, r in enumerate(rader[hi + 1:], start=hi + 2):
        if not r or r[0] is None or (g(r, 'mal') is None and g(r, 'navn') is None):
            continue
        t = TYPEMAP.get(s(g(r, 'type')))
        if not t:
            feil.append(f'Rad {n}: ukjent type «{g(r, "type")}»'); continue
        mal = int(g(r, 'mal'))
        unik = g(r, 'unik')
        unik = int(unik) if isinstance(unik, (int, float)) else None
        if t == 'forslag':
            forslag_rader += 1
            if unik == 1:
                forslag[str(mal)] += 1
                q = g(r, 'kvalitet')
                fklasse[str(int(q)) if isinstance(q, (int, float)) else 'ingen'] += 1
            continue
        if t == 'henvisning':
            henv += 1; continue
        pub_ssb = s(g(r, 'pub_ssb'))
        mi = g(r, 'meta_intern')
        meta_g, meta_n = metaflagg(mi, 'Global'), metaflagg(mi, 'Nasjonal')
        glob = t in ('global', 'tematisk')
        pub = None if pub_ssb is None else ('nei' if pub_ssb == 'Ikke publisert' else 'ja')
        metadata = meta_g if glob else meta_n
        if pub == 'ja':
            st = 'pub_meta' if metadata == 'ja' else ('pub_nometa' if metadata == 'nei' else 'pub_ukjent')
        elif pub == 'nei':
            st = 'ikke_pub'
        else:
            st = 'ukjent'
        q = g(r, 'kvalitet')
        sek = s(g(r, 'seksjon'))
        navn = s(g(r, 'navn'))
        inds.append({
            'id': s(g(r, 'id')) or '', 'mal': mal, 'delmal': s(g(r, 'delmal')), 'type': t,
            'navn': (s(g(r, 'navn_sdg')) or s(g(r, 'navn_sp')) or navn) if glob else navn,
            'navn_en': navn if glob else None,
            'status': st, 'publisert': pub, 'publisert_dato': dato(g(r, 'publisert')), 'metadata': metadata,
            'annex2026': {'Ja': 'ja', 'Nei': 'nei', 'Ja (via 15.a.1)': 'ja'}.get(s(g(r, 'annex'))),
            'fn_samsvar': s(g(r, 'samsvar')),
            'kvalitetsklasse': int(q) if isinstance(q, (int, float)) else None,
            'produsent': s(g(r, 'produsent')), 'ssb_seksjon': None if sek == 'N/A' else sek,
            'custodian': s(g(r, 'custodian')), 'unsd_kode': s(g(r, 'unsd')),
            'lenke': None if t == 'global' else publink(g(r, 'lenker')),
            'nokkel': s(g(r, 'nokkel')), 'unik': unik, 'forhold': s(g(r, 'forhold')), 'pub_ssb': pub_ssb,
            'pub_global': janei(g(r, 'pub_global')), 'pub_nasjonal': janei(g(r, 'pub_nasjonal')),
            'meta_global': meta_g, 'meta_nasjonal': meta_n,
            'tbl': '; '.join(n for k, n in TBL if s(g(r, k))) or None,
            'strategisk': s(g(r, 'strategisk')), 'utv_primar': s(g(r, 'utv_primar')), 'utv_sekundar': s(g(r, 'utv_sekundar')),
            'evaluering': s(g(r, 'evaluering')), 'ford_tid': s(g(r, 'ford_tid')), 'ford_geo': s(g(r, 'ford_geo')),
            'ford_gruppe': s(g(r, 'ford_gruppe')), 'initiativ': s(g(r, 'initiativ')),
        })
    meta = {'kilde': f'Bærekraftsindikatorer – all informasjon, versjon {versjon_tekst} ({dato_tekst}), fanen Vurdering'
            if versjon_tekst else f'Bærekraftsindikatorer – all informasjon (arbeidsbok, {dato_tekst}), fanen Vurdering',
            'dato': dato_tekst, 'versjon': versjon_tekst, 'forslag_per_mal': forslag, 'forslag_klasse': fklasse, 'forslag_rader': forslag_rader,
            'henvisninger': henv}
    return {'meta': meta, 'indikatorer': inds}, feil


def tillegg(wb):
    def rader(navn):
        return [list(r) for r in wb[navn].iter_rows(values_only=True)] if navn in wb.sheetnames else []
    tekst = lambda v: None if v is None else str(v)
    delmal, prio, ks = [], [], []
    for r in rader('Status Meld. St. 35')[4:]:
        if not s(r[2]): continue
        delmal.append({'mal': int(r[0]), 'delmal': s(r[2]), 'tekst': s(r[3]), 'maloppnaelse': s(r[5]),
                       'utvikling': s(r[6]), 'vurdering': s(r[7]), 'side': tekst(r[8])})
    for r in rader('Strategiske prioriteringer')[4:]:
        if not s(r[0]): continue
        mal = [int(x) for x in liste(r[6]) if x.isdigit() and 1 <= int(x) <= 17]
        prio.append({'kilde': s(r[0]), 'niva': s(r[1]), 'tema': s(r[2]), 'delomrade': s(r[3]), 'tekst': s(r[4]),
                     'omfang': s(r[5]), 'mal': mal, 'delmal': liste(r[7]), 'side': tekst(r[8]), 'sprak': s(r[9])})
    for r in rader('KS anbefalte indikatorer')[4:]:
        if not s(r[0]) or s(r[0]) == 'Kilde:': continue
        ks.append({'navn': s(r[0]), 'sett': s(r[1]), 'delmal': liste(r[11] if r[11] else r[3]),
                   'fn_indikatorer': liste(r[12]), 'tbl': s(r[4]), 'tidsintervall': s(r[7]), 'niva': s(r[8]),
                   'kvalitet': s(r[9]), 'kilde': s(r[10]), 'merknad': s(r[13])})
    return delmal, prio, ks


if __name__ == '__main__':
    src, out = sys.argv[1], sys.argv[2]
    wb = openpyxl.load_workbook(src, data_only=True)
    ver, vdato = versjon([list(r) for r in wb['Veiledning'].iter_rows(values_only=True)]) if 'Veiledning' in wb.sheetnames else (None, None)
    d = sys.argv[3] if len(sys.argv) > 3 else (vdato or datetime.date.today().strftime('%d.%m.%Y'))
    data, feil = rens([list(r) for r in wb['Vurdering'].iter_rows(values_only=True)], d, ver)
    for f in feil: print('ADVARSEL', f)
    data['delmal'], data['prioriteringer'], data['ks'] = tillegg(wb)
    json.dump(data, open(out + '/indikatorer.json', 'w'), ensure_ascii=False, indent=1)
    with open(out + '/indikatorer.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=FELT); w.writeheader(); w.writerows(data['indikatorer'])
    I = data['indikatorer']
    print(len(I), collections.Counter(i['type'] for i in I), collections.Counter(i['status'] for i in I))
    print('forslag unike', sum(data['meta']['forslag_per_mal'].values()), 'rader', data['meta']['forslag_rader'], 'henv', data['meta']['henvisninger'])
