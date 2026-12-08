/* Guides dropdown (preview 2026-11-25).
   To add a guide: add one line to GUIDES below and a card on /guides/index.html.
   Every page's Guides menu is rebuilt from this list, so the nav stays in step everywhere.
   The HTML inside each menu is the no-JavaScript fallback. */
(function () {
  var GUIDES = [
    { title: "Visual Artists", href: "/guides/visual-artists/" }
  ];

  function norm(p) { return (p || "/").replace(/index\.html$/, "").replace(/\/?$/, "/"); }
  var here = norm(location.pathname);

  var drops = Array.prototype.slice.call(document.querySelectorAll("details.nav-drop"));
  if (!drops.length) return;

  drops.forEach(function (d) {
    var menu = d.querySelector("[data-guides-menu]");
    if (menu) {
      var frag = document.createDocumentFragment();
      GUIDES.forEach(function (g) {
        var a = document.createElement("a");
        a.href = g.href;
        a.textContent = g.title;
        if (norm(g.href) === here) a.setAttribute("aria-current", "page");
        frag.appendChild(a);
      });
      var all = document.createElement("a");
      all.href = "/guides/";
      all.className = "nav-drop-all";
      all.textContent = "All guides";
      if (here === "/guides/") all.setAttribute("aria-current", "page");
      frag.appendChild(all);
      menu.innerHTML = "";
      menu.appendChild(frag);
    }
    if (here.indexOf("/guides/") === 0) d.classList.add("is-current");
    var summary = d.querySelector("summary");
    if (summary) summary.setAttribute("aria-expanded", d.open ? "true" : "false");
    d.addEventListener("toggle", function () {
      if (summary) summary.setAttribute("aria-expanded", d.open ? "true" : "false");
    });
  });

  function closeAll(except) {
    drops.forEach(function (d) { if (d !== except) d.open = false; });
  }
  document.addEventListener("click", function (e) {
    drops.forEach(function (d) { if (d.open && !d.contains(e.target)) d.open = false; });
  });
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    drops.forEach(function (d) {
      if (d.open) {
        d.open = false;
        var s = d.querySelector("summary");
        if (s && d.contains(document.activeElement)) s.focus();
      }
    });
  });
  document.addEventListener("focusin", function (e) {
    drops.forEach(function (d) { if (d.open && !d.contains(e.target)) d.open = false; });
  });
  closeAll(null);
})();

/* Phone menu controller (tap fix 2026-12-03).
   The per-page inline scripts still own open/close (they toggle body.nav-open, the backdrop,
   aria-expanded, Esc, and close on link taps). This keeps the open panel tappable and the page still:
   - while open on a phone, the panel is lifted to <body>, so no page-local z-index or stacking
     context (like .wrap { position: relative; z-index: 1 }) can put the backdrop on top of it;
     it returns to the header when the menu closes;
   - html gets .nav-lock while open (page behind the menu does not scroll; removed before a
     same-page #link scrolls, so smooth scroll works);
   - aria-expanded / aria-label always match the real state;
   - widening past the phone breakpoint (rotate / resize) or returning via back button closes it. */
(function () {
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav") || document.querySelector("nav.site-nav");
  if (!toggle || !nav || !window.MutationObserver || !window.matchMedia) return;
  var root = document.documentElement, body = document.body;
  var mq = window.matchMedia("(max-width: 1180px)");
  var marker = null, closeBtn = null;

  function lift() {
    if (marker || nav.parentNode === body) return;
    var focused = nav.contains(document.activeElement) ? document.activeElement : null;
    marker = document.createComment("site-nav-home");
    nav.parentNode.insertBefore(marker, nav);
    body.appendChild(nav);
    /* the panel sits over the hamburger, so give it its own 44px close button */
    if (!closeBtn) {
      closeBtn = document.createElement("button");
      closeBtn.type = "button";
      closeBtn.className = "nav-close";
      closeBtn.setAttribute("aria-label", "Close menu");
      closeBtn.innerHTML = "&times;";
      closeBtn.addEventListener("click", function () { toggle.click(); });
    }
    nav.insertBefore(closeBtn, nav.firstChild);
    if (focused && focused.focus) { try { focused.focus({ preventScroll: true }); } catch (e) {} }
  }
  function drop() {
    if (!marker) return;
    var focused = nav.contains(document.activeElement) ? document.activeElement : null;
    if (closeBtn && closeBtn.parentNode) closeBtn.parentNode.removeChild(closeBtn);
    if (marker.parentNode) {
      marker.parentNode.insertBefore(nav, marker);
      marker.parentNode.removeChild(marker);
    }
    marker = null;
    if (focused && focused.focus) { try { focused.focus({ preventScroll: true }); } catch (e) {} }
  }
  function apply() {
    var open = body.classList.contains("nav-open");
    if (open && !mq.matches) { toggle.click(); return; } /* desktop width: let the page's own handler close it */
    if (open) { lift(); root.classList.add("nav-lock"); }
    else { drop(); root.classList.remove("nav-lock"); }
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
    toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
  }
  new MutationObserver(apply).observe(body, { attributes: true, attributeFilter: ["class"] });
  if (mq.addEventListener) mq.addEventListener("change", apply);
  else if (mq.addListener) mq.addListener(apply);
  window.addEventListener("pageshow", function (e) {
    if (e.persisted && body.classList.contains("nav-open")) toggle.click();
  });
  apply();
})();
