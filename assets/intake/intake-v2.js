/* Companion intake v2 (preview). One script for EN and ES; all words live in the HTML. */
(function () {
  "use strict";
  var form = document.getElementById("intake");
  if (!form) return;

  /* ---- Sending ----
     PREVIEW_STUB = true: nothing leaves the device. "Send" walks to the thanks page.
     Go-live (separate yes): set PREVIEW_STUB = false and ENDPOINT to the FormSubmit alias,
     e.g. "https://formsubmit.co/ajax/<alias>". Never point a preview at a live endpoint.
     Any manual test send must carry the label EVE_SMOKE in the name field. */
  var PREVIEW_STUB = true;
  var ENDPOINT = "";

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
  var state = { screen: "welcome", order: {}, reviewing: false, sc5: "unset" };
  var sending = false;

  function t(el, key) { return el.getAttribute("data-msg-" + key) || form.getAttribute("data-msg-" + key) || ""; }

  /* ---------- storage ---------- */
  function collect() {
    var data = {};
    Array.prototype.forEach.call(form.elements, function (el) {
      if (!el.name || el.type === "submit" || el.type === "button" || el.name.charAt(0) === "_") return;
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
      localStorage.setItem(KEY, JSON.stringify({ v: 1, screen: state.screen, order: state.order, sc5: state.sc5, data: collect(), ts: Date.now() }));
      if (!flash) return;
      try { sessionStorage.removeItem(SENT); } catch (x) {} // a real edit means a new intake has started
      savedEl.classList.add("on");
      clearTimeout(savedTimer);
      savedTimer = setTimeout(function () { savedEl.classList.remove("on"); }, 1600);
    } catch (e) { /* storage off: the form still works, it just won't resume */ }
  }
  function saveSoon() { clearTimeout(saveTimer); saveTimer = setTimeout(function () { save(true); }, 250); }
  function load() {
    try { var raw = localStorage.getItem(KEY); return raw ? JSON.parse(raw) : null; } catch (e) { return null; }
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
      var frac = target.getAttribute("data-frac");
      var done = frac !== null ? (step - 1) + parseFloat(frac) : step;
      bar.style.width = Math.round((done / 6) * 1000) / 10 + "%";
      var label = progText.replace("{n}", step) + " · " + target.getAttribute("data-step-name");
      var sub = target.getAttribute("data-sub");
      if (sub) label += " · " + sub;
      progNow.textContent = label;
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
    switch (id) {
      case "welcome": return "s1";
      case "s1": return "s2";
      case "s2": return "s3";
      case "s3": return "sc1";
      case "sc1": return "sc2";
      case "sc2": return "sc3";
      case "sc3": return "sc4";
      case "sc4": return "sc5-offer";
      case "sc5-offer": return "s4";
      case "sc5": return "s4";
      case "s4": return "s5";
      case "s5": return "s6";
    }
    return "welcome";
  }
  function prevOf(id) {
    switch (id) {
      case "s1": return "welcome";
      case "s2": return "s1";
      case "s3": return "s2";
      case "sc1": return "s3";
      case "sc2": return "sc1";
      case "sc3": return "sc2";
      case "sc4": return "sc3";
      case "sc5-offer": return "sc4";
      case "sc5": return "sc5-offer";
      case "s4": return state.sc5 === "yes" ? "sc5" : "sc5-offer";
      case "s5": return "s4";
      case "s6": return "s5";
    }
    return "welcome";
  }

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
    saveSoon();
  });
  form.addEventListener("change", saveSoon);

  /* ---------- buttons ---------- */
  document.addEventListener("click", function (e) {
    var b = e.target.closest("button[data-act]");
    if (!b || !(form.contains(b) || progress.contains(b))) return;
    var act = b.getAttribute("data-act");
    var screen = b.closest(".screen");
    if (act === "next") { e.preventDefault(); if (validate(screen)) show(state.reviewing && screen.id !== "s6" && b.hasAttribute("data-to-card") ? "s6" : nextOf(screen.id)); }
    else if (act === "back") { e.preventDefault(); show(prevOf(screen.id)); }
    else if (act === "card") { e.preventDefault(); if (validate(screen)) show("s6"); }
    else if (act === "start") { e.preventDefault(); show("s1"); }
    else if (act === "resume") { e.preventDefault(); show(state.resumeTo || "s1"); }
    else if (act === "restart") {
      e.preventDefault(); clearSaved(); form.reset(); state.order = {}; state.reviewing = false; state.sc5 = "unset";
      placeChoices(); document.getElementById("resume").hidden = true; show("s1");
    }
    else if (act === "sc5-yes") { e.preventDefault(); state.sc5 = "yes"; show("sc5"); }
    else if (act === "sc5-skip") {
      e.preventDefault(); state.sc5 = "no";
      byId.sc5.querySelectorAll("input[type=radio]").forEach(function (r) { r.checked = false; });
      var o = byId.sc5.querySelector("textarea"); if (o) o.value = "";
      show(state.reviewing ? "s6" : "s4");
    }
    else if (act === "edit") { e.preventDefault(); show(b.getAttribute("data-goto")); }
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
    var who = [val("contact_name"), val("contact_email")].filter(Boolean).join(" · ");
    put("who", who);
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
    var scenes = [];
    form.querySelectorAll("[data-scene-holder]").forEach(function (h) {
      var n = h.getAttribute("data-scene-holder");
      if (n === "5" && state.sc5 !== "yes") return;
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
    if (val("brief_look_voice_link")) look.push({ lead: form.getAttribute("data-msg-voice"), text: form.getAttribute("data-msg-voice-yes") });
    putList("look", look);
  }

  /* ---------- send (double-submit guard) ---------- */
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (sending) return;
    var screen = byId.s6;
    if (!validate(screen)) return;
    sending = true;
    var btn = form.querySelector('button[type="submit"]');
    btn.disabled = true; btn.setAttribute("aria-disabled", "true");
    btn.textContent = btn.getAttribute("data-sending");
    var status = document.getElementById("send-status");
    if (status) status.textContent = btn.getAttribute("data-sending");
    // Done/open: blank brief fields become open questions for the walk-through.
    var data = collect(), open = [];
    Object.keys(data).forEach(function (k) { if (k.indexOf("brief_") === 0 && k !== "brief_open_blank" && (Array.isArray(data[k]) ? !data[k].length : !String(data[k]).trim())) open.push(k); });
    form.elements.brief_open_blank.value = open.join(", ");
    form.elements.submitted_at.value = new Date().toISOString();
    if (PREVIEW_STUB || !ENDPOINT) {
      try { sessionStorage.setItem("txai_intake_v2_preview_sends", String(1 + parseInt(sessionStorage.getItem("txai_intake_v2_preview_sends") || "0", 10))); } catch (x) {}
      setTimeout(function () { clearSaved(); try { sessionStorage.setItem(SENT, "1"); } catch (x) {} location.assign(thanksUrl); }, reduce ? 50 : 500);
      return;
    }
    fetch(ENDPOINT, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } })
      .then(function (r) { if (!r.ok) throw new Error(String(r.status)); clearSaved(); try { sessionStorage.setItem(SENT, "1"); } catch (x) {} location.assign(thanksUrl); })
      .catch(function () {
        sending = false; btn.disabled = false; btn.removeAttribute("aria-disabled");
        btn.textContent = btn.getAttribute("data-label");
        if (status) status.textContent = form.getAttribute("data-msg-sendfail");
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
    state = { screen: "welcome", order: {}, reviewing: false, sc5: "unset" };
    placeChoices();
    var rs = document.getElementById("resume"); if (rs) rs.hidden = true;
    screens.forEach(function (sc) { sc.hidden = sc.id !== "welcome"; });
    progress.hidden = true;
    try { history.replaceState({ s: "welcome" }, "", location.pathname + location.search); } catch (x) {}
    try { localStorage.removeItem(KEY); } catch (x) {}
    return true;
  }
  window.addEventListener("pageshow", function () { wipeIfSent(); });
  // carry answers across a language switch, and keep them if the tab closes mid-typing
  document.querySelectorAll("a.lang").forEach(function (a) { a.addEventListener("click", function () { if (state.screen !== "welcome") save(); }); });
  window.addEventListener("pagehide", function () { try { if (sessionStorage.getItem(SENT) !== "1" && state.screen !== "welcome") save(); } catch (x) {} });

  /* ---------- start ---------- */
  // Screens are ids; keep the browser from jumping to them on load.
  try { history.scrollRestoration = "manual"; } catch (e) {}
  window.addEventListener("load", function () { if (window.scrollY < 200) window.scrollTo(0, 0); });
  var saved = wipeIfSent() ? null : load();
  if (saved && saved.data) {
    state.order = saved.order || {};
    state.sc5 = saved.sc5 || "unset";
    apply(saved.data);
    // reopen "my own words" boxes that have text
    form.querySelectorAll(".own textarea").forEach(function (ta) {
      if (ta.value.trim()) { var box = ta.closest(".own"); box.hidden = false; var tg = form.querySelector('[aria-controls="' + box.id + '"]'); if (tg) tg.setAttribute("aria-expanded", "true"); }
    });
  }
  placeChoices();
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
