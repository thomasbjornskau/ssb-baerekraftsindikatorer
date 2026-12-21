# Minstekrav til metadata

<p class="kapittel-meta">Kapittel 4 · Veileder · <em>Hva må være på plass før en indikator publiseres?</em></p>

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
| Publisert med metadata | Publisert, og metadata er på plass | 173 |
| Publisert, metadata mangler | Publisert, men metadata mangler, helt eller delvis | 73 |
| Publisert, metadata ikke registrert | Publisert, men metadata er ikke registrert | 1 |
| Ikke publisert | Nasjonal indikator som ikke er publisert på ssb.no | 12 |
| Publiseringsstatus ikke registrert | Nasjonal indikator uten nummer og publiseringsstatus | 6 |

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

## Gi innspill {#innspill}

<section class="innspill" data-kap="k4" data-tittel="Kapittel 4 · Minstekrav til metadata" markdown="0">
<p class="innspill-ingress">Materialet er et utkast. Hjelp oss å kvalitetssikre det: vurder punktene under, og skriv det du mener er feil, uklart eller mangler. Svarene lagres bare i denne nettleseren til du sender dem.</p>
<h3>Stemmer det teksten sier?</h3>
<fieldset class="ks-punkt" data-sporsmal="Er beskrivelsen av malen og de 13 feltene riktig, og er malen fra oktober 2022 fortsatt den som gjelder?">
<legend>Er beskrivelsen av malen og de 13 feltene riktig, og er malen fra oktober 2022 fortsatt den som gjelder?</legend>
<div class="valg">
<label><input type="radio" name="k4.ks1.vurdering" value="stemmer" data-k="k4.ks1.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k4.ks1.vurdering" value="stemmer-ikke" data-k="k4.ks1.vurdering"> Må rettes</label>
<label><input type="radio" name="k4.ks1.vurdering" value="vet-ikke" data-k="k4.ks1.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k4.ks1.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Bør minstekravet vedtas slik det er foreslått, og hvem vedtar det: SSB eller arbeidsgruppen?">
<legend>Bør minstekravet vedtas slik det er foreslått, og hvem vedtar det: SSB eller arbeidsgruppen?</legend>
<div class="valg">
<label><input type="radio" name="k4.ks2.vurdering" value="stemmer" data-k="k4.ks2.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k4.ks2.vurdering" value="stemmer-ikke" data-k="k4.ks2.vurdering"> Må rettes</label>
<label><input type="radio" name="k4.ks2.vurdering" value="vet-ikke" data-k="k4.ks2.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k4.ks2.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Skal minstekravet også gjelde rene globale indikatorer?">
<legend>Skal minstekravet også gjelde rene globale indikatorer?</legend>
<div class="valg">
<label><input type="radio" name="k4.ks3.vurdering" value="stemmer" data-k="k4.ks3.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k4.ks3.vurdering" value="stemmer-ikke" data-k="k4.ks3.vurdering"> Må rettes</label>
<label><input type="radio" name="k4.ks3.vurdering" value="vet-ikke" data-k="k4.ks3.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k4.ks3.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Bør arbeidsboka registrere om alle felt er fylt ut, og ikke bare om metadataboksen finnes?">
<legend>Bør arbeidsboka registrere om alle felt er fylt ut, og ikke bare om metadataboksen finnes?</legend>
<div class="valg">
<label><input type="radio" name="k4.ks4.vurdering" value="stemmer" data-k="k4.ks4.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k4.ks4.vurdering" value="stemmer-ikke" data-k="k4.ks4.vurdering"> Må rettes</label>
<label><input type="radio" name="k4.ks4.vurdering" value="vet-ikke" data-k="k4.ks4.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k4.ks4.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Er koblingen til FNs metadatastruktur (SDG-MSD) riktig?">
<legend>Er koblingen til FNs metadatastruktur (SDG-MSD) riktig?</legend>
<div class="valg">
<label><input type="radio" name="k4.ks5.vurdering" value="stemmer" data-k="k4.ks5.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k4.ks5.vurdering" value="stemmer-ikke" data-k="k4.ks5.vurdering"> Må rettes</label>
<label><input type="radio" name="k4.ks5.vurdering" value="vet-ikke" data-k="k4.ks5.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k4.ks5.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Hvor skal fag levere ferdig utfylte metadata, og hvem publiserer dem?">
<legend>Hvor skal fag levere ferdig utfylte metadata, og hvem publiserer dem?</legend>
<div class="valg">
<label><input type="radio" name="k4.ks6.vurdering" value="stemmer" data-k="k4.ks6.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="k4.ks6.vurdering" value="stemmer-ikke" data-k="k4.ks6.vurdering"> Må rettes</label>
<label><input type="radio" name="k4.ks6.vurdering" value="vet-ikke" data-k="k4.ks6.vurdering"> Vet ikke</label>
</div>
<textarea data-k="k4.ks6.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<h3>Andre innspill</h3>
<label class="felt">Hva gjelder det?<select data-k="k4.gjelder"><option value="">Velg</option><option value="tekst">Teksten</option><option value="annet">Annet</option></select></label>
<label class="felt">Hva er feil, uklart eller mangler?<textarea data-k="k4.feil" rows="4"></textarea></label>
<label class="felt">Forslag til endring<textarea data-k="k4.forslag" rows="3"></textarea></label>
<label class="felt">Navn og seksjon (valgfritt)<input type="text" data-k="k4.navn"></label>
<div class="knapper">
<button type="button" data-handling="issue" class="primaer">Send som sak på GitHub</button>
<button type="button" data-handling="epost">Send på e-post</button>
<button type="button" data-handling="kopier">Kopier</button>
<button type="button" data-handling="last-ned">Last ned (.md)</button>
<button type="button" data-handling="tom" class="fare">Tøm</button>
</div>
<p class="status" aria-live="polite"></p>
</section>
