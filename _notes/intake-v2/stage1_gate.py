"""Stage 1 Landing Gate (G1-G10) + Stage 2 Ethics Pulse gate for Intake v2.

Pure data validation, Python stdlib only. No network, no files, no mail, no webhook.
Contract: Aiyana's landing schema v1 (Brain/Agents/Aiyana/Intake_v2_Sprint_2026-12-12/, Section 1 gate G1-G10
and the Zone A JSON Schema) as ruled YES by Michael, 2026-12-13 1:09 AM CST (Decision 3).
Zone A carrier: Michael's Option A (same ruling): the validated Zone A JSON is handed to Eve or Enola Day, who
commit it as Brain/Queue/Intake_ZoneA/<intake_id>.json. This module only NAMES that target path as data and
never writes it. Option B (a second mailbox) is rejected and cannot be selected.

Usage:
    result = evaluate(submission)          # dict, see evaluate()
    stage2 = stage2_check(result.get("zone_a"), override=None)

Internal file (underscore folder: GitHub Pages does not publish it)."""
import re
from datetime import datetime, timedelta, timezone

SCHEMA_VERSION = "intake-v2-registry-zonea-1"
QUEUE_DIR = "Brain/Queue/Intake_ZoneA"
COMMIT_OWNER = "Eve or Enola"
CARRIER = "option_a_queue_file"
GATES = ("G1", "G2", "G3", "G4", "G5", "G6", "G7", "G8", "G9", "G10")

UUID4 = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$")
CT_TS = re.compile(r"^20[0-9]{2}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(\.[0-9]{1,3})?-0[56]:00$")
NAME_RE = re.compile(r"^[^@\d<>/\\]+$")                      # Zone A holder_display_name
REGION_RE = re.compile(r"^[A-Za-z .'-]+(, ?[A-Za-z .'-]+)?$")  # Zone A holder_region_coarse
COMPANION_RE = re.compile(r"^([A-Za-z][A-Za-z .'-]*|TBD)$")
EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]{2,}$")
FORM_VERSION_RE = re.compile(r"^intake-v2[a-z0-9._-]{0,24}$")
# Aiyana's propertyNames "not" pattern, case-insensitive: these substrings may not appear in any Zone A key.
FORBIDDEN_KEY = re.compile(r"16p|sixteenp|sixteeenp|personalit|mbti|ennea|birth|email|phone|address|drive_?id|legal_?name", re.I)
# Zone B names (Section 2): must never appear as a Zone A key.
ZONE_B_KEYS = frozenset({
    "holder_legal_name", "holder_display_name_raw", "holder_email", "holder_phone", "holder_mailing_address",
    "region_raw", "raw_freeform_disclosures", "scene_picks_and_order", "case_or_medical_flags",
    "payment_or_billing_ref", "consent_timestamp_and_version", "invite_ref", "contact_check_result",
    "contact_name", "contact_email", "region", "intake_ref", "_honey", "_cc", "_subject", "_next",
})
PII_VALUE = re.compile(r"[^\s@]+@[^\s@]+\.[^\s@]+|https?://|\bdrive\.google|\bdocs\.google|\+?\d[\d\s().-]{8,}\d")

PATH_SCENES = {"work": (1, 2, 4, 3), "life": (6, 3, 7, 5), "both": (1, 6, 4, 5)}  # build.py PATH_SCENES
MMX_ENUMS = {
    "motivation": ("people", "promise", "clear_deck", "craft", "other"),
    "identity": ("how_i_treat", "work_i_stand_by", "convictions", "family_community", "other"),
    "context": ("work", "home", "both", "transition"),
    "time": ("morning", "deadline", "late_night", "after_hard_day", "other"),
}
MMX_MULTI = {"motivation", "identity", "time"}  # up to two picks
PULSE_UNDER_LOAD = ("straight_facts", "slow_sort", "options_keep_call", "hold_line")
PULSE_ASSUME = ("label_it", "ask_first", "both_pushback")
PLATFORMS = {"grok": "Grok", "chatgpt": "ChatGPT", "claude": "Claude", "gemini": "Gemini", "copilot": "Copilot"}
PULSE_STATUS = ("pending", "pass", "hold", "escalate")
PULSE_ROUTE = ("none", "evita", "eve", "michael")


