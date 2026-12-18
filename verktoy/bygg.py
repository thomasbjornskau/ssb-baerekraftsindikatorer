"""Bygger markdown-sidene (Bærekraftsindikatorene) i docs/ fra verktoy/innhold.py.

Kjør fra repoets rot:  python verktoy/bygg.py
Nøklene i skjemaene (data-k) er stabile. Endres de, finner ikke nettleseren igjen
innspill som allerede er lagret.
"""
import html
import re
from pathlib import Path

from innhold import KAPITLER, TILLEGG

ALLE = KAPITLER + TILLEGG


def navn(k):
    if k["nr"] == "0":
        return "Inngang"
    if k["nr"].isalpha():
        return f"Vedlegg {k['nr']}"
    return f"Kapittel {k['nr']}"

ROT = Path(__file__).resolve().parent.parent
DOCS = ROT / "docs"
FIG = DOCS / "figurer"


def svgtekst(kode):
    s = (FIG / f"{kode}.svg").read_text(encoding="utf-8")
    t = re.search(r'font-size="46"[^>]*>([^<]*)<', s).group(1)
    u = re.search(r'font-size="24"[^>]*>([^<]*)<', s).group(1)
    return html.unescape(t), html.unescape(u)


def figur(kode):
    t, u = svgtekst(kode)
    alt = f"{t}. {u}".replace("[", "(").replace("]", ")")
    return (f'<figure class="figur" id="figur-{kode.lower()}" markdown="span">\n'
            f'  [![{alt}](figurer/{kode}.svg){{ loading=lazy }}](figurer/{kode}.svg)\n'
            f'  <figcaption>Figur {kode}. {html.escape(t)} · '
            f'<a href="figurer/{kode}.svg" download>Last ned SVG</a></figcaption>\n'
            f'</figure>')


def e(s):
    return html.escape(s, quote=True)


def skjema(k):
    kid = f"k{k['nr']}"
    tittel = f"{navn(k)} · {k['tittel']}"
    linjer = [f'<section class="innspill" data-kap="{kid}" data-tittel="{e(tittel)}" markdown="0">',
              '<p class="innspill-ingress">Materialet er et utkast. Hjelp oss å kvalitetssikre det: '
              'vurder punktene under, og skriv det du mener er feil, uklart eller mangler. '
              'Svarene lagres bare i denne nettleseren til du sender dem.</p>',
              '<h3>Stemmer det teksten sier?</h3>']
    for i, sp in enumerate(k["ks"], 1):
        key = f"{kid}.ks{i}"
        linjer.append(f'<fieldset class="ks-punkt" data-sporsmal="{e(sp)}">')
        linjer.append(f'<legend>{e(sp)}</legend>')
        linjer.append('<div class="valg">')
        for v, lbl in (("stemmer", "Teksten stemmer"), ("stemmer-ikke", "Må rettes"), ("vet-ikke", "Vet ikke")):
            linjer.append(f'<label><input type="radio" name="{key}.vurdering" value="{v}" data-k="{key}.vurdering"> {lbl}</label>')
        linjer.append('</div>')
        linjer.append(f'<textarea data-k="{key}.kommentar" rows="2" placeholder="Hva er riktig? Hvor står det? (valgfritt)"></textarea>')
        linjer.append('</fieldset>')
    figval = "".join(f'<option value="{f}">{f} {e(svgtekst(f)[0])}</option>' for f in k["figurer"])
    linjer += [
        '<h3>Andre innspill</h3>',
        f'<label class="felt">Hva gjelder det?<select data-k="{kid}.gjelder"><option value="">Velg</option>'
        f'<option value="tekst">Teksten</option>{figval}<option value="annet">Annet</option></select></label>',
        f'<label class="felt">Hva er feil, uklart eller mangler?<textarea data-k="{kid}.feil" rows="4"></textarea></label>',
        f'<label class="felt">Forslag til endring<textarea data-k="{kid}.forslag" rows="3"></textarea></label>',
        f'<label class="felt">Navn og seksjon (valgfritt)<input type="text" data-k="{kid}.navn"></label>',
        '<div class="knapper">',
        '<button type="button" data-handling="issue" class="primaer">Send som sak på GitHub</button>',
        '<button type="button" data-handling="epost">Send på e-post</button>',
        '<button type="button" data-handling="kopier">Kopier</button>',
        '<button type="button" data-handling="last-ned">Last ned (.md)</button>',
        '<button type="button" data-handling="tom" class="fare">Tøm</button>',
        '</div>',
        '<p class="status" aria-live="polite"></p>',
        '</section>']
    return "\n".join(linjer)


