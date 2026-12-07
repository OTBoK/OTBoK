/* OTBoK site script: the search box in the header.

   Works like the one in the Rosetta User Manual. The page list it searches,
   assets/js/search-index.js, is made by Jekyll on every build and is only
   loaded the first time someone uses the box, so pages stay quick to open. */
(function () {
  "use strict";

  function esc(s) {
    return s.replace(/[&<>"]/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c];
    });
  }

  /* The index text still has HTML codes such as &amp; - turn them back into characters.
     A <textarea> only ever holds text, so nothing in it can run. */
  var decoder = document.createElement("textarea");
  function decode(s) {
    if (s.indexOf("&") === -1) return s;
    decoder.innerHTML = s;
    return decoder.value;
  }

  /* Letters with accents match their plain forms, so "guilloche" finds "Guilloché". */
  function plain(s) {
    return s.normalize ? s.normalize("NFD").replace(/[̀-ͯ]/g, "") : s;
  }

  function words(q) {
    return plain(q.toLowerCase()).split(/[^a-z0-9.#-]+/).filter(function (w) { return w.length > 1; });
  }

  function count(hay, w) {
    var n = 0, i = hay.indexOf(w);
    while (i !== -1) { n++; i = hay.indexOf(w, i + w.length); }
    return n;
  }

  function search(q) {
    var ws = words(q), pages = window.OTBOK_SEARCH || [], out = [];
    if (!ws.length) return out;
    pages.forEach(function (p) {
      if (!p.lt) {                       // lower-case, accent-free copies, made once
        p.t = decode(p.t);
        p.x = decode(p.x);
        p.h = p.h.map(function (h) { return [h[0], decode(h[1])]; });
        p.lt = plain(p.t.toLowerCase());
        p.lx = plain(p.x.toLowerCase());
        p.lh = p.h.map(function (h) { return plain(h[1].toLowerCase()); });
      }
      var score = 0, ok = true;
      ws.forEach(function (w) {
        var inT = count(p.lt, w), inX = count(p.lx, w), inH = 0;
        p.lh.forEach(function (h) { inH += count(h, w); });
        if (!inT && !inX && !inH) ok = false;
        score += inT * 20 + inH * 6 + Math.min(inX, 15);
      });
      if (!ok) return;
      // the section heading that matches most words, to link straight to it
      var best = null, bestN = 0;
      p.lh.forEach(function (lh, i) {
        var n = 0;
        ws.forEach(function (w) { if (lh.indexOf(w) !== -1) n++; });
        if (n > bestN) { best = p.h[i]; bestN = n; }
      });
      // a snippet around the first match in the text
      var at = -1;
      ws.forEach(function (w) { var i = p.lx.indexOf(w); if (i !== -1 && (at === -1 || i < at)) at = i; });
      var snip = "";
      if (at !== -1) {
        var s = Math.max(0, at - 60), e = Math.min(p.x.length, at + 110);
        snip = (s > 0 ? "…" : "") + p.x.slice(s, e) + (e < p.x.length ? "…" : "");
      }
      out.push({ p: p, score: score, head: best, snip: snip });
    });
    out.sort(function (a, b) { return b.score - a.score; });
    return out.slice(0, 15);
  }

  function highlight(text, ws) {
    var h = esc(text), flat = plain(h);
    if (flat.length !== h.length) flat = h;           // keep positions lined up
    var marks = [];
    ws.forEach(function (w) {
      var re = new RegExp(w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"), "ig"), m;
      while ((m = re.exec(flat))) marks.push([m.index, m.index + m[0].length]);
    });
    if (!marks.length) return h;
    marks.sort(function (a, b) { return a[0] - b[0]; });
    var out = "", pos = 0;
    marks.forEach(function (r) {
      if (r[0] < pos) return;                          // overlapping match
      out += h.slice(pos, r[0]) + "<mark>" + h.slice(r[0], r[1]) + "</mark>";
      pos = r[1];
    });
    return out + h.slice(pos);
  }

  function setUpSearch() {
    var box = document.querySelector(".site-search");
    if (!box) return;
    box.hidden = false;
    var input = box.querySelector("input"), list = box.querySelector(".search-results"), sel = -1;
    var loading = null;

    function load(then) {
      if (window.OTBOK_SEARCH) { then(); return; }
      if (!loading) {
        loading = [];
        var s = document.createElement("script");
        s.src = box.getAttribute("data-index");
        s.onload = function () { loading.forEach(function (f) { f(); }); };
        s.onerror = function () {
          list.innerHTML = '<p class="search-none">Search could not be loaded.</p>';
          list.hidden = false;
        };
        document.head.appendChild(s);
      }
      loading.push(then);
    }

    function links() { return list.querySelectorAll("a"); }
    function mark(i) {
      var a = links();
      if (!a.length) return;
      sel = (i + a.length) % a.length;
      for (var k = 0; k < a.length; k++) a[k].classList.toggle("active", k === sel);
      a[sel].scrollIntoView({ block: "nearest" });
    }
    function show() {
      var q = input.value.trim();
      sel = -1;
      if (!q) { list.hidden = true; list.innerHTML = ""; return; }
      load(function () {
        if (input.value.trim() !== q) return;          // typing moved on
        var ws = words(q), res = search(q);
        if (!res.length) {
          list.innerHTML = '<p class="search-none">Nothing found for “' + esc(q) + '”.</p>';
        } else {
          list.innerHTML = res.map(function (r) {
            var href = r.p.u + (r.head ? "#" + r.head[0] : "");
            return '<a href="' + esc(href) + '"><span class="search-title">' + highlight(r.p.t, ws) +
              (r.head ? ' <span class="search-head">› ' + highlight(r.head[1], ws) + "</span>" : "") +
              "</span>" +
              (r.snip ? '<span class="search-snip">' + highlight(r.snip, ws) + "</span>" : "") + "</a>";
          }).join("");
        }
        list.hidden = false;
      });
    }

    input.addEventListener("input", show);
    input.addEventListener("focus", function () { load(function () {}); if (input.value.trim()) show(); });
    input.addEventListener("keydown", function (e) {
      if (e.key === "ArrowDown") { e.preventDefault(); mark(sel + 1); }
      else if (e.key === "ArrowUp") { e.preventDefault(); mark(sel - 1); }
      else if (e.key === "Enter") {
        var a = links();
        if (a.length) { e.preventDefault(); window.location.href = a[sel < 0 ? 0 : sel].getAttribute("href"); }
      } else if (e.key === "Escape") { list.hidden = true; input.blur(); }
    });
    document.addEventListener("click", function (e) { if (!box.contains(e.target)) list.hidden = true; });
    // "/" jumps to the search box, as on many sites
    document.addEventListener("keydown", function (e) {
      if (e.key === "/" && document.activeElement !== input &&
          !/input|textarea|select/i.test(document.activeElement.tagName)) {
        e.preventDefault(); input.focus();
      }
    });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", setUpSearch);
  else setUpSearch();
})();