class CarrierError(ValueError):
    pass


def resolve_carrier(name=CARRIER):
    """Option A is the only carrier. Option B (second mailbox) and anything else is rejected."""
    if name != CARRIER:
        raise CarrierError("Only Option A (%s) is allowed; Option B (second mailbox) is rejected." % CARRIER)
    return CARRIER


def queue_path(intake_id):
    if not isinstance(intake_id, str) or not UUID4.match(intake_id):
        raise ValueError("intake_id must be a UUID v4")
    return "%s/%s.json" % (QUEUE_DIR, intake_id)


# ---------- helpers ----------
def _s(form, key):
    v = form.get(key, "")
    return v.strip() if isinstance(v, str) else ""


def _picks(form, key):
    return [x.strip() for x in re.split(r",", _s(form, key)) if x.strip()]


def to_central(utc_iso):
    """Form submitted_at (UTC ISO, e.g. 2026-12-13T07:11:33.059Z) -> America/Chicago ISO with -06:00/-05:00."""
    s = utc_iso.strip()
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    dt = datetime.fromisoformat(s)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    try:
        from zoneinfo import ZoneInfo
        loc = dt.astimezone(ZoneInfo("America/Chicago"))
    except Exception:  # no tz database: US rule (second Sunday of March 2:00 to first Sunday of November 2:00)
        y = dt.year
        d = datetime(y, 3, 8, 8, tzinfo=timezone.utc)
        d += timedelta(days=(6 - d.weekday()) % 7)
        e = datetime(y, 11, 1, 7, tzinfo=timezone.utc)
        e += timedelta(days=(6 - e.weekday()) % 7)
        off = -5 if d <= dt < e else -6
        loc = dt.astimezone(timezone(timedelta(hours=off)))
    out = loc.isoformat(timespec="milliseconds") if loc.microsecond else loc.isoformat(timespec="seconds")
    return out


def scenes_answered(form, path):
    n = 0
    for sc in PATH_SCENES.get(path, ()):
        if _s(form, "brief_standing_scene%d_pick" % sc) or _s(form, "brief_standing_scene%d_own" % sc):
            n += 1
    return n


def mmx_state(form):
    """complete = all four factors answered; skipped_by_holder = none; otherwise partial."""
    got = {k: [p for p in _picks(form, "brief_mmx_" + k)] for k in MMX_ENUMS}
    answered = [k for k, v in got.items() if v]
    if len(answered) == 4:
        return "complete", got
    if not answered:
        return "skipped_by_holder", got
    return "partial", got


def _mmx_valid(got):
    for k, vals in got.items():
        if len(vals) != len(set(vals)):
            return False
        if k in MMX_MULTI:
            if len(vals) > 2:
                return False
        elif len(vals) > 1:
            return False
        if any(v not in MMX_ENUMS[k] for v in vals):
            return False
    return True


