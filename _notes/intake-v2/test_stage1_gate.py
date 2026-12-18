"""Unit tests for stage1_gate (G1-G10, Option A queue path, Stage 2 gate). Stdlib only.
Run:  python3 -m unittest _notes/intake-v2/test_stage1_gate.py -v     (from the repo root)
  or  python3 _notes/intake-v2/test_stage1_gate.py -v
Test data is invented. SAMPLE_FORM is the real field set the Intake v2 page's payload() produced on the
preview branch (captured with Playwright, 2026-12-13), with invented values."""
import copy
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stage1_gate as g  # noqa: E402

SAMPLE_FORM = {
    "form_version": "intake-v2-preview", "lang": "en", "_subject": "TexanoAI Companion Intake",
    "_cc": "michael@texanoai.com,eve@texanoai.com", "_template": "table", "_captcha": "false", "_next": "",
    "intake_ref": "invite_01", "brief_open_blank": "", "submitted_at": "2026-12-13T07:11:33.059Z", "_honey": "",
    "path": "both", "contact_name": "Sample Holder", "contact_email": "sample@example.com", "region": "Texas",
    "age_18_plus": "yes", "brief_skills_home_tool": "grok", "brief_skills_device": "phone",
    "brief_mmx_motivation_other": "", "brief_mmx_identity_other": "", "brief_mmx_context": "both",
    "brief_mmx_time_other": "after the kids sleep", "brief_pulse_under_load": "slow_sort",
    "brief_pulse_assumption_check": "both_pushback", "brief_memory_clear_day": "A private story about my week",
    "brief_memory_loves": "", "brief_memory_beside": "", "brief_memory_topics": "",
    "brief_standing_scene1_pick": "C", "brief_standing_scene1_own": "", "brief_standing_scene1_order": "C,A,B",
    "brief_standing_scene4_pick": "C", "brief_standing_scene4_own": "", "brief_standing_scene4_order": "C,A,B",
    "brief_standing_scene5_pick": "C", "brief_standing_scene5_own": "", "brief_standing_scene5_order": "C,A,B",
    "brief_standing_scene6_pick": "B", "brief_standing_scene6_own": "", "brief_standing_scene6_order": "B,A,C",
    "brief_standing_steering": "ask_first", "brief_standing_be_with_me": "", "brief_skills_learning": "",
    "brief_offpage_take_slow": "", "brief_look_name": "Sage", "brief_look_vibe": "", "brief_look_picture": "",
    "brief_open_notes": "", "consent_privacy": "yes", "brief_skills_tools_used": "claude",
    "brief_mmx_motivation": "promise", "brief_mmx_identity": "how_i_treat, work_i_stand_by", "brief_mmx_time": "late_night, other",
}
IID = "5b0c3a52-7d1e-4f0a-9c44-2f6f6a1d9e10"
REF = "c3d1f7a8-2b6e-4a9d-8e51-0a7b9c2d4e66"


def sub(**over):
    s = {"form": copy.deepcopy(SAMPLE_FORM),
         "pipeline": {"stored": True, "intake_id": IID, "private_record_ref": REF, "received_at_ct": "2026-12-13T01:11:35-06:00"},
         "ethics_pulse_result": {"status": "pending", "routed_to": "none"}}
    for k, v in over.items():
        s[k] = v
    return s


def form_with(**kv):
    s = sub()
    for k, v in kv.items():
        if v is None:
            s["form"].pop(k, None)
        else:
            s["form"][k] = v
    return s


