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

Hvert bærekraftsmål har flere delmål. For å følge med på utviklingen vedtok FN i 2017 et globalt indikatorrammeverk. Etter revisjonen i 2025 har rammeverket 234 unike indikatorer.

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

For noen globale indikatorer er det også laget en nasjonal spesifisering, for eksempel en avgrensning som passer bedre for norske forhold. Spesifiseringen har samme nummer som den globale indikatoren og regnes som samme indikator.

### SSBs indikatorsett

SSBs indikatorsett består av 253 indikatorer. Hver indikator telles én gang:

| Kategori | Antall | Forklaring |
| --- | --- | --- |
| Ren global | 26 | Global indikator som SSB publiserer, uten nasjonal spesifisering |
| Kombinert | 77 | Global indikator med nasjonal spesifisering |
| Ren nasjonal | 150 | Nasjonal indikator med bokstav |

I eksempelet over er 3.5.2 en ren global indikator, og 3.5.a og 3.5.b er rene nasjonale. 3.5.1 publiseres ikke av SSB og er ikke med i settet.

I tillegg er 236 indikatorer foreslått i Meld. St. 40 uten at de er etablert. For mange av dem mangler det data, metode eller et målbart begrep.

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

FN gjennomgår indikatorlisten hvert femte år og gjør mindre justeringer årlig. Etter revisjonen i 2025 må 35 indikatorer i FN-listen følges opp. 8 av dem er i SSBs indikatorsett. Kapittel 3 beskriver hvordan endringene håndteres.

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
         "Er beskrivelsen av nasjonal spesifisering dekkende, og er «nasjonal spesifisering» det rette begrepet?",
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
Kapittelet beskriver kategoriene i SSBs indikatorsett og reglene for hvordan indikatorene telles. Det samme regelsettet brukes i [status](status/index.html).

### Tre kategorier

SSBs indikatorsett har 253 indikatorer, fordelt på tre kategorier:

| Kategori | Antall | Eksempel |
| --- | --- | --- |
| Ren global | 26 | 3.5.2 Alkoholforbruk per innbygger (15 år og eldre) |
| Kombinert | 77 | 3.7.2 Fødselstall blant unge jenter. Nasjonal spesifisering: 15–19 år |
| Ren nasjonal | 150 | 3.5.a Omsetning av alkoholholdige drikkevarer per innbygger |

**Ren global indikator.** En indikator fra FNs globale rammeverk som SSB publiserer, uten nasjonal spesifisering. Den har FNs nummer og følger FNs definisjon så langt dataene tillater.

**Kombinert indikator.** En global indikator der SSB publiserer en nasjonal spesifisering. Den globale indikatoren og spesifiseringen har samme nummer og telles som én indikator. 71 av de 77 kombinerte indikatorene har én spesifisering. Fire har to, og to har tre (1.2.2 og 1.3.1).

**Ren nasjonal indikator.** En indikator som SSB har etablert på grunnlag av målepunktene i Meld. St. 40 (2020–2021). Den finnes ikke i FNs liste. Nummeret består av delmålet og en bokstav, for eksempel 3.5.a.

### Nasjonal spesifisering

En nasjonal spesifisering er en tilpasning av en global indikator til norske forhold eller til tilgjengelig statistikk. På ssb.no beskrives dette som indikatorer som ligger tett opp mot de offisielle, men er tilpasset norske forhold og tilgjengelig grunnlagsstatistikk.

Spesifiseringene i settet er av ulike slag. Inndelingen under er laget for denne veilederen og er ikke en offisiell klassifisering:

| Slag | Eksempel | Global indikator | Nasjonal spesifisering |
| --- | --- | --- | --- |
| Avgrensning | 3.7.2 | Fødselstall blant jenter 10–14 år og 15–19 år | Bare 15–19 år |
| Norsk statistikkbegrep | 1.2.2 | Fattigdom etter nasjonale definisjoner | Vedvarende lavinntekt |
| Fra land til Norge | 1.5.3 | Antall land som vedtar nasjonale strategier for katastroferisiko | Om Norge har gjennomført en slik strategi |
| Nærliggende mål | 3.6.1 | Dødelighet i trafikkulykker | Drepte og hardt skadde i trafikkulykker |

