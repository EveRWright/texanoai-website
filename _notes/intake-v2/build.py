#!/usr/bin/env python3
"""Builds intake-v2 (EN + ES) and its thanks pages from one template so the two languages stay 1:1.
Run from anywhere:  python3 _notes/intake-v2/build.py
Internal file (underscore folder: GitHub Pages does not publish it)."""
import json, os, sys, html
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import copy_en, copy_es

V = "20261216a"  # one cache-bust key for the intake CSS/JS/art
ART = "/assets/intake/"
# Scene sets per path: Esther's PATH_SCENES (69c8318), the one config list. Values are SCENES "n" ids.
PATH_SCENES = {"work": [1, 2, 4, 3], "life": [6, 3, 7, 5], "both": [1, 6, 4, 5]}
PATHS = PATH_SCENES
# ---- Hero slot: the only place hero files are named. Swap = drop files, change these + the two CSS vars. ----
# Concept B "Night Desk & Kintsugi Vessel" (Michael's lock 2026-12-13 1:17 AM CST). Phone art = crop of the same master (x 1000-1920, y 440-910)
# stacked under the copy on phones (CSS) so the vessel and desk can never sit under the text.
HERO = {"phone": "2026-12-13_intake_v2_hero_B_night_desk_vessel_phone", "phone_wh": (920, 470),
        "wide": "2026-12-13_intake_v2_hero_B_night_desk_vessel", "wide_wh": (1920, 1080)}

def e(s): return html.escape(s, quote=True)

def star(c, sr=False):
    # visible * ; spoken word only where no aria-required carries it (fieldsets)
    return '<span class="req" aria-hidden="true">*</span>' + (f'<span class="sr-only"> ({e(c["req_word"])})</span>' if sr else "")

def req_key(c): return f'<p class="req-key">{e(c["req_key"])}</p>'

def withdraw(c, cls="note withdraw"):
    from urllib.parse import quote
    href = f'mailto:{c["withdraw_mail"]}?subject={quote(c["withdraw_subject"], safe="")}'
    return f'<p class="{cls}">{e(c["withdraw_pre"])} <a href="{href}">{e(c["withdraw_mail"])}</a>.</p>'


def head(c, title, canonical_path):
    other = c["other_lang_href"].replace("intake-v2.html", os.path.basename(canonical_path))
    return f'''<!doctype html>
<html lang="{c["html_lang"]}">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
  <meta name="robots" content="noindex,nofollow" />
  <title>{e(title)}</title>
  <meta name="description" content="{e(c["desc"])}" />
  <meta name="theme-color" content="#0E1628" />
  <meta name="format-detection" content="telephone=no" />
  <link rel="alternate" hreflang="{c["html_lang"]}" href="{canonical_path}" />
  <link rel="alternate" hreflang="{c["other_lang_code"]}" href="{other}" />
  <link rel="icon" type="image/svg+xml" href="/assets/favicon.svg" />
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-wings-32.png?v=20261023" />
  <link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-wings-16.png?v=20261023" />
  <link rel="apple-touch-icon" href="/assets/favicon-wings-32.png?v=20261023" />
  <link rel="preload" href="/assets/intake/fonts/source-sans-3-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="preload" href="/assets/intake/fonts/source-serif-4-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="stylesheet" href="/assets/intake/intake-v2.css?v={V}" />
'''

def topbar(c, lang_href, skip_key="skip"):
    return f'''  <a class="skip" href="#main">{e(c[skip_key])}</a>
  <header>
  <div class="preview-strip" role="note">{e(c["preview_strip"])}</div>
  <div class="top">
    <div class="wrap">
      <a class="logo" href="{c["home"]}" aria-label="{e(c["logo_label"])}"><img src="/assets/logo-texanoai-blackline.png?v=20261023" alt="TexanoAI™" width="226" height="72" /></a>
      <a class="lang" href="{lang_href}" hreflang="{c["other_lang_code"]}" lang="{c["other_lang_code"]}">{e(c["other_lang_label"])}</a>
    </div>
  </div>
  </header>
'''

def footer(c):
    return f'''  <footer class="foot">
    <div class="wrap">
      {withdraw(c, "withdraw")}
      <p>{e(c["foot1"])}</p>
      <p>{e(c["foot2"])} · <a href="{c["privacy"]}">{e(c["foot_privacy"])}</a></p>
    </div>
  </footer>
'''

