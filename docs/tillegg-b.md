# Slik er grunnlaget laget

<p class="kapittel-meta">Vedlegg B · Vedlegg · <em>Hvordan ble arbeidsboka bygd opp?</em></p>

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

## Gi innspill {#innspill}

<section class="innspill" data-kap="kB" data-tittel="Vedlegg B · Slik er grunnlaget laget" markdown="0">
<p class="innspill-ingress">Materialet er et utkast. Hjelp oss å kvalitetssikre det: vurder punktene under, og skriv det du mener er feil, uklart eller mangler. Svarene lagres bare i denne nettleseren til du sender dem.</p>
<h3>Stemmer det teksten sier?</h3>
<fieldset class="ks-punkt" data-sporsmal="Er beskrivelsen av stegene riktig og fullstendig?">
<legend>Er beskrivelsen av stegene riktig og fullstendig?</legend>
<div class="valg">
<label><input type="radio" name="kB.ks1.vurdering" value="stemmer" data-k="kB.ks1.vurdering"> Teksten stemmer</label>
<label><input type="radio" name="kB.ks1.vurdering" value="stemmer-ikke" data-k="kB.ks1.vurdering"> Må rettes</label>
<label><input type="radio" name="kB.ks1.vurdering" value="vet-ikke" data-k="kB.ks1.vurdering"> Vet ikke</label>
</div>
<textarea data-k="kB.ks1.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>
</fieldset>
<h3>Andre innspill</h3>
<label class="felt">Hva gjelder det?<select data-k="kB.gjelder"><option value="">Velg</option><option value="tekst">Teksten</option><option value="annet">Annet</option></select></label>
<label class="felt">Hva er feil, uklart eller mangler?<textarea data-k="kB.feil" rows="4"></textarea></label>
<label class="felt">Forslag til endring<textarea data-k="kB.forslag" rows="3"></textarea></label>
<label class="felt">Navn og seksjon (valgfritt)<input type="text" data-k="kB.navn"></label>
<div class="knapper">
<button type="button" data-handling="issue" class="primaer">Send som sak på GitHub</button>
<button type="button" data-handling="epost">Send på e-post</button>
<button type="button" data-handling="kopier">Kopier</button>
<button type="button" data-handling="last-ned">Last ned (.md)</button>
<button type="button" data-handling="tom" class="fare">Tøm</button>
</div>
<p class="status" aria-live="polite"></p>
</section>
