"""Innholdet i nettstedet: tekst per kapittel, figurer og kvalitetssikringspunkter.

{{FIG:kode}} settes inn som figur. <span class="ks"> markerer det som må kvalitetssikres.
Skjemanøklene bygger på nr og rekkefølgen i ks. Legg nye ks-punkter til nederst.
"""

UNDER_ARBEID = '''!!! info "Under arbeid"
    Kapittelet er ikke skrevet ferdig. Punktene under viser hva det skal dekke. Innspill er velkomne allerede nå.
'''

KAPITLER = [
# ------------------------------------------------------------------ 0
dict(nr="0", fil="kapittel-0.md", tittel="Fra mål til indikator", lag="Introduksjon",
     sporsmal="Hva er bærekraftsindikatorene, og hva er SSBs rolle?",
     figurer=["B1"],
     tekst=r"""
Denne siden gir en kort innføring i hvordan bærekraftsmålene måles, og hvilken rolle SSB har. Kapitlene i veilederen går mer i detalj.

### Bakgrunn

FNs medlemsland vedtok Agenda 2030 i 2015. Agendaen har 17 bærekraftsmål og 169 delmål. Norge har sluttet seg til målene.

### Mål, delmål og indikatorer

Hvert bærekraftsmål har flere delmål. For å følge med på utviklingen vedtok FN i 2017 et globalt indikatorrammeverk. Etter 2025-revisjonen og 2026-justeringene har rammeverket 234 unike indikatorer.

Indikatorene nummereres etter mål og delmål. Eksempel:

| Nivå | Nummer | Innhold |
| --- | --- | --- |
| Mål | 3 | God helse og livskvalitet |
| Delmål | 3.5 | Styrke forebygging og behandling av rusmiddelmisbruk, blant annet misbruk av narkotiske stoffer og skadelig bruk av alkohol |
| Global indikator | 3.5.1 | Dekning av behandlingstiltak for stoffmisbruk |
| Global indikator | 3.5.2 | Alkoholforbruk per innbygger (15 år og eldre) per kalenderår |

{{FIG:B1}}

### Nasjonale indikatorer

I handlingsplanen *Mål med mening*, Meld. St. 40 (2020–2021), foreslo regjeringen nasjonale målepunkter for delmålene. SSB har på grunnlag av målepunktene etablert nasjonale indikatorer, i samarbeid med departementer og underliggende etater. Indikatorene bygger i hovedsak på offisiell statistikk fra SSB og andre nasjonale statistikkprodusenter. De nummereres med delmålet og en bokstav. Under delmål 3.5 finnes for eksempel:

- 3.5.a Omsetning av alkoholholdige drikkevarer, alkoholliter per innbygger 15 år og eldre
- 3.5.b Andel 16–24 år som rapporterer bruk av alkohol og cannabis

Mange globale indikatorer brukes også i det nasjonale settet. De fleste er uendret, men noen er et utsnitt av den globale indikatoren eller tilpasset norske forhold. De har samme nummer som den globale indikatoren og regnes som samme indikator.

### SSBs indikatorsett

SSBs indikatorsett er indikatorene som er publisert på ssb.no: 252 indikatornumre. Hvert nummer telles én gang, slik ssb.no teller:

| Kategori | Antall | Forklaring |
| --- | --- | --- |
| Ren global | 35 | Global indikator som er publisert bare på ssb.no/sdg |
| Kombinert | 79 | Global indikator som også er publisert i det nasjonale settet |
| Ren nasjonal | 138 | Nasjonal indikator med bokstav |

I tillegg har arbeidsboka 18 nasjonale indikatorer som ikke er publisert. De er ikke med i settet.

I eksempelet over er 3.5.2 en ren global indikator, og 3.5.a og 3.5.b er rene nasjonale. 3.5.1 publiseres ikke av SSB og er ikke med i settet.

I tillegg er 230 indikatorer foreslått i Meld. St. 40 uten at de er etablert. For mange av dem mangler det data, metode eller et målbart begrep.

### Ansvar

- Digitaliserings- og forvaltningsdepartementet koordinerer arbeidet med bærekraftsmålene nasjonalt. Utenriksdepartementet koordinerer den internasjonale innsatsen.
- SSB produserer og publiserer indikatorene.
- Regjeringen vurderer måloppnåelsen, i Meld. St. 35 (2024–2025) og i den årlige rapporten om oppfølgingen av bærekraftsmålene, som er et vedlegg til statsbudsjettet.
- Departementene rapporterer på sine områder i budsjettproposisjonene.
- En arbeidsgruppe vedtar endringer i indikatorsettet.

<span class="ks">KS: Arbeidsgruppens mandat og sammensetning beskrives i kapittel 1 når det er avklart.</span>

### Publisering og rapportering

SSB publiserer indikatorene på [ssb.no/baerekraftsmaalene](https://www.ssb.no/baerekraftsmaalene) (nasjonale indikatorer) og [ssb.no/sdg](https://www.ssb.no/sdg) (globale indikatorer). SSB utarbeider også statistikkvedlegget til Norges frivillige rapport til FN (Voluntary National Review, VNR), sist i 2026.

### Endringer i FNs indikatorliste

FN-resolusjonen om indikatorrammeverket fastsatte grundige gjennomganger i 2020 og 2025, og listen justeres i tillegg årlig. Etter revisjonen i 2025 må 35 indikatorer i FN-listen følges opp. 9 av dem er i SSBs indikatorsett. Kapittel 3 beskriver hvordan endringene håndteres.

### Status

[Status](status/index.html) gir en oversikt over indikatorsettet: hvor indikatorene er publisert, om metadata er på plass, og om de samsvarer med FN-listen. Regjeringens vurdering av måloppnåelse vises i en egen seksjon, merket med kilde.

### Kapitlene i veilederen

1. **[Landskapet](kapittel-1.md).** Roller og ansvar.
2. **[Indikatortypene](kapittel-2.md).** Kategoriene i indikatorsettet og hvordan de telles.
3. **[Nummerering og FN-revisjoner](kapittel-3.md).** Nummerering og håndtering av endringer i FN-listen.
4. **[Minstekrav til metadata](kapittel-4.md).** Krav før publisering.
5. **[Vurdere en indikator](kapittel-5.md).** Taksonomien og kvalitetsklassene.
6. **[Prosess for endringer](kapittel-6.md).** Hvordan indikatorer legges til eller tas ut.
7. **[Presentasjon på ssb.no](kapittel-7.md).** Hvordan indikatorene vises.
8. **[Koblinger til andre rammeverk og politikk](kapittel-8.md).** EU, naturavtalen og nasjonale prioriteringer.
""",
     ks=["Er delmål 3.5 et egnet eksempel?",
         "Er det riktig at en arbeidsgruppe vedtar endringer i indikatorsettet?",
         "Er beskrivelsen av hvordan globale indikatorer brukes i det nasjonale settet dekkende?",
         "Er beskrivelsen av publisering og rapportering riktig og fullstendig?",
         "Ligger regjeringens vurdering av måloppnåelsen fortsatt i et eget vedlegg til statsbudsjettet, eller samles rapporteringen i Nasjonalbudsjettet, slik SSBs side fra 2021 sier?"]),
# ------------------------------------------------------------------ 1
dict(nr="1", fil="kapittel-1.md", tittel="Landskapet", lag="Veileder",
     sporsmal="Hvem eier listen, tallet og vurderingen?",
     figurer=[],
     tekst=UNDER_ARBEID + r"""
Bærekraftsmålene måles på tre nivåer, og hvert har sin egen eier. Det viktigste skillet for SSB er mellom å levere indikatorer og å vurdere måloppnåelse.

**Dette kommer:**

- Globalt: FNs statistikkommisjon og IAEG-SDGs forvalter listen, nummereringen og tier-klassifiseringen.
- Europa: Eurostats indikatorsett for EU og CES-veikartet for statistikkbyråene.
- Nasjonalt: regjeringen vurderer måloppnåelse, departementene rapporterer, SSB lager indikatorene, arbeidsgruppen vedtar endringer.
- Lokalt: KS og kommunene, og taksonomien SSB utviklet for KS.
- Figur: Hvem gjør hva (tegnes når arbeidsgruppens rolle er avklart).

Regjeringens vurdering av måloppnåelse står i [Meld. St. 35 (2024–2025)](https://www.regjeringen.no/no/dokumenter/meld.-st.-35-20242025/id3110260/). Status gjengir vurderingen i en egen seksjon, merket som regjeringens, ved siden av hvor godt SSB måler hvert delmål.
""",
     ks=["Hvem er med i arbeidsgruppen for bærekraftsindikatorer, og hva er mandatet?",
         "Er rollefordelingen mellom regjeringen, departementene og SSB riktig beskrevet?"]),
# ------------------------------------------------------------------ 2
dict(nr="2", fil="kapittel-2.md", tittel="Indikatortypene", lag="Veileder",
     sporsmal="Hva slags indikatorer har vi, og hvordan telles de?",
     figurer=[],
     tekst=r"""
Kapittelet beskriver kategoriene i SSBs indikatorsett og reglene for hvordan indikatorene telles. Reglene er de samme som i arbeidsboka (versjon 3.6) og i [status](status/index.html).

### Tre kategorier

SSBs indikatorsett er indikatorene som er publisert på ssb.no: 252 indikatornumre, fordelt på tre kategorier. Kategorien følger hvor indikatoren er publisert:

| Kategori | Antall | Eksempel |
| --- | --- | --- |
| Ren global | 35 | 3.5.2 Skadelig bruk av alkohol |
| Kombinert | 79 | 3.2.1 Dødelighet blant barn under fem år |
| Ren nasjonal | 138 | 3.5.a Omsetning av alkoholholdige drikkevarer per innbygger |

**Ren global indikator.** En indikator fra FNs globale rammeverk som SSB publiserer bare på [ssb.no/sdg](https://www.ssb.no/sdg).

**Kombinert indikator.** En global indikator som er publisert både på ssb.no/sdg og i det nasjonale settet på [ssb.no/baerekraftsmaalene](https://www.ssb.no/baerekraftsmaalene). Den telles som én indikator.

**Ren nasjonal indikator.** En indikator som SSB har etablert på grunnlag av målepunktene i Meld. St. 40 (2020–2021). Den finnes ikke i FNs liste. Nummeret består av delmålet og en bokstav, for eksempel 3.5.a. Arbeidsboka har i tillegg 18 nasjonale indikatorer som ikke er publisert, eller som mangler nummer og publiseringsstatus. De er ikke med i settet.

### Globale indikatorer i det nasjonale settet

Arbeidsboka beskriver hvordan en global indikator brukes i det nasjonale settet, i kolonnen «Forhold til global indikator»:

| Forhold | Rader | Eksempel |
| --- | --- | --- |
| Samme som global | 76 | 3.7.2 Fødselstall blant unge jenter, 15–19 år |
| Del av global (utsnitt eller disaggregering) | 9 | 3.2.1 vises for jenter og gutter hver for seg |
| Nasjonal tilpasning | 3 | 1.3.1 Antall som mottar sosialhjelp |
| Uavklart | 1 | Én rad under 13.1.2 |

De fleste kombinerte indikatorene er altså de samme som de globale. Bare noen få er et utsnitt eller en tilpasning. I veilederen brukes *nasjonal spesifisering* om utsnitt og tilpasninger. På ssb.no beskrives de som indikatorer som ligger tett opp mot de offisielle, men er tilpasset norske forhold og tilgjengelig grunnlagsstatistikk.

### Regler for telling

Telleenheten er indikatornummeret, slik ssb.no teller. Arbeidsboka har én rad per indikator og delmål, så samme nummer kan stå flere ganger. Reglene er:

1. Hvert indikatornummer telles én gang.
2. En global indikator som brukes i det nasjonale settet, telles under det globale nummeret. Det gjelder også utsnitt og nasjonale tilpasninger.
3. En FN-indikator som står under flere delmål, har ett nummer per delmål. Hvert nummer telles for seg. 1.5.3, 11.b.1 og 13.1.2 er for eksempel tre indikatornumre, selv om FN regner dem som én indikator.
4. Bokstavdelinger (a/b) og flere figurer for samme indikator er disaggregeringer og telles ikke for seg.
5. Like forslag under flere delmål telles én gang. Henvisninger til andre indikatorer telles ikke.
6. Bare indikatorer som er publisert på ssb.no, er med i settet.

Noen globale indikatorer brukes i indikatorrapporten under et annet delmål enn FNs: 1.2.2 under 10.2, 3.a.1 under 3.4 og 17.8.1 under 1.4. De telles under det globale nummeret. I status vises de også under delmålet der de er brukt.

<span class="ks">KS: Arbeidsbokas tellenøkkel (versjon 3.6) bygger på FNs UNSD-kode og slår sammen FNs gjentatte indikatorer. Status teller derfor per indikatornummer selv. Tellenøkkelen bør endres til indikatornummeret for globale indikatorer.</span>

### Fra arbeidsbok til indikatorsett

| Radtype i arbeidsboka | Rader | I indikatorsettet |
| --- | --- | --- |
| Global, inkludert 2 tematiske (UNESCO) | 253 numre | 35 rene globale og 79 kombinerte. 139 publiseres ikke av SSB og er utenfor settet |
| Nasjonal variant (gjenbruk av global) | 87 | Telles under det globale nummeret |
| Nasjonal | 159 | 138 rene nasjonale. 18 er ikke publisert. To rader (3.4.1 for kvinner og for menn) telles under 3.4.1, og 4.1.a står to ganger |
| Forslag, ikke etablert | 236 | 230 unike forslag, utenfor settet. Vises som antall |
| Henvisning | 13 | Telles ikke |

### Avstemming mot ssb.no

Tellingen er den samme som på ssb.no: 35 numre bare på ssb.no/sdg, 79 begge steder (inkludert UNESCO-indikatorene 4.3.2 og 4.3.3) og 138 bare på ssb.no/baerekraftsmaalene, til sammen 252.

<span class="ks">KS: Disse er ikke avklart: seks nasjonale indikatorer uten nummer og uten publiseringsstatus (én under delmål 2.1, fire under 2.5 og én under 5.5), og én rad under 13.1.2 der indikatorrapporten trolig bruker feil nummer (innholdet tilsvarer 13.1.3). Status viser dem under «Om dataene».</span>
""",
     ks=["Er inndelingen i rene globale, kombinerte og rene nasjonale riktig, og er det riktig at kategorien følger publiseringen på ssb.no?",
         "Er «nasjonal spesifisering» et nyttig samlebegrep for utsnitt og nasjonale tilpasninger, eller bør veilederen bare bruke arbeidsbokas begreper?",
         "Er det riktig at indikatorsettet er det som er publisert på ssb.no (252), og at upubliserte nasjonale indikatorer holdes utenfor?",
         "Hva skal skje med de seks nasjonale indikatorene uten nummer?",
         "Bruker indikatorrapporten feil nummer for raden under 13.1.2, og hører den til 13.1.3?",
         "Skal tellenøkkelen i arbeidsboka bygge på indikatornummeret i stedet for UNSD-koden?"]),
# ------------------------------------------------------------------ 3
dict(nr="3", fil="kapittel-3.md", tittel="Nummerering og FN-revisjoner", lag="Veileder",
     sporsmal="Hvordan får en indikator nummeret sitt, og hva gjør vi når FN endrer listen?",
     figurer=[],
     tekst=r"""
### Nummerering

Indikatorene nummereres etter mål, delmål og løpenummer.

| Type | Format | Eksempel |
| --- | --- | --- |
| Global indikator | mål.delmål.løpenummer | 3.5.2 |
| Global indikator under delmål med bokstav | mål.bokstav.løpenummer | 3.a.1 |
| Nasjonal indikator | mål.delmål.bokstav | 3.5.a |
| Global indikator i det nasjonale settet | Samme nummer som den globale indikatoren | 3.2.1 |

Delmål med bokstav (som 3.a) er FNs delmål om virkemidler for gjennomføring. De må ikke forveksles med nasjonale indikatorer: 1.a.2 er en global indikator under delmål 1.a, mens 1.2.a er en nasjonal indikator under delmål 1.2.

Noen FN-indikatorer står under flere delmål, med ulike nummer. Et eksempel er 1.5.3, 11.b.1 og 13.1.2. Hvert nummer telles for seg, se [kapittel 2](kapittel-2.md).

<span class="ks">KS: Det finnes ikke en skrevet regel for hvilken bokstav en ny nasjonal indikator får, eller om en bokstav kan gjenbrukes når en indikator tas ut. Forslag: Nye indikatorer får neste ledige bokstav under delmålet, og bokstaver gjenbrukes ikke.</span>

### Når FN endrer listen

FN-resolusjonen om indikatorrammeverket fastsatte grundige gjennomganger i 2020 og 2025. I tillegg justeres listen årlig, sist i mars 2026 (E/CN.3/2026/12). Etter 2025-revisjonen ble SSBs interne indikatorliste i SharePoint sammenlignet tekst for tekst med FN-listen. Resultatet:

| Utfall | Antall | Hva gjøres |
| --- | --- | --- |
| Uendret | 216 | Ingenting |
| Endret ordlyd | 19 | Navnet oppdateres i arbeidsboka og på ssb.no |
| Revidert | 9 | Definisjon og beregning kontrolleres mot FNs metadata |
| Erstattet, samme nummer | 3 | Behandles som ny indikator. Opplysningene om den gamle gjelder ikke |
| Ny, mangler i arbeidsboka | 4 | Det vurderes om den kan lages, og den legges inn i arbeidsboka |

<span class="ks">FORSLAG: Handlingene i høyre kolonne er et forslag og er ikke vedtatt.</span>

### Berørte indikatorer i SSBs sett

Av de 35 endringene gjelder 9 indikatorer i SSBs indikatorsett:

| Nummer | Kategori | Endring |
| --- | --- | --- |
| 2.5.1 | Kombinert | Endret ordlyd |
| 2.5.2 | Kombinert | Endret ordlyd |
| 4.b.1 | Ren global | Endret ordlyd |
| 10.4.2 | Ren global | Endret ordlyd |
| 10.b.1 | Ren global | Endret ordlyd |
| 13.2.1 | Kombinert | Revidert |
| 15.9.1 | Ren global | Revidert |
| 16.1.4 | Kombinert | Endret ordlyd |
| 17.6.1 | Ren global | Endret ordlyd |

For de kombinerte indikatorene må det også vurderes om bruken i det nasjonale settet fortsatt passer. 13.2.1 er en nasjonal tilpasning, så den er særlig viktig å kontrollere. De øvrige 26 endringene gjelder FN-indikatorer som SSB ikke publiserer. [Status](status/index.html) viser utfallet for hver indikator i kolonnen «FN-revisjonen 2025».
""",
     ks=["Er handlingene per utfall riktige, og hvem har ansvaret for hver av dem?",
         "Bør nye nasjonale indikatorer få neste ledige bokstav, og skal bokstaver aldri gjenbrukes?",
         "Er de ni berørte indikatorene fulgt opp, særlig 13.2.1 og 15.9.1, som er revidert?",
         "Skal bruken i det nasjonale settet av 2.5.1, 2.5.2, 13.2.1 og 16.1.4 vurderes på nytt etter revisjonen?"]),
# ------------------------------------------------------------------ 4
dict(nr="4", fil="kapittel-4.md", tittel="Minstekrav til metadata", lag="Veileder",
     sporsmal="Hva må være på plass før en indikator publiseres?",
     figurer=[],
     tekst=r"""
Kapittelet beskriver hvilke metadata som skal følge en indikator på ssb.no. Det bygger på SSBs mal for indikatorbeskrivelse fra oktober 2022, som brukes på [ssb.no/baerekraftsmaalene](https://www.ssb.no/baerekraftsmaalene).

### Hva som publiseres per indikator

Hver indikator vises med fire elementer:

| Element | Innhold |
| --- | --- |
| Tittel | Tittelen fra feltet «Tilgjengelig indikator» |
| Figur eller tabell | Forslag til oppsett tas imot, men publiseringsløsningen støtter ikke alle oppsett |
| Kilde | Lenke til data eller statistikkilde |
| Metadata | Egen boks med feltene under |

### Metadatafeltene

Metadataboksen har 13 felt. Kolonnen til høyre viser omtrent tilsvarende del av FNs metadatastruktur for SDG-indikatorene (SDG-MSD).

| Felt | Innhold | SDG-MSD |
| --- | --- | --- |
| Indikator | Tittel som i FNs indikatorsett eller et definert nasjonalt målepunkt | 0.c |
| Tilgjengelig indikator | Tittel på indikatoren SSB faktisk kan lage. Skal helst være lik «Indikator» | 0.d, 6 |
| Delmål | Tittel på delmålet | 0.b |
| Geografisk dekning | Grunnkrets, kommune, fylke, landet eller annet | 5 |
| Måleenhet | For eksempel prosent, antall eller per 1 000 innbyggere | 2.b |
| Definisjoner | Definisjoner som er nødvendige for å forstå indikatoren, og kort om beregning, eller lenke til dokumentasjon | 2.a, 4.c |
| Forklaring | Hvorfor indikatoren er relevant for delmålet, og om økning eller nedgang er ønsket utvikling | 4.a |
| Tilgjengelige inndelinger | For eksempel kjønn, alder, funksjonsevne, offentlig og privat | 5 |
| Kilde | Data- eller statistikkilde, med lenke | 3.a |
| Statistikkside | Lenke til statistikksiden på ssb.no, med informasjon om neste oppdatering | 3.d |
| Data, tidsserie, siste oppdatering | Årstall eller periode | 5 |
| Frekvens for oppdatering | Årlig, månedlig eller annet | 3.c |
| Metadata er sist oppdatert | Dato | 0.e |

<span class="ks">KS: Koblingen til SDG-MSD er laget for denne veilederen og er omtrentlig. Den bør kontrolleres mot FNs gjeldende metadatamal.</span>

### Minstekrav

<span class="ks">FORSLAG: Minstekravet under er et forslag og er ikke vedtatt.</span>

1. Alle 13 felt skal være fylt ut før indikatoren publiseres.
2. Et felt skal ikke stå tomt eller med «-». Hvis feltet ikke er relevant, skrives det, for eksempel «Ingen inndelinger».
3. «Forklaring» skal si hvilken retning som er ønsket utvikling.
4. Hvis «Tilgjengelig indikator» avviker fra «Indikator», skal «Definisjoner» si hva avviket består i.
5. «Metadata er sist oppdatert» skal ha full dato og endres ved hver revisjon av teksten.
6. Indikatoren skal ha en taksonomivurdering (se under).

### Tilgjengelig indikator og nasjonal spesifisering

Feltene «Indikator» og «Tilgjengelig indikator» er der en nasjonal spesifisering dokumenteres. «Indikator» viser den globale indikatoren eller målepunktet. «Tilgjengelig indikator» viser det SSB faktisk publiserer. Når de to titlene er ulike, er indikatoren et utsnitt av den globale eller tilpasset norske forhold, se [kapittel 2](kapittel-2.md).

### Globale indikatorer

På [ssb.no/sdg](https://www.ssb.no/sdg) har metadataboksen færre felt. Den viser til FNs metadata for de globale indikatorene, i feltet «Globale metadata». Boksen for 4.2.2 har for eksempel inndelinger, kilde, tidsserie og årstall for siste oppdatering av metadata, men ikke forklaring, statistikkside eller frekvens.

Fra versjon 3.4 registrerer arbeidsboka metadata for både globale og nasjonale indikatorer, etter SSBs interne oversikt.

<span class="ks">KS: Skal minstekravet gjelde for rene globale indikatorer, eller er det nok å vise til FNs metadata og oppgi kilde, tidsserie og oppdatering?</span>

### Eksempel: 4.2.b

Metadataboksen for 4.2.b *Andel barnehageansatte med pedagogisk utdannelse* på ssb.no, slik den sto i desember 2026:

| Felt | Verdi | Vurdering mot forslaget |
| --- | --- | --- |
| Indikator | 4.2.b) Andel barnehageansatte med pedagogisk utdannelse | Oppfylt |
| Tilgjengelig indikator | Samme som Indikator | Oppfylt |
| Delmål | 4.2 | Oppfylt |
| Geografisk dekning | Norge | Oppfylt |
| Måleenhet | Prosent | Oppfylt |
| Definisjoner | Skiller mellom lærerutdanning og annen pedagogisk utdanning, med lenke til «Om statistikken» | Oppfylt |
| Forklaring | «-» | Mangler |
| Tilgjengelige inndelinger | «-» | Mangler, eller skal være «Ingen inndelinger» |
| Kilde | Statistikkbanken, tabell 12094 | Oppfylt |
| Statistikkside | Ansatte i barnehage og skole | Oppfylt |
| Data, tidsserie, siste oppdatering | «Se Kilde» | Bør oppgi periode |
| Frekvens for oppdatering | Årlig | Oppfylt |
| Metadata er sist oppdatert | 06.01.2025 | Oppfylt |

Arbeidsboka registrerer at 4.2.b har metadata. Eksempelet viser at registreringen sier at boksen finnes, ikke at alle felt er fylt ut. For 4.2.a *Andel barn som går i barnehage* er det ingen metadataboks, og arbeidsboka registrerer at metadata mangler.

### Taksonomivurdering

Malen har et eget ark for vurdering etter SSBs taksonomi for indikatorer til bærekraftsmålene (Notater 2021/03). Vurderingen har tre deler:

- **Mål:** hvilket delmål indikatoren er relevant for.
- **Kvalitet:** kvalitetsklasse 1, 2 eller 3.
- **Perspektiv:** strategisk prioritering, utviklingsområde, evaluering av tiltak og fordeling.

Kvalitetsklassen registreres i arbeidsboka. Kapittel 5 beskriver vurderingen.

### Slik vises metadata i status

Status bruker registreringen i arbeidsboka, etter SSBs interne oversikt. En kombinert indikator regnes som publisert med metadata bare hvis metadata er på plass både som global og som nasjonal indikator.

| I status | Betyr | Indikatorer |
| --- | --- | --- |
| Publisert med metadata | Publisert, og metadata er på plass | 178 |
| Publisert, metadata mangler | Publisert, men metadata mangler, helt eller delvis | 74 |

Tallene er indikatornumre i settet (252). De 18 nasjonale indikatorene som ikke er publisert, er ikke med.

Status kontrollerer ikke innholdet i boksene.

### Mal til utfylling

```text
Indikator:
Tilgjengelig indikator:
Delmål:
Geografisk dekning:
Måleenhet:
Definisjoner:
Forklaring:
Tilgjengelige inndelinger:
Kilde:
Statistikkside:
Data, tidsserie, siste oppdatering:
Frekvens for oppdatering:
Metadata er sist oppdatert:
```
""",
     ks=["Er beskrivelsen av malen og de 13 feltene riktig, og er malen fra oktober 2022 fortsatt den som gjelder?",
         "Bør minstekravet vedtas slik det er foreslått, og hvem vedtar det: SSB eller arbeidsgruppen?",
         "Skal minstekravet også gjelde rene globale indikatorer?",
         "Bør arbeidsboka registrere om alle felt er fylt ut, og ikke bare om metadataboksen finnes?",
         "Er koblingen til FNs metadatastruktur (SDG-MSD) riktig?",
         "Hvor skal fag levere ferdig utfylte metadata, og hvem publiserer dem?"]),
# ------------------------------------------------------------------ 5
dict(nr="5", fil="kapittel-5.md", tittel="Vurdere en indikator", lag="Veileder",
     sporsmal="Hvordan klassifiseres og vurderes en indikator?",
     figurer=[],
     tekst=r"""
Kapittelet beskriver hvordan en indikator klassifiseres etter SSBs taksonomi for indikatorer til bærekraftsmålene, og hvordan vurderingen føres i fanen Vurdering i arbeidsboka.

<span class="ks">Klassifiseringen skal gjøres av departementene og fagmiljøene. Det som står i arbeidsboka i dag, er arbeidsgrunnlag: kvalitetsklasser og enkelte perspektivfelt er overført fra indikatorrapporten, og resten er satt sammen med KI. Ingenting av det er en vedtatt vurdering.</span>

### Taksonomien

SSB utviklet taksonomien på oppdrag fra KS, i samarbeid med et utvalg kommuner og fylker høsten 2020. Den er beskrevet i [SSB Notater 2021/03](https://www.ssb.no/natur-og-miljo/artikler-og-publikasjoner/taksonomi-for-klassifisering-av-indikatorer-til-baerekraftsmalene) og på engelsk i [Documents 2021/11](https://ssb.no/en/natur-og-miljo/artikler-og-publikasjoner/a-taxonomy-for-indicators-related-to-the-sustainable-development-goals). Kommunene er de primære brukerne, men taksonomien er generisk og kan brukes på nasjonalt nivå.

Taksonomien har tre dimensjoner:

| Dimensjon | Spørsmål | Hva som registreres | Kolonner i Vurdering |
| --- | --- | --- | --- |
| Mål | Hva handler indikatoren om? | Delmål (minst ett, kan være flere) og trippel bunnlinje: menneske, miljø, økonomi (flere kan gjelde) | B–C, AQ, AR–AT |
| Perspektiv | Hva brukes indikatoren til? | Minst ett av fire: strategisk prioritering, utviklingsområde, evaluering og fordeling | AU–BA |
| Kvalitet | Hvor brukbar er indikatoren til formålet? | Nøyaktig én kvalitetsklasse, med begrunnelse | BB–BM |

### Perspektiv

| Perspektiv | Verdier |
| --- | --- |
| Strategisk prioritering | Delområdene i Meld. St. 35 (2024–2025), kap. 4–7, for eksempel 4.1 Livskvalitet og folkehelse og 5.1 Klimatilpasning, sikkerhet og beredskap. Listen kan utvides |
| Utviklingsområde | 14 områder: natur og miljø, bebyggelse, vann og søppel, transport, energi, økonomi, næring, arbeid/sysselsetting, oppvekst og utdanning, kultur, helse, sosial og velferd, trygghet og beredskap, styring og demokrati, digitalisering |
| Evaluering | Hvor i resultatkjeden indikatoren måler: innsatsfaktorer, aktiviteter, resultater, brukereffekter eller samfunnseffekter |
| Fordeling | Tidsintervall, laveste geografiske nivå (land, fylke, kommune, under kommunenivå) og sosioøkonomisk gruppe |

Notatet peker på at leddene i resultatkjeden kan være vanskelige å skille. Det åpner for å slå dem sammen til fire ledd (innsatsfaktor, produkt eller tjeneste, brukereffekt, samfunnseffekt) eller to (innsats og resultat).

Perspektivet påvirker kvaliteten. Samme indikator kan være god til ett formål og svak til et annet. Bestem derfor perspektivet før kvaliteten vurderes.

### Kvalitetsklasser

| Klasse | Betyr | Hva som fylles ut |
| --- | --- | --- |
| 1 | Indikatoren kan vurderes mot de europeiske kvalitetskriteriene (ESS) | Alle fem kriterier: relevans, nøyaktighet, aktualitet, sammenheng og sammenlignbarhet, tilgjengelighet og klarhet. Skala: god, tilfredsstillende, svak eller ikke vurdert |
| 2 | Indikatoren er under utvikling, under planlegging av utvikling eller uklar | Tilstand og forventet tid |
| 3 | Indikatoren kan ikke lages nå | Hva som mangler: data, metode eller et målbart begrep |

En indikator har nøyaktig én klasse på et gitt tidspunkt. Skalaen for ESS-kriteriene er arbeidsbokas forslag. Taksonomien angir ikke skala.

### Slik vurderes en indikator

1. **Finn raden.** Fanen Vurdering har én rad per indikator og delmål. Globale indikatorer står først, og nasjonale varianter står rett under.
2. **Mål.** Kontroller delmålet. Før opp andre delmål indikatoren belyser, og kryss av for trippel bunnlinje.
3. **Perspektiv.** Velg minst ett av de fire perspektivene. Bruk nedtrekkslistene.
4. **Kvalitet.** Velg klasse og fyll ut feltene for klassen. Felt som ikke gjelder klassen, blir grå.
5. **Samlet vurdering.** Sett samlet relevans for Norge (høy, middels, lav eller ikke relevant) og anbefaling (beholde global indikator, tilpasse nasjonalt, supplere med nasjonal, erstatte med nasjonal, utgå eller avklares). Skriv begrunnelse, hvem som har vurdert og dato. Dette er tillegg i arbeidsboka og ikke en del av taksonomien.
6. **Kontroll.** Kolonne G viser «OK» når raden oppfyller minstekravet, og ellers hva som mangler.

Kontrollen i kolonne G sjekker at:

- raden har SDG-mål
- minst én bunnlinje er valgt
- minst ett perspektiv er fylt ut
- kvalitetsklasse er satt
- klasse 1 har vurdering av alle fem ESS-kriterier, og at ESS-feltene bare er fylt ut i klasse 1
- klasse 2 har tilstand
- klasse 3 har minst én mangel

### Status for vurderingen

| Del | Status i arbeidsboka (versjon 3.6) |
| --- | --- |
| Kvalitetsklasse | Satt for nasjonale indikatorer og forslag, overført fra indikatorrapporten. Ikke satt for globale indikatorer |
| Perspektiv | Fylt ut for 20 nasjonale indikatorer, overført fra indikatorrapporten |
| Trippel bunnlinje og andre delmål | Ikke fylt ut |
| ESS-kriterier, samlet relevans og anbefaling | Ikke fylt ut |

Av de 230 unike forslagene som ikke er etablert, er 16 i klasse 1, 74 i klasse 2 og 131 i klasse 3. 9 har ingen klasse. [Status](status/index.html) viser hvor mye som er klassifisert, og lar deg filtrere indikatorene etter taksonomien.

### KS og kommunene

KS bruker taksonomien i Bærekraftsindikatorbanken. KS har klassifisert sju indikatorsett med rundt 1 100 indikatorer. Et funn var at svært mange indikatorer måler lett målbare resultater og svært få måler samfunnseffekt. KS har også en Excel-mal som kommunene kan bruke til å klassifisere egne indikatorer. Arbeidsboka har de 32 indikatorene KS anbefaler, med KS' klassifisering, i fanen KS anbefalte indikatorer.

Se [KS: Indikatorer og taksonomi](https://www.ks.no/fagomrader/barekraftsmalene/maling-kartlegging-og-analyse-av-barekraft/indikatorer-og-taksonomi/).
""",
     ks=["Hvem skal klassifisere indikatorene: departementene, fagseksjonene i SSB eller arbeidsgruppen?",
         "Hvilket perspektiv skal legges til grunn når kvaliteten vurderes nasjonalt?",
         "Skal de globale indikatorene få kvalitetsklasse?",
         "Skal evaluering brukes med fem ledd, eller slås sammen til fire eller to?",
         "Er skalaen for ESS-kriteriene (god, tilfredsstillende, svak, ikke vurdert) og listen over anbefalinger riktig?",
         "Skal samlet relevans og anbefaling være med, når de ikke er en del av taksonomien?"]),
# ------------------------------------------------------------------ 6
dict(nr="6", fil="kapittel-6.md", tittel="Prosess for endringer", lag="Veileder",
     sporsmal="Hvordan kommer en endring inn i listen?",
     figurer=[],
     tekst=UNDER_ARBEID + r"""
Ingen indikator legges til eller fjernes uten vedtak i arbeidsgruppen. Kapittelet skal beskrive den årlige syklusen fra kildene kommer inn til status er oppdatert.

**Dette kommer:**

- Kildene inn: FNs liste, statistikkvedlegget, indikatorrapporten og SSBs indikatorliste.
- Vurdering med taksonomien, forslag til endring og vedtak i arbeidsgruppen.
- Publisering på ssb.no.
- Oppdatering av status med [oppdateringssiden](oppdater/index.html).
- Figurene «Årssyklusen» og «Kildene bak status».

Eurostats årlige gjennomgang av EUs indikatorsett er en mulig mal for prosessen.
""",
     ks=["Finnes det faste tidspunkter i året, for eksempel knyttet til statsbudsjettet, VNR eller FNs databaseoppdatering?",
         "Hvem foreslår endringer, og hvordan kommer forslaget til arbeidsgruppen?"]),
# ------------------------------------------------------------------ 7
dict(nr="7", fil="kapittel-7.md", tittel="Presentasjon på ssb.no", lag="Veileder",
     sporsmal="Hvordan vises en indikator for publikum?",
     figurer=[],
     tekst=UNDER_ARBEID + r"""
SSB har to sider for indikatorene: [nasjonale indikatorer](https://www.ssb.no/baerekraftsmaalene) og [globale indikatorer](https://www.ssb.no/sdg). Kapittelet skal beskrive hvordan en indikatorblokk er bygd opp.

Kapittelet skrives sammen med kommunikasjonsavdelingen og holdes kort inntil videre.
""",
     ks=["Skal kapittelet skrives nå, eller vente til det er avklart med kommunikasjonsavdelingen?"]),
# ------------------------------------------------------------------ 8
dict(nr="8", fil="kapittel-8.md", tittel="Koblinger til andre rammeverk og politikk", lag="Veileder",
     sporsmal="Hvor møter indikatorene andre indikatorsett og norsk politikk?",
     figurer=[],
     tekst=UNDER_ARBEID + r"""
Arbeidsboka kobler indikatorene til fire andre rammeverk og 23 politiske initiativ. 105 av 251 FN-indikatorer finnes også i minst ett av GBF, Eurostats SDG-sett eller Beyond GDP.

!!! warning "Forbehold"
    Koblingene til GBF og Eurostat er vurdert av KI og ikke kvalitetssikret. Koblingene til politiske initiativ er tematiske vurderinger på delmålsnivå. De sier ikke at initiativet bruker indikatoren.

**Dette kommer:**

- Rammeverkene: naturavtalens overvåkingsrammeverk (GBF), Eurostats SDG-indikatorer, FNs ekspertgruppe for Beyond GDP og sveitsiske MONET 2030 (bare som inspirasjon).
- De politiske initiativene, nasjonalt og regionalt, og fylkeseksemplene.
- Hva koblingene kan brukes til, og hva de ikke kan brukes til.
""",
     ks=["Hvem skal kvalitetssikre koblingene til GBF og Eurostat?",
         "Hører de politiske initiativene hjemme i veilederen, eller bare i arbeidsboka?"]),
]