class FullPass(unittest.TestCase):
    def test_all_ten_pass_and_option_a_payload(self):
        r = g.evaluate(sub())
        self.assertEqual(r["status"], "intake_received")
        self.assertEqual(r["failed_gates"], [])
        self.assertTrue(all(v is None for v in r["gates"].values()))
        self.assertEqual(list(r["gates"]), ["G%d" % i for i in range(1, 11)])
        self.assertTrue(r["route_to_aiyana"])
        self.assertFalse(r["private_store_only"])
        self.assertEqual(r["queue_path"], "Brain/Queue/Intake_ZoneA/%s.json" % IID)
        self.assertEqual(r["commit_owner"], "Eve or Enola")
        self.assertEqual(r["carrier"], "option_a_queue_file")
        self.assertEqual(g.validate_zone_a(r["zone_a"]), [])

    def test_zone_a_content(self):
        za = g.evaluate(sub())["zone_a"]
        self.assertEqual(za["stage_locked"], "1 Intake received")
        self.assertEqual(za["intake_status"], "complete")
        self.assertEqual(za["holder_display_name"], "Sample Holder")
        self.assertEqual(za["holder_region_coarse"], "Texas")
        self.assertEqual(za["companion_name_preference"], "Sage")
        self.assertIs(za["invite_ref_present"], True)
        self.assertEqual(za["scenes_answered"], 4)
        self.assertEqual(za["target_platform"], "Grok")
        self.assertEqual(za["tier_requested"], "TBD")
        self.assertEqual(za["mmx_status"], "complete")
        self.assertEqual(za["mmx_profile"], {"motivation": ["promise"], "identity": ["how_i_treat", "work_i_stand_by"],
                                             "context": "both", "time": ["late_night", "other"], "other_text_present": True})
        self.assertEqual(za["ethics_pulse_picks"], {"under_load": "slow_sort", "assumption_check": "both_pushback"})
        self.assertEqual(za["submitted_at_ct"], "2026-12-13T01:11:33.059-06:00")
        self.assertEqual(za["certificate_hold_default"], "ON")

    def test_summer_time_conversion(self):
        self.assertEqual(g.to_central("2026-07-01T12:00:00Z"), "2026-07-01T07:00:00-05:00")