def picture(name, wh, alt, pos=None, lazy=True):
    style = f' style="object-position:{pos}"' if pos else ""
    load = 'loading="lazy" decoding="async"' if lazy else 'fetchpriority="high" decoding="async"'
    return (f'<picture><source type="image/webp" srcset="{ART}{name}.webp" />'
            f'<img src="{ART}{name}.jpg" alt="{e(alt)}" width="{wh[0]}" height="{wh[1]}" {load}{style} /></picture>')

def hero(c):
    # one <picture>: wide art from 768px, phone art below. Positions come from --hero-pos-* in the CSS.
    p, w = HERO["phone"], HERO["wide"]
    return (f'<picture>'
            f'<source media="(min-width: 768px)" type="image/webp" srcset="{ART}{w}.webp" />'
            f'<source media="(min-width: 768px)" srcset="{ART}{w}.jpg" />'
            f'<source type="image/webp" srcset="{ART}{p}.webp" />'
            f'<img src="{ART}{p}.jpg" alt="{e(c["hero_alt"])}" width="{HERO["phone_wh"][0]}" height="{HERO["phone_wh"][1]}" fetchpriority="high" decoding="async" />'
            f'</picture>')

def chips(name, opts, kind="radio", cls="", required=False, plain=None, extra_attr=""):
    out = []
    for val, lab, *rest in opts:
        sub = f'<span class="sub">{e(rest[0])}</span>' if rest and kind == "radio" and name == "brief_standing_steering" else ""
        say = ""
        if name == "brief_memory_keep": say = f' data-say="{e(rest[0])}"'
        if name == "brief_standing_steering": say = f' data-say="{e(lab + " " + rest[0])}"'
        pl = f' data-plain="{e(plain[val])}"' if plain and val in plain else ""
        chk = ""  # nothing starts ticked
        tall = " tall" if sub or name == "brief_memory_keep" else ""
        out.append(f'<label class="chip{tall}"><input type="{kind}" name="{name}" value="{val}"{say}{pl}{chk} /><span class="mk" aria-hidden="true"></span>'
                   f'<span><span class="lbl">{e(lab)}</span>{sub}</span></label>')
    return f'<div class="chips {cls}">' + "".join(out) + "</div>"

def nav(c, next_label=None, back=True, to_card=True, primary="next"):
    b = f'<button type="button" class="btn btn-ghost" data-act="back">{e(c["back"])}</button>' if back else ""
    n = f'<button type="button" class="btn btn-primary" data-act="{primary}">{e(next_label or c["next"])}</button>'
    k = f'<button type="button" class="btn-link back-to-card" data-act="card" hidden>{e(c["to_card"])}</button>' if to_card else ""
    return f'<div class="nav-row">{n}{b}{k}</div>'

def field_text(c, name, label, hint=None, kind="textarea", required=False, err=None, attrs="", opt=True):
    fid = "f_" + name
    hint_html = f'<span class="hint" id="{fid}_h">{e(hint)}</span>' if hint else ""
    desc = []
    if hint: desc.append(fid + "_h")
    check = ""
    if required or err:
        desc.append(fid + "_e")
    if required: check = f' data-check="{ "email" if kind=="email" else "text"}" data-msg-required="{e(err)}"'
    elif err and kind == "url": check = f' data-check="url" data-msg-required="{e(err)}"'
    ad = f' aria-describedby="{" ".join(desc)}"' if desc else ""
    req = ' required aria-required="true"' if required else ""
    optm = f'<span class="opt">{e(c["optional"])}</span>' if (opt and not required) else ""
    if kind == "textarea":
        ctrl = f'<textarea id="{fid}" name="{name}" rows="4"{ad}{req} {attrs}></textarea>'
    else:
        ctrl = f'<input id="{fid}" name="{name}" type="{kind}"{ad}{req} {attrs} />'
    errp = f'<span class="err" id="{fid}_e" aria-live="polite"></span>' if (required or err) else ""
    mark = star(c) if required else ""
    return f'<div class="field"{check}><label for="{fid}">{e(label)}{mark}{optm}</label>{hint_html}{ctrl}{errp}</div>'