TILLEGG = [
# ------------------------------------------------------------------ A
dict(nr="A", fil="tillegg-a.md", tittel="Arbeidsboka", lag="Vedlegg",
     sporsmal="Hva inneholder arbeidsboka, og hvordan er den bygd opp?",
     figurer=[],
     tekst=r"""
Grunnlaget for status og veilederen er arbeidsboka «Bærekraftsindikatorer – all informasjon», versjon 3.6 (21.12.2026). Den har 18 faner. Vurdering er hovedarket. De andre fanene er grunnlag og oppsummeringer.

Arbeidsboka ligger ikke i repoet, fordi den inneholder kontaktpersoner og interne lenker. Den rensede indikatorlisten ligger i [data](data/indikatorer.csv).

| Fane | Innhold | Omfang |
| --- | --- | --- |
| Veiledning | Bruk av malen, fargekoder, telling og forklaring av fanene | – |
| Versjonslogg | Endringer per versjon, nyeste øverst | Fra versjon 3.0 |
| Vurdering | Én rad per indikator og delmål, i kolonnegruppene Identifikasjon, Kontroll, Indikatorrapport, Publisering SSB, Indikatorliste SSB (SharePoint), Andre rammeverk, Mål, Perspektiv, Kvalitet og Samlet vurdering. Data starter i rad 4 | 748 rader |
| Oversikt | Tellinger per bærekraftsmål, som formler mot Vurdering, inkludert unike indikatorer | 17 mål |
| Publisering ssb.no | Publiseringsstatus per indikatornummer og avstemming av tellingene mot ssb.no og intern oversikt | 255 numre |
| Strategiske prioriteringer | Prioriteringer og tiltak fra Meld. St. 40, Meld. St. 35 og VNR 2026 | 383 rader |
| Status Meld. St. 35 | Måloppnåelse og utvikling som tekst | 169 delmål, 126 vurdert i meldingen |
| Ikke nådd – delmål | Delmål der Norge ikke når målet, er nær eller har negativ utvikling | 75 delmål |
| Utfordringer – mål | Hovedutfordringer per mål fra Meld. St. 35 og VNR 2026 | 17 mål |
| Politiske initiativ | Initiativ koblet til delmål | 23 initiativ, 11 fylkeseksempler |
| GBF | Indikatorer i naturavtalens overvåkingsrammeverk | 375 rader |
| Eurostat EU SDG | EUs SDG-indikatorsett | 145 rader, 111 unike |
| Beyond GDP | Foreslåtte indikatorer fra FNs ekspertgruppe | 31 rader, 15 med SDG-kode |
| MONET 2030 | Sveits' indikatorsystem, bare som inspirasjon | 117 rader |
| Indikatorliste SharePoint | SSBs liste over globale indikatorer, eksportert 10.12.2026 | – |
| KS anbefalte indikatorer | Indikatorene KS anbefaler i Bærekraftsindikatorbanken, koblet til delmål | 32 indikatorer |
| Eksempler og Lister | Eksempelrader og verdier til nedtrekkslistene | – |

**Fargekoder i Vurdering:** grønn er en global indikator som finnes i Statistical Annex 2026. Blå er en rad fra den nasjonale indikatorrapporten. Lilla er en indikator der FHI er nasjonal produsent.

Status bruker fanene Vurdering, Status Meld. St. 35, Strategiske prioriteringer og KS anbefalte indikatorer. Fanene Ikke nådd og Utfordringer brukes ikke.
""",
     ks=["Hva skal arbeidsboka hete i veilederen? Dokumentasjonsrapporten bruker et annet filnavn enn arbeidsboka som er i bruk.",
         "Hvem eier arbeidsboka, og hvor ligger gjeldende versjon?"]),
# ------------------------------------------------------------------ B
dict(nr="B", fil="tillegg-b.md", tittel="Slik er grunnlaget laget", lag="Vedlegg",
     sporsmal="Hvordan ble arbeidsboka bygd opp?",
     figurer=[],
     tekst=r"""
Arbeidsboka ble bygd i ni steg i desember 2026. Hvert steg bygger på det forrige. Dokumentasjonsrapporten er datert 9.12.2026, og steg 9 kom 10.12.2026.

| Steg | Hva ble gjort | Resultat |
| --- | --- | --- |
| 1 | Mal for SSBs taksonomi i Excel | Arket Vurdering med kolonner for perspektiv, utviklingsområde, kvalitetsklasse, samlet relevans, anbefaling og kontroll |
| 2 | FNs indikatorliste og Statistical Annex 2026 | Alle FN-indikatorer etter siste revisjon. De som er med i Statistical Annex, er merket grønne |
| 3 | Strategiske prioriteringer | Prioriteringer fra Meld. St. 40, Meld. St. 35 og VNR 2026, og lister over delmål Norge ikke når |
| 4 | Strategiske mål | Nedtrekkslisten for strategisk prioritering bygger på Meld. St. 35 |
| 5 | Status fra Meld. St. 35 | Måloppnåelse og utvikling for de 126 delmålene meldingen vurderer, lest av symbolene i PDF-en. De 43 delmålene med bokstav skulle vurderes i VNR 2026 |
| 6 | Indikatorrapporten for de nasjonale indikatorene | Nasjonale indikatorer, nasjonale spesifiseringer og 236 forslag som ikke er etablert |
| 7 | Andre rammeverk | Én fane per rammeverk: GBF, Eurostat EU SDG, Beyond GDP og MONET 2030 |
| 8 | Politiske initiativ | 23 initiativ koblet til delmål, nasjonalt og regionalt |
| 9 | SSBs indikatorliste i SharePoint | Koblet på de globale radene og sammenlignet med gjeldende FN-liste: 216 uendret, 19 endret ordlyd, 9 revidert, 3 erstattet, 4 nye mangler |

Open SDG ble ikke brukt som kilde, fordi indikatorene der ikke er identiske med FNs liste.

### Fra arbeidsbok til status

Status bygger bare på fanen Vurdering. [Oppdateringssiden](oppdater/index.html) leser fanen i nettleseren, tar ut kontaktpersoner, saksnumre, interne lenker og arbeidsnotater, og lager [indikatorlisten](data/indikatorer.csv) som status henter. Det samme kan gjøres med Python-skriptet i repoet.
""",
     ks=["Er beskrivelsen av stegene riktig og fullstendig?"]),
# ------------------------------------------------------------------ C
dict(nr="C", fil="tillegg-c.md", tittel="Kvalitetskontroll og forbehold", lag="Vedlegg",
     sporsmal="Hva er kontrollert, og hva kan vi ikke stole helt på?",
     figurer=[],
     tekst=r"""
Alle tall i arbeidsboka er formler eller hentet direkte fra kildene.

### Kontroller som er gjort

- Formlene er regnet om etter hver versjon: 2 776 formler og ingen feilverdier.
- Tellingene i Oversikt bruker én betingelse per klasse, slik at ingen rader telles dobbelt.
- Status fra Meld. St. 35 er lest av symbolene i PDF-en, ikke tolket fra tekst.
- Utfordringene fra VNR 2026 er kontrollert setning for setning: alle 108 setningene står i regjeringens avsnitt, ingen i sivilsamfunnets vurderinger.
- Kildene til de politiske initiativene ble åpnet og kontrollert 9.12.2026. Påstander som ikke kunne bekreftes, er tatt ut eller merket.
- Oppdateringssiden og Python-skriptet gir identiske datafiler fra samme arbeidsbok.

### Forbehold

- Koblingene til GBF (der kilden ikke markerer SDG) og Eurostat er vurdert av KI og bør kvalitetssikres. Samsvar er merket «Lik» eller «Nær».
- Koblingene til politiske initiativ er i hovedsak tematiske vurderinger på delmålsnivå. De sier ikke at initiativet bruker indikatoren.
- MONET 2030 er bare koblet på delmålsnivå, som inspirasjon.
- To indikatornavn i Beyond GDP er avkortet i kilden og merket «[…]».
- Integreringsmeldinga, Industrimeldingen og Perspektivmeldingen er hentet fra Meld. St. 35 og ikke statuskontrollert separat.
- Fylkeseksemplene er ikke en fullstendig oversikt.
- SSBs indikatorliste i SharePoint er ikke oppdatert etter revisjonen i 2025. Publiseringsstatus for globale indikatorer kan derfor være utdatert.
""",
     ks=["Mangler det forbehold som brukerne av status bør kjenne til?"]),
# ------------------------------------------------------------------ D
dict(nr="D", fil="tillegg-d.md", tittel="Begreper", lag="Vedlegg",
     sporsmal="Hva betyr ordene vi bruker?",
     figurer=[],
     tekst=r"""
| Begrep | Betydning |
| --- | --- |
| Bærekraftsmål | Ett av de 17 målene i Agenda 2030 |
| Delmål | Ett av de 169 konkrete målene under de 17 bærekraftsmålene, nummerert som 1.2 |
| Indikator | En måling som følger utviklingen for et delmål, nummerert som 1.2.2 |
| Global indikator | Indikator fra FNs globale indikatorrammeverk |
| Nasjonal spesifisering | Utsnitt eller nasjonal tilpasning av en global indikator, med samme nummer. Arbeidsboka kaller radene «nasjonal variant (gjenbruk)» og beskriver forholdet i kolonnen «Forhold til global indikator» |
| Tellenøkkel | Arbeidsbokas nøkkel for unik indikator. For globale indikatorer bygger den på UNSD-koden. Status teller i stedet per indikatornummer |
| Nasjonal indikator | Egen norsk indikator for et delmål, med bokstav som 1.2.a |
| Forslag | Indikator foreslått i Meld. St. 40 som ikke er etablert |
| Målepunkt | Det Meld. St. 40 foreslår å måle for et delmål. SSB lager indikatorene som svarer til målepunktene |
| Statistical Annex | Statistikkvedlegget SSB lager til Norges frivillige rapport til FN (VNR) |
| VNR | Voluntary National Review, Norges frivillige rapport til FN om oppfølgingen av målene |
| Custodian agency | FN-organisasjonen som har ansvaret for en global indikator |
| Tier-klassifisering | FNs inndeling av globale indikatorer etter hvor godt data finnes globalt |
| Kvalitetsklasse | Klasse 1–3 i taksonomien: hvor brukbar en indikator er til formålet |
| Taksonomien | SSBs klassifisering av indikatorer etter mål, perspektiv og kvalitet (Notater 2021/03) |
| Arbeidsgruppen | Arbeidsgruppen for bærekraftsindikatorer, som vedtar endringer i listen |
| Status | Metainformasjon om indikatorene: publisering, metadata, samsvar med FN og kvalitet. Ikke måloppnåelse |
""",
     ks=["Er definisjonene riktige, og mangler det begreper?"]),
]

