# Arbeidsboka

<p class="kapittel-meta">Vedlegg A · Vedlegg · <em>Hva inneholder arbeidsboka, og hvordan er den bygd opp?</em></p>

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

## Gi innspill {#innspill}

<section class="innspill" data-kap="kA" data-tittel="Vedlegg A · Arbeidsboka" markdown="0">
<p class="innspill-ingress">Materialet er et utkast. Hjelp oss å kvalitetssikre det: vurder punktene under, og skriv det du mener er feil, uklart eller mangler. Svarene lagres bare i denne nettleseren til du sender dem.</p>
<h3>Stemmer det teksten sier?</h3>
<fieldset class="ks-punkt" data-sporsmal="Hva skal arbeidsboka hete i veilederen? Dokumentasjonsrapporten bruker et annet filnavn enn arbeidsboka som er i bruk.">
<legend>Hva skal arbeidsboka hete i veilederen? Dokumentasjonsrapporten bruker et annet filnavn enn arbeidsboka som er i bruk.</legend>
<div class="valg">
<label><input type="radio" name="kA.ks1.vurdering" value="stemmer" data-k="kA.ks1.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="kA.ks1.vurdering" value="stemmer-ikke" data-k="kA.ks1.vurdering"> Må rettes</label>
<label><input type="radio" name="kA.ks1.vurdering" value="vet-ikke" data-k="kA.ks1.vurdering"> Vet ikke</label>
</div>
<textarea data-k="kA.ks1.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<fieldset class="ks-punkt" data-sporsmal="Hvem eier arbeidsboka, og hvor ligger gjeldende versjon?">
<legend>Hvem eier arbeidsboka, og hvor ligger gjeldende versjon?</legend>
<div class="valg">
<label><input type="radio" name="kA.ks2.vurdering" value="stemmer" data-k="kA.ks2.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="kA.ks2.vurdering" value="stemmer-ikke" data-k="kA.ks2.vurdering"> Må rettes</label>
<label><input type="radio" name="kA.ks2.vurdering" value="vet-ikke" data-k="kA.ks2.vurdering"> Vet ikke</label>
</div>
<textarea data-k="kA.ks2.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<h3>Andre innspill</h3>
<label class="felt">Hva gjelder det?<select data-k="kA.gjelder"><option value="">Velg</option><option value="tekst">Teksten</option><option value="annet">Annet</option></select></label>
<label class="felt">Hva er feil, uklart eller mangler?<textarea data-k="kA.feil" rows="4"></textarea></label>
<label class="felt">Forslag til endring<textarea data-k="kA.forslag" rows="3"></textarea></label>
<label class="felt">Navn og seksjon (valgfritt)<input type="text" data-k="kA.navn"></label>
<div class="knapper">
<button type="button" data-handling="issue" class="primaer">Send som sak på GitHub</button>
<button type="button" data-handling="epost">Send på e-post</button>
<button type="button" data-handling="kopier">Kopier</button>
<button type="button" data-handling="last-ned">Last ned (.md)</button>
<button type="button" data-handling="tom" class="fare">Tøm</button>
</div>
<p class="status" aria-live="polite"></p>
</section>
