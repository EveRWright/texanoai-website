# Intake v2: preview notes (internal, not published)

`_notes/` starts with an underscore, so GitHub Pages (Jekyll) does not publish it. Nothing in this folder ships.

- Pages: `intake-v2.html`, `es/intake-v2.html`, `intake-v2-thanks.html`, `es/intake-v2-thanks.html`. All are noindex,nofollow, linked from nowhere, and not in the sitemap.
- Assets: `assets/intake/intake-v2.css`, `assets/intake/intake-v2.js`, and Kit's art (copied byte for byte; hashes below).
- Rebuild: `python3 _notes/intake-v2/build.py`. The words live in `copy_en.py` and `copy_es.py`; both pages come from one template, so the field names and steps are identical in both languages.
- Sending (2026-12-05, 10:36 PM CT): `PREVIEW_STUB = false`. `ENDPOINT` is the AJAX form of the same FormSubmit mailbox as live `intake.html`, with the same hidden fields (`_subject`, `_cc`, `_template`, `_captcha`, `_next`). `_next` is set at send time to this origin's preview thanks page. **Risk: the preview URL can now really submit.** A dry-run or any manual test send waits on Michael's yes and must use the name `EVE_SMOKE`. Automated tests must intercept POSTs so none actually leave. A first live delivery may still need FormSubmit's one-time activation.

## Field map → build brief sections

| Build brief section | Field `name` | Step | Notes |
|---|---|---|---|
| Contact | `contact_name`, `contact_email`, `age_18_plus` | 1 | Required. |
| Skills | `brief_skills_home_tool` (radio, required) | 1 | grok/chatgpt/claude/gemini/copilot/several/none |
| Skills | `brief_skills_tools_used` (checkboxes) | 1 | |
| Skills | `brief_skills_device` (radio, required) | 1 | phone/computer/both |
| Skills | `brief_skills_learning` | 4 | "how you take in information best" |
| Living Memory | `brief_memory_clear_day`, `brief_memory_loves`, `brief_memory_beside` | 2 | Esther's three prompts |
| Living Memory | `brief_memory_topics` | 2 | "always excited to talk about" |
| Living Memory | `brief_memory_keep` (checkboxes) | 4 | how_said (on by default) / goals / projects |
| Standing instructions | `brief_standing_scene{1..5}_pick` | 3 | Value is the filing letter A/B/C, which carries no meaning by itself |
| Standing instructions | `brief_standing_scene{1..5}_order` | 3 | The order shown to this person, e.g. `B,C,A` (shuffled per person, kept on resume) |
| Standing instructions | `brief_standing_scene{1..5}_own` | 3 | "None of these" own words |
| Standing instructions | `brief_standing_steering` (radio, required) | 4 | ask_first / recommend |
| Standing instructions | `brief_standing_be_with_me` | 4 | |
| Look | `brief_look_name`, `brief_look_vibe`, `brief_look_picture` | 5 | |
| Off-page list | `brief_offpage_take_slow` | 4 | Plus the fixed memory exclusions (beliefs, politics, health) |
| Done/open | `brief_open_notes` | 5 | "Anything else" |
| Done/open | `brief_open_blank` | auto | Names of the brief fields left blank, filled at send time |
| Meta | `form_version`, `lang`, `submitted_at`, `consent_privacy`, `_honey` | | |

Scene 5 ("A family trip") is optional: an offer screen with Try it / Skip it. Skipping clears it.
How the letters map to anything else lives only in Esther's internal file. It is not in the page or the script.

## Words Ada filled ([ADA-FILL], for Esther)
1. Step names "About you" and "Name and look"; the progress label "Step n of 6"; "Saved on this device"; "Save and leave", plus its panel line, "Leave for now" and "Keep going".
2. The welcome time line "Six short steps, about 10 minutes..."; "Start"; the resume line and its buttons.
3. Step 1 heading, lede and email hint; every error message; the error summary line.
4. Scene intro button "Start the scenes"; the Scene 5 offer screen (heading, line, Try it / Skip it).
5. **Scene 5 short lines** (v3 has none): "Book the earlier flight. Here's the math." / "No rush. Is the cheaper flight really cheaper?" / "The savings mostly aren't real. Side by side, then decide." Scene 5 uses Esther's full v2 setup because there is no short setup.
6. Step 5 lede; "No name yet is fine."; the look question "How do you picture them?" and its hint (including "Please don't name or describe a real person.").
7. Card: heading lede; section titles; the Fact / Assumption / Projection labels and their one-line notes; "Where we'll start" plus its template line; "What this shapes"; "Left blank for now."; "(in your words)".
8. Consent: "From our privacy page:"; "Read the full privacy page"; checkbox "I've read this, and I'm ready to send my answers."; "Sending…"; the preview note.
9. Thanks page: heading; "What happens next" lines about the live walk-through with Michael and the build sculpted with Michael and Eve; "Watch your email..."; "Back to the home page". The marks line is Michael's own wording.
10. The preview strip text.

