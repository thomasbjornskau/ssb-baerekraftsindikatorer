// Innspillsskjemaer for Bærekraftsindikatorene.
// Svarene lagres i localStorage under én nøkkel. Ingenting sendes før brukeren velger det.
(function () {
  "use strict";
  var NOKKEL = "baerekraftsindikatorer-innspill-v1";
  var CFG = window.INNSPILL_CONFIG || {};

  function les() {
    try { return JSON.parse(localStorage.getItem(NOKKEL)) || {}; } catch (e) { return {}; }
  }
  function skriv(data) {
    try { localStorage.setItem(NOKKEL, JSON.stringify(data)); return true; } catch (e) { return false; }
  }
  function klokke() {
    var d = new Date();
    return ("0" + d.getHours()).slice(-2) + ":" + ("0" + d.getMinutes()).slice(-2);
  }
  function dato() { return new Date().toISOString().slice(0, 10); }

  // ---------- skjema per kapittel
  function felter(sek) { return sek.querySelectorAll("[data-k]"); }

  function fyll(sek, data) {
    felter(sek).forEach(function (el) {
      var k = el.getAttribute("data-k");
      if (el.type === "radio") { el.checked = data[k] === el.value; }
      else if (data[k] !== undefined) { el.value = data[k]; }
    });
  }

  function lagre(sek, status) {
    var data = les();
    var kap = sek.getAttribute("data-kap");
    Object.keys(data).forEach(function (k) { if (k.indexOf(kap + ".") === 0) delete data[k]; });
    felter(sek).forEach(function (el) {
      var k = el.getAttribute("data-k");
      if (el.type === "radio") { if (el.checked) data[k] = el.value; }
      else if (el.value && el.value.trim()) { data[k] = el.value; }
    });
    var ok = skriv(data);
    if (status) status.textContent = ok ? "Lagret i denne nettleseren kl. " + klokke() + "." :
      "Nettleseren tillater ikke lagring. Kopier eller last ned svarene før du forlater siden.";
  }

  var VURD = { "stemmer": "Teksten stemmer", "stemmer-ikke": "Må rettes", "vet-ikke": "Vet ikke" };

  function markdownFor(kap, tittel, data, url) {
    var ut = [];
    var ks = [];
    var spm = ((window.INNSPILL_SPORSMAL || {})[kap] || {}).ks || [];
    var n = Math.max(spm.length, 1);
    for (var i = 1; i <= n; i++) {
      var v = data[kap + ".ks" + i + ".vurdering"];
      var c = data[kap + ".ks" + i + ".kommentar"];
      if (v || c) {
        var sp = spm[i - 1] || ("Punkt " + i);
        ks.push("- **" + sp + "**  \n  " + (v ? VURD[v] : "Ikke vurdert") + (c ? " – " + c.replace(/\n/g, " ") : ""));
      }
    }
    var felt = [["gjelder", "Gjelder"], ["feil", "Hva er feil, uklart eller mangler"], ["forslag", "Forslag til endring"], ["navn", "Fra"]];
    var andre = [];
    felt.forEach(function (f) { var v = data[kap + "." + f[0]]; if (v) andre.push("**" + f[1] + ":** " + v); });
    if (!ks.length && !andre.length) return "";
    ut.push("## " + tittel);
    if (url) ut.push("Side: " + url);
    ut.push("");
    if (ks.length) { ut.push("### Kvalitetssikringspunkter"); ut = ut.concat(ks); ut.push(""); }
    if (andre.length) { ut.push("### Andre innspill"); ut = ut.concat(andre.map(function (a) { return a + "  "; })); ut.push(""); }
    return ut.join("\n");
  }

  function lastNed(navn, tekst, type) {
    var blob = new Blob([tekst], { type: type || "text/markdown;charset=utf-8" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = navn;
    document.body.appendChild(a); a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
  }

  function kopier(tekst, status) {
    function ok() { if (status) status.textContent = "Kopiert til utklippstavlen."; }
    function feil() { if (status) status.textContent = "Kunne ikke kopiere. Bruk «Last ned» i stedet."; }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(tekst).then(ok, feil);
    } else {
      try {
        var t = document.createElement("textarea"); t.value = tekst; document.body.appendChild(t);
        t.select(); document.execCommand("copy"); t.remove(); ok();
      } catch (e) { feil(); }
    }
  }

  function settOpp(sek) {
    var status = sek.querySelector(".status");
    var kap = sek.getAttribute("data-kap");
    var tittel = sek.getAttribute("data-tittel");
    fyll(sek, les());
    sek.addEventListener("input", function () { lagre(sek, status); });
    sek.addEventListener("change", function () { lagre(sek, status); });

    var bIssue = sek.querySelector('[data-handling="issue"]');
    var bEpost = sek.querySelector('[data-handling="epost"]');
    if (!CFG.repo && bIssue) bIssue.hidden = true;
    if (!CFG.epost && bEpost) bEpost.hidden = true;

    sek.querySelectorAll("[data-handling]").forEach(function (b) {
      b.addEventListener("click", function () {
        lagre(sek, null);
        var md = markdownFor(kap, tittel, les(), location.href.split("#")[0]);
        var h = b.getAttribute("data-handling");
        if (h !== "tom" && !md) { status.textContent = "Det er ingenting å sende ennå."; return; }
        if (h === "kopier") kopier(md, status);
        else if (h === "last-ned") { lastNed("innspill-" + kap + "-" + dato() + ".md", "# Innspill til Bærekraftsindikatorene\n\n" + md); status.textContent = "Lastet ned."; }
        else if (h === "issue") {
          var url = "https://github.com/" + CFG.repo + "/issues/new?title=" +
            encodeURIComponent("Innspill: " + tittel) + "&body=" + encodeURIComponent(md.slice(0, 6000));
          window.open(url, "_blank", "noopener");
          status.textContent = "Åpnet GitHub i en ny fane. Svarene ligger fortsatt her til du tømmer skjemaet.";
        } else if (h === "epost") {
          location.href = "mailto:" + CFG.epost + "?subject=" + encodeURIComponent("Innspill: " + tittel) +
            "&body=" + encodeURIComponent(md.slice(0, 1800));
        } else if (h === "tom") {
          if (!confirmTom()) return;
          felter(sek).forEach(function (el) { if (el.type === "radio") el.checked = false; else el.value = ""; });
          lagre(sek, null); status.textContent = "Skjemaet er tømt.";
        }
      });
    });
  }

  // Bekreftelse uten modal dialog: krever to klikk innen 4 sekunder.
  var tomKlikk = 0;
  function confirmTom() {
    var na = Date.now();
    if (na - tomKlikk < 4000) { tomKlikk = 0; return true; }
    tomKlikk = na;
    document.querySelectorAll(".status, .status-alle").forEach(function (s) {
      s.textContent = "Klikk «Tøm» én gang til for å bekrefte.";
    });
    return false;
  }

  // ---------- oversiktssiden
  function settOppOversikt() {
    var tabell = document.querySelector(".innspill-oversikt");
    if (!tabell) return;
    var status = document.querySelector(".status-alle");
    function oppdater() {
      var data = les();
      tabell.querySelectorAll(".teller").forEach(function (td) {
        var kap = td.getAttribute("data-kap");
        var n = Object.keys(data).filter(function (k) { return k.indexOf(kap + ".") === 0; }).length;
        td.textContent = n ? n + (n === 1 ? " felt" : " felt") : "–";
      });
    }
    function alleMd() {
      var data = les();
      var deler = [];
      tabell.querySelectorAll("tr").forEach(function (tr) {
        var td = tr.querySelector(".teller"); if (!td) return;
        var kap = td.getAttribute("data-kap");
        var tittel = tr.querySelector("a").textContent;
        var url = new URL(tr.querySelector("a").getAttribute("href"), location.href).href.split("#")[0];
        var md = markdownFor(kap, tittel, data, url);
        if (md) deler.push(md);
      });
      return deler.length ? "# Innspill til Bærekraftsindikatorene\n\nDato: " + dato() + "\n\n" + deler.join("\n") : "";
    }
    oppdater();
    document.querySelectorAll("[data-alle]").forEach(function (el) {
      var h = el.getAttribute("data-alle");
      if (h === "hent") {
        el.addEventListener("change", function () {
          var f = el.files && el.files[0]; if (!f) return;
          var r = new FileReader();
          r.onload = function () {
            try {
              var inn = JSON.parse(r.result);
              var data = les();
              Object.keys(inn).forEach(function (k) { data[k] = inn[k]; });
              skriv(data); oppdater(); status.textContent = "Hentet " + Object.keys(inn).length + " felt fra sikkerhetskopien.";
            } catch (e) { status.textContent = "Filen kunne ikke leses som sikkerhetskopi."; }
          };
          r.readAsText(f);
        });
        return;
      }
      el.addEventListener("click", function () {
        var md = alleMd();
        if (h === "last-ned") { if (!md) { status.textContent = "Du har ingen innspill ennå."; return; } lastNed("innspill-baerekraftsindikatorer-" + dato() + ".md", md); status.textContent = "Lastet ned."; }
        else if (h === "kopier") { if (!md) { status.textContent = "Du har ingen innspill ennå."; return; } kopier(md, status); }
        else if (h === "backup") { lastNed("innspill-sikkerhetskopi-" + dato() + ".json", JSON.stringify(les(), null, 1), "application/json"); status.textContent = "Sikkerhetskopi lastet ned."; }
        else if (h === "tom") { if (!confirmTom()) return; skriv({}); oppdater(); status.textContent = "Alle innspill er slettet fra denne nettleseren."; }
      });
    });
  }

  function start() {
    document.querySelectorAll("section.innspill").forEach(settOpp);
    settOppOversikt();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
