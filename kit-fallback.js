/* Offline fallback renderer for Quinone Catchers.
 *
 * Both pages in this repository are drawn by DSRun(), which lives in a
 * JavaScript bundle served from Devin's CDN. If that host ever stops serving
 * it, the pages have nothing to draw with and go blank apart from an error.
 * Every number they show, though, is already in this repository, inside the
 * <script id="artifact-data"> block of each page.
 *
 * This file reads that block and renders a plain, dependency-free version of
 * the report. It does nothing at all while the kit loads normally; it only
 * takes over when window.DSRun is missing. No network access, no libraries.
 */
(function () {
  "use strict";

  function start() {
    if (window.DSRun) return; // the real renderer is present; stay out of its way
    var el = document.getElementById("artifact-data");
    if (!el) return;
    var D;
    try {
      D = JSON.parse(el.textContent);
    } catch (e) {
      return;
    }
    render(D);
  }

  var CSS =
    "#ds-fallback{max-width:900px;margin:0 auto;padding:24px 20px 96px;" +
    "font:16px/1.65 ui-sans-serif,system-ui,-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;" +
    "color:#1b1f24;background:#fff}" +
    "#ds-fallback h1{font-size:28px;line-height:1.25;margin:0 0 8px}" +
    "#ds-fallback h2{font-size:14px;letter-spacing:.12em;text-transform:uppercase;color:#6b7680;" +
    "margin:44px 0 10px;font-weight:600}" +
    "#ds-fallback h3{font-size:16px;margin:20px 0 4px}" +
    "#ds-fallback p{margin:0 0 12px}" +
    "#ds-fallback .lede{color:#4a545e}" +
    "#ds-fallback .note{border:1px solid #e3c08a;background:#fdf6e9;border-radius:8px;" +
    "padding:14px 16px;margin:0 0 28px;font-size:14.5px;line-height:1.6}" +
    "#ds-fallback .note b{display:block;margin-bottom:4px}" +
    "#ds-fallback .step{border-left:2px solid #e2e6ea;padding:2px 0 2px 16px;margin:0 0 18px}" +
    "#ds-fallback .step .k{font:12px/1 ui-monospace,SFMono-Regular,Menlo,monospace;color:#8a949e;" +
    "letter-spacing:.06em;text-transform:uppercase}" +
    "#ds-fallback .step p{margin:4px 0 0;color:#39424b;font-size:15px}" +
    "#ds-fallback .wrap{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:0 0 20px}" +
    "#ds-fallback table{border-collapse:collapse;width:100%;font-size:14px}" +
    "#ds-fallback th{text-align:left;font:600 11px/1.3 ui-monospace,SFMono-Regular,Menlo,monospace;" +
    "letter-spacing:.06em;text-transform:uppercase;color:#6b7680;padding:0 12px 8px 0;" +
    "border-bottom:1px solid #d7dde3;white-space:nowrap}" +
    "#ds-fallback td{padding:7px 12px 7px 0;border-bottom:1px solid #eef1f4;vertical-align:top}" +
    "#ds-fallback td.m{font:13px/1.5 ui-monospace,SFMono-Regular,Menlo,monospace;white-space:nowrap}" +
    "#ds-fallback a{color:#1a62c7}" +
    "#ds-fallback footer{margin-top:48px;padding-top:18px;border-top:1px solid #e2e6ea;" +
    "color:#6b7680;font-size:13.5px}" +
    "@media (prefers-color-scheme: dark){" +
    "#ds-fallback{color:#e6edf3;background:#0f1419}" +
    "#ds-fallback h2,#ds-fallback th,#ds-fallback footer{color:#93a1ad}" +
    "#ds-fallback .lede,#ds-fallback .step p{color:#b9c4ce}" +
    "#ds-fallback .note{border-color:#5c4a24;background:#231d12}" +
    "#ds-fallback .step{border-left-color:#2b333c}" +
    "#ds-fallback th{border-bottom-color:#38414b}" +
    "#ds-fallback td{border-bottom-color:#20272e}" +
    "#ds-fallback a{color:#6cb0ff}}";

  function h(tag, attrs, kids) {
    var n = document.createElement(tag);
    if (attrs) for (var k in attrs) if (attrs[k] != null) n.setAttribute(k, attrs[k]);
    (kids || []).forEach(function (c) {
      n.appendChild(typeof c === "string" ? document.createTextNode(c) : c);
    });
    return n;
  }

  function num(v, dp) {
    if (v === null || v === undefined || v === "" || (typeof v === "number" && isNaN(v))) return "\u2013";
    return typeof v === "number" ? v.toFixed(dp == null ? 1 : dp) : String(v);
  }

  // rows: array of arrays; cols: array of {t: header, m: true for monospace}
  function table(cols, rows) {
    var head = h("tr", null, cols.map(function (c) { return h("th", null, [c.t]); }));
    var body = rows.map(function (r) {
      return h("tr", null, r.map(function (cell, i) {
        return h("td", cols[i] && cols[i].m ? { "class": "m" } : null, [String(cell)]);
      }));
    });
    return h("div", { "class": "wrap" }, [h("table", null, [h("thead", null, [head]), h("tbody", null, body)])]);
  }

  function section(title, node) {
    var f = document.createDocumentFragment();
    f.appendChild(h("h2", null, [title]));
    f.appendChild(node);
    return f;
  }

  function render(D) {
    var style = document.createElement("style");
    style.textContent = CSS;
    document.head.appendChild(style);

    var root = document.getElementById("root");
    if (root) {
      root.textContent = ""; // the kit's mount point, empty anyway when the kit is missing
    } else {
      root = h("div");
      document.body.appendChild(root);
    }
    var box = h("div", { id: "ds-fallback" });

    box.appendChild(h("h1", null, ["Quinone Catchers"]));
    box.appendChild(h("p", { "class": "lede" }, [
      "Intercepting reactive dopamine metabolites without NQO1: a quantum-chemistry interim report. " +
      "Preliminary, AI-assisted work; not peer reviewed."
    ]));

    var note = h("div", { "class": "note" });
    note.appendChild(h("b", null, ["This is the plain version of the page."]));
    note.appendChild(document.createTextNode(
      "The interactive view is drawn by a JavaScript bundle served from Devin's CDN, which did not load. " +
      "Everything below is read from the data this page already carries, so no number here depends on that host. " +
      "The full write-up, with methods and caveats, is in README.md in the repository."
    ));
    box.appendChild(note);

    if (D.generated) {
      box.appendChild(h("p", { "class": "lede" }, ["Results regenerated " + D.generated + "."]));
    }

    // Barriers computed at the DFT level: the headline result of the report.
    if (D.gpu_barriers && D.gpu_barriers.length) {
      box.appendChild(section("Barriers (GPU DFT)", table(
        [{ t: "Family" }, { t: "Description" }, { t: "Status", m: true },
         { t: "\u0394E\u2021", m: true }, { t: "\u0394G\u2021", m: true },
         { t: "\u0394G rxn", m: true }, { t: "Imag. mode", m: true }],
        D.gpu_barriers.map(function (b) {
          return [b.family || "", b.description || "", b.status || "",
                  num(b.dE_act), num(b.dG_act), num(b.dG_rxn),
                  b.ts_imag == null ? "\u2013" : num(b.ts_imag, 0) + "i cm\u207b\u00b9"];
        })
      )));
    }

    // Site profile for the addition chemistry.
    if (D.profile && D.profile.length) {
      box.appendChild(section("Addition sites", table(
        [{ t: "Name" }, { t: "Site", m: true }, { t: "Origin" },
         { t: "Imag. modes", m: true }, { t: "Distance / \u00c5", m: true },
         { t: "\u0394G", m: true }, { t: "\u0394E", m: true }],
        D.profile.map(function (p) {
          return [p.name || "", p.site || "", p.origin || "", num(p.n_imag, 0),
                  num(p.d, 2), num(p.dG), num(p.dE)];
        })
      )));
    }

    // Composite reaction free energies.
    if (D.reactions && D.reactions.length) {
      box.appendChild(section("Reactions (" + D.reactions.length + ")", table(
        [{ t: "Id", m: true }, { t: "Description" }, { t: "\u0394G\u00b0 PBE0", m: true },
         { t: "\u0394G\u00b0 \u03c9B97X", m: true }, { t: "Spread", m: true },
         { t: "\u0394G pH 7.4", m: true }],
        D.reactions.map(function (r) {
          return [r.id || "", r.description || "", num(r.dG0_PBE0), num(r.dG0_wB97X),
                  num(r.xc_spread), num(r.dG_pH7p4_mean)];
        })
      )));
    }

    // Species library.
    if (D.species && D.species.length) {
      box.appendChild(section("Species (" + D.species.length + ")", table(
        [{ t: "Name", m: true }, { t: "Formula", m: true }, { t: "Charge", m: true },
         { t: "Status", m: true }, { t: "Imag.", m: true }, { t: "Note" }],
        D.species.map(function (s) {
          return [s.name || "", s.formula || "", num(s.charge, 0), s.status || "",
                  num(s.n_imag, 0), s.note || ""];
        })
      )));
    }

    // Negative results are part of the report, so they are kept in view.
    if (D.failed && D.failed.length) {
      box.appendChild(section("Did not finish", table(
        [{ t: "Name", m: true }, { t: "Status", m: true }, { t: "Note" }],
        D.failed.map(function (f) { return [f.name || "", f.status || "", f.note || ""]; })
      )));
    }

    // The running journal, including the steps that failed.
    if (D.journal && D.journal.length) {
      var steps = h("div");
      D.journal.forEach(function (j) {
        var s = h("div", { "class": "step" });
        s.appendChild(h("div", { "class": "k" }, [j.t || ""]));
        s.appendChild(h("h3", null, [j.title || ""]));
        s.appendChild(h("p", null, [j.text || ""]));
        steps.appendChild(s);
      });
      box.appendChild(section("Work journal", steps));
    }

    var foot = h("footer");
    foot.appendChild(document.createTextNode("Plain rendering of the data in this page. Full report: "));
    foot.appendChild(h("a", { href: "https://github.com/InquilineKea/dopamine-quinone-detox-atlas#readme" }, ["README"]));
    foot.appendChild(document.createTextNode(" \u00b7 "));
    foot.appendChild(h("a", { href: "https://github.com/InquilineKea/dopamine-quinone-detox-atlas" }, ["repository"]));
    box.appendChild(foot);

    root.appendChild(box);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
})();
