/* StoryEngine Workshop lesson widget, template v1. Draws the summary card, map, research
   record and option cards when the widget calls drawLesson(content). Styles, colours and map geometry are generated
   from the skill's own render scripts; do not edit them here. Never change a published
   version: publish a new one, so earlier lessons keep their design. */
(function (root) {
  "use strict";
  var C = {"steps": [["Signal", "you"], ["Structure", "StoryEngine"], ["Evidence", "Claude and you"], ["Meaning", "you, with Claude"], ["Next run", ""]], "results": ["Challenged", "Localized", "Preserved", "Sharpened", "Split", "Unchanged"], "slots": ["question", "see", "see_note", "result", "revealed", "revealed_note", "test_1", "test_2", "se_did", "claude_did", "you_decide"], "cardCss": ".p{display:flex;flex-wrap:wrap;gap:4px 8px;font-size:13px;color:var(--text-secondary);margin:0 0 12px}.p b{font-weight:500;color:var(--text-primary)}.p .now,.p .now b{color:#D85A30}.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px}.c{background:var(--bg-neutral);border-radius:12px;padding:14px 16px}.c.f{border:1px solid #D85A30}.k{font-size:12px;color:var(--text-secondary);margin:0 0 6px}.c.f .k{color:#D85A30}.t{font-size:16px;line-height:1.45;margin:0 0 6px;color:var(--text-primary)}.d{font-size:13px;line-height:1.5;margin:0;color:var(--text-secondary)}.r{border-top:3px solid;padding-top:8px;font-size:13px;line-height:1.5;color:var(--text-secondary)}.r b{display:block;font-weight:500;color:var(--text-primary)}", "mapCss": ".m{border-collapse:separate;border-spacing:4px;width:100%;table-layout:fixed}.m th{font-size:12px;font-weight:400;color:var(--text-secondary);padding:6px 4px;text-align:center}.m th.n{font-weight:500;color:var(--text-primary);text-align:left}.m td{vertical-align:top;padding:12px 14px;border-radius:8px}.m b{display:block;font-size:15px;font-weight:500;margin-bottom:4px}.m ul{margin:0;padding-left:16px;font-size:13px;line-height:1.45;color:#111111}.m li{margin:0 0 4px}.m .a{font-size:12px;font-style:italic;color:#4A4640;margin-bottom:6px}.m .o{font-style:italic;color:#4A4640}.m .e{font-size:13px;font-style:italic;color:#4A4640}.m .s{font-family:'DejaVu Sans', 'Segoe UI Symbol', 'Noto Sans Symbols 2', sans-serif}.m p{font-size:12px;color:var(--text-secondary);margin:8px 4px 0}", "recCss": ".rr{margin-top:16px}.rr h3{font-size:14px;font-weight:500;margin:0 0 8px;color:var(--text-primary,currentColor)}.rr .k2{font-size:12px;color:var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent));margin:0 0 6px}.rr table{border-collapse:collapse;width:100%;font-size:12.5px}.rr th,.rr td{border-bottom:1px solid color-mix(in srgb,currentColor 14%,transparent);padding:6px 6px;text-align:left;vertical-align:top}.rr th{font-weight:500;color:var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent))}.rr td.m{text-align:center;width:1%;white-space:nowrap;font-size:15px}.rr tr.l td{background:color-mix(in srgb,#1D9E75 10%,transparent)}.rr .pr{color:var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent))}.rr .rd{font-size:13px;line-height:1.5;margin:8px 0 0;color:var(--text-primary,currentColor)}.rr .jw{display:grid;grid-template-columns:auto repeat(2,minmax(0,1fr));gap:6px;font-size:12.5px;line-height:1.45}.rr .jw .ax{background:none;padding:4px 2px;font-size:11.5px;color:var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent))}.rr .jw div{border-radius:8px;padding:8px 10px;background:color-mix(in srgb,currentColor 6%,transparent)}.rr .jw b{display:block;font-weight:500;color:var(--text-primary,currentColor)}.rr .st{font-size:12.5px;margin:8px 0 0;color:var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent))}.rr .tw{overflow-x:auto}", "optCss": ".oc{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:12px}.oc .c{background:var(--bg-neutral,color-mix(in srgb,currentColor 6%,transparent));border-radius:12px;padding:14px 16px}.oc .c.s{border:1px solid #D85A30}.oc .b{display:inline-block;font-size:11px;font-weight:500;color:#fff;background:#D85A30;border-radius:999px;padding:2px 9px;margin:0 0 6px}.oc .w{font-size:12px;color:#D85A30;margin:0 0 6px;text-wrap:pretty}.oc .t{font-size:15px;font-weight:500;margin:0 0 4px;color:var(--text-primary,currentColor)}.oc .o{font-size:12px;color:var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent));margin:0 0 8px}.oc .i{font-size:13px;line-height:1.45;margin:0 0 6px;color:var(--text-primary,currentColor);text-wrap:pretty}.oc .i span{color:var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent))}.oc .g{font-size:12px;color:var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent));margin:8px 0 0}.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}", "short": [["var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent))", "var(--q2)"], ["var(--text-primary,currentColor)", "var(--q1)"], ["color-mix(in srgb,currentColor 14%,transparent)", "var(--q3)"], ["color-mix(in srgb,currentColor 6%,transparent)", "var(--q4)"]], "wrap": ".lw{--q2:var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent));--q1:var(--text-primary,currentColor);--q3:color-mix(in srgb,currentColor 14%,transparent);--q4:color-mix(in srgb,currentColor 6%,transparent)}", "maps": {"culture": {"name": "scenarioDNA Culture Map", "x_left": "Analytic", "x_right": "Expressive", "y_top": "Static", "y_bottom": "Progressive", "quadrants": [["TL", "residual", "Residual"], ["TR", "dominant", "Dominant"], ["BL", "disruptive", "Disruptive"], ["BR", "emergent", "Emergent"]]}, "johari": {"name": "Johari Window", "x_left": "Known to self", "x_right": "Not known to self", "y_top": "Known to others", "y_bottom": "Not known to others", "quadrants": [["TL", "open", "Open / Arena"], ["TR", "blind", "Blind / Blindspot"], ["BL", "hidden", "Hidden / Facade"], ["BR", "unknown", "Unknown"]]}, "greimas": {"name": "Greimas Semiotic Square", "x_left": "", "x_right": "", "y_top": "contrariety", "y_bottom": "subcontrariety", "quadrants": [["TL", "s1", "S1"], ["TR", "s2", "S2"], ["BL", "not_s2", "not-S2"], ["BR", "not_s1", "not-S1"]]}}, "heads": {"culture": ["▲ Static (Mainstream)", "▼ Progressive (Subculture)"], "johari": ["▲ Known to others", "▼ Not known to others"], "greimas": ["Contraries", "Subcontraries"]}, "pal": {"culture": {"residual": ["#D6E4F5", "#1F4E8C"], "dominant": ["#F8D5CF", "#A32A1B"], "disruptive": ["#D3EBD5", "#1E6B33"], "emergent": ["#E2D6F2", "#5B2E91"]}, "johari": {"open": ["#D3EBD5", "#1E6B33"], "blind": ["#F8EAB5", "#7A5B00"], "hidden": ["#F9DCBC", "#9A4A00"], "unknown": ["#E6E3DD", "#4A4640"]}, "greimas": {"s1": ["#D6E4F5", "#1F4E8C"], "s2": ["#F8D5CF", "#A32A1B"], "not_s2": ["#F9DCBC", "#9A4A00"], "not_s1": ["#E2D6F2", "#5B2E91"]}}, "arch": {"residual": ["Everyman", "Ruler", "Caregiver"], "dominant": ["Innocent", "Lover", "Hero"], "emergent": ["Explorer", "Creator", "Jester"], "disruptive": ["Rebel", "Sage", "Magician"]}, "status": {"not_addressed": "Not addressed in {material}.", "not_analyzed": "Not yet analyzed.", "searched": "Searched: {terms}. Nothing placed.", "open": "Left open: {question}", "target": "Open: {target}"}, "neutral": "No items placed.", "material": "the supplied material", "greimas": "Top row: contraries. Bottom row: subcontraries. Diagonals: contradictions (S1 vs not-S1, S2 vs not-S2). Verticals: implication (S1 to not-S2, S2 to not-S1).", "markers": "●◐○"};
  function s(v) { return v === undefined || v === null ? "" : String(v); }
  function t(v) { return s(v).trim(); }
  function escM(v) { return s(v).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  function esc(v) { return escM(v).replace(/"/g, "&quot;").replace(/'/g, "&#x27;"); }
  function no(m) { throw new Error(m); }

  function normalize(spec) {
    spec = JSON.parse(JSON.stringify(spec));
    var m = spec.map;
    if (m && m.cells) Object.keys(m.cells).forEach(function (k) {
      var i = m.cells[k];
      if (typeof i === "string") i = [i];
      if (Array.isArray(i)) i = i.map(function (x) { return x && typeof x === "object" ? s(x.text) : x; });
      m.cells[k] = i;
    });
    if (spec.record && Array.isArray(spec.record.hypotheses)) spec.record.hypotheses.forEach(function (h) {
      if (h && typeof h.text === "string")
        h.text = h.text.replace(/^\s*H?\d{1,2}\s*[.:)]\s+/, "").replace(/\s*\((?:H\s*\d+)\)\s*$/i, "");
    });
    return spec;
  }

  function card(c) {
    if (!c || typeof c !== "object") no("give the card slots");
    var miss = C.slots.filter(function (k) { return !t(c[k]); });
    if (miss.length) no("card is missing: " + miss.join(", "));
    if (C.results.indexOf(c.result) < 0) no("result must be one of: " + C.results.join(", "));
    if (c.you_decide.indexOf("?") >= 0) no("you_decide states the decision; the only question goes in Your turn");
    var step = c.step === undefined ? 2 : parseInt(c.step, 10);
    if (!(step >= 0 && step <= 4)) no("step must be 0 to 4");
    var e = {}; C.slots.forEach(function (k) { e[k] = esc(c[k]); });
    var strip = C.steps.map(function (p, i) {
      var who = p[1] ? " " + esc(p[1]) : "";
      if (i === step) return '<span class="now">▸ <b>' + p[0] + "</b>" + who + "</span>";
      return "<span><b>" + p[0] + "</b>" + who + (i < step ? " ✓" : "") + "</span>";
    }).join("<span>→</span>");
    function box(cls, k, a, b, st) {
      return '<div class="' + cls + '"><p class="k">' + k + '</p><p class="t"' + (st || "") + ">" + a + '</p><p class="d">' + b + "</p></div>";
    }
    function role(col, k, a) { return '<div class="r" style="border-color:' + col + '"><b>' + k + "</b>" + a + "</div>"; }
    return ['<h2 class="sr-only">Where this analysis stands: ' + e.question + "</h2>", "@@STYLE@@",
      '<div class="p">' + strip + "</div>", '<div class="g">',
      box("c", "What everyone sees", e.see, e.see_note),
      box("c f", "What the structure revealed", e.result + ": " + e.revealed, e.revealed_note),
      box("c", "What to test next", e.test_1, e.test_2, ' style="font-size:15px"'),
      "</div>", '<div class="g" style="margin-top:12px">',
      role("#1D9E75", "StoryEngine did", e.se_did), role("#D85A30", "Claude did", e.claude_did),
      role("#BA7517", "You decide", e.you_decide), "</div>"].join("\n");
  }

  function filled(cells, k) { return (cells[k] || []).map(t).filter(Boolean); }
  function emptyText(k, cells, status) {
    var st = status[k];
    if (st === undefined || st === null) return C.neutral;
    if (typeof st === "string") st = { status: st };
    var kind = t(st.status).toLowerCase(), f = C.status[kind];
    if (!f) no("cell '" + k + "': status must be one of " + Object.keys(C.status).join(", "));
    if (filled(cells, k).length) no("cell '" + k + "' has items and a status; give one or the other");
    function need(n, dot) {
      var v = t(st[n]);
      if (!v) no("cell '" + k + "': status '" + kind + "' needs \"" + n + '"');
      return dot && !/[.?!]$/.test(v) ? v + "." : v;
    }
    function put(n, v) { return f.split("{" + n + "}").join(v); }
    if (kind === "searched") return put("terms", need("terms").replace(/\.+$/, ""));
    if (kind === "open") return put("question", need("question", true));
    if (kind === "target") return put("target", need("target", true));
    if (kind === "not_addressed") return put("material", t(st.material).replace(/\.+$/, "") || C.material);
    return f;
  }
  function map(spec) {
    var key = (spec.map || "culture").toLowerCase(), m = C.maps[key];
    if (!m) no("unknown map '" + key + "'. Use one of: " + Object.keys(C.maps).join(", "));
    var cells = spec.cells || {}, status = spec.status || {};
    var valid = m.quadrants.map(function (q) { return q[1]; });
    [[cells, "cell"], [status, "status"]].forEach(function (p) {
      var bad = Object.keys(p[0]).filter(function (k) { return valid.indexOf(k) < 0; });
      if (bad.length) no("unknown " + p[1] + " key(s) for " + key + ": " + bad.join(", ") + ". Valid keys: " + valid.join(", "));
    });
    Object.keys(status).forEach(function (k) { emptyText(k, cells, status); });
    if (spec.storyengine_material !== true) Object.keys(cells).forEach(function (k) {
      filled(cells, k).forEach(function (x) {
        if (/^storyengine:/i.test(x)) no("an item is labelled StoryEngine: but storyengine_material is not true");
      });
    });
    var accent = s(spec.accent).toLowerCase(), name = spec.title || m.name, at = {};
    m.quadrants.forEach(function (q) { at[q[0]] = q; });
    function item(x) {
      var b = escM(x);
      C.markers.split("").forEach(function (mk) { b = b.split(mk).join('<span class="s">' + mk + "</span>"); });
      return "<li" + (/^open:/i.test(x) ? ' class="o"' : "") + ">" + b + "</li>";
    }
    function cell(co) {
      var q = at[co], k = q[1], p = C.pal[key][k], li = filled(cells, k);
      return '<td style="background:' + p[0] + (k === accent ? ";outline:2px solid " + p[1] : "") + '"><b style="color:' + p[1] + '">' + escM(q[2]) + "</b>" +
        (key === "culture" && spec.show_archetypes ? '<div class="a">' + escM(C.arch[k].join(", ")) + "</div>" : "") +
        (li.length ? "<ul>" + li.map(item).join("") + "</ul>" : '<div class="e">' + escM(emptyText(k, cells, status)) + "</div>") + "</td>";
    }
    function head(x) { return "<tr><th>" + escM(x).replace(/ \(/g, "<br>(") + "</th>"; }
    var out = ['<table class="m" style="margin-top:16px">',
      '<tr><th class="n" style="width:15%">' + escM(name) + "</th><th>" + (m.x_left ? "&#9664; " + escM(m.x_left) : "") + "</th><th>" + (m.x_right ? escM(m.x_right) + " &#9654;" : "") + "</th></tr>",
      head(C.heads[key][0]) + cell("TL") + cell("TR") + "</tr>",
      head(C.heads[key][1]) + cell("BL") + cell("BR") + "</tr>", "</table>"];
    if (key === "greimas") out.push("<p>" + escM(C.greimas) + "</p>");
    if (spec.footer) out.push("<p>" + escM(spec.footer) + "</p>");
    var body = out.join("\n");
    var css = C.mapCss.match(/[^{}]+\{[^{}]*\}/g).filter(function (r) {
      var sel = r.split("{")[0], hit = /^\.m \.([aoes])/.exec(sel);
      if (hit) return body.indexOf('class="' + hit[1] + '"') >= 0;
      return !(sel.indexOf(".m p") === 0 && body.indexOf("<p>") < 0);
    }).join("");
    return [body, css];
  }

  function record(r) {
    var show = r.show && r.show.length ? r.show : ["hypotheses", "johari"], out = ['<div class="rr">', "<h3>Your research record</h3>"];
    if (show.indexOf("hypotheses") >= 0) {
      var ev = r.evidence, hy = r.hypotheses;
      if (!Array.isArray(ev) || ev.length < 1 || ev.length > 7) no("record.evidence: give one to seven evidence labels");
      if (!Array.isArray(hy) || hy.length < 2 || hy.length > 6) no("record.hypotheses: give two to six rows");
      if (!hy[0].prior) no("record.hypotheses: the first row is the user's prior (prior: true)");
      var open = hy.every(function (h) { return (h.marks || []).every(function (m) { return m === "?"; }); });
      var leads = hy.filter(function (h) { return h.lead; }).length;
      if (open && leads) no("record.hypotheses: every mark is ?, so no row can lead");
      if (!open && leads !== 1) no("record.hypotheses: mark exactly one row lead");
      hy.forEach(function (h) {
        if (!t(h.text)) no("record.hypotheses: every row needs text");
        if ((h.marks || []).length !== ev.length) no("record.hypotheses: each row needs one mark per evidence column");
        h.marks.forEach(function (m) { if (["●", "◐", "✕", "–", "?"].indexOf(m) < 0) no("record marks must be one of ● ◐ ✕ – ?"); });
      });
      if (!t(r.reading)) no("record.reading: one line on the lead and what would change it");
      out.push('<p class="k2">Competing hypotheses · ● consistent ◐ mixed ✕ inconsistent – no bearing ? open</p>');
      out.push('<div class="tw"><table><tr><th>Hypothesis</th>' + ev.map(function (e, i) { return "<th>E" + (i + 1) + " " + esc(e) + "</th>"; }).join("") + "</tr>" +
        hy.map(function (h, i) {
          return "<tr" + (h.lead ? ' class="l"' : "") + "><td>H" + (i + 1) + " " + esc(h.text) + (h.prior ? ' <span class="pr">(your prior)</span>' : "") + (h.lead ? " · leading" : "") + "</td>" +
            h.marks.map(function (m) { return '<td class="m">' + esc(m) + "</td>"; }).join("") + "</tr>";
        }).join("") + "</table></div>");
      out.push('<p class="rd">' + esc(r.reading) + "</p>");
    }
    if (show.indexOf("johari") >= 0) {
      var j = r.johari || {};
      ["self", "arena", "facade", "blind", "unknown"].forEach(function (k) { if (!t(j[k])) no("record.johari needs " + k + "; 'self' is the subject of inquiry"); });
      out.push('<p class="k2" style="margin-top:12px">Johari Window · Self: ' + esc(j.self) + " · Others: " + esc(j.others || "the public") + "</p>");
      out.push('<div class="jw"><div class="ax"></div><div class="ax">Known to self</div><div class="ax">Not known to self</div><div class="ax">Known to others</div>' +
        "<div><b>Arena</b>" + esc(j.arena) + "</div><div><b>Blind spot</b>" + esc(j.blind) + '</div><div class="ax">Not known to others</div>' +
        "<div><b>Façade</b>" + esc(j.facade) + "</div><div><b>Unknown</b>" + esc(j.unknown) + "</div></div>");
    }
    (r.status || []).forEach(function (l) { out.push('<p class="st">' + esc(l) + "</p>"); });
    out.push("</div>");
    return out.join("\n");
  }

  function options(o) {
    var cs = o.cards;
    if (!Array.isArray(cs) || cs.length < 2 || cs.length > 3) no("cards: give two or three");
    var sug = cs.filter(function (c) { return c.suggested; });
    if (sug.length !== 1) no("cards: mark exactly one card suggested");
    if (!t(sug[0].why)) no("the suggested card needs a why: one clause on why it comes first");
    cs.forEach(function (c, i) {
      if (!t(c.title)) no("card " + (i + 1) + " needs a title");
      if (!t(c.grows)) no("card " + (i + 1) + " needs grows: the record it adds to");
      if (!Array.isArray(c.items) || !c.items.length) no("card " + (i + 1) + " needs at least one item");
      c.items.forEach(function (x) { if (!t(x.name) || !t(x.note)) no("card " + (i + 1) + ": every item needs a name and a note"); });
    });
    return ['<p class="k" style="margin:28px 0 10px;font-size:14px;font-weight:500;color:var(--text-primary,currentColor)">' + esc(o.heading || "Where this can go") + "</p>", '<div class="oc">']
      .concat(cs.map(function (c) {
        return '<div class="' + (c.suggested ? "c s" : "c") + '">' + (c.suggested ? '<span class="b">Suggested</span><p class="w">Why: ' + esc(c.why) + "</p>" : "") +
          '<p class="t">' + esc(c.title) + "</p>" + (t(c.outcome) ? '<p class="o">You end up with: ' + esc(c.outcome) + "</p>" : "") +
          c.items.map(function (x) { return '<p class="i">' + esc(x.name) + " <span>" + esc(x.note) + "</span></p>"; }).join("") +
          '<p class="g">Grows: ' + esc(c.grows) + "</p></div>";
      }), ["</div>"]).join("\n");
  }

  function render(spec) {
    spec = normalize(spec);
    var bad = [], parts = [], css = C.cardCss;
    function part(name, fn) { try { fn(); } catch (e) { bad.push(name + ": " + e.message); } }
    part("card", function () { parts.push(card(spec.card)); });
    if (spec.map) part("map", function () { var m = map(spec.map); parts.push(m[0]); css += m[1]; });
    if (spec.record) part("record", function () { parts.push(record(spec.record)); css += C.recCss; });
    if (spec.options) part("options", function () { parts.push(options(spec.options)); css += C.optCss; });
    if (bad.length) { var err = new Error("problems"); err.list = bad; throw err; }
    C.short.forEach(function (p) { css = css.split(p[0]).join(p[1]); });
    var out = parts.join("\n").split("@@STYLE@@").join("<style>" + C.wrap + css + "</style>"), n = out.indexOf("\n");
    return out.slice(0, n) + '\n<div class="lw">\n' + out.slice(n + 1) + "\n</div>";
  }

  if (typeof module !== "undefined" && module.exports) { module.exports = { render: render }; return; }
  root.drawLesson = function (spec) {
    var el = document.getElementById("lesson");
    try { el.innerHTML = render(spec); }
    catch (e) {
      el.innerHTML = '<p style="font-size:14px;margin:0 0 6px;color:var(--text-primary)">This card could not be drawn. Ask Claude to fix it:</p><ul style="font-size:13px;margin:0;padding-left:18px;color:var(--text-secondary)">' +
        (e.list || [e.message]).map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>";
    }
  };
})(typeof window !== "undefined" ? window : this);