def group(c, name, legend, inner, err=None, kind="radio", note=None):
    gid = "g_" + name
    check = f' data-check="{kind}" data-msg-required="{e(err)}" aria-describedby="{gid}_e"' if err else ""
    optm = "" if err else f'<span class="opt">{e(c["optional"])}</span>'
    note_html = f'<p class="note">{e(note)}</p>' if note else ""
    errp = f'<span class="err" id="{gid}_e" aria-live="polite"></span>' if err else ""
    mark = star(c, sr=True) if err else ""
    return f'<fieldset{check}><legend>{e(legend)}{mark}{optm}</legend>{inner}{note_html}{errp}</fieldset>'

def screen(sid, step, step_name, body, sub=None, frac=None):
    extra = (f' data-sub="{e(sub)}"' if sub else "") + (f' data-frac="{frac}"' if frac is not None else "")
    return f'<section class="screen" id="{sid}" data-step="{step}" data-step-name="{e(step_name)}"{extra} hidden><div class="wrap">{body}</div></section>\n'

def summary(): return '<div class="err-summary" role="alert" aria-live="assertive"></div>'

def scene(c, sc, alt, optional=False):
    n = sc["n"]
    # position depends on the chosen path; JS fills "{n}" at runtime (the "4" stays literal in sc_of)
    pos = next((ps.index(n) + 1 for ps in PATHS.values() if n in ps), 1)
    eyebrow = c["sc_of"].replace("{n}", str(pos))
    items = []
    for i, (fid, short, full) in enumerate(sc["opts"]):
        rid = f"sc{n}_{fid}_full"
        items.append(
            f'<li class="choice" data-id="{fid}">'
            f'<label class="chip"><input type="radio" name="brief_standing_scene{n}_pick" value="{fid}" /><span class="mk" aria-hidden="true"></span><span class="lbl">{e(short)}</span></label>'
            f'<button type="button" class="show" data-act="reveal" aria-expanded="false" aria-controls="{rid}" aria-label="{e(c["show_aria"])}" '
            f'data-show="{e(c["show"])}" data-hide="{e(c["hide"])}" data-show-aria="{e(c["show_aria"])}" data-hide-aria="{e(c["hide_aria"])}">{e(c["show"])}</button>'
            f'<p class="reply" id="{rid}" hidden>“{e(full)}”</p></li>')
    own_id = f"sc{n}_own"
    label = c["next_scene"]
    gid = f"g_sc{n}"
    body = (f'{summary()}<div class="scene-grid"><div class="art{" tall" if n == 5 else ""}">{picture(sc["img"], (1080,1350), alt, sc["pos"])}</div><div>'
            f'<p class="eyebrow" data-scof>{e(eyebrow)}</p><h2>{e(sc["title"])}</h2><p class="scene-setup">{e(sc["setup"])}</p>'
            f'<fieldset data-check="scene" data-scene-holder="{n}" data-title="{e(sc["title"])}" data-msg-required="{e(c["sc_err"])}" aria-describedby="{gid}_e">'
            f'<legend class="note">{e(c["sc_pick"])}{star(c, sr=True)}</legend>'
            f'<ul class="choices" data-scene="{n}">{"".join(items)}</ul>'
            f'<button type="button" class="own-toggle" data-act="own" aria-expanded="false" aria-controls="{own_id}">{e(c["none"])}</button>'
            f'<div class="own field" id="{own_id}" hidden><label for="f_sc{n}_own">{e(c["own_l"])}</label>'
            f'<textarea id="f_sc{n}_own" name="brief_standing_scene{n}_own" rows="3"></textarea></div>'
            f'<span class="err" id="{gid}_e" aria-live="polite"></span></fieldset>'
            f'<input type="hidden" name="brief_standing_scene{n}_order" value="" />'
            f'<p class="note">{e(c["sc_note"])}</p>'
            f'{nav(c, label)}</div></div>')
    return screen(f"sc{n}", 3, c["steps"][2], body, sub=eyebrow, frac=.25 * pos)