class IndividualGateFailures(unittest.TestCase):
    def assertOnly(self, s, gate):
        r = g.evaluate(s)
        self.assertEqual(r["failed_gates"], [gate], r["failed_reasons"])
        self.assertEqual(r["status"], "incomplete")
        self.assertFalse(r["route_to_aiyana"])
        self.assertTrue(r["private_store_only"])
        self.assertIsNone(r["queue_path"])
        self.assertIsNone(r["zone_a"])
        self.assertIsNone(r["commit_owner"])
        self.assertIn(gate, r["failed_reasons"])
        self.assertTrue(r["failed_reasons"][gate])
        self.assertFalse(r["stage2_allowed"])

    def test_G1_not_stored(self):
        s = sub(); s["pipeline"]["stored"] = False; self.assertOnly(s, "G1")

    def test_G1_no_ids(self):
        s = sub(); s["pipeline"]["intake_id"] = None; self.assertOnly(s, "G1")
        s = sub(); s["pipeline"]["private_record_ref"] = "not-a-uuid"; self.assertOnly(s, "G1")

    def test_G1_ref_equals_id(self):
        s = sub(); s["pipeline"]["private_record_ref"] = IID; self.assertOnly(s, "G1")

    def test_G1_received_time_not_central(self):
        s = sub(); s["pipeline"]["received_at_ct"] = "2026-12-13T07:11:35Z"; self.assertOnly(s, "G1")

    def test_G2_consent(self):
        self.assertOnly(form_with(consent_privacy=None), "G2")
        self.assertOnly(form_with(consent_privacy=""), "G2")

    def test_G3_adult(self):
        self.assertOnly(form_with(age_18_plus=None), "G3")

    def test_G4_name(self):
        self.assertOnly(form_with(contact_name=""), "G4")
        self.assertOnly(form_with(contact_name="me@example.com"), "G4")
        self.assertOnly(form_with(contact_name="Agent 007"), "G4")
        self.assertOnly(form_with(contact_name="x" * 61), "G4")

    def test_G5_email(self):
        self.assertOnly(form_with(contact_email=""), "G5")
        self.assertOnly(form_with(contact_email="not-an-email"), "G5")

    def test_G6_path(self):
        r = g.evaluate(form_with(path=""))
        self.assertIn("G6", r["failed_gates"])
        self.assertIn("G7", r["failed_gates"])  # no path, so scenes cannot be checked
        self.assertEqual(r["status"], "incomplete")
        self.assertIn("G6", g.evaluate(form_with(path="everything"))["failed_gates"])

    def test_G7_scenes(self):
        self.assertOnly(form_with(brief_standing_scene4_pick=""), "G7")
        self.assertOnly(form_with(brief_standing_scene6_pick=None), "G7")

    def test_G7_own_words_count(self):
        s = form_with(brief_standing_scene4_pick="", brief_standing_scene4_own="I would say it my way")
        r = g.evaluate(s)
        self.assertEqual(r["status"], "intake_received")
        self.assertEqual(r["zone_a"]["scenes_answered"], 4)

    def test_G7_scenes_outside_the_path_do_not_count(self):
        s = form_with(brief_standing_scene4_pick="", brief_standing_scene2_pick="A")  # scene 2 is a work-only scene
        self.assertOnly(s, "G7")

    def test_G8_mmx_values(self):
        self.assertOnly(form_with(brief_mmx_context="sideways"), "G8")
        self.assertOnly(form_with(brief_mmx_motivation="people, promise, craft"), "G8")  # three picks
        self.assertOnly(form_with(brief_mmx_identity="convictions, convictions"), "G8")  # duplicate pick

    def test_G8_states(self):
        self.assertEqual(g.evaluate(sub())["zone_a"]["mmx_status"], "complete")
        s = form_with(brief_mmx_motivation="", brief_mmx_identity="", brief_mmx_context="", brief_mmx_time="")
        za = g.evaluate(s)["zone_a"]
        self.assertEqual(za["mmx_status"], "skipped_by_holder")
        self.assertNotIn("mmx_profile", za)
        s = form_with(brief_mmx_identity="", brief_mmx_time="")
        za = g.evaluate(s)["zone_a"]
        self.assertEqual(za["mmx_status"], "partial")
        self.assertEqual(set(za["mmx_profile"]), {"motivation", "context", "other_text_present"})

    def test_G9_pulse_state(self):
        s = sub(); s["ethics_pulse_result"] = None; self.assertOnly(s, "G9")
        s = sub(); s["ethics_pulse_result"] = {"status": "maybe", "routed_to": "none"}; self.assertOnly(s, "G9")
        s = sub(); s["ethics_pulse_result"] = {"status": "hold", "routed_to": "none"}; self.assertOnly(s, "G9")
        s = sub(); s["ethics_pulse_result"] = {"status": "pass", "routed_to": "none", "reviewed_at_ct": "yesterday"}; self.assertOnly(s, "G9")

    def test_G9_pending_pass_hold_escalate_all_valid(self):
        for st, rt in (("pending", "none"), ("pass", "none"), ("hold", "evita"), ("escalate", "michael")):
            s = sub(); s["ethics_pulse_result"] = {"status": st, "routed_to": rt}
            r = g.evaluate(s)
            self.assertEqual(r["status"], "intake_received", (st, r["failed_reasons"]))  # receipt is kept even under hold

    def test_G10_honeypot(self):
        self.assertOnly(form_with(_honey="gotcha"), "G10")

    def test_G10_smoke_name(self):
        self.assertOnly(form_with(contact_name="EVE_SMOKE test"), "G10")

    def test_marked_test_record_is_never_filed(self):
        s = form_with(contact_name="EVE_SMOKE test"); s["is_test"] = True
        r = g.evaluate(s)
        self.assertEqual(r["status"], "test_record")
        self.assertFalse(r["route_to_aiyana"])
        self.assertTrue(r["private_store_only"])
        self.assertIsNone(r["queue_path"])
        self.assertIsNone(r["zone_a"])

    def test_several_failures_all_listed(self):
        s = form_with(consent_privacy=None, age_18_plus=None, contact_email="")
        self.assertEqual(g.evaluate(s)["failed_gates"], ["G2", "G3", "G5"])

    def test_empty_submission(self):
        r = g.evaluate({})
        self.assertEqual(r["status"], "incomplete")
        self.assertIsNone(r["queue_path"])
        self.assertGreaterEqual(len(r["failed_gates"]), 7)

    def test_reasons_never_echo_values(self):
        r = g.evaluate(form_with(contact_name="me@example.com", contact_email="leaky@example.com x"))
        self.assertNotIn("example.com", json.dumps(r))


