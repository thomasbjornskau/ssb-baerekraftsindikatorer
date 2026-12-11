"""Lager data/indikatorer.csv og data/indikatorer.json fra arbeidsboka.

Bruk: python3 scripts/lag_indikatordata.py <arbeidsbok.xlsx> data [dato, f.eks. 10.12.2026]
"""
import openpyxl, json, re, csv, sys, collections, datetime
src=sys.argv[1]; out=sys.argv[2]
dato=sys.argv[3] if len(sys.argv)>3 else datetime.date.today().strftime('%d.%m.%Y')
wb=openpyxl.load_workbook(src,data_only=True)
ws=wb['Vurdering']
ci=lambda L: openpyxl.utils.column_index_from_string(L)-1
rows=[[c.value for c in r] for r in ws.iter_rows(min_row=3) if r[0].value is not None and (r[1].value is not None or r[5].value is not None)]
TYPEMAP={'Global (FN)':'global','Tematisk (UNESCO)':'tematisk','Global, nasjonal variant (gjenbruk)':'variant','Nasjonal indikator':'nasjonal','Nasjonalt forslag – ikke laget':'forslag','Henvisning til annen indikator':'henvisning'}
def aa(r,k):
    for l in str(r[ci('AA')] or '').split('\n'):
        if l.startswith(k+':'): return l.split(':',1)[1].strip()
    return None
def s(v): return None if v in (None,'') else str(v).strip()
def date(v):
    m=re.search(r'(\d{2})\.(\d{2})\.(\d{4})',str(v or '')); return f'{m.group(3)}-{m.group(2)}-{m.group(1)}' if m else None
def publink(v):
    for u in re.findall(r'https?://\S+',str(v or '')):
        if 'ssb.no' in u and 'sharepoint' not in u: return u.rstrip(').,')
    return None

def liste(v):
    return [x.strip() for x in str(v if v is not None else '').split(',') if x.strip()]
def tillegg(wb):
    def rader(navn):
        return [list(r) for r in wb[navn].iter_rows(values_only=True)] if navn in wb.sheetnames else []
    def tekst(v): return None if v is None else str(v)
    delmal, prio, ks = [], [], []
    for r in rader('Status Meld. St. 35')[4:]:
        if not s(r[2]): continue
        delmal.append({'mal': int(r[0]), 'delmal': s(r[2]), 'tekst': s(r[3]), 'maloppnaelse': s(r[5]), 'utvikling': s(r[6]),
                       'vurdering': s(r[7]), 'side': tekst(r[8])})
    for r in rader('Strategiske prioriteringer')[4:]:
        if not s(r[0]): continue
        mal = [int(x) for x in liste(r[6]) if x.isdigit() and 1 <= int(x) <= 17]
        prio.append({'kilde': s(r[0]), 'niva': s(r[1]), 'tema': s(r[2]), 'delomrade': s(r[3]), 'tekst': s(r[4]),
                     'omfang': s(r[5]), 'mal': mal, 'delmal': liste(r[7]), 'side': tekst(r[8]), 'sprak': s(r[9])})
    for r in rader('KS anbefalte indikatorer')[4:]:
        if not s(r[0]) or s(r[0]) == 'Kilde:': continue
        ks.append({'navn': s(r[0]), 'sett': s(r[1]), 'delmal': liste(r[11] if r[11] else r[3]), 'fn_indikatorer': liste(r[12]),
                   'tbl': s(r[4]), 'tidsintervall': s(r[7]), 'niva': s(r[8]), 'kvalitet': s(r[9]), 'kilde': s(r[10]), 'merknad': s(r[13])})
    return delmal, prio, ks
inds=[]; forslag=collections.Counter(); henv=0
for r in rows:
    t=TYPEMAP[r[ci('G')]]
    goal=int(r[ci('B')]); target=s(r[ci('C')])
    if t=='forslag':
        forslag[goal]+=1; continue
    if t=='henvisning': henv+=1; continue
    pubraw=s(r[ci('P')]); meta=s(r[ci('Q')])
    if t in ('global','tematisk'):
        p=aa(r,'Publisert ssb.no')
        if p=='Ja': pub='ja'
        elif p and p.startswith('Delvis'): pub='delvis'
        elif p=='Nei': pub='nei'
        else: pub=None
        metadata=None
    elif t=='variant':
        pub='ja'; metadata={'Ja':'ja','Nei':'nei'}.get(meta)
    else:
        pub='ja' if pubraw and pubraw.startswith('Ja') else ('nei' if pubraw else None)
        if pub is None and s(r[ci('O')]) and str(r[ci('O')]).startswith('Ja'): pub='klargjort'
        metadata={'Ja':'ja','Nei':'nei'}.get(meta)
    if pub in ('ja','delvis'):
        st='pub_meta' if metadata=='ja' else ('pub_nometa' if metadata=='nei' else 'pub_ukjent')
    elif pub in ('nei','klargjort'): st='ikke_pub'
    else: st='ukjent'
    q=r[ci('AQ')]
    name_no = s(r[ci('Y')]) if t in ('global','tematisk') else s(r[ci('F')])
    inds.append({
      'id': s(r[ci('D')]) or '', 'mal': goal, 'delmal': target, 'type': t,
      'navn': name_no or s(r[ci('F')]), 'navn_en': s(r[ci('F')]) if t in ('global','tematisk') else None,
      'status': st, 'publisert': pub, 'publisert_dato': date(pubraw), 'metadata': metadata,
      'annex2026': {'Ja':'ja','Nei':'nei','Ja (via 15.a.1)':'ja'}.get(s(r[ci('H')])),
      'fn_samsvar': s(r[ci('T')]), 'kvalitetsklasse': int(q) if isinstance(q,(int,float)) else None,
      'produsent': s(r[ci('U')]), 'ssb_seksjon': (None if s(r[ci('V')])=='N/A' else s(r[ci('V')])),
      'custodian': s(r[ci('X')]), 'unsd_kode': s(r[ci('J')]), 'lenke': publink(r[ci('R')]) if t!='global' else None,
    })
meta={'kilde':f'Bærekraftsindikatorer – all informasjon (arbeidsbok, {dato}), fanen Vurdering','dato':dato,'forslag_per_mal':{str(k):forslag[k] for k in range(1,18)},'henvisninger':henv}
dm,pr,ksl=tillegg(wb)
json.dump({'meta':meta,'indikatorer':inds,'delmal':dm,'prioriteringer':pr,'ks':ksl},open(out+'/indikatorer.json','w'),ensure_ascii=False,indent=1)
with open(out+'/indikatorer.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(inds[0].keys())); w.writeheader(); w.writerows(inds)
print(len(inds), collections.Counter(i['type'] for i in inds), collections.Counter(i['status'] for i in inds), sum(forslag.values()), henv)
print(collections.Counter((i['type'],i['status']) for i in inds))
print(collections.Counter(i['fn_samsvar'] for i in inds))