# ---------- Stage 1 gate ----------
def check_gates(sub):
    """Return {gate_id: reason_or_None}. None means the gate passed. Reasons never echo submitted values."""
    form = sub.get("form") or {}
    pipe = sub.get("pipeline") or {}
    pulse = sub.get("ethics_pulse_result")
    fails = {}

    def fail(g, why):
        fails.setdefault(g, why)

    # G1 pipeline accepted and stored, minted intake_id and private_record_ref
    iid, ref = pipe.get("intake_id"), pipe.get("private_record_ref")
    if pipe.get("stored") is not True:
        fail("G1", "pipeline did not confirm the submission was accepted and stored")
    elif not (isinstance(iid, str) and UUID4.match(iid)):
        fail("G1", "intake_id missing or not a UUID v4")
    elif not (isinstance(ref, str) and UUID4.match(ref)):
        fail("G1", "private_record_ref missing or not a UUID v4")
    elif iid == ref:
        fail("G1", "private_record_ref must differ from intake_id")
    elif not (isinstance(pipe.get("received_at_ct"), str) and CT_TS.match(pipe["received_at_ct"])):
        fail("G1", "received_at_ct missing or not America/Chicago")
    # G2 consent
    if _s(form, "consent_privacy") != "yes":
        fail("G2", "consent_privacy is not yes")
    # G3 18+
    if _s(form, "age_18_plus") != "yes":
        fail("G3", "age_18_plus is not yes")
    # G4 display name present and passes the Zone A name pattern
    name = _s(form, "contact_name")
    if not name:
        fail("G4", "contact_name is empty")
    elif len(name) > 60 or not NAME_RE.match(name):
        fail("G4", "contact_name fails the Zone A name pattern (1-60 chars, no @, digits, slashes or angle brackets)")
    # G5 email present and valid (checked in Zone B only; Zone A never gets the address)
    if not EMAIL_RE.match(_s(form, "contact_email")):
        fail("G5", "contact_email missing or not a valid address")
    # G6 path chosen
    path = _s(form, "path")
    if path not in PATH_SCENES:
        fail("G6", "path is not work, life or both")
    # G7 all four scenes for the path answered (pick, or own words)
    if path in PATH_SCENES:
        have = scenes_answered(form, path)
        if have < 4:
            fail("G7", "%d of 4 scenes for the chosen path answered" % have)
    else:
        fail("G7", "cannot check scenes without a valid path")
    # G8 MMX step has a state (complete, partial or skipped_by_holder); values must be Annie's enums
    state, got = mmx_state(form)
    if not _mmx_valid(got):
        fail("G8", "an MMX pick is outside Annie's values or exceeds the pick limit")
    # G9 Ethics Pulse has a state (pending is valid); hold/escalate must be routed to a person
    if not isinstance(pulse, dict) or pulse.get("status") not in PULSE_STATUS or pulse.get("routed_to") not in PULSE_ROUTE:
        fail("G9", "ethics_pulse_result missing or has no valid state and routing")
    elif pulse["status"] in ("hold", "escalate") and pulse["routed_to"] == "none":
        fail("G9", "hold or escalate must be routed to evita, eve or michael")
    elif "reviewed_at_ct" in pulse and not (isinstance(pulse["reviewed_at_ct"], str) and CT_TS.match(pulse["reviewed_at_ct"])):
        fail("G9", "reviewed_at_ct is not America/Chicago")
    # G10 honeypot empty; no EVE_SMOKE name unless the record is marked a test
    if _s(form, "_honey"):
        fail("G10", "honeypot field is not empty")
    if name.upper().startswith("EVE_SMOKE") and not sub.get("is_test"):
        fail("G10", "EVE_SMOKE test name on a record not marked as a test")
    return {g: fails.get(g) for g in GATES}


def build_zone_a(sub):
    """Build the Zone A payload from a submission that passed G1-G10. Never copies Zone B values."""
    form, pipe, pulse = sub["form"], sub["pipeline"], sub["ethics_pulse_result"]
    state, got = mmx_state(form)
    za = {
        "schema_version": SCHEMA_VERSION,
        "intake_id": pipe["intake_id"],
        "private_record_ref": pipe["private_record_ref"],
        "form_version": _s(form, "form_version"),
        "language": _s(form, "lang"),
        "submitted_at_ct": to_central(_s(form, "submitted_at")),
        "received_at_ct": pipe["received_at_ct"],
        "holder_display_name": _s(form, "contact_name"),
        "invite_ref_present": bool(_s(form, "intake_ref")),
        "consent_on_file": True,
        "adult_confirmed": True,
        "path": _s(form, "path"),
        "scenes_answered": scenes_answered(form, _s(form, "path")),
        "target_platform": PLATFORMS.get(_s(form, "brief_skills_home_tool"), "TBD"),
        "tier_requested": "TBD",
        "mmx_status": state,
        "ethics_pulse_result": {k: pulse[k] for k in ("status", "routed_to", "reviewed_at_ct") if k in pulse},
        "intake_status": "complete",
        "stage_locked": "1 Intake received",
        "certificate_hold_default": "ON",
        "inception_date": "not yet recorded",
        "registry_id": "not yet assigned",
    }
    region = _s(form, "region")
    if region and len(region) <= 40 and REGION_RE.match(region):
        za["holder_region_coarse"] = region  # anything that is not state / city-state text stays in Zone B only
    cn = _s(form, "brief_look_name")
    za["companion_name_preference"] = cn if cn and len(cn) <= 40 and COMPANION_RE.match(cn) else "TBD"
    if _s(form, "brief_standing_steering") in ("ask_first", "recommend"):
        za["steering_preference"] = _s(form, "brief_standing_steering")
    if state != "skipped_by_holder":
        prof = {k: (v if k in MMX_MULTI else v[0]) for k, v in got.items() if v}
        prof["other_text_present"] = any(_s(form, "brief_mmx_%s_other" % k) for k in ("motivation", "identity", "time"))
        za["mmx_profile"] = prof
    picks = {}
    if _s(form, "brief_pulse_under_load") in PULSE_UNDER_LOAD:
        picks["under_load"] = _s(form, "brief_pulse_under_load")
    if _s(form, "brief_pulse_assumption_check") in PULSE_ASSUME:
        picks["assumption_check"] = _s(form, "brief_pulse_assumption_check")
    if picks:
        za["ethics_pulse_picks"] = picks
    return za


