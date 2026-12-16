/* Companion intake v2 (preview). One script for EN and ES; all words live in the HTML. */
(function () {
  "use strict";
  var form = document.getElementById("intake");
  if (!form) return;

  /* ---- Sending ----
     ENDPOINT is the AJAX form of the same FormSubmit mailbox live intake.html posts to.
     Hidden fields (_subject, _cc, _template, _captcha, _next) match that live form; _next
     is set at send time to this origin's preview thanks page. PREVIEW_STUB is false, so
     Send can really deliver. A dry-run wait on Michael's yes must use EVE_SMOKE in the name.
     Automated tests must intercept POSTs so nothing actually leaves. */
  var PREVIEW_STUB = false;
  var ENDPOINT = "https://formsubmit.co/ajax/intake@texanoai.com";

  var lang = form.getAttribute("data-lang") || "en";
  var thanksUrl = form.getAttribute("data-thanks");
  // One save key for both languages: field names are identical, so answers carry across a language switch.
  var KEY = "txai_intake_v2";
  var SENT = "txai_intake_v2_sent";
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var screens = Array.prototype.slice.call(document.querySelectorAll(".screen"));
  var byId = {};
  screens.forEach(function (s) { byId[s.id] = s; });
  var progress = document.getElementById("progress");
  var bar = progress.querySelector(".bar > span");
  var progNow = progress.querySelector(".now");
  var progText = progress.getAttribute("data-label"); // "Step {n} of 6"
  var savedEl = progress.querySelector(".saved");
  var state = { screen: "welcome", order: {}, reviewing: false, path: "" };
  // scene sets per path come from the build (one config list in build.py)
  var PATHS = {}, PATH_LABELS = {};
  try { PATHS = JSON.parse(form.getAttribute("data-msg-paths") || "{}"); PATH_LABELS = JSON.parse(form.getAttribute("data-msg-path-labels") || "{}"); } catch (x) {}
  function active() { return (PATHS[state.path] || []).map(function (n) { return "sc" + n; }); }
  var sending = false;
  /* ---- Option A anti-spam (Eve-approved, Hour 2): keep AJAX + _honey; plus a dwell timer, a human-interaction gate,
     and a final check that the consent box was ticked by a real click/tap or key. No captcha, no third party. ---- */
  var T0 = Date.now(), MIN_DWELL_MS = 8000, human = { moves: 0, inputs: 0, consent: false };
  ["pointerdown", "keydown", "touchstart"].forEach(function (ev) { document.addEventListener(ev, function (e) { if (e.isTrusted) { human.inputs++; saveHuman(); } }, { passive: true, capture: true }); });
  /* Hour 3 (Corin): the interaction counts survive a reload, Save and leave, and an EN/ES switch.
     They live in their own localStorage key, not in the answers, so no new field is ever sent. */
  var HKEY = "txai_intake_v2_h";
  function saveHuman() { try { localStorage.setItem(HKEY, JSON.stringify({ m: human.moves, i: human.inputs, c: human.consent, ts: Date.now() })); } catch (x) {} }
  function loadHuman() {
    try {
      var h = JSON.parse(localStorage.getItem(HKEY) || "null");
      if (!h || !h.ts || Date.now() - h.ts > TTL_MS) return null;
      return h;
    } catch (x) { return null; }
  }
  function clearHuman() { try { localStorage.removeItem(HKEY); } catch (x) {} }
  function humanOk() { return Date.now() - T0 >= MIN_DWELL_MS && human.moves >= 3 && human.inputs >= 3 && human.consent; }
  function humanStrong() { return human.moves >= 3 && human.inputs >= 3; }
  // Consent counts as a real tick when the box is checked and this visit had real interaction. The earlier rule also
  // needed the change event's isTrusted flag and a saved flag, which could leave a visibly checked box "not consented"
  // after a reload or a restored session, and the send was then refused.
  function syncConsent() {
    var c = form.elements.consent_privacy;
    if (c && c.checked && (human.inputs > 0 || human.moves > 0)) human.consent = true;
  }
  var TTL_MS = 14 * 24 * 60 * 60 * 1000; // saved answers expire after 14 days

  function t(el, key) { return el.getAttribute("data-msg-" + key) || form.getAttribute("data-msg-" + key) || ""; }

  /* ---------- storage ---------- */
  function sanitizeRef(raw) {
    var s = String(raw || "").trim().replace(/[^A-Za-z0-9_-]/g, "");
    return s.length > 64 ? s.slice(0, 64) : s;
  }
  function applyRef() {
    var el = form.elements.intake_ref;
    if (!el) return;
    var raw = "";
    try { raw = new URLSearchParams(location.search).get("ref") || ""; } catch (x) {}
    el.value = sanitizeRef(raw);
  }
  function collect() {
    var data = {};
    Array.prototype.forEach.call(form.elements, function (el) {
      if (!el.name || el.type === "submit" || el.type === "button" || el.name.charAt(0) === "_" || el.name === "intake_ref") return;
      if (el.type === "radio") { if (el.checked) data[el.name] = el.value; else if (!(el.name in data)) data[el.name] = ""; return; }
      if (el.type === "checkbox") { data[el.name] = data[el.name] || []; if (el.checked) data[el.name].push(el.value); return; }
      data[el.name] = el.value;
    });
    return data;
  }
  function apply(data) {
    Array.prototype.forEach.call(form.elements, function (el) {
      if (!el.name || !(el.name in data)) return;
      var v = data[el.name];
      if (el.type === "radio") el.checked = (el.value === v);
      else if (el.type === "checkbox") el.checked = Array.isArray(v) && v.indexOf(el.value) !== -1;
      else if (el.type !== "hidden" || el.hasAttribute("data-keep")) el.value = v;
    });
  }
  var saveTimer = null, savedTimer = null;
  function save(flash) {
    try {
      localStorage.setItem(KEY, JSON.stringify({ v: 1, screen: state.screen, order: state.order, path: state.path, data: collect(), ts: Date.now() }));
      if (!flash) return;
      try { sessionStorage.removeItem(SENT); } catch (x) {} // a real edit means a new intake has started
      savedEl.classList.add("on");
      clearTimeout(savedTimer);
      savedTimer = setTimeout(function () { savedEl.classList.remove("on"); }, 1600);
    } catch (e) { /* storage off: the form still works, it just won't resume */ }
  }
  function saveSoon() { clearTimeout(saveTimer); saveTimer = setTimeout(function () { save(true); }, 250); }
  function load() {
    try {
      var raw = localStorage.getItem(KEY); if (!raw) return null;
      var d = JSON.parse(raw);
      if (!d || !d.ts || Date.now() - d.ts > TTL_MS) { localStorage.removeItem(KEY); return null; }
      return d;
    } catch (e) { return null; }
  }
  function clearSaved() { try { localStorage.removeItem(KEY); } catch (e) {} }

  /* ---------- scene reply order (fresh per person, kept on resume) ---------- */
  function shuffle(a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var x = a[i]; a[i] = a[j]; a[j] = x; } return a; }
  function placeChoices() {
    document.querySelectorAll(".choices[data-scene]").forEach(function (list) {
      var n = list.getAttribute("data-scene");
      var items = Array.prototype.slice.call(list.children);
      var ids = items.map(function (li) { return li.getAttribute("data-id"); });
      var order = state.order[n];
      if (!order || order.length !== ids.length || order.some(function (x) { return ids.indexOf(x) === -1; })) order = state.order[n] = shuffle(ids.slice());
      order.forEach(function (id) { list.appendChild(list.querySelector('[data-id="' + id + '"]')); });
      var hid = form.querySelector('input[name="brief_standing_scene' + n + '_order"]');
      if (hid) hid.value = order.join(",");
    });
  }

  /* ---------- screens ---------- */
  function show(id, opts) {
    opts = opts || {};
    var target = byId[id] || byId.welcome;
    screens.forEach(function (s) { s.hidden = s !== target; });
    state.screen = target.id;
    var step = parseInt(target.getAttribute("data-step") || "0", 10);
    progress.hidden = step === 0;
    if (step) {
      // inside step 3 the bar moves a little on each scene
      // whole steps, except inside Step 3 where each scene fills a quarter of the step
      var frac = target.getAttribute("data-frac");
      var done = (step === 3 && frac !== null) ? (step - 1) + parseFloat(frac) : step;
      bar.style.width = Math.round((done / 6) * 1000) / 10 + "%";
      var stepTxt = progText.replace("{n}", step), sub = target.getAttribute("data-sub");
      var label = stepTxt + " · " + (sub && step === 3 ? sub : target.getAttribute("data-step-name"));
      progNow.textContent = "";
      var a1 = document.createElement("span"); a1.className = "nw"; a1.textContent = stepTxt; progNow.appendChild(a1);
      progNow.appendChild(document.createTextNode(" · "));
      var a2 = document.createElement("span"); a2.className = "nw"; a2.textContent = (sub && step === 3) ? sub : target.getAttribute("data-step-name"); progNow.appendChild(a2);
      bar.parentNode.setAttribute("aria-valuenow", String(step));
      bar.parentNode.setAttribute("aria-valuetext", label);
    }
    document.querySelectorAll(".back-to-card").forEach(function (b) { b.hidden = !state.reviewing || target.id === "s6"; });
    if (target.id === "s6") { state.reviewing = true; buildCard(); }
    if (!opts.noHistory) {
      var url = target.id === "welcome" ? location.pathname + location.search : "#" + target.id;
      try { history[opts.replace ? "replaceState" : "pushState"]({ s: target.id }, "", url); } catch (e) {}
    }
    window.scrollTo(0, 0);
    if (!opts.noFocus) {
      var h = target.querySelector("h1, h2");
      if (h) { h.setAttribute("tabindex", "-1"); h.focus({ preventScroll: true }); }
    }
    save();
  }
  function nextOf(id) {
    var a = active(), k = a.indexOf(id);
    if (k !== -1) return k + 1 < a.length ? a[k + 1] : "s4";
    switch (id) {
      case "welcome": return "path";
      case "path": return "s1";
      case "s1": return "s2";
      case "s2": return "s3";
      case "s3": return a[0] || "path";
      case "s4": return "s5";
      case "s5": return "s6";
    }
    return "welcome";
  }
  function prevOf(id) {
    var a = active(), k = a.indexOf(id);
    if (k !== -1) return k > 0 ? a[k - 1] : "s3";
    switch (id) {
      case "path": return "welcome";
      case "s1": return "path";
      case "s2": return "s1";
      case "s3": return "s2";
      case "s4": return a[a.length - 1] || "s3";
      case "s5": return "s4";
      case "s6": return "s5";
    }
    return "welcome";
  }
  /* ---------- path: labels follow it. Switching keeps every answer (switching back restores it);
     only the current path's scenes go on the card and in the payload. ---------- */
  function relabel() {
    var a = active(), tpl = form.getAttribute("data-msg-scof") || "";
    a.forEach(function (id, k) {
      var sc = byId[id]; if (!sc) return;
      var sub = tpl.replace("{n}", String(k + 1));
      sc.setAttribute("data-sub", sub);
      sc.setAttribute("data-frac", String((k + 1) / 4));
      var eb = sc.querySelector("[data-scof]"); if (eb) eb.textContent = sub;
      var nb = sc.querySelector('[data-act="next"]');
      if (nb) nb.textContent = form.getAttribute(k + 1 === a.length ? "data-msg-continue" : "data-msg-next-scene");
    });
    var ed = form.querySelector('.edit[data-goto^="sc"]'); if (ed && a[0]) ed.setAttribute("data-goto", a[0]);
  }
  function setPath(p) {
    if (p === state.path) return;
    state.path = p; relabel();
  }
  form.addEventListener("change", function (e) { if (e.target.name === "path" && e.target.checked) setPath(e.target.value); });
  // what Send would carry: every field except scenes outside the current path
  function inPath(name) { var m = /^brief_standing_scene(\d+)_/.exec(name); return !m || (PATHS[state.path] || []).indexOf(parseInt(m[1], 10)) !== -1; }
  function payload() {
    var fd = new FormData(form), out = new FormData();
    // multi-pick boxes go as one comma-separated value per field, so the mail table keeps every pick
    var multi = {};
    fd.forEach(function (v, k) {
      if (!inPath(k)) return;
      var el = form.querySelector('input[type="checkbox"][name="' + k + '"]');
      if (el && k !== "age_18_plus" && k !== "consent_privacy") { (multi[k] = multi[k] || []).push(v); return; }
      out.append(k, v);
    });
    Object.keys(multi).forEach(function (k) { out.set(k, multi[k].join(", ")); });
    // optional MMX / Ethics Pulse (Annie v2): a skip is sent empty, never a default (unchecked boxes are otherwise omitted)
    ["brief_mmx_motivation","brief_mmx_identity","brief_mmx_context","brief_mmx_time","brief_pulse_under_load","brief_pulse_assumption_check",
     "brief_mmx_motivation_other","brief_mmx_identity_other","brief_mmx_time_other","brief_skills_tools_used","region","intake_ref"].forEach(function (k) {
      if (!String(out.get(k) || "").trim()) out.set(k, "");
    });
    return out;
  }
  window.__txaiIntakePayload = function () { var o = {}; payload().forEach(function (v, k) { o[k] = v; }); return o; };

  /* ---------- validation (inline, announced) ---------- */
  function setErr(holder, ctrl, msg) {
    var err = holder.querySelector(".err");
    if (err) err.textContent = msg;
    (ctrl || holder).setAttribute("aria-invalid", msg ? "true" : "false");
  }
  function validate(screen) {
    var bad = [];
    screen.querySelectorAll("[data-check]").forEach(function (holder) {
      var kind = holder.getAttribute("data-check"), msg = "", ctrl = null, first = null;
      if (kind === "text") {
        ctrl = holder.querySelector("input, textarea"); first = ctrl;
        if (!ctrl.value.trim()) msg = t(holder, "required");
      } else if (kind === "email") {
        ctrl = holder.querySelector("input"); first = ctrl;
        var v = ctrl.value.trim();
        if (!v || !ctrl.checkValidity() || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) msg = t(holder, "required");
      } else if (kind === "url") {
        ctrl = holder.querySelector("input"); first = ctrl;
        var u = ctrl.value.trim();
        if (u && !/^https:\/\/[^\s.]+\.[^\s]{2,}$/i.test(u)) msg = t(holder, "required");
      } else if (kind === "check") {
        ctrl = holder.querySelector("input"); first = ctrl;
        if (!ctrl.checked) msg = t(holder, "required");
      } else if (kind === "radio") {
        first = holder.querySelector("input");
        if (!holder.querySelector("input:checked")) msg = t(holder, "required");
      } else if (kind === "scene") {
        first = holder.querySelector("input");
        var own = holder.querySelector("textarea");
        if (!holder.querySelector("input:checked") && !(own && own.value.trim())) msg = t(holder, "required");
      }
      setErr(holder, kind === "radio" || kind === "scene" ? holder : ctrl, msg);
      if (msg) bad.push(first || holder);
    });
    var sum = screen.querySelector(".err-summary");
    if (sum) sum.textContent = bad.length ? t(form, "summary").replace("{n}", bad.length) : "";
    if (bad.length) bad[0].focus();
    return bad.length === 0;
  }
  // clear an error as soon as it's fixed
  form.addEventListener("input", function (e) {
    var holder = e.target.closest("[data-check]");
    if (holder && holder.getAttribute("aria-invalid") === "true" || holder && holder.querySelector('[aria-invalid="true"]')) {
      var ok = true, kind = holder.getAttribute("data-check");
      if (kind === "radio") ok = !!holder.querySelector("input:checked");
      else if (kind === "scene") ok = !!holder.querySelector("input:checked") || !!(holder.querySelector("textarea") && holder.querySelector("textarea").value.trim());
      else if (kind === "check") ok = e.target.checked;
      else if (kind === "email") ok = e.target.checkValidity() && /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(e.target.value.trim());
      else if (kind === "url") ok = !e.target.value.trim() || /^https:\/\/[^\s.]+\.[^\s]{2,}$/i.test(e.target.value.trim());
      else ok = !!e.target.value.trim();
      if (ok) setErr(holder, kind === "radio" || kind === "scene" ? holder : e.target, "");
    }
    clearSummaryIfFixed(e.target);
    saveSoon();
  });
  function clearSummaryIfFixed(el) {
    var scr = el && el.closest && el.closest(".screen"); if (!scr) return;
    var sum = scr.querySelector(".err-summary");
    if (sum && sum.textContent && scr.querySelectorAll('[aria-invalid="true"]').length === 0) sum.textContent = "";
  }
  form.addEventListener("change", function (e) {
    var holder = e.target.closest("[data-check]");
    if (holder && (e.target.type === "radio" || e.target.type === "checkbox")) {
      var kind = holder.getAttribute("data-check");
      var ok2 = kind === "check" ? e.target.checked : !!holder.querySelector("input:checked");
      if (ok2 && (holder.getAttribute("aria-invalid") === "true" || holder.querySelector('[aria-invalid="true"]'))) setErr(holder, kind === "radio" || kind === "scene" ? holder : e.target, "");
    }
    if (e.target.name === "consent_privacy") { human.consent = !!e.target.checked && (e.isTrusted !== false || human.inputs > 0 || human.moves > 0); saveHuman(); }
    // MMX: at most two picks; "Something else" opens its own small box
    var fs = e.target.closest("fieldset[data-max]");
    if (fs && e.target.type === "checkbox") {
      var max = parseInt(fs.getAttribute("data-max"), 10);
      var on = fs.querySelectorAll("input[type=checkbox]:checked").length;
      fs.querySelectorAll("input[type=checkbox]").forEach(function (c) { if (!c.checked) { c.disabled = on >= max; c.closest(".chip").classList.toggle("is-off", on >= max); } });
    }
    syncOther();
    syncNone();
    clearSummaryIfFixed(e.target);
    saveSoon();
  });
  function syncOther() {
    form.querySelectorAll(".other-box").forEach(function (w) {
      var name = w.querySelector("input").name.replace(/_other$/, "");
      var on = !!form.querySelector('input[name="' + name + '"][value="other"]:checked');
      w.hidden = !on; if (!on) w.querySelector("input").value = "";
    });
    form.querySelectorAll("fieldset[data-max]").forEach(function (fs) {
      var max = parseInt(fs.getAttribute("data-max"), 10), on = fs.querySelectorAll("input[type=checkbox]:checked").length;
      fs.querySelectorAll("input[type=checkbox]").forEach(function (c) { if (!c.checked) { c.disabled = on >= max; c.closest(".chip").classList.toggle("is-off", on >= max); } else { c.disabled = false; c.closest(".chip").classList.remove("is-off"); } });
    });
  }
  // "None yet" hides "What do you already use?" (and clears it)
  function syncNone() {
    var w = document.getElementById("used-wrap"); if (!w) return;
    var none = !!form.querySelector('input[name="brief_skills_home_tool"][value="none"]:checked');
    w.hidden = none;
    if (none) w.querySelectorAll("input:checked").forEach(function (c) { c.checked = false; });
  }

  /* ---------- buttons ---------- */
  document.addEventListener("click", function (e) {
    var b = e.target.closest("button[data-act]");
    if (!b || !(form.contains(b) || progress.contains(b))) return;
    var act = b.getAttribute("data-act");
    var screen = b.closest(".screen");
    if (e.isTrusted && (act === "next" || act === "start" || act === "back" || act === "edit" || act === "card" || act === "resume")) { human.moves++; saveHuman(); }
    if (act === "next") { e.preventDefault(); if (validate(screen)) show(state.reviewing && screen.id !== "s6" && b.hasAttribute("data-to-card") ? "s6" : nextOf(screen.id)); }
    else if (act === "back") { e.preventDefault(); show(prevOf(screen.id)); }
    else if (act === "card") { e.preventDefault(); if (validate(screen)) show("s6"); }
    else if (act === "start") { e.preventDefault(); show("path"); }
    else if (act === "resume") { e.preventDefault(); show(state.resumeTo || "s1"); }
    else if (act === "restart") {
      e.preventDefault(); clearSaved(); clearHuman(); form.reset(); state.order = {}; state.reviewing = false; state.path = "";
      placeChoices(); relabel(); document.getElementById("resume").hidden = true; show("path");
    }
    else if (act === "edit") { e.preventDefault(); show(b.getAttribute("data-goto")); }
    else if (act === "print") { e.preventDefault(); buildCard(); save(); try { window.print(); } catch (x) {} }
    else if (act === "clear") {
      e.preventDefault();
      if (!window.confirm(form.getAttribute("data-msg-clear-confirm") || "")) return;
      clearSaved(); clearHuman(); form.reset(); state.order = {}; state.reviewing = false; state.path = "";
      form.querySelectorAll(".own").forEach(function (x) { x.hidden = true; });
      placeChoices(); relabel(); syncOther(); syncNone();
      document.getElementById("resume").hidden = true; show("welcome"); try { localStorage.removeItem(KEY); } catch (x) {}
    }
    else if (act === "reveal") {
      e.preventDefault();
      var r = document.getElementById(b.getAttribute("aria-controls"));
      var open = b.getAttribute("aria-expanded") === "true";
      r.hidden = open; b.setAttribute("aria-expanded", open ? "false" : "true");
      b.textContent = b.getAttribute(open ? "data-show" : "data-hide");
      b.setAttribute("aria-label", b.getAttribute(open ? "data-show-aria" : "data-hide-aria"));
    }
    else if (act === "leave") {
      e.preventDefault(); save(true);
      var lp = document.getElementById("leave-panel"); lp.hidden = false;
      var lh = lp.querySelector("[tabindex]"); if (lh) lh.focus();
    }
    else if (act === "stay") {
      e.preventDefault(); document.getElementById("leave-panel").hidden = true;
      var cur = byId[state.screen].querySelector("h1, h2"); if (cur) cur.focus();
    }
    else if (act === "own") {
      e.preventDefault();
      var box = document.getElementById(b.getAttribute("aria-controls"));
      var isOpen = b.getAttribute("aria-expanded") === "true";
      box.hidden = isOpen; b.setAttribute("aria-expanded", isOpen ? "false" : "true");
      if (!isOpen) {
        b.closest("[data-check]").querySelectorAll("input[type=radio]").forEach(function (r) { r.checked = false; });
        box.querySelector("textarea").focus();
      }
      saveSoon();
    }
  });
  // picking a reply after writing your own keeps your words but the pick counts
  form.addEventListener("change", function (e) {
    if (e.target.type === "radio" && e.target.closest(".choices")) {
      var holder = e.target.closest("[data-check]");
      var tog = holder.querySelector('[data-act="own"]');
      var box = tog && document.getElementById(tog.getAttribute("aria-controls"));
      if (box && !box.querySelector("textarea").value.trim()) { box.hidden = true; tog.setAttribute("aria-expanded", "false"); }
    }
  });
  // Enter in a one-line field moves forward instead of submitting the whole form
  form.addEventListener("keydown", function (e) {
    if (e.key !== "Enter" || e.isComposing) return;
    var el = e.target;
    if (el.tagName === "TEXTAREA" || el.tagName === "BUTTON" || el.tagName === "A" || el.tagName === "SELECT") return;
    if (el.type === "checkbox" || el.type === "radio") return;
    e.preventDefault();
    var screen = el.closest(".screen");
    var nb = screen && screen.querySelector('[data-act="next"]');
    if (nb) nb.click();
  });
  window.addEventListener("popstate", function (e) {
    var id = (e.state && e.state.s) || location.hash.replace("#", "") || "welcome";
    if (byId[id]) show(id, { noHistory: true });
  });

  /* ---------- review card (plain words, built with textContent only) ---------- */
  function val(name) { var el = form.elements[name]; if (!el) return ""; if (el.length && el[0] && el[0].type === "radio") { var c = form.querySelector('input[name="' + name + '"]:checked'); return c ? c.value : ""; } return (el.value || "").trim(); }
  function labelFor(name) { var c = form.querySelector('input[name="' + name + '"]:checked'); return c ? (c.getAttribute("data-say") || c.closest("label").querySelector(".lbl").textContent.trim()) : ""; }
  function labelsFor(name) { return Array.prototype.map.call(form.querySelectorAll('input[name="' + name + '"]:checked'), function (c) { return c.getAttribute("data-say") || c.closest("label").querySelector(".lbl").textContent.trim(); }); }
  function put(slot, text, quote) {
    var el = form.querySelector('[data-card="' + slot + '"]');
    if (!el) return;
    el.textContent = "";
    if (text) { el.textContent = quote ? "“" + text + "”" : text; el.className = quote ? "quote" : ""; }
    else { el.textContent = form.getAttribute("data-msg-empty"); el.className = "empty"; }
  }
  function putList(slot, items) {
    var ul = form.querySelector('[data-card="' + slot + '"]');
    if (!ul) return;
    ul.textContent = "";
    if (!items.length) { var li = document.createElement("li"); li.className = "empty"; li.textContent = form.getAttribute("data-msg-empty"); ul.appendChild(li); return; }
    items.forEach(function (x) { var li = document.createElement("li"); if (x.lead) { var b = document.createElement("strong"); b.textContent = x.lead + " "; li.appendChild(b); } li.appendChild(document.createTextNode(x.text)); ul.appendChild(li); });
  }
  function buildCard() {
    var who = [val("contact_name"), val("contact_email")].filter(Boolean).join("\u00A0· ");
    put("who", who);
    var region = val("region"), regEl = form.querySelector('[data-card="region"]');
    if (regEl) {
      if (region) {
        var lead = form.getAttribute("data-msg-region") || "";
        put("region", lead ? (lead + " " + region) : region, false);
        regEl.hidden = false;
      } else { regEl.textContent = ""; regEl.hidden = true; }
    }
    var tool = labelFor("brief_skills_home_tool"), dev = labelFor("brief_skills_device"), also = labelsFor("brief_skills_tools_used");
    put("where", [tool, dev, also.length ? form.getAttribute("data-msg-also") + " " + also.join(", ") : ""].filter(Boolean).join(" · "));
    var assume = form.querySelector('[data-card="assume"]');
    if (assume) {
      var dv = form.querySelector('input[name="brief_skills_device"]:checked');
      var tl = form.querySelector('input[name="brief_skills_home_tool"]:checked');
      var line = "";
      if (tl && dv) line = assume.getAttribute("data-tpl").replace("{tool}", tl.getAttribute("data-plain") || tool).replace("{device}", dv.getAttribute("data-plain") || dev);
      assume.textContent = line || form.getAttribute("data-msg-empty");
    }
    put("clear_day", val("brief_memory_clear_day"), true);
    put("loves", val("brief_memory_loves"), true);
    put("beside", val("brief_memory_beside"), true);
    var mmx = [], ML = {};
    try { ML = JSON.parse(form.getAttribute("data-msg-mmx-labels") || "{}"); } catch (x) {}
    Object.keys(ML).forEach(function (name) {
      var picks = labelsFor(name), other = form.elements[name + "_other"] ? String(form.elements[name + "_other"].value || "").trim() : "";
      if (other) picks = picks.map(function (p) { return p; }).concat(["“" + other + "”"]);
      if (picks.length) mmx.push({ lead: ML[name] + ":", text: picks.join(", ") });
    });
    function row(slot, name) {
      var r = form.querySelector('[data-card-row="' + slot + '"]'); if (!r) return;
      var v = val(name); r.hidden = !v; if (v) put(slot, v, true);
    }
    row("topics", "brief_memory_topics"); row("notes", "brief_open_notes");
    var mmxUl = form.querySelector('[data-card="mmx"]');
    var mmxFloor = form.querySelector('[data-card="mmx-floor"]');
    if (mmxUl) {
      if (mmx.length) { putList("mmx", mmx); mmxUl.hidden = false; }
      else { mmxUl.textContent = ""; mmxUl.hidden = true; }
    }
    if (mmxFloor) {
      mmxFloor.hidden = !mmx.length;
      if (mmx.length) mmxFloor.textContent = form.getAttribute("data-msg-mmx-floor") || "";
    }
    var scenes = [];
    var vals = {}; try { vals = JSON.parse(form.getAttribute("data-msg-path-vals") || "{}"); } catch (x) {}
    put("path", vals[state.path] || "");
    active().forEach(function (id) {
      var h = byId[id] && byId[id].querySelector("[data-scene-holder]"); if (!h) return;
      var title = h.getAttribute("data-title");
      var pick = h.querySelector("input:checked");
      var own = (h.querySelector("textarea") || {}).value || "";
      // our own summary of a picked reply: no quote marks (only the person's own words are quoted)
      if (pick) scenes.push({ lead: title + ":", text: pick.closest(".choice").querySelector(".lbl").textContent.trim() });
      else if (own.trim()) scenes.push({ lead: title + ":", text: "“" + own.trim() + "”" + " " + form.getAttribute("data-msg-own") });
    });
    putList("scenes", scenes);
    put("steering", labelFor("brief_standing_steering"));
    putList("memory", labelsFor("brief_memory_keep").map(function (x) { return { text: x }; }));
    put("be_with", val("brief_standing_be_with_me"), true);
    put("info", val("brief_skills_learning"), true);
    put("slow", val("brief_offpage_take_slow"), true);
    var look = [];
    if (val("brief_look_name")) look.push({ lead: form.getAttribute("data-msg-name"), text: val("brief_look_name") });
    var vibeSel = form.elements.brief_look_vibe;
    if (vibeSel && vibeSel.value) look.push({ lead: form.getAttribute("data-msg-vibe"), text: vibeSel.options[vibeSel.selectedIndex].text });
    if (val("brief_look_picture")) look.push({ lead: form.getAttribute("data-msg-look"), text: val("brief_look_picture") });
    putList("look", look);
  }

  /* ---------- send (double-submit guard) ---------- */
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (sending) return;
    var screen = byId.s6;
    if (!validate(screen)) return;
    var status = document.getElementById("send-status");
    function fail(msg) {
      if (!status) return;
      status.textContent = msg; status.classList.add("is-error"); status.setAttribute("role", "alert");
      status.setAttribute("tabindex", "-1"); try { status.focus(); } catch (x) {}
    }
    // Anti-spam never fails silently (Safari submit bug, 2026-12-16): every blocked send shows a message.
    // The honeypot no longer blocks on its own: Safari autofill can fill a hidden text field, and the old silent
    // return then dropped a real person's send with no message, no POST and no thank-you page.
    // A filled honeypot still counts as a bot signal: the send goes ahead only if the human-interaction gate passed.
    syncConsent();
    var honeyFilled = !!(form.elements._honey && form.elements._honey.value);
    if (!humanOk() || (honeyFilled && !humanStrong())) { fail(form.getAttribute("data-msg-spam-wait")); return; }
    if (status) { status.classList.remove("is-error"); status.setAttribute("role", "status"); }
    sending = true;
    var btn = form.querySelector('button[type="submit"]');
    btn.disabled = true; btn.setAttribute("aria-disabled", "true");
    btn.textContent = btn.getAttribute("data-sending");
    if (status) status.textContent = btn.getAttribute("data-sending");
    // Done/open: blank brief fields become open questions for the walk-through.
    var data = collect(), open = [];
    Object.keys(data).forEach(function (k) { if (inPath(k) && k.indexOf("brief_") === 0 && k !== "brief_open_blank" && (Array.isArray(data[k]) ? !data[k].length : !String(data[k]).trim())) open.push(k); });
    form.elements.brief_open_blank.value = open.join(", ");
    form.elements.submitted_at.value = new Date().toISOString();
    applyRef();
    var nextEl = form.elements._next;
    if (nextEl) {
      var nextPath = nextEl.getAttribute("data-thanks-path") || thanksUrl || "";
      try { nextEl.value = new URL(nextPath, location.origin).href; } catch (x) { nextEl.value = nextPath; }
    }
    function goThanks() {
      try { sessionStorage.setItem("txai_intake_v2_preview_sends", String(1 + parseInt(sessionStorage.getItem("txai_intake_v2_preview_sends") || "0", 10))); } catch (x) {}
      clearSaved(); clearHuman(); try { sessionStorage.setItem(SENT, "1"); } catch (x) {} location.assign(thanksUrl);
    }
    if (PREVIEW_STUB || !ENDPOINT) {
      setTimeout(goThanks, reduce ? 50 : 500);
      return;
    }
    // Safari can leave a fetch pending forever on a stalled connection; give up after 20 s and show the error.
    var ctl = (typeof AbortController === "function") ? new AbortController() : null;
    var timer = setTimeout(function () { if (ctl) ctl.abort(); }, 20000);
    fetch(ENDPOINT, { method: "POST", body: payload(), headers: { Accept: "application/json" }, signal: ctl ? ctl.signal : undefined })
      .then(function (r) {
        clearTimeout(timer);
        if (!r.ok) throw new Error(String(r.status));
        // FormSubmit answers JSON {success:"true"|"false"}. A 200 with success "false" is a failed send: stay and say so.
        return r.text().then(function (txt) {
          var j = null; try { j = JSON.parse(txt); } catch (x) {}
          if (j && (j.success === "false" || j.success === false)) throw new Error("formsubmit: " + String(j.message || "not accepted"));
        });
      })
      .then(function () { goThanks(); })
      .catch(function () {
        clearTimeout(timer);
        sending = false; btn.disabled = false; btn.removeAttribute("aria-disabled");
        btn.textContent = btn.getAttribute("data-label");
        fail(form.getAttribute("data-msg-sendfail"));
      });
  });

  /* ---------- after a send: Back must not show the last person's answers ---------- */
  function wipeIfSent() {
    var sent = false;
    try { sent = sessionStorage.getItem(SENT) === "1"; } catch (x) {}
    if (!sent) return false;
    clearSaved(); form.reset();
    form.querySelectorAll(".own").forEach(function (b) { b.hidden = true; });
    form.querySelectorAll('[data-act="own"]').forEach(function (b) { b.setAttribute("aria-expanded", "false"); });
    form.querySelectorAll('[aria-invalid="true"]').forEach(function (x) { x.setAttribute("aria-invalid", "false"); });
    form.querySelectorAll(".err, .err-summary").forEach(function (x) { x.textContent = ""; });
    sending = false;
    var btn = form.querySelector('button[type="submit"]');
    if (btn) { btn.disabled = false; btn.removeAttribute("aria-disabled"); btn.textContent = btn.getAttribute("data-label"); }
    state = { screen: "welcome", order: {}, reviewing: false, path: "" };
    placeChoices(); relabel();
    var rs = document.getElementById("resume"); if (rs) rs.hidden = true;
    screens.forEach(function (sc) { sc.hidden = sc.id !== "welcome"; });
    progress.hidden = true;
    try { history.replaceState({ s: "welcome" }, "", location.pathname + location.search); } catch (x) {}
    try { localStorage.removeItem(KEY); } catch (x) {}
    applyRef();
    return true;
  }
  window.addEventListener("pageshow", function () { wipeIfSent(); });
  // carry answers across a language switch, and keep them if the tab closes mid-typing
  document.querySelectorAll("a.lang").forEach(function (a) {
    a.addEventListener("click", function () {
      if (state.screen !== "welcome") save();
      try {
        var u = new URL(a.getAttribute("href"), location.href);
        u.search = location.search;
        a.setAttribute("href", u.pathname + u.search + u.hash);
      } catch (x) {}
    });
  });
  window.addEventListener("pagehide", function () { try { if (sessionStorage.getItem(SENT) !== "1" && state.screen !== "welcome") save(); } catch (x) {} });

  /* ---------- start ---------- */
  // Screens are ids; keep the browser from jumping to them on load.
  try { history.scrollRestoration = "manual"; } catch (e) {}
  window.addEventListener("load", function () { if (window.scrollY < 200) window.scrollTo(0, 0); });
  var saved = wipeIfSent() ? null : load();
  if (!saved) clearHuman();
  else {
    var hh = loadHuman();
    if (hh) {
      human.moves = hh.m || 0; human.inputs = hh.i || 0;
      var cd = saved.data && saved.data.consent_privacy;
      human.consent = !!hh.c && Array.isArray(cd) && cd.indexOf("yes") !== -1; // only if that same visit ticked it for real
    }
    // a returning visitor who was past the welcome already moved through the steps on this device
    if (saved.screen && saved.screen !== "welcome") { human.moves = Math.max(human.moves, 3); human.inputs = Math.max(human.inputs, 3); }
  }
  if (saved && saved.data) {
    state.order = saved.order || {};
    apply(saved.data);
    state.path = (saved.data && saved.data.path) || saved.path || "";
    // reopen "my own words" boxes that have text
    form.querySelectorAll(".own textarea").forEach(function (ta) {
      if (ta.value.trim()) { var box = ta.closest(".own"); box.hidden = false; var tg = form.querySelector('[aria-controls="' + box.id + '"]'); if (tg) tg.setAttribute("aria-expanded", "true"); }
    });
  }
  applyRef();
  placeChoices();
  relabel();
  syncOther();
  syncNone();
  var hashId = location.hash.replace("#", "");
  if (saved && saved.screen && saved.screen !== "welcome") {
    state.resumeTo = saved.screen;
    state.reviewing = saved.screen === "s6";
    // a reload drops you back where you were
    show(byId[hashId] && hashId !== "welcome" ? hashId : saved.screen, { replace: true, noFocus: true });
  } else {
    show("welcome", { replace: true, noFocus: true });
  }
  var resume = document.getElementById("resume");
  if (resume && saved && saved.screen && saved.screen !== "welcome") resume.hidden = false;
})();