KILDER = r"""
- [FNs globale indikatorrammeverk og IAEG-SDGs](https://unstats.un.org/sdgs/), med [2025 Comprehensive Review](https://unstats.un.org/sdgs/iaeg-sdgs/2025-comprehensive-review/) og [tier-klassifiseringen](https://unstats.un.org/sdgs/iaeg-sdgs/tier-classification).
- [SDMX for SDG-indikatorene](https://unstats.un.org/sdgs/iaeg-sdgs/sdmx-working-group/): datastruktur (DSD) og metadatastruktur (MSD).
- [Eurostat: EUs SDG-indikatorer](https://ec.europa.eu/eurostat/web/sdi).
- [UNECE: CES Road Map on Statistics for SDGs, 2. utgave](https://unece.org/statistics/publications/CES-roadmap-sdg-2), 2021.
- Meld. St. 40 (2020–2021) *Mål med mening*.
- [Meld. St. 35 (2024–2025)](https://www.regjeringen.no/no/dokumenter/meld.-st.-35-20242025/id3110260/).
- [Oppfølging av berekraftsmåla i Noreg](https://www.regjeringen.no/no/dokumenter/oppfolging-av-berekraftsmala-i-noreg/id3174026/), vedlegg til statsbudsjettet.
- [SSB: Nasjonale indikatorer](https://www.ssb.no/baerekraftsmaalene) og [globale indikatorer](https://www.ssb.no/sdg).
- [SSB: Nasjonale indikatorer til FNs bærekraftsmål](https://www.ssb.no/baerekraftsmaalene/artikler/nasjonale-indikatorer-til-fns-baerekraftsmal), 6.12.2023.
- [SSB: Globale indikatorer for bærekraft](https://www.ssb.no/sdg/artikler-og-publikasjoner/globale-indikatorer-for-baerekraft), 13.7.2021. Tallene på siden (231 indikatorer, 99 hos SSB) er utdaterte.
- [Regjeringen: Bærekraftsmålene og Agenda 2030](https://www.regjeringen.no/no/tema/utenrikssaker/utviklingssamarbeid/bkm_agenda2030/id2510974/), oppdatert 13.11.2025.
- [SSB: Statistikkvedlegg til VNR 2026](https://www.ssb.no/natur-og-miljo/forurensning-og-klima/artikler/sustainable-development-goals.indicators-for-norway), Rapporter 2026/16.
- [SSB: Taksonomi for klassifisering av indikatorer til bærekraftsmålene](https://www.ssb.no/natur-og-miljo/artikler-og-publikasjoner/taksonomi-for-klassifisering-av-indikatorer-til-baerekraftsmalene), Notater 2021/03.
- [KS: Måling, kartlegging og analyse av bærekraft](https://www.ks.no/fagomrader/barekraftsmalene/maling-kartlegging-og-analyse-av-barekraft/).
- SSB: Mal for indikatorbeskrivelse, oktober 2022. Intern.
- [KS: Indikatorer og taksonomi](https://www.ks.no/fagomrader/barekraftsmalene/maling-kartlegging-og-analyse-av-barekraft/indikatorer-og-taksonomi/) og [Dette er taksonomien](https://www.ks.no/fagomrader/barekraftsmalene/maling-kartlegging-og-analyse-av-barekraft/dette-er-taksonomien/).
- [SSB: Bærekraftsmål 4 God utdanning, nasjonale indikatorer](https://www.ssb.no/baerekraftsmaalene/god-utdanning), brukt som eksempel på metadataboksen.
- Arbeidsboka «Bærekraftsindikatorer – all informasjon» (10.12.2026) og dokumentasjonsrapporten for indikatorsettet (9.12.2026). Interne.
"""