# ---------- Zone A validation (mirrors Aiyana's closed JSON Schema; no external library) ----------
_TOP = {"schema_version", "intake_id", "private_record_ref", "form_version", "language", "submitted_at_ct", "received_at_ct",
        "holder_display_name", "holder_region_coarse", "companion_name_preference", "invite_ref_present", "consent_on_file",
        "adult_confirmed", "path", "scenes_answered", "target_platform", "tier_requested", "mmx_status", "mmx_profile",
        "ethics_pulse_result", "steering_preference", "intake_status", "stage_locked", "certificate_hold_default",
        "inception_date", "registry_id", "ethics_pulse_picks"}
_REQUIRED = ("schema_version", "intake_id", "private_record_ref", "form_version", "language", "submitted_at_ct", "received_at_ct",
             "holder_display_name", "consent_on_file", "adult_confirmed", "path", "mmx_status", "ethics_pulse_result",
             "intake_status", "stage_locked", "certificate_hold_default", "inception_date", "registry_id")


def _walk_keys(o, trail=""):
    if isinstance(o, dict):
        for k, v in o.items():
            yield trail + str(k), str(k)
            yield from _walk_keys(v, trail + str(k) + ".")
    elif isinstance(o, list):
        for v in o:
            yield from _walk_keys(v, trail)


def _walk_strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for v in o.values():
            yield from _walk_strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from _walk_strings(v)