def card_block(c, slot_title, goto, inner, tag="fact"):
    tags = {"fact": ("kind-fact", c["tag_fact"]), "assume": ("kind-assume", c["tag_assume"]), "project": ("kind-project", c["tag_project"])}
    tc, tl = tags[tag]
    edit = f'<button type="button" class="edit" data-act="edit" data-goto="{goto}" aria-label="{e(c["edit"] + ": " + slot_title)}">{e(c["edit"])}</button>' if goto else ""
    return f'<div class="card-group"><h3><span>{e(slot_title)}</span>{edit}</h3><span class="kind {tc}">{e(tl)}</span>{inner}</div>'

def intake(c, scenes, alts, out_path, canonical, lang_href):
    S = c["steps"]
    msgs = {"summary": c["summary"], "empty": c["empty"], "also": c["also"], "own": c["own_note"], "name": c["card_name"],
            "vibe": c["card_vibe"], "look": c["card_look"], "sendfail": c["sendfail"],
            "mmx-labels": json.dumps(c["c_mmx"], ensure_ascii=False), "mmx-floor": c["c_mmx_floor"], "topics": c["c_topics"], "notes": c["c_notes"],
            "clear-confirm": c["clear_confirm"], "spam-wait": c["spam_wait"],
            "scof": c["sc_of"], "next-scene": c["next_scene"], "continue": c["continue"],
            "paths": json.dumps(PATHS), "path-labels": json.dumps(dict(c["path_opts"]), ensure_ascii=False), "path-vals": json.dumps(c["c_path_val"], ensure_ascii=False), "region": c["region_card"]}
    data_msgs = " ".join(f'data-msg-{k}="{e(v)}"' for k, v in msgs.items())
    h = head(c, c["title"], canonical)
    h += f'  <link rel="preload" as="image" type="image/webp" href="{ART}{HERO["phone"]}.webp" media="(max-width: 767px)" />\n'
    h += f'  <link rel="preload" as="image" type="image/webp" href="{ART}{HERO["wide"]}.webp" media="(min-width: 768px)" />\n'
    h += '</head>\n<body>\n' + topbar(c, lang_href) + '  <main id="main">\n'
    h += f'  <h1 class="sr-only">{e(c["w_eyebrow"])}</h1>\n'
    # progress + save-and-leave (every step)
    h += f'''  <div class="progress" id="progress" data-label="{e(c["step_label"])}" hidden>
    <div class="wrap">
      <div class="progress-row"><span class="now" aria-live="polite"></span><button type="button" class="leave" data-act="leave" form="intake">{e(c["leave"])}</button></div>
      <div class="bar" role="progressbar" aria-label="{e(c["progress_aria"])}" aria-valuemin="1" aria-valuemax="6" aria-valuenow="1"><span></span></div>
      <span class="saved" aria-hidden="true">{e(c["saved"])}</span>
      <div class="leave-panel" id="leave-panel" role="region" aria-label="{e(c["leave"])}" hidden>
        <p tabindex="-1">{e(c["leave_msg"])}</p>
        <div class="nav-row"><a class="btn btn-primary" href="{c["home"]}">{e(c["leave_go"])}</a><button type="button" class="btn btn-ghost" data-act="stay" form="intake">{e(c["leave_stay"])}</button></div>
      </div>
    </div>
  </div>
'''
    h += f'  <form id="intake" class="intake" data-lang="{c["lang"]}" data-thanks="{c["thanks"]}" action="https://formsubmit.co/intake@texanoai.com" method="POST" {data_msgs} novalidate>\n'
    # meta fields
    h += ('    <input type="hidden" name="form_version" value="intake-v2-preview" />\n'
          f'    <input type="hidden" name="lang" value="{c["lang"]}" />\n'
          '    <input type="hidden" name="_subject" value="TexanoAI Companion Intake" />\n'
          '    <input type="hidden" name="_cc" value="michael@texanoai.com,eve@texanoai.com" />\n'
          '    <input type="hidden" name="_template" value="table" />\n'
          '    <input type="hidden" name="_captcha" value="false" />\n'
          f'    <input type="hidden" name="_next" value="" data-thanks-path="{c["thanks"]}" />\n'
          '    <input type="hidden" name="intake_ref" id="intake_ref" value="" />\n'
          '    <input type="hidden" name="brief_open_blank" value="" />\n'
          '    <input type="hidden" name="submitted_at" value="" />\n'
          )
    # welcome
    wp = "".join(f"<p>{e(x)}</p>" for x in c["w_p"])
    wf = "".join(f'<p class="fixed-line">{e(x)}</p>' for x in c["w_fixed"])
    h += f'''<section class="screen" id="welcome" data-step="0"><div class="wrap wide">
<div class="hero">{hero(c)}<div class="hero-in"><p class="eyebrow">{e(c["w_eyebrow"])}</p><h2 class="hero-title">{e(c["w_h1"])}</h2><p class="hero-ctx">{e(c["w_ctx"])}</p></div></div>
<div class="resume" id="resume" hidden><p>{e(c["w_resume"])}</p><div class="nav-row"><button type="button" class="btn btn-primary" data-act="resume">{e(c["w_resume_go"])}</button><button type="button" class="btn btn-ghost" data-act="restart">{e(c["w_restart"])}</button></div></div>
<div class="nav-row start-row"><button type="button" class="btn btn-primary" data-act="start">{e(c["w_start"])}</button></div>
<div class="narrow">
<div class="beat beat-1">{wp}<p>{e(c["w_human"])}</p></div><div class="beat beat-3">{wf}</div><p class="note">{e(c["w_time"])}</p></div>
</div></section>
'''
    # path choice (right after welcome; part of step 1)
    b = (f'{summary()}<p class="eyebrow">{e(c["path_step"])}</p><h2>{e(c["path_h"])}</h2>'
         + group(c, "path", c["path_p"], chips("path", c["path_opts"], cls="cols-1"), err=c["path_err"])
         + nav(c))
    h += screen("path", 1, c["path_step"], b)
    # step 1
    b = (f'{summary()}<p class="eyebrow">{e(S[0])}</p><h2>{e(c["s1_h"])}</h2><p class="lede">{e(c["s1_lede"])}</p>{req_key(c)}'
         + field_text(c, "contact_name", c["name_l"], kind="text", required=True, err=c["name_err"], attrs='autocomplete="name" autocapitalize="words" spellcheck="false" enterkeyhint="next"')
         + field_text(c, "contact_email", c["email_l"], hint=c["email_hint"], kind="email", required=True, err=c["email_err"], attrs='autocomplete="email" inputmode="email" autocapitalize="off" spellcheck="false" enterkeyhint="next"')
         + field_text(c, "region", c["region_l"], hint=c.get("region_hint") or None, kind="text", attrs='maxlength="120" autocapitalize="words" spellcheck="false" enterkeyhint="next"')
         + f'<div class="field" data-check="check" data-msg-required="{e(c["age_err"])}"><div class="chips cols-1"><label class="chip"><input type="checkbox" name="age_18_plus" value="yes" required aria-required="true" aria-describedby="f_age_e" /><span class="mk" aria-hidden="true"></span><span class="lbl">{e(c["age_l"])}{star(c)}</span></label></div><span class="err" id="f_age_e" aria-live="polite"></span></div>'
         + group(c, "brief_skills_home_tool", c["home_l"], chips("brief_skills_home_tool", c["home_opts"], plain=c["tool_plain"]), err=c["home_err"])
         + '<div id="used-wrap">' + group(c, "brief_skills_tools_used", c["used_l"], chips("brief_skills_tools_used", c["used_opts"], kind="checkbox")) + '</div>'
         + group(c, "brief_skills_device", c["dev_l"], chips("brief_skills_device", c["dev_opts"], cls="cols-1", plain=c["dev_plain"]), err=c["dev_err"])
         + nav(c, back=True))
    h += screen("s1", 1, S[0], b)
    # step 2
    def promptp(name, t, q, ph):
        return prompt(name, t, q).replace('autocapitalize="sentences">', 'autocapitalize="sentences" placeholder="' + e(ph) + '">')
    def prompt(name, t, q):
        fid = "f_" + name
        return f'<div class="field"><label for="{fid}"><span class="q-title">{e(t)}</span>{e(q)}<span class="opt">{e(c["optional"])}</span></label><textarea id="{fid}" name="{name}" rows="5" autocapitalize="sentences"></textarea></div>'
    def mmxq(name, single=False):
        q, opts = c["mmx_q"][name]
        kind = "radio" if single else "checkbox"
        inner = chips(name, opts, kind=kind, cls="compact")
        hint = f'<p class="hint">{e(c["pick1"] if single else c["pick2"])}</p>'
        other = ""
        if any(v == "other" for v, _ in opts):
            oid = "f_" + name + "_other"
            other = (f'<div class="field other-box" id="{oid}_w" hidden><label for="{oid}">{e(c["mmx_other_l"])}</label>'
                     f'<input type="text" id="{oid}" name="{name}_other" maxlength="160" autocapitalize="sentences" /></div>')
        maxa = "" if single else ' data-max="2"'
        return f'<fieldset class="mmx-q"{maxa}><legend>{e(q)}</legend>{hint}{inner}{other}</fieldset>'
    b = (f'<p class="eyebrow">{e(S[1])}</p><h2>{e(c["s2_h"])}</h2><p class="lede">{e(c["s2_lede"])}</p><p class="note free-note">{e(c["free_note"])}</p>'
         + f'<div class="mmx"><p class="eyebrow">{e(c["mmx_eyebrow"])}</p><h3 class="mmx-h">{e(c["mmx_h"])}</h3><p class="lede">{e(c["mmx_p"])}</p><p class="note mmx-gloss">{e(c["mmx_gloss"])}</p>'
         + f'<h4 class="part">{e(c["mmx_part_a"])}</h4>'
         + mmxq("brief_mmx_motivation") + mmxq("brief_mmx_identity") + mmxq("brief_mmx_context", True) + mmxq("brief_mmx_time")
         + f'<div class="breath" aria-hidden="true"></div><h4 class="part">{e(c["mmx_part_b"])}</h4>'
         + mmxq("brief_pulse_under_load", True) + mmxq("brief_pulse_assumption_check", True)
         + '</div>'
         + f'<div class="s2a"><p class="eyebrow">{e(c["s2a_eyebrow"])}</p>'
         + promptp("brief_memory_clear_day", c["p1_t"], c["p1_q"], c["s2a_ph"][0]) + promptp("brief_memory_loves", c["p2_t"], c["p2_q"], c["s2a_ph"][1]) + promptp("brief_memory_beside", c["p3_t"], c["p3_q"], c["s2a_ph"][2])
         + field_text(c, "brief_memory_topics", c["topics_l"], attrs='autocapitalize="sentences" placeholder="' + e(c["s2a_ph"][3]) + '"') + '</div>'
         + nav(c))
    h += screen("s2", 2, S[1], b)
    # step 3 intro + scenes
    b = f'<p class="eyebrow">{e(S[2])}</p><h2>{e(c["s3_h"])}</h2>' + "".join(f"<p>{e(x)}</p>" for x in c["s3_p"]) + nav(c, c["s3_go"])
    h += screen("s3", 3, S[2], b, frac=.1)
    for i in range(len(scenes)): h += scene(c, scenes[i], alts[i])
    # step 4
    steer = chips("brief_standing_steering", c["steer_opts"], cls="cols-1")
    mem = chips("brief_memory_keep", c["mem_opts"], kind="checkbox", cls="cols-1")
    def linkmail(t):
        t = e(t); m = "contact@texanoai.com"
        return t.replace(m, f'<a href="mailto:{m}">{m}</a>')
    memnotes = "".join(f'<p class="note withdraw">{linkmail(x)}</p>' for x in c["mem_notes"])
    b = (f'{summary()}<p class="eyebrow">{e(S[3])}</p><h2>{e(c["s4_h"])}</h2><p class="lede">{e(c["s4_lede"])}</p>{req_key(c)}'
         + group(c, "brief_standing_steering", c["steer_l"], steer, err=c["steer_err"], note=c["steer_note"])
         + f'<fieldset><legend>{e(c["mem_l"])}</legend>{mem}{memnotes}</fieldset>'
         + f'<p class="note free-note">{e(c["free_note"])}</p>'
         + field_text(c, "brief_standing_be_with_me", c["be_l"], attrs='autocapitalize="sentences"')
         + field_text(c, "brief_skills_learning", c["info_l"], hint=c["info_hint"], attrs='autocapitalize="sentences"')
         + field_text(c, "brief_offpage_take_slow", c["slow_l"], hint=c["slow_hint"], attrs='autocapitalize="sentences"')
         + nav(c))
    h += screen("s4", 4, S[3], b)
    # step 5
    vibe = "".join(f'<option value="{v}">{e(l)}</option>' for v, l in c["vibe_opts"])
    b = (f'{summary()}<p class="eyebrow">{e(S[4])}</p><h2>{e(c["s5_h"])}</h2><p class="lede">{e(c["s5_lede"])}</p><p class="note free-note">{e(c["free_note"])}</p>'
         + field_text(c, "brief_look_name", c["cname_l"], hint=c["cname_hint"], kind="text", attrs='autocomplete="off" autocapitalize="words" enterkeyhint="next"')
         + f'<div class="field"><label for="f_brief_look_vibe">{e(c["vibe_l"])}<span class="opt">{e(c["optional"])}</span></label><select id="f_brief_look_vibe" name="brief_look_vibe"><option value="">{e(c["vibe_pick"])}</option>{vibe}</select></div>'
         + field_text(c, "brief_look_picture", c["look_l"], hint=c["look_hint"], attrs='autocapitalize="sentences"')
         + field_text(c, "brief_open_notes", c["notes_l"], attrs='autocapitalize="sentences"')
         + nav(c))
    h += screen("s5", 5, S[4], b)
    # step 6 card
    words = (f'<p><strong>{e(c["c_clear"])}:</strong> <span data-card="clear_day"></span></p>'
             f'<p><strong>{e(c["c_loves"])}:</strong> <span data-card="loves"></span></p>'
             f'<p><strong>{e(c["c_beside"])}:</strong> <span data-card="beside"></span></p>'
             f'<p data-card-row="topics" hidden><strong>{e(c["c_topics"])}:</strong> <span data-card="topics"></span></p>'
             f'<ul data-card="mmx"></ul><p class="kind-note" data-card="mmx-floor" hidden></p>')
    choices = (f'<p><strong>{e(c["c_steer"])}</strong> <span data-card="steering"></span></p>'
               f'<p><strong>{e(c["c_mem"])}</strong></p><ul data-card="memory"></ul>'
               f'<p><strong>{e(c["c_be"])}</strong> <span data-card="be_with"></span></p>'
               f'<p><strong>{e(c["c_info"])}</strong> <span data-card="info"></span></p>'
               f'<p><strong>{e(c["c_slow"])}</strong> <span data-card="slow"></span></p>')
    fact_note = f'<p class="kind-note">{e(c["tag_fact_note"])}</p>'
    card = ('<div class="card" aria-live="off">'
            + card_block(c, c["c_about"], "s1", fact_note + '<p data-card="who"></p><p data-card="region" hidden></p><p data-card="where"></p>')
            + card_block(c, c["c_words"], "s2", words)
            + card_block(c, c["c_scenes"], "sc1", f'<p><strong>{e(c["c_path"])}</strong> <span data-card="path"></span></p><ul data-card="scenes"></ul>')
            + card_block(c, c["c_choices"], "s4", choices)
            + card_block(c, c["c_look"], "s5", f'<ul data-card="look"></ul><p data-card-row="notes" hidden><strong>{e(c["c_notes"])}:</strong> <span data-card="notes"></span></p>')
            + card_block(c, c["c_assume"], "s1", f'<p class="kind-note">{e(c["tag_assume_note"])}</p><p data-card="assume" data-tpl="{e(c["assume_tpl"])}"></p>', tag="assume")
            + card_block(c, c["c_project"], None, f'<p class="kind-note">{e(c["tag_project_note"])}</p>' + "".join(f"<p>{e(x)}</p>" for x in c["card_fixed"]), tag="project")
            + '</div>')
    tr = (f'<p class="note privacy-tr-note"><strong>{e(c["privacy_tr_note"])}</strong></p>' if "privacy_tr_note" in c else "") + (f'<p class="note">{e(c["privacy_tr"])}</p>' if "privacy_tr" in c else "")
    qlang = ' lang="en"' if c["lang"] != "en" else ""
    nxt = "".join(f"<li>{e(x)}</li>" for x in c["next_lines"])
    b = (f'{summary()}<p class="eyebrow">{e(S[5])}</p><h2>{e(c["s6_h"])}</h2><p class="lede">{e(c["s6_lede"])}</p>{card}'
         + f'<div class="card-tools"><button type="button" class="btn btn-ghost" data-act="print">{e(c["print_btn"])}</button><p class="note">{e(c["print_note"])}</p></div>'
         + f'<div class="next-strip"><h3>{e(c["next_h"])}</h3><ol>{nxt}</ol></div>'
         + f'{req_key(c)}<p class="note">{e(c["consent_intro"])}</p><blockquote class="privacy"{qlang} cite="{c["privacy"]}"><p>{e(c["privacy_quote"])}</p><p>{e(c["privacy_quote2"])}</p></blockquote>{tr}'
         + f'<p class="privacy-link"><a href="{c["privacy"]}" target="_blank" rel="noopener">{e(c["privacy_link"])}</a></p>'
         + f'<div class="field" data-check="check" data-msg-required="{e(c["consent_err"])}"><div class="chips cols-1"><label class="chip"><input type="checkbox" name="consent_privacy" value="yes" required aria-required="true" aria-describedby="f_consent_e" /><span class="mk" aria-hidden="true"></span><span class="lbl">{e(c["consent_l"])}{star(c)}</span></label></div><span class="err" id="f_consent_e" aria-live="polite"></span></div>'
         + f'<div class="nav-row"><button type="submit" class="btn btn-primary" data-label="{e(c["send"])}" data-sending="{e(c["sending"])}">{e(c["send"])}</button><button type="button" class="btn btn-ghost" data-act="back">{e(c["back"])}</button></div>'
         + f'<p class="send-status" id="send-status" role="status" aria-live="polite" tabindex="-1"></p><p class="preview-note">{e(c["preview_note"])}</p>'
         + f'<p class="clear-row"><button type="button" class="btn-link" data-act="clear">{e(c["clear_btn"])}</button></p>')
    h += screen("s6", 6, S[5], b)
    h += '    <div class=\"sr-only\" aria-hidden=\"true\"><input type=\"text\" name=\"_honey\" tabindex=\"-1\" autocomplete=\"off\" readonly /></div>\n  </form>\n  </main>\n' + footer(c) + f'  <script src="/assets/intake/intake-v2.js?v={V}" defer></script>\n</body>\n</html>\n'
    write(out_path, h)

