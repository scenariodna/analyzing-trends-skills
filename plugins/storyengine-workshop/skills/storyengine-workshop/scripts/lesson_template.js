/* StoryEngine Workshop lesson widget, template v1. Draws the summary card, map, research
   record and option cards when the widget calls drawLesson(content). Styles, colours and map geometry are generated
   from the skill's own render scripts; do not edit them here. Never change a published
   version: publish a new one, so earlier lessons keep their design. */
(function (root) {
  "use strict";
  var C = /*CONST*/null;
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