Skillet mot en ren nasjonal indikator er at spesifiseringen måler det samme som den globale indikatoren, bare tilpasset. En ren nasjonal indikator måler noe FNs liste ikke har for delmålet.

<span class="ks">KS: Grensen mellom spesifisering og egen nasjonal indikator er ikke alltid tydelig. Eksempler å vurdere er 3.6.1 (dødelighet mot drepte og hardt skadde) og 1.3.1 (sosiale velferdsordninger mot alderspensjon og sosialhjelp).</span>

### Regler for telling

1. Hver indikator telles én gang, etter nummer.
2. En global indikator med nasjonal spesifisering telles som én kombinert indikator.
3. Flere rader med samme nummer telles én gang. 1.2.2 står for eksempel fire ganger i arbeidsboka, og 4.1.a to ganger.
4. Noen FN-indikatorer står under flere delmål med ulike nummer, for eksempel 1.5.3, 11.b.1 og 13.1.2. FN teller dem én gang hver i listen over 251 indikatornummer, og én gang samlet blant de 234 unike. I SSBs indikatorsett telles hvert nummer.
5. En global indikator er med i settet bare hvis SSB publiserer den, helt eller delvis, eller hvis den har en nasjonal spesifisering.
6. Rader som ikke passer i reglene, holdes utenfor til de er avklart.

### Fra arbeidsbok til indikatorsett

Arbeidsboka har én rad per indikator og type. Tabellen viser hvordan radene blir til indikatorer i settet. Arbeidsboka kaller spesifiseringene «nasjonal variant».

| Radtype i arbeidsboka | Rader | I indikatorsettet |
| --- | --- | --- |
| Global, inkludert 2 tematiske (UNESCO) | 253 | 26 rene globale og 77 kombinerte. 150 publiseres ikke av SSB og er utenfor settet |
| Nasjonal variant | 87 | 85 rader gir spesifiseringene til de 77 kombinerte. 2 rader må avklares |
| Nasjonal | 159 | 150 rene nasjonale. 8 rader må avklares, og 4.1.a står to ganger |
| Forslag, ikke etablert | 236 | Utenfor settet. Vises som antall |
| Henvisning | 13 | Utenfor settet |

<span class="ks">KS: Ti rader passer ikke i reglene og er holdt utenfor til de er avklart: seks nasjonale indikatorer uten nummer, to nasjonale indikatorer med globalt nummer (3.4.1 for kvinner og for menn) og to nasjonale spesifiseringer uten tilsvarende global indikator (17.19.2.a og b). Status viser dem under «Om dataene».</span>

### Kategoriene i status