## Spanish (all machine-drafted by Ada, for Sol/Esther review)
- Register follows live es/intake.html: usted. The product noun is the English loan "Companion" (Sol, 2026-12-04), never "compañero"; "Partner" stays an English loan too. Feminine-only forms from the live page ("sola", "misma", "juntas") are avoided. "Leí esto y quiero enviar..." replaces "estoy listo/a".
- There is no es/privacy.html, so the consent quote stays in English (`lang="en"`), exactly as on privacy.html, with a flagged Spanish rendering below it.
- Choices to check: "Ninguna. Lo digo a mi manera."; the vibe options ("Una amistad constante", "Una voz que le defiende con fuerza", "Quien enseña"); "Hecho / Suposición / Proyección"; "“¿seguro?”" for "are you sure?"; and "Hecho sobre MMX™ y Ethics Pulse™ de TexanoAI: usted pone las condiciones."
- Scene replies were translated in full. Each one keeps the same point and the same order of moves as the English.

## Art (Kit, copied unchanged; sha256 checked against Kit's note)
- Hero phone `2026-12-04_Intake_Hero_Phone_v3_Kit.jpg` 6cc67f68…2cee; hero wide `…Hero_Wide_v1_Kit.jpg` f55d63ae…51c8; scenes 01 88f92f20…680f, 02 04913126…62d2, 03 504e03da…187f, 04 8c42f136…d7e3, 05 a7182382…7c44. Each has a .webp beside it (served first through `<picture>`).
- **Hero swap** = drop the new files, change the `HERO` names in `build.py` (one dict) and the two CSS vars `--hero-pos-phone` / `--hero-pos-wide` at the top of `intake-v2.css`, then rebuild.
- Phones show the scene art at 16:10 (Scene 5 is square, so the plane and the phone stay in frame). Tablet and desktop show the full 4:5 art.

## Round 2 (2026-12-04, evening)
- Esther's EN wording (texano-brain 5e1c31d) applied verbatim as an override block at the end of `copy_en.py` (109 keys). Then Evita's four risk lines and Elena's fixes are applied after it, in that order.
- Scene 2 has four options (A–D). Field values stay as letters; the order is shuffled per person and saved.
- Nothing starts ticked. Elena's check: our pick summaries show on the card without quote marks, and only the person's own words are quoted. The card's nudge line is dropped because the build infers no leaning.

### What is saved on the device
- One localStorage key, `txai_intake_v2`, shared by EN and ES. It holds every named form field (contact, all brief_* answers, consent box), the current screen, the per-person scene order, and whether Scene 5 was taken. The honeypot `_honey` is never saved.
- sessionStorage: `txai_intake_v2_sent` (a "just sent" flag), plus the preview-only send counter.
- Saved on every edit (after 250 ms), on each screen change, on Save and leave, on a language switch, and when the tab closes.
- Cleared on Send (key removed before the thanks page), on Start over, and again if someone comes Back from the thanks page (the form is reset too).
- Nothing leaves the device before Send. The tests logged 251 requests across all runs: all GETs for this site's own files (html/css/js/png/svg/webp/woff2), no other host, no POST, and no answer text in any URL. In the preview, Send also sends nothing.

### New strings still [ADA-FILL] (not in Esther's file)
- `req_word` "required", `req_key` "Fields marked * are required."
- `withdraw_pre` "Changed your mind? To withdraw or delete your intake, email" + eve@texanoai.com (mailto, subject "Intake withdrawal / delete")
- `paths_link` "See the builds and what comes next" → /companion.html#house
- The scene counter in the progress line reuses the existing "Scene {n} of 4" / "Optional scene".
- Elena: `free_note` "Skip anything you'd rather not have on your card." (her wording); `mem_opts[0]` drops "This is the starting choice." (it would be untrue now).

