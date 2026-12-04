# Intake v2: preview notes (internal, not published)

`_notes/` starts with an underscore, so GitHub Pages (Jekyll) does not publish it. Nothing in this folder ships.

- Pages: `intake-v2.html`, `es/intake-v2.html`, `intake-v2-thanks.html`, `es/intake-v2-thanks.html`. All are noindex,nofollow, linked from nowhere, and not in the sitemap.
- Assets: `assets/intake/intake-v2.css`, `assets/intake/intake-v2.js`, and Kit's art (copied byte for byte; hashes below).
- Rebuild: `python3 _notes/intake-v2/build.py`. The words live in `copy_en.py` and `copy_es.py`; both pages come from one template, so the field names and steps are identical in both languages.
- Sending: `PREVIEW_STUB = true` in `intake-v2.js`. Nothing leaves the device. **Going live is a separate yes.** When it comes, set `PREVIEW_STUB = false` and `ENDPOINT = "https://formsubmit.co/ajax/<hashed alias>"`, and add `_subject`/`_template` hidden fields if wanted. Any manual test send must use the name `EVE_SMOKE`.

## Field map → build brief sections

| Build brief section | Field `name` | Step | Notes |
|---|---|---|---|
| Contact | `contact_name`, `contact_email`, `age_18_plus` | 1 | Required. |
| Skills | `brief_skills_home_tool` (radio, required) | 1 | grok/chatgpt/claude/gemini/copilot/several/none |
| Skills | `brief_skills_tools_used` (checkboxes) | 1 | |
| Skills | `brief_skills_device` (radio, required) | 1 | phone/computer/both |
| Skills | `brief_skills_learning` | 4 | "how you take in information best" |
| Memory core | `brief_memory_clear_day`, `brief_memory_loves`, `brief_memory_beside` | 2 | Esther's three prompts |
| Memory core | `brief_memory_topics` | 2 | "always excited to talk about" |
| Memory core | `brief_memory_personality_16p` | 2 | Optional, free text |
| Memory core | `brief_memory_keep` (checkboxes) | 4 | how_said (on by default) / goals / projects |
| Standing instructions | `brief_standing_scene{1..5}_pick` | 3 | Value is the filing letter A/B/C, which carries no meaning by itself |
| Standing instructions | `brief_standing_scene{1..5}_order` | 3 | The order shown to this person, e.g. `B,C,A` (shuffled per person, kept on resume) |
| Standing instructions | `brief_standing_scene{1..5}_own` | 3 | "None of these" own words |
| Standing instructions | `brief_standing_steering` (radio, required) | 4 | ask_first / recommend |
| Standing instructions | `brief_standing_be_with_me` | 4 | |
| Look | `brief_look_name`, `brief_look_vibe`, `brief_look_picture`, `brief_look_voice_link` | 5 | The voice note is a link only (FormSubmit can't take audio) |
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
6. Step 5 lede; "No name yet is fine."; the look question "How do you picture them?" and its hint (including "Please don't name or describe a real person."); the voice-note label, hint and error.
7. Card: heading lede; section titles; the Fact / Assumption / Projection labels and their one-line notes; "Where we'll start" plus its template line; "What this shapes"; "Left blank for now."; "(in your words)".
8. Consent: "From our privacy page:"; "Read the full privacy page"; checkbox "I've read this, and I'm ready to send my answers."; "Sending…"; the preview note.
9. Thanks page: heading; "What happens next" lines about the live walk-through with Michael and the build sculpted with Michael and Eve; "Watch your email..."; "Back to the home page". The marks line is Michael's own wording.
10. The preview strip text.

## Spanish (all machine-drafted by Ada, for Sol/Esther review)
- Register follows live es/intake.html: usted, "compañero". Feminine-only forms from the live page ("sola", "misma", "juntas") are avoided. "Leí esto y quiero enviar..." replaces "estoy listo/a".
- There is no es/privacy.html, so the consent quote stays in English (`lang="en"`), exactly as on privacy.html, with a flagged Spanish rendering below it.
- Choices to check: "Ninguna. Lo digo a mi manera."; the vibe options ("Una amistad constante", "Una voz que le defiende con fuerza", "Quien enseña"); "Hecho / Suposición / Proyección"; "“¿seguro?”" for "are you sure?"; and "Hecho sobre MMX™ y Ethics Pulse™ de TexanoAI: usted pone las condiciones."
- Scene replies were translated in full. Each one keeps the same point and the same order of moves as the English.

## Art (Kit, copied unchanged; sha256 checked against Kit's note)
- Hero phone `2026-12-04_Intake_Hero_Phone_v3_Kit.jpg` 6cc67f68…2cee; hero wide `…Hero_Wide_v1_Kit.jpg` f55d63ae…51c8; scenes 01 88f92f20…680f, 02 04913126…62d2, 03 504e03da…187f, 04 8c42f136…d7e3, 05 a7182382…7c44. Each has a .webp beside it (served first through `<picture>`).
- **Hero swap** = drop the new files, change the `HERO` names in `build.py` (one dict) and the two CSS vars `--hero-pos-phone` / `--hero-pos-wide` at the top of `intake-v2.css`, then rebuild.
- Phones show the scene art at 16:10 (Scene 5 is square, so the plane and the phone stay in frame). Tablet and desktop show the full 4:5 art.