def validate_zone_a(za):
    """Return a list of problems (empty = valid). Also enforces zero PII and zero Zone B, mechanically."""
    errs = []
    if not isinstance(za, dict):
        return ["Zone A must be an object"]
    for path_, k in _walk_keys(za):
        if FORBIDDEN_KEY.search(k):
            errs.append("forbidden key: " + path_)
        if k in ZONE_B_KEYS:
            errs.append("Zone B key in Zone A: " + path_)
    for k in za:
        if k not in _TOP:
            errs.append("unknown top-level key: " + k)
    for k in _REQUIRED:
        if k not in za:
            errs.append("missing required key: " + k)
    consts = {"schema_version": SCHEMA_VERSION, "consent_on_file": True, "adult_confirmed": True, "intake_status": "complete",
              "stage_locked": "1 Intake received", "certificate_hold_default": "ON", "inception_date": "not yet recorded",
              "registry_id": "not yet assigned"}
    for k, v in consts.items():
        if k in za and za[k] != v:
            errs.append("constant violated: " + k)
    for k in ("intake_id", "private_record_ref"):
        if k in za and not (isinstance(za[k], str) and UUID4.match(za[k])):
            errs.append("not a UUID v4: " + k)
    if za.get("intake_id") and za.get("intake_id") == za.get("private_record_ref"):
        errs.append("private_record_ref equals intake_id")
    if "form_version" in za and not (isinstance(za["form_version"], str) and FORM_VERSION_RE.match(za["form_version"])):
        errs.append("form_version pattern")
    if za.get("language") not in ("en", "es"):
        errs.append("language enum")
    for k in ("submitted_at_ct", "received_at_ct"):
        if k in za and not (isinstance(za[k], str) and CT_TS.match(za[k])):
            errs.append("not America/Chicago: " + k)
    n = za.get("holder_display_name")
    if "holder_display_name" in za and not (isinstance(n, str) and 1 <= len(n) <= 60 and NAME_RE.match(n)):
        errs.append("holder_display_name pattern")
    if "holder_region_coarse" in za:
        r = za["holder_region_coarse"]
        if not (isinstance(r, str) and len(r) <= 40 and REGION_RE.match(r)):
            errs.append("holder_region_coarse pattern")
    if "companion_name_preference" in za:
        c = za["companion_name_preference"]
        if not (isinstance(c, str) and len(c) <= 40 and COMPANION_RE.match(c)):
            errs.append("companion_name_preference pattern")
    if "invite_ref_present" in za and not isinstance(za["invite_ref_present"], bool):
        errs.append("invite_ref_present must be boolean")
    if za.get("path") not in PATH_SCENES:
        errs.append("path enum")
    if "scenes_answered" in za and not (isinstance(za["scenes_answered"], int) and not isinstance(za["scenes_answered"], bool) and 0 <= za["scenes_answered"] <= 5):
        errs.append("scenes_answered range")
    if "target_platform" in za and za["target_platform"] not in ("Grok", "ChatGPT", "Claude", "Gemini", "Copilot", "TBD"):
        errs.append("target_platform enum")
    if "tier_requested" in za and za["tier_requested"] != "TBD":
        errs.append("tier_requested must be TBD")
    if za.get("mmx_status") not in ("complete", "partial", "skipped_by_holder"):
        errs.append("mmx_status enum")
    if "steering_preference" in za and za["steering_preference"] not in ("ask_first", "recommend"):
        errs.append("steering_preference enum")
    prof = za.get("mmx_profile")
    if prof is not None:
        if not isinstance(prof, dict):
            errs.append("mmx_profile must be an object")
        else:
            for k, v in prof.items():
                if k == "other_text_present":
                    if not isinstance(v, bool):
                        errs.append("other_text_present must be boolean")
                elif k not in MMX_ENUMS:
                    errs.append("unknown mmx_profile key: " + k)
                elif k in MMX_MULTI:
                    if not (isinstance(v, list) and 1 <= len(v) <= 2 and len(set(map(str, v))) == len(v) and all(x in MMX_ENUMS[k] for x in v)):
                        errs.append("mmx_profile." + k)
                elif v not in MMX_ENUMS[k]:
                    errs.append("mmx_profile." + k)
    if za.get("mmx_status") == "complete":
        if not isinstance(prof, dict) or any(k not in prof for k in MMX_ENUMS):
            errs.append("mmx complete needs all four factors")
    if za.get("mmx_status") == "skipped_by_holder" and "mmx_profile" in za:
        errs.append("mmx skipped must not carry mmx_profile")
    ep = za.get("ethics_pulse_result")
    if not isinstance(ep, dict):
        errs.append("ethics_pulse_result must be an object")
    else:
        for k in ep:
            if k not in ("status", "routed_to", "reviewed_at_ct"):
                errs.append("unknown ethics_pulse_result key: " + k)
        if ep.get("status") not in PULSE_STATUS or ep.get("routed_to") not in PULSE_ROUTE:
            errs.append("ethics_pulse_result status/routed_to")
        elif ep["status"] in ("hold", "escalate") and ep["routed_to"] == "none":
            errs.append("hold/escalate must be routed to a person")
        if "reviewed_at_ct" in ep and not (isinstance(ep["reviewed_at_ct"], str) and CT_TS.match(ep["reviewed_at_ct"])):
            errs.append("reviewed_at_ct not America/Chicago")
    pk = za.get("ethics_pulse_picks")
    if pk is not None:
        if not isinstance(pk, dict):
            errs.append("ethics_pulse_picks must be an object")
        else:
            for k, v in pk.items():
                if k == "under_load" and v in PULSE_UNDER_LOAD:
                    continue
                if k == "assumption_check" and v in PULSE_ASSUME:
                    continue
                errs.append("ethics_pulse_picks." + k)
    # values: no email, URL, drive link or phone-shaped string anywhere
    for s in _walk_strings(za):
        if CT_TS.match(s) or UUID4.match(s):  # validated by their own patterns above; dates look phone-shaped
            continue
        if PII_VALUE.search(s):
            errs.append("PII-shaped value in Zone A")
            break
    return errs