def side(k):
    ut = [f"# {k['tittel']}", "",
          f'<p class="kapittel-meta">{navn(k)} · {k["lag"]} · <em>{e(k["sporsmal"])}</em></p>', ""]
    tekst = k["tekst"].strip()
    tekst = re.sub(r"\{\{FIG:([A-Za-z0-9]+)\}\}", lambda m: figur(m.group(1)), tekst)
    ut.append(tekst)
    ut.append("")
    if k.get("sammenheng"):
        innrykk = "\n".join(("    " + l) if l.strip() else "" for l in k["sammenheng"].strip().splitlines())
        ut += ['??? abstract "I sammenheng – for deg som kan mye fra før"', "", innrykk, ""]
    ut += ["## Gi innspill {#innspill}", "", skjema(k), ""]
    (DOCS / k["fil"]).write_text("\n".join(ut), encoding="utf-8")


def forside():
    rader = "\n".join(
        f"| [{'Inngang' if k['nr']=='0' else k['nr']}. {k['tittel']}]({k['fil']}) | {k['lag']} | {k['sporsmal']} | "
        + ", ".join(f"[{f}](figurer.md#{f.lower()})" for f in k["figurer"]) + " |"
        for k in KAPITLER)
    tillegg = "\n".join(
        f"| [{k['nr']}. {k['tittel']}]({k['fil']}) | {k['sporsmal']} | "
        + ", ".join(f"[{f}](figurer.md#{f.lower()})" for f in k["figurer"]) + " |"
        for k in TILLEGG)
    tekst = f"""# Bærekraftsindikatorene

<p class="ingress">Veileder og status for SSBs indikatorer til FNs bærekraftsmål: hvilke indikatorer som finnes, hvem som eier dem, og hvordan de lages, dokumenteres, vurderes og endres.</p>

!!! warning "Utkast til kvalitetssikring"
    Materialet er et utkast og er ikke kvalitetssikret av arbeidsgruppen for bærekraftsindikatorer. Det som er tolkning eller ikke bekreftet, er merket <span class="ks">KS</span> i teksten og i figurene. Nederst i hvert kapittel kan du gi innspill. Se [Gi innspill](innspill.md).

{figur("B1")}

## Begynn her

**Er du ny, eller vil du forstå hva dette handler om?** Les [Fra mål til indikator](kapittel-0.md). Den gir en kort innføring i mål, delmål, indikatorer og SSBs rolle.

**Vil du se hvor indikatorene står nå?** Gå til [status](status/index.html).

**Jobber du med en indikator?** Bruk kapitlene i veilederen. De kan leses hver for seg.

## Kapitlene

| Kapittel | Lag | Spørsmål | Figurer |
| --- | --- | --- | --- |
{rader}

## Vedlegg

| Vedlegg | Spørsmål | Figurer |
| --- | --- | --- |
{tillegg}

## Data

Indikatorlisten ligger som [CSV](data/indikatorer.csv) og [JSON](data/indikatorer.json). Den oppdateres med [oppdateringssiden](oppdater/index.html).
"""
    (DOCS / "index.md").write_text(tekst, encoding="utf-8")


def figuroversikt():
    ut = ["# Figurer", "",
          "Alle figurene i materialet, ordnet etter kapittel. Klikk på en figur for full størrelse. "
          "Figurene er SVG i 1920 × 1080 og kan settes rett inn i PowerPoint.", "",
          ]
    for k in ALLE:
        if not k["figurer"]:
            continue
        ut += [f"## {navn(k)} · {k['tittel']}", ""]
        for f in k["figurer"]:
            t, u = svgtekst(f)
            ut += [f'<div class="figurkort" id="{f.lower()}" markdown>', "",
                   f"[![{t}](figurer/{f}.svg){{ loading=lazy }}](figurer/{f}.svg)", "",
                   f"**{f} {t}**  ", f"{u}  ", f"[Les i kapittelet]({k['fil']}#figur-{f.lower()}) · "
                   f'<a href="figurer/{f}.svg" download>Last ned SVG</a>', "", "</div>", ""]
    (DOCS / "figurer.md").write_text("\n".join(ut), encoding="utf-8")