def thanks(c, out_path, canonical, lang_href):
    h = head(c, c["t_title"], canonical) + '</head>\n<body>\n' + topbar(c, lang_href, "t_skip")
    nx = "".join(f'<li><strong>{e(t)}</strong> {e(d)}</li>' for t, d in c["t_steps"])
    tp = "".join(f"<p>{e(x)}</p>" for x in c["t_p"])
    h += f'''  <main id="main"><section class="screen"><div class="wrap">
<p class="eyebrow">{e(c["t_eyebrow"])}</p><h1 tabindex="-1">{e(c["t_h1"])}</h1>{tp}
<h2>{e(c["t_next_h"])}</h2><ol class="t-steps">{nx}</ol>
<p class="fixed-line">{e(c["t_marks"])}</p>
<div class="nav-row"><a class="btn btn-primary" href="{c["paths_href"]}">{e(c["paths_link"])}</a><a class="btn btn-ghost" href="{c["home"]}">{e(c["t_home"])}</a></div>
</div></section></main>
''' + footer(c) + '</body>\n</html>\n'
    write(out_path, h)

def write(rel, s):
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(s); print("wrote", rel, len(s), "bytes")

en_alts = [s["alt"] for s in copy_en.SCENES]
es_scenes = [dict(es, img=en["img"], pos=en["pos"]) for es, en in zip(copy_es.SCENES, copy_en.SCENES)]
intake(copy_en.C, copy_en.SCENES, en_alts, "intake-v2.html", "/intake-v2.html", "/es/intake-v2.html")
intake(copy_es.C, es_scenes, copy_es.ALT, "es/intake-v2.html", "/es/intake-v2.html", "/intake-v2.html")
thanks(copy_en.C, "intake-v2-thanks.html", "/intake-v2-thanks.html", "/es/intake-v2-thanks.html")
thanks(copy_es.C, "es/intake-v2-thanks.html", "/es/intake-v2-thanks.html", "/intake-v2-thanks.html")