class OptionAQueueAndZeroPII(unittest.TestCase):
    def test_queue_path_exact(self):
        self.assertEqual(g.queue_path(IID), "Brain/Queue/Intake_ZoneA/5b0c3a52-7d1e-4f0a-9c44-2f6f6a1d9e10.json")
        with self.assertRaises(ValueError):
            g.queue_path("../../etc/passwd")
        with self.assertRaises(ValueError):
            g.queue_path(REF.upper())

    def test_incomplete_emits_no_queue_payload(self):
        r = g.evaluate(form_with(consent_privacy=None))
        self.assertIsNone(r["queue_path"])
        self.assertIsNone(r["zone_a"])
        self.assertFalse(r["route_to_aiyana"])
        self.assertTrue(r["private_store_only"])

    def test_option_b_rejected(self):
        for name in ("option_b", "second_mailbox", "mailbox", "webhook", "", None):
            with self.assertRaises(g.CarrierError):
                g.resolve_carrier(name)
            with self.assertRaises(g.CarrierError):
                g.evaluate(sub(), carrier=name)
        self.assertEqual(g.resolve_carrier("option_a_queue_file"), "option_a_queue_file")

    def test_no_transport_code_in_module(self):
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stage1_gate.py"), encoding="utf-8") as fh:
            src = fh.read()
        for bad in ("import requests", "urllib", "smtplib", "socket", "http.client", "subprocess", "open(", "os.system"):
            self.assertNotIn(bad, src, bad)

    def test_zone_a_has_no_pii_or_zone_b(self):
        r = g.evaluate(sub())
        blob = json.dumps(r["zone_a"])
        for leak in ("sample@example.com", "example.com", "@", "A private story", "after the kids sleep", "invite_01",
                     "C,A,B", "contact_email", "contact_name", "_honey", "_cc", "michael@texanoai.com",
                     "brief_standing_scene", "brief_memory", "brief_open_notes"):
            self.assertNotIn(leak, blob, leak)
        for k in r["zone_a"]:
            self.assertNotIn(k, g.ZONE_B_KEYS)
        self.assertIsNone(g.FORBIDDEN_KEY.search(" ".join(k for _, k in g._walk_keys(r["zone_a"]))))

    def test_free_text_never_copied(self):
        s = form_with(brief_look_vibe="vibe text", brief_look_picture="picture text", brief_open_notes="notes text",
                      brief_standing_be_with_me="be text", region="12 Main Street, Austin")
        za = g.evaluate(s)["zone_a"]
        blob = json.dumps(za)
        for t in ("vibe text", "picture text", "notes text", "be text", "Main Street"):
            self.assertNotIn(t, blob)
        self.assertNotIn("holder_region_coarse", za)  # not state or city-state text, so it stays in Zone B

    def test_bad_companion_name_becomes_tbd(self):
        self.assertEqual(g.evaluate(form_with(brief_look_name="call me at 555-123-4567"))["zone_a"]["companion_name_preference"], "TBD")

    def test_validator_rejects_pii_and_zone_b_keys(self):
        za = g.evaluate(sub())["zone_a"]
        for key, val in (("holder_email", "x"), ("contact_email", "a@b.co"), ("region", "x"), ("holder_legal_name", "x"),
                         ("mbti", "x"), ("brief_memory_personality_16p", "x"), ("drive_file_id", "x"), ("invite_ref", "x"),
                         ("birth_record", "x"), ("holder_phone", "x"), ("private_notes", "x")):
            bad = dict(za); bad[key] = val
            self.assertTrue(g.validate_zone_a(bad), key)
        bad = copy.deepcopy(za); bad["mmx_profile"]["email"] = "a@b.co"
        self.assertTrue(g.validate_zone_a(bad))
        bad = copy.deepcopy(za); bad["holder_display_name"] = "see me@example.com"
        self.assertTrue(g.validate_zone_a(bad))
        bad = copy.deepcopy(za); bad["holder_region_coarse"] = "https://x.example"
        self.assertTrue(g.validate_zone_a(bad))

    def test_validator_rejects_constant_and_shape_violations(self):
        za = g.evaluate(sub())["zone_a"]
        for key, val in (("stage_locked", "2 Build"), ("inception_date", "2026-12-13"), ("registry_id", "R-1"),
                         ("certificate_hold_default", "OFF"), ("intake_status", "incomplete"), ("consent_on_file", False),
                         ("submitted_at_ct", "2026-12-13T07:11:33Z"), ("tier_requested", "Gold"), ("path", "other"),
                         ("scenes_answered", 6), ("intake_id", "nope"), ("language", "fr")):
            bad = dict(za); bad[key] = val
            self.assertTrue(g.validate_zone_a(bad), key)
        bad = dict(za); bad.pop("holder_display_name")
        self.assertTrue(g.validate_zone_a(bad))
        bad = dict(za); bad["ethics_pulse_result"] = {"status": "hold", "routed_to": "none"}
        self.assertTrue(g.validate_zone_a(bad))
        bad = copy.deepcopy(za); bad["mmx_profile"]["motivation"] = ["people", "promise", "craft"]
        self.assertTrue(g.validate_zone_a(bad))
        bad = copy.deepcopy(za); del bad["mmx_profile"]["time"]
        self.assertTrue(g.validate_zone_a(bad))  # mmx complete needs all four

    def test_legacy_preview_values_are_not_accepted(self):
        # the pre-Annie preview values (someone / clear_it / mornings ...) are outside Annie's enums
        self.assertIn("G8", g.evaluate(form_with(brief_mmx_motivation="someone"))["failed_gates"])