def innspillside():
    rader = "\n".join(f'<tr><td><a href="{k["fil"].replace(".md", ".html")}#innspill">{navn(k)} · {e(k["tittel"])}</a></td>'
                      f'<td class="teller" data-kap="k{k["nr"]}">–</td></tr>' for k in ALLE)
    tekst = f"""# Gi innspill

Materialet er et utkast, og vi trenger hjelp til å kvalitetssikre det. Nederst i hvert kapittel finner du et skjema med punktene vi er usikre på, og plass til egne innspill.

## Slik virker det

1. **Fyll ut skjemaet** nederst i kapitlene du har lest. Du trenger ikke svare på alt.
2. **Svarene lagres i nettleseren din** mens du skriver, så du kan ta en pause og komme tilbake. Ingenting sendes før du selv velger det.
3. **Send innspillene** på en av disse måtene:
    - *Send som sak på GitHub* åpner et nytt «issue» i repoet med svarene ferdig utfylt. Det krever en GitHub-konto, og saken blir synlig for alle som kan se repoet.
    - *Send på e-post* åpner e-postprogrammet ditt med svarene i meldingen.
    - *Kopier* eller *Last ned* hvis du heller vil lime inn svarene et annet sted.

!!! note "Personvern"
    Skjemaet lagrer svarene i nettleserens lokale lagring på denne maskinen. Nettstedet har ingen server og samler ikke inn noe. Navn og seksjon er valgfritt. Skriv ikke inn taushetsbelagte opplysninger.

## Dine innspill så langt

<table class="innspill-oversikt" markdown="0">
<thead><tr><th>Kapittel</th><th>Utfylte felt</th></tr></thead>
<tbody>
{rader}
</tbody>
</table>

<div class="knapper alle" markdown="0">
<button type="button" data-alle="last-ned" class="primaer">Last ned alle innspill (.md)</button>
<button type="button" data-alle="kopier">Kopier alle</button>
<button type="button" data-alle="backup">Sikkerhetskopi (.json)</button>
<label class="knapp-fil">Hent fra sikkerhetskopi<input type="file" accept=".json,application/json" data-alle="hent"></label>
<button type="button" data-alle="tom" class="fare">Tøm alle</button>
</div>
<p class="status-alle" aria-live="polite"></p>
"""
    (DOCS / "innspill.md").write_text(tekst, encoding="utf-8")


def kilder():
    from innhold import KILDER
    tekst = "# Kilder og kvalitetssikring\n\n## Kilder\n\n" + KILDER.strip() + """

## Merking

Det som er tolkning, eksempel eller ikke bekreftet, er merket på to måter:

- I teksten med <span class="ks">KS: …</span>.
- I figurene med grå stiplede felt, «?» eller etikettene FORSLAG, Diskusjon og Scenario. Bunnlinjen i hver figur sier hva som er tolkning.

Punktene vi trenger svar på, står i skjemaet nederst i hvert kapittel. Se [Gi innspill](innspill.md).
"""
    (DOCS / "kilder.md").write_text(tekst, encoding="utf-8")


def sporsmal_js():
    import json
    data = {f"k{k['nr']}": {"tittel": navn(k) + " · " + k["tittel"],
                            "fil": k["fil"], "ks": k["ks"]} for k in ALLE}
    (DOCS / "js" / "innspill-sporsmal.js").write_text(
        "// Generert av verktoy/bygg.py. Ikke rediger for hånd.\nwindow.INNSPILL_SPORSMAL = "
        + json.dumps(data, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")


if __name__ == "__main__":
    sporsmal_js()
    for k in ALLE:
        side(k)
    forside()
    figuroversikt()
    innspillside()
    kilder()
    print("Bygget", len(KAPITLER), "kapitler og", len(TILLEGG), "tillegg")
