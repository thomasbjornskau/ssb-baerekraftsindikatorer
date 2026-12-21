# SSB bærekraftsindikatorer

Indikatorer, status og veiledning for SSBs arbeid med indikatorer til FNs bærekraftsmål.

> **Utkast.** Innholdet er ikke kvalitetssikret av arbeidsgruppen for bærekraftsindikatorer. Offisielle tall står på [ssb.no/baerekraftsmaalene](https://www.ssb.no/baerekraftsmaalene).

## Innhold

Nettstedet bygges med MkDocs Material og publiseres på GitHub Pages med GitHub Actions ved hver push til main.

| Mappe | Innhold |
| --- | --- |
| `verktoy/innhold.py` | All tekst i kapitlene, figurplassering og kvalitetssikringspunktene. **Rediger her.** |
| `verktoy/bygg.py` | Lager `docs/*.md` fra innhold.py. Kjør `cd verktoy && python bygg.py` etter endringer |
| `docs/figurer/` | Konseptfigurene som SVG (1920 × 1080), navngitt B1, B2 … |
| `docs/status/` | Statussiden. Henter `docs/data/indikatorer.json` |
| `docs/oppdater/` | Siden som lager datafilene fra arbeidsboka, direkte i nettleseren |
| `docs/data/` | Indikatorlisten som CSV og JSON |
| `scripts/` | Samme rensing som Python-skript, for kjøring i terminal |

Lokalt: `pip install -r requirements.txt` og `mkdocs serve`.

Statussiden viser metainformasjon om indikatorene. Regjeringens vurdering av måloppnåelse fra [Meld. St. 35 (2024–2025)](https://www.regjeringen.no/no/dokumenter/meld.-st.-35-20242025/id3110260/), de strategiske prioriteringene og KS' anbefalte indikatorer vises i en egen seksjon, merket med kilde.

## Data

`docs/data/indikatorer.csv` og `docs/data/indikatorer.json` har 499 rader: 251 globale, 2 tematiske (UNESCO), 87 nasjonale varianter og 159 nasjonale indikatorer. Forslagene fra Meld. St. 40 som ikke er laget, er bare med som antall unike forslag per mål (`meta.forslag_per_mal`, 230 i alt). Statussiden teller unike indikatorer etter feltet `nokkel`.

Skriptene finner kolonnene i fanen Vurdering etter navn, ikke bokstav. Overskriftsraden er raden der kolonne A er «Løpenr.». Versjon og dato leses fra fanen Veiledning. JSON-filen har også `delmal` (regjeringens vurdering av 169 delmål), `prioriteringer` (383 strategiske prioriteringer) og `ks` (32 indikatorer KS anbefaler).

Felt:

| Felt | Betydning |
| --- | --- |
| `id` | FN-nummer. Nasjonale indikatorer har bokstav i stedet for løpenummer (1.2.a) |
| `mal`, `delmal` | Bærekraftsmål og delmål |
| `type` | `global`, `tematisk`, `variant` eller `nasjonal` |
| `navn`, `navn_en` | Norsk navn, og engelsk FN-navn for globale indikatorer |
| `status` | `pub_meta`, `pub_nometa`, `pub_ukjent`, `ikke_pub` eller `ukjent` |
| `publisert`, `publisert_dato`, `metadata` | Publisering på ssb.no og om metadata er på plass for raden |
| `nokkel`, `unik` | Arbeidsbokas tellenøkkel og om raden telles som unik (1/0) |
| `forhold` | Forhold til global indikator for rader i det nasjonale settet |
| `pub_ssb`, `pub_global`, `pub_nasjonal` | Publiseringsstatus på ssb.no: kun global, kun nasjonal, både eller ikke publisert |
| `meta_global`, `meta_nasjonal` | Metadata etter SSBs interne oversikt |
| `tbl`, `strategisk`, `utv_primar`, `utv_sekundar`, `evaluering`, `ford_tid`, `ford_geo`, `ford_gruppe` | Taksonomien: trippel bunnlinje og perspektiv, som i arbeidsboka |
| `initiativ` | Politiske initiativ koblet via delmålet |
| `annex2026` | Med i statistikkvedlegget til VNR 2026 |
| `fn_samsvar` | Samsvar med FNs liste etter revisjonen i 2025 |
| `kvalitetsklasse` | 1, 2 eller 3 etter SSBs taksonomi (Notater 2021/03) |
| `produsent`, `ssb_seksjon`, `custodian` | Nasjonal produsent, SSB-seksjon og FNs ansvarlige organisasjon |
| `unsd_kode`, `lenke` | FNs seriekode og lenke til ssb.no eller Statistikkbanken |

Kontaktpersoner, saksnumre, interne lenker og arbeidsnotater er tatt ut og skal ikke legges inn her.

## Oppdatere

Statussiden henter dataene fra `docs/data/indikatorer.json`. Å oppdatere den er derfor bare å bytte ut de to filene i `docs/data/`.

1. Åpne **oppdater/** på GitHub Pages-adressen og slipp inn arbeidsboka. Filen leses i nettleseren og lastes ikke opp noe sted.
2. Kontroller oppsummeringen og listen over endringer fra dagens data.
3. Last ned `indikatorer.json` og `indikatorer.csv`.
4. Last dem opp til `docs/data/` på github.com (Add file → Upload files) og velg Commit changes.

Statussiden viser de nye tallene etter et par minutter.

Alternativt, i terminal: `pip install -r scripts/requirements.txt`, deretter `python3 scripts/lag_indikatordata.py <arbeidsbok.xlsx> docs/data <dd.mm.åååå>`. Python-skriptet og `oppdater/rens.js` gir identiske filer.

Begge forutsetter at fanen Vurdering har samme kolonneoppsett som arbeidsboka fra 10.12.2026. Arbeidsboka skal ikke legges i repoet. `.gitignore` stopper Excel-filer.

Statussiden må åpnes via GitHub Pages eller en lokal webserver (`python3 -m http.server`). Åpnet direkte som fil får den ikke hentet dataene.

## Kilder

Arbeidsboka «Bærekraftsindikatorer – all informasjon» (10.12.2026), som samler FNs globale indikatorliste, indikatorrapporten for de nasjonale indikatorene og SSBs indikatorliste for de globale indikatorene.