Status viser kategoriene som tre ringer i hjulet: rene globale innerst, kombinerte i midten og rene nasjonale ytterst. Tabellen og filteret bruker de samme kategoriene. Tellingen følger reglene over, slik at tallene i status og i denne veilederen er de samme.
""",
     ks=["Er inndelingen i rene globale, kombinerte og rene nasjonale riktig, og stemmer 253 med fagets egen telling?",
         "Er definisjonen av nasjonal spesifisering dekkende, og er grensen mot ren nasjonal indikator riktig trukket?",
         "Er inndelingen av spesifiseringene (avgrensning, norsk statistikkbegrep, fra land til Norge, nærliggende mål) nyttig, eller bør den tas ut?",
         "Skal FN-indikatorer som står under flere delmål (som 1.5.3, 11.b.1 og 13.1.2) telles én gang per nummer, slik regel 4 sier?",
         "Hvorfor står enkelte spesifiseringer to ganger med samme navn (1.2.2, 3.a.1, 17.8.1), og 4.1.a to ganger som nasjonal indikator? Er det dubletter?",
         "2.5.1 har en rad for nasjonal variant uten navn. Skal den være der?",
         "Skal 3.4.1 for kvinner og for menn regnes som nasjonale spesifiseringer, slik at 3.4.1 blir kombinert?",
         "Skal 17.19.2.a og 17.19.2.b regnes som rene nasjonale indikatorer?",
         "Hva skal skje med de seks nasjonale indikatorene uten nummer?"]),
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
| Nasjonal spesifisering | Samme nummer som den globale indikatoren | 3.7.2 |

Delmål med bokstav (som 3.a) er FNs delmål om virkemidler for gjennomføring. De må ikke forveksles med nasjonale indikatorer: 1.a.2 er en global indikator under delmål 1.a, mens 1.2.a er en nasjonal indikator under delmål 1.2.

Noen FN-indikatorer står under flere delmål, med ulike nummer. Et eksempel er 1.5.3, 11.b.1 og 13.1.2. Se regel 4 i [kapittel 2](kapittel-2.md).

<span class="ks">KS: Det finnes ikke en skrevet regel for hvilken bokstav en ny nasjonal indikator får, eller om en bokstav kan gjenbrukes når en indikator tas ut. Forslag: Nye indikatorer får neste ledige bokstav under delmålet, og bokstaver gjenbrukes ikke.</span>

### Når FN endrer listen

FN gjennomgår indikatorlisten grundig hvert femte år og gjør mindre justeringer hvert år. Ved revisjonen i 2025 ble SSBs liste sammenlignet tekst for tekst med FN-listen. Resultatet:

| Utfall | Antall | Hva gjøres |
| --- | --- | --- |
| Uendret | 216 | Ingenting |
| Endret ordlyd | 19 | Navnet oppdateres i arbeidsboka og på ssb.no |
| Revidert | 9 | Definisjon og beregning kontrolleres mot FNs metadata |
| Erstattet, samme nummer | 3 | Behandles som ny indikator. Opplysningene om den gamle gjelder ikke |
| Ny, mangler i arbeidsboka | 4 | Det vurderes om den kan lages, og den legges inn i arbeidsboka |

<span class="ks">FORSLAG: Handlingene i høyre kolonne er et forslag og er ikke vedtatt.</span>

### Berørte indikatorer i SSBs sett

Av de 35 endringene gjelder 8 indikatorer i SSBs indikatorsett:

| Nummer | Kategori | Endring |
| --- | --- | --- |
| 2.5.1 | Kombinert | Endret ordlyd |
| 2.5.2 | Kombinert | Endret ordlyd |
| 4.b.1 | Ren global | Endret ordlyd |
| 10.4.2 | Ren global | Endret ordlyd |
| 10.b.1 | Ren global | Endret ordlyd |
| 13.2.1 | Kombinert | Revidert |
| 16.1.4 | Kombinert | Endret ordlyd |
| 17.6.1 | Ren global | Endret ordlyd |

For de kombinerte indikatorene må det også vurderes om den nasjonale spesifiseringen fortsatt passer. De øvrige 27 endringene gjelder FN-indikatorer som SSB ikke publiserer. [Status](status/index.html) viser utfallet for hver indikator i kolonnen «FN-revisjonen 2025».
""",
     ks=["Er handlingene per utfall riktige, og hvem har ansvaret for hver av dem?",
         "Bør nye nasjonale indikatorer få neste ledige bokstav, og skal bokstaver aldri gjenbrukes?",
         "Er de åtte berørte indikatorene fulgt opp, særlig 13.2.1, som er revidert?",
         "Skal nasjonale spesifiseringer under 2.5.1, 2.5.2, 13.2.1 og 16.1.4 vurderes på nytt etter revisjonen?"]),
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

Feltene «Indikator» og «Tilgjengelig indikator» er der en nasjonal spesifisering dokumenteres. «Indikator» viser den globale indikatoren eller målepunktet. «Tilgjengelig indikator» viser det SSB faktisk publiserer. Når de to titlene er ulike, er indikatoren en kombinert indikator, se [kapittel 2](kapittel-2.md).

### Globale indikatorer

