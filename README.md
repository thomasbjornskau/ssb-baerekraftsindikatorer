# SSB bærekraftsindikatorer

Indikatorer, status og veiledning for SSBs arbeid med indikatorer til FNs bærekraftsmål.

> **Utkast.** Innholdet er ikke kvalitetssikret av arbeidsgruppen for bærekraftsindikatorer. Offisielle tall står på [ssb.no/baerekraftsmaalene](https://www.ssb.no/baerekraftsmaalene).

## Innhold

| Mappe | Innhold |
| --- | --- |
| `status/` | Statusside med metainformasjon om indikatorene: publisering, metadata, FN-samsvar etter revisjonen i 2025, kvalitetsklasse og produsent |
| `data/` | Indikatorlisten som CSV og JSON, én rad per indikator |
| `scripts/` | Skript som lager datafilene og statussiden fra arbeidsboka |
| `veileder/` | Kommer |

Statussiden viser **ikke** hvordan Norge ligger an med målene. Regjeringens vurdering står i [Meld. St. 35 (2024–2025)](https://www.regjeringen.no/no/dokumenter/meld.-st.-35-20242025/id3110260/).

## Data

`data/indikatorer.csv` og `data/indikatorer.json` har 499 indikatorer: 251 globale, 2 tematiske (UNESCO), 87 nasjonale varianter og 159 nasjonale indikatorer. De 236 forslagene fra Meld. St. 40 som ikke er laget, er bare med som antall per mål (`meta.forslag_per_mal` i JSON-filen).

Felt:

| Felt | Betydning |
| --- | --- |
| `id` | FN-nummer. Nasjonale indikatorer har bokstav i stedet for løpenummer (1.2.a) |
| `mal`, `delmal` | Bærekraftsmål og delmål |
| `type` | `global`, `tematisk`, `variant` eller `nasjonal` |
| `navn`, `navn_en` | Norsk navn, og engelsk FN-navn for globale indikatorer |
| `status` | `pub_meta`, `pub_nometa`, `pub_ukjent`, `ikke_pub` eller `ukjent` |
| `publisert`, `publisert_dato`, `metadata` | Publisering på ssb.no og om metadata er på plass |
| `annex2026` | Med i statistikkvedlegget til VNR 2026 |
| `fn_samsvar` | Samsvar med FNs liste etter revisjonen i 2025 |
| `kvalitetsklasse` | 1, 2 eller 3 etter SSBs taksonomi (Notater 2021/03) |
| `produsent`, `ssb_seksjon`, `custodian` | Nasjonal produsent, SSB-seksjon og FNs ansvarlige organisasjon |
| `unsd_kode`, `lenke` | FNs seriekode og lenke til ssb.no eller Statistikkbanken |

Kontaktpersoner, saksnumre, interne lenker og arbeidsnotater er tatt ut og skal ikke legges inn her.

## Oppdatere

```
python3 scripts/lag_indikatordata.py <arbeidsbok.xlsx> data
```

Deretter settes `data/indikatorer.json` inn i `scripts/status_mal.html` der det står `__DATA__`, og resultatet lagres som `status/index.html`.

## Kilder

Arbeidsboka «Bærekraftsindikatorer – all informasjon» (10.12.2026), som samler FNs globale indikatorliste, indikatorrapporten for de nasjonale indikatorene og SSBs indikatorliste for de globale indikatorene.