class Stage2(unittest.TestCase):
    OV = {"override_by": "Eve", "reason": "Reviewed with Michael; no concern", "override_at_ct": "2026-12-13T09:00:00-06:00"}

    def za(self, status, routed="none"):
        s = sub(); s["ethics_pulse_result"] = {"status": status, "routed_to": routed}
        return g.evaluate(s)["zone_a"]

    def test_pass_allows(self):
        r = g.stage2_check(self.za("pass"))
        self.assertTrue(r["stage2_allowed"])
        self.assertIsNone(r["stage2_blocked_reason"])

    def test_pending_hold_escalate_block(self):
        for st, rt in (("pending", "none"), ("hold", "evita"), ("escalate", "michael")):
            r = g.stage2_check(self.za(st, rt))
            self.assertFalse(r["stage2_allowed"], st)
            self.assertIn(st, r["stage2_blocked_reason"])

    def test_evaluate_reports_stage2(self):
        s = sub(); s["ethics_pulse_result"] = {"status": "hold", "routed_to": "evita"}
        r = g.evaluate(s)
        self.assertEqual(r["status"], "intake_received")  # receipt kept
        self.assertFalse(r["stage2_allowed"])
        s["ethics_pulse_result"] = {"status": "pass", "routed_to": "none"}
        self.assertTrue(g.evaluate(s)["stage2_allowed"])

    def test_named_override_allows(self):
        for st, rt in (("pending", "none"), ("hold", "evita"), ("escalate", "michael")):
            r = g.stage2_check(self.za(st, rt), override=dict(self.OV))
            self.assertTrue(r["stage2_allowed"], st)
            self.assertEqual(r["override_by"], "Eve")

    def test_unnamed_or_partial_override_blocks(self):
        z = self.za("hold", "evita")
        for bad in ({}, {"override_by": ""}, {"override_by": "  ", "reason": "x", "override_at_ct": self.OV["override_at_ct"]},
                    {"override_by": "Eve", "reason": "", "override_at_ct": self.OV["override_at_ct"]},
                    {"override_by": "Eve", "reason": "ok"}, {"override_by": "Eve", "reason": "ok", "override_at_ct": "today"},
                    {"override_by": None, "reason": "ok", "override_at_ct": self.OV["override_at_ct"]},
                    {"override_by": ["Eve"], "reason": "ok", "override_at_ct": self.OV["override_at_ct"]}, "Eve", True):
            self.assertFalse(g.stage2_check(z, override=bad)["stage2_allowed"], repr(bad))

    def test_no_stage1_record_blocks_even_with_override(self):
        self.assertFalse(g.stage2_check(None, override=dict(self.OV))["stage2_allowed"])
        self.assertFalse(g.stage2_check({}, override=dict(self.OV))["stage2_allowed"])

    def test_incomplete_never_stage2(self):
        r = g.evaluate(form_with(age_18_plus=None))
        self.assertFalse(r["stage2_allowed"])
        self.assertFalse(g.stage2_check(r["zone_a"], override=dict(self.OV))["stage2_allowed"])


class SchemaCrossCheck(unittest.TestCase):
    """Optional: if jsonschema and Aiyana's schema file are available, validate against the real contract too.
    Set ZONEA_SCHEMA=/path/to/2026-12-12_Intake_v2_Registry_ZoneA_Schema_v1.json. Skipped otherwise."""
    def test_against_aiyana_schema(self):
        path = os.environ.get("ZONEA_SCHEMA")
        if not path or not os.path.exists(path):
            self.skipTest("ZONEA_SCHEMA not set")
        try:
            import jsonschema
        except ImportError:
            self.skipTest("jsonschema not installed")
        with open(path, encoding="utf-8") as fh:
            schema = json.load(fh)
        jsonschema.Draft202012Validator.check_schema(schema)
        v = jsonschema.Draft202012Validator(schema)
        for st, rt in (("pending", "none"), ("pass", "none"), ("hold", "evita")):
            s = sub(); s["ethics_pulse_result"] = {"status": st, "routed_to": rt}
            za = g.evaluate(s)["zone_a"]
            self.assertEqual(list(v.iter_errors(za)), [])
        for variant in (form_with(brief_mmx_motivation="", brief_mmx_identity="", brief_mmx_context="", brief_mmx_time=""),
                        form_with(brief_mmx_identity="", brief_mmx_time=""), form_with(region="Hawaii", lang="es")):
            self.assertEqual(list(v.iter_errors(g.evaluate(variant)["zone_a"])), [])


if __name__ == "__main__":
    unittest.main()