På [ssb.no/sdg](https://www.ssb.no/sdg) har metadataboksen færre felt. Den viser til FNs metadata for de globale indikatorene, i feltet «Globale metadata». Boksen for 4.2.2 har for eksempel inndelinger, kilde, tidsserie og årstall for siste oppdatering av metadata, men ikke forklaring, statistikkside eller frekvens.

Arbeidsboka registrerer ikke metadata for globale indikatorer. I status vises de som «metadata ikke registrert».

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

Status bruker registreringen i arbeidsboka:

| I status | Betyr | Rader for nasjonale indikatorer og spesifiseringer |
| --- | --- | --- |
| Publisert med metadata | Publisert, og arbeidsboka sier at metadata er på plass | 181 |
| Publisert, metadata mangler | Publisert, og arbeidsboka sier at metadata mangler | 46 |
| Publisert, metadata ikke registrert | Publisert, men metadatafeltet er tomt. Gjelder også alle publiserte globale indikatorer | 2 |
| Ikke publisert | Ikke publisert på ssb.no | 11 |
| Publiseringsstatus ikke registrert | Feltet for publisering er tomt | 6 |

Tallene er rader i arbeidsboka, ikke indikatorer. Status kontrollerer ikke innholdet i boksene.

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
     sporsmal="Hvor brukbar er indikatoren?",
     figurer=[],
     tekst=UNDER_ARBEID + r"""
Indikatorene vurderes med taksonomien SSB utviklet for KS i 2021 ([SSB Notater 2021/03](https://www.ssb.no/natur-og-miljo/artikler-og-publikasjoner/taksonomi-for-klassifisering-av-indikatorer-til-baerekraftsmalene)). Den klassifiserer indikatorer langs tre dimensjoner: mål, perspektiv og kvalitet.

| Kvalitetsklasse | Betyr |
| --- | --- |
| 1 | Kan vurderes mot de europeiske kvalitetskriteriene: relevans, nøyaktighet, aktualitet, sammenlignbarhet og tilgjengelighet |
| 2 | Under utvikling, under planlegging eller uavklart, med forventet tid |
| 3 | Kan ikke lages nå fordi data, metode eller et målbart begrep mangler |

I arbeidsboka er kvalitetsklasse satt for de nasjonale indikatorene og forslagene, men ikke for de globale. Kolonnene for perspektiv, samlet relevans og anbefaling er klare til bruk, men ikke fylt ut.

**Dette kommer:** hvordan arket Vurdering brukes steg for steg, kriteriene for hver klasse, og figuren «Vurdere en indikator».
""",
     ks=["Skal de globale indikatorene også få kvalitetsklasse?",
         "Hvem fyller ut perspektiv, samlet relevans og anbefaling, og når?"]),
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
Grunnlaget for status og veilederen er arbeidsboka «Bærekraftsindikatorer – all informasjon». Den har 15 faner. Vurdering er hovedarket. De andre fanene er grunnlag og oppsummeringer.

Arbeidsboka ligger ikke i repoet, fordi den inneholder kontaktpersoner og interne lenker. Den rensede indikatorlisten ligger i [data](data/indikatorer.csv).

| Fane | Innhold | Omfang |
| --- | --- | --- |
| Veiledning | Bruk av malen, fargekoder og forklaring av fanene | – |
| Vurdering | Én rad per indikator, i kolonnegruppene ID, Rapport, Rammeverk, Mål, Perspektiv, Kvalitet, Samlet og Kontroll | 748 rader, plass til 860 |
| Oversikt | Tellinger per bærekraftsmål, som formler mot Vurdering | 17 mål, 23 nøkkeltall |
| Strategiske prioriteringer | Prioriteringer og tiltak fra Meld. St. 40, Meld. St. 35 og VNR 2026 | 383 rader |
| Status Meld. St. 35 | Måloppnåelse og utvikling som tekst | 169 delmål |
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
| 5 | Status fra Meld. St. 35 | Måloppnåelse og utvikling for 169 delmål, lest av symbolene i PDF-en |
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
| Nasjonal spesifisering | Tilpasning av en global indikator til norske forhold, med samme nummer. Kalles «nasjonal variant» i arbeidsboka |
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
- [SSB: Bærekraftsmål 4 God utdanning, nasjonale indikatorer](https://www.ssb.no/baerekraftsmaalene/god-utdanning), brukt som eksempel på metadataboksen.
- Arbeidsboka «Bærekraftsindikatorer – all informasjon» (10.12.2026) og dokumentasjonsrapporten for indikatorsettet (9.12.2026). Interne.
"""