# ---------- public entry points ----------
def evaluate(sub, carrier=CARRIER):
    """Run G1-G10. Submission shape (all plain data):
        {"form": {...form field name -> value, as the page's payload() sends them...},
         "pipeline": {"stored": bool, "intake_id": uuid4, "private_record_ref": uuid4, "received_at_ct": CT iso},
         "ethics_pulse_result": {"status": "pending|pass|hold|escalate", "routed_to": "none|evita|eve|michael", ...},
         "is_test": bool (optional)}
    Returns a dict with status "intake_received" ONLY when G1-G10 all pass (and it is not a test record).
    Otherwise status "incomplete" (or "test_record") with route_to_aiyana False, private_store_only True,
    queue_path None, and the failed gate ids with reasons. No Zone A payload is emitted unless all gates pass."""
    resolve_carrier(carrier)
    checks = check_gates(sub)
    failed = [g for g in GATES if checks[g]]
    base = {"gates": checks, "failed_gates": failed, "failed_reasons": {g: checks[g] for g in failed}, "carrier": CARRIER}
    if failed:
        return dict(base, status="incomplete", route_to_aiyana=False, private_store_only=True, queue_path=None, zone_a=None,
                    commit_owner=None, stage2_allowed=False, stage2_blocked_reason="Stage 1 not reached (incomplete)")
    name = ((sub.get("form") or {}).get("contact_name") or "").strip().upper()
    if sub.get("is_test") or name.startswith("EVE_SMOKE"):
        return dict(base, status="test_record", route_to_aiyana=False, private_store_only=True, queue_path=None, zone_a=None,
                    commit_owner=None, stage2_allowed=False, stage2_blocked_reason="test record is never filed")
    za = build_zone_a(sub)
    problems = validate_zone_a(za)
    if problems:  # hard stop: a Zone A that fails validation is never queued
        return dict(base, status="incomplete", route_to_aiyana=False, private_store_only=True, queue_path=None, zone_a=None,
                    commit_owner=None, zone_a_problems=problems, stage2_allowed=False,
                    stage2_blocked_reason="Zone A failed validation; nothing queued")
    s2 = stage2_check(za)
    return dict(base, status="intake_received", route_to_aiyana=True, private_store_only=False,
                queue_path=queue_path(za["intake_id"]), commit_owner=COMMIT_OWNER, zone_a=za,
                stage2_allowed=s2["stage2_allowed"], stage2_blocked_reason=s2["stage2_blocked_reason"])


def stage2_check(zone_a, override=None):
    """Stage 2 stays blocked until Ethics Pulse is pass, or a named person records an override.
    override = {"override_by": "<named person>", "reason": "...", "override_at_ct": "<America/Chicago ISO>"}"""
    if not isinstance(zone_a, dict) or zone_a.get("stage_locked") != "1 Intake received":
        return {"stage2_allowed": False, "stage2_blocked_reason": "no Stage 1 record"}
    ep = zone_a.get("ethics_pulse_result") or {}
    if ep.get("status") == "pass":
        return {"stage2_allowed": True, "stage2_blocked_reason": None, "basis": "ethics_pulse_pass"}
    if isinstance(override, dict):
        who, why, at = override.get("override_by"), override.get("reason"), override.get("override_at_ct")
        if (isinstance(who, str) and who.strip() and isinstance(why, str) and why.strip()
                and isinstance(at, str) and CT_TS.match(at)):
            return {"stage2_allowed": True, "stage2_blocked_reason": None, "basis": "named_override", "override_by": who.strip()}
        return {"stage2_allowed": False,
                "stage2_blocked_reason": "override needs a named person (override_by), a reason, and an America/Chicago timestamp"}
    return {"stage2_allowed": False,
            "stage2_blocked_reason": "Ethics Pulse is %s; Stage 2 needs pass or a named person's override" % ep.get("status", "unknown")}