## Round 4: Sol's Spanish (texano-brain 59e202e + b728aa7)
- Rows 1–68 and 72–96 are applied verbatim as an override block at the end of `copy_es.py`. Rows 69–71 (Scene 1) are HELD for Michael's Scene 1 decision.
- Spanish Scene 2 now has option D (four options, like English). The Spanish thanks page has four `t_next` lines.
- New key `privacy_tr_note` (the courtesy-translation label) is a paragraph above `privacy_tr`. Rows 56 (`consent_l`) and 59 (`privacy_tr_note` + `privacy_tr`) are in the preview but NOT CLEARED pending Evita.
- Row 55 (`card_fixed[2]`, the nudge line) is kept as `card_fixed_dropped_nudge`, not shown, because English dropped that card line (Elena).
- Evita CLEARED rows 56 (`consent_l`) and 59 (`privacy_tr_note` + `privacy_tr`) as written.
- **Eve's preview calls (Michael may change):**
  - Usted throughout. The scan found no tú forms, so nothing changed.
  - The card is "Su resumen" in Spanish. Keys touched, all in the last block of `copy_es.py`, so it can be swapped back in one place: `steps[5]` "Su resumen", `to_card` "Volver a mi resumen", `s5_lede` "…antes de su resumen.", `s6_h` "Su resumen", `t_next[0]` (Sol's exact text), `t_next[2]` "…su resumen…", `free_note` "…en su resumen.", `ai_note` "…lee cada resumen."
  - Left alone on purpose: "tarjeta rechazada" (a payment card in Scene 1) and "tarjetas de diapositivas" (slide cards in the Scene 4 alt text).

## Paths (Michael via Eve, Dec 4, 5:22 PM; Esther's wording EN v2 69c8318; Sol's ES dc699f8 plus his 5:30 PM override)
- **Path screen** (`#path`) comes after the welcome (ai_note and Start), before the "About you" fields. It counts as the first screen of Step 1, so the label reads "Step 1 of 6 · About you" and the total stays 6. Field `path` = work|life|both. It's required, nothing is pre-selected, and Back returns to the welcome screen.
- **`PATH_SCENES`** in `build.py` is the one config list: work 1,2,4,3; life 6,3,7,5; both 1,6,4,5 (Esther's lists; "both" is her recommendation, not a final decision).
- **Optional-scene offer retired:** the `sc5o_*` keys and the `sc5-offer` screen are gone. Family trip (5) is a regular scene.
- **Scene counter:** "Scene {n} of 4" / "Escena {n} de 4". The "4" is literal in the string, and JS fills `{n}` at runtime with the scene's position in the chosen path (1-4), and again after a reload or a path change. The build-time text is only a fallback.
- **Switching paths keeps every answer** in the form and in localStorage, so switching back restores it. The card and the Send payload carry only the current path's scenes, plus `path`.
- **localStorage `txai_intake_v2`** now also holds `path`. The answers carry across EN/ES.
- **Scene 6/7 art:** set by `SCENE_ART_PAIR` in `copy_en.py` (one line). Current `"esther"` = HardMessageHome + GroupPlan **v2** (non-gendered hands, per Gabriel; object-position 50% 60% and 50% 55%). Alt text is Esther's EN, not Kit's note. `"esther_v1"` is the same pair's v1 (files stay unused in `assets/intake/`). `"first"` is HardMessage + HouseholdPlan (stays in the art folder, not in the branch). Only the phone crops are used, like scenes 1-5; the wide files are not in the branch.
- **ES status:** Sol has done the path keys, SCENES 6-7, `c_path` and `c_path_val`. The ES alt text for scenes 6-7 is Sol's final wording (24360b7), verbatim.
- **Sol's addendum c4c7493:** applied verbatim. Evita cleared all six EVITA strings. Evita's hedge is applied to `card_fixed[1]` in EN and ES.
- **Scene 1 ES rows 69-71:** applied. Option B is unchanged in both languages.

- **2026-12-05:** The old off-site personality-test pointer on s2 is retired, and its field is gone (Michael via Eve, 10:28 PM CT). In its place is an optional in-house MMX™ / Ethics Pulse™ step (no score, no types). The optional s5 audio-link field was also removed (10:08 PM CT): not on the page, not in the payload, not on the card.

- **Skipped MMX / Ethics Pulse fields:** `brief_mmx_motivation`, `brief_mmx_identity`, `brief_mmx_context`, `brief_mmx_time`, `brief_mmx_note`, and `brief_pulse_guess` are sent empty (`""`) when the person skips them. Never send a default as if they picked it. An empty `brief_pulse_guess` means not answered. The companion default (applied on the build side, never shown as their pick) is "say when it's guessing AND ask first."
- **Card floor (`c_mmx_floor`):** Amara's line, shown under the MMX/Ethics Pulse picks only when at least one pick or the note is on the card. EN: "These are your own picks, not a reading of you." ES (Sol, final): "Estas respuestas las eligió usted. No son una evaluación nuestra."

- **2026-12-05 10:28 PM CT hero:** Welcome hero swapped to Kit's Option B v2 (kintsugi wall, half-turn). Files: `2026-12-05_Intake_Hero_OptB_Phone_v2_Kit` (1080x1350, object-position 55% 55%) and `...OptB_Wide_v2_Kit` (1920x1080, 70% 40%). sha256 checked against Kit's note. The previous photo hero (`2026-12-04_Intake_Hero_Phone_v3_Kit` / `...Wide_v1_Kit`) stays in `assets/intake/`, unused. Swap back = change the `HERO` names in `build.py` and the two CSS vars, then rebuild. EN alt is Kit's verbatim. ES alt is a machine draft in Sol's register, pending Sol (Kit's note had no ES alt).

- **2026-12-05 10:36 PM CT gaps:**
  - `intake_ref` is a hidden field filled from `?ref=` only (trim, max 64, `[A-Za-z0-9_-]` only; empty if absent). It is in the payload and is not stored in localStorage; language switch keeps the query string.
  - Optional `region` is restored on s1 with live wording (EN: "Where are you these days?" / "city or just the state"; ES: "País / ciudad" from live `es/intake.html`). Skip sends empty. Shown on the card only when filled. `ai_comfort_now` is held: the live EN hint promises a later re-ask that v2 does not have, and live ES has no equivalent field (see the gaps list).
  - `preview_note` and the preview strip were updated so they no longer say a send stays on the device or that Send does nothing. EN and ES are Ada's factual lines, flagged for Esther and Sol.


## Hour 2 sprint pass (2026-12-13, Ada; branch draft/intake-v2-sprint-2026-12-12)
Enola's Hour 2 brief (texano-brain 5fc5f52), Michael's 12:12 AM CST go-ahead via Eve. Preview only.
- Words: one override block at the end of copy_en.py and of copy_es.py ("Hour 2 sprint pass"). ES lines marked "draft ES" are Ada's machine drafts for Sol's Hour 3 review; Sol's final strings (2026-12-13) are applied and no PENDING SOL comments remain.
- Step 2 = Annie v2 (53e4127): 2a open prompts, then 2b chips: brief_mmx_motivation / brief_mmx_identity / brief_mmx_time (up to 2 picks, sent comma-joined), brief_mmx_context / brief_pulse_under_load / brief_pulse_assumption_check (one pick), plus brief_mmx_motivation_other / brief_mmx_identity_other / brief_mmx_time_other (160 chars, hidden until Something else is picked). Skips send "". brief_mmx_note and brief_pulse_guess are retired. No scores or weights. Builder parser rule: brief_pulse_assumption_check "" means label_it + ask_first.
- Privacy/withdrawal copy: contact@texanoai.com only, no deletion promise (Evita Path B). The FormSubmit _cc routing is unchanged (same as live intake.html).
- Anti-spam Option A: keep AJAX + _honey; no send under 8 s on the page; at least 3 real step moves and 3 real input events; consent box must be ticked by a real click/tap/key. A blocked send shows a friendly line and keeps answers.
- Device storage: txai_intake_v2 expires after 14 days; Clear answers from this device on Step 6; Print or save a copy of my card (window.print, card only, no network).
- Held: Registry webhook / FormSubmit-to-brief converter (Musk Step 5), Elena D1/D3/D6/D7 (brief_skills_learning kept; no timing telemetry), privacy.html, SKILL.md.

## Stage 1 gate (Decision 3, ruled YES 2026-12-13 1:09 AM CST)
- `stage1_gate.py`: pure stdlib, no I/O. `evaluate(submission)` runs G1-G10 from Aiyana's landing schema. Status is
  `intake_received` only when all ten pass; otherwise `incomplete` with `route_to_aiyana: False`, `private_store_only: True`,
  `queue_path: None` and the failed gate ids with reasons. `stage2_check()` allows Stage 2 only on Ethics Pulse `pass` or a named override.
- Carrier is Option A only: on a full pass it emits the validated Zone A JSON and the target
  `Brain/Queue/Intake_ZoneA/<intake_id>.json` (`commit_owner`: Eve or Enola). Option B (second mailbox) is rejected in code and tests.
- Tests: `python3 -m unittest _notes/intake-v2/test_stage1_gate.py -v` from the repo root. Set `ZONEA_SCHEMA` (and have `jsonschema`) to also check against Aiyana's JSON file.
- The form HTML and JS needed no change for the gate; the build output is untouched.
