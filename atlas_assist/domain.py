"""Fictional geocode sensitivity exercise. No agreement or evidence is verified."""

import hashlib
import json

DESCRIPTION = (
    "Calculate how many correctly classified records a fictional geocode sample needs "
    "under both denominator rules. Use basis points (9800 means 98%). "
    "Keep contested, missing and conflicting evidence unresolved."
)
COUNT = {"type": "integer", "minimum": 0, "maximum": 1_000_000}
BPS = {"type": "integer", "minimum": 0, "maximum": 10_000}
PROPERTIES = {
    "sample_size": dict(COUNT, minimum=1), "correct": COUNT, "incorrect": COUNT,
    "flagged_unresolvable": COUNT, "threshold_bps": BPS, "max_flagged_bps": BPS,
    "denominator": {"type": "string", "enum": ["unspecified", "all_sampled", "exclude_flagged"]},
    "evidence_state": {"type": "string", "enum": ["fictional_counts", "contested", "missing", "conflicting"]},
}
SCHEMA = {
    "type": "object", "additionalProperties": False, "properties": PROPERTIES,
    "required": ["threshold_bps", "max_flagged_bps", "denominator", "evidence_state"],
}
EXAMPLE = {
    "sample_size": 1000, "correct": 972, "incorrect": 11, "flagged_unresolvable": 17,
    "threshold_bps": 9800, "max_flagged_bps": 200, "denominator": "unspecified",
    "evidence_state": "fictional_counts",
}


def analyse(data: dict) -> dict:
    encoded = json.dumps(data, sort_keys=True, separators=(",", ":")).encode("utf-8")
    result = {
        "method": "geocode-sensitivity/1. Integer bounds with counts and flags held fixed.",
        "input_sha256": hashlib.sha256(encoded).hexdigest(),
        "digest_scope": "UTF-8 JSON with sorted keys and compact separators, not original evidence bytes.",
        "status": "UNKNOWN", "human_review_required": True, "payment_authorised": False,
    }
    if data["evidence_state"] != "fictional_counts":
        return dict(result, reason=data["evidence_state"], next="Resolve the evidence before calculating.")
    if not {"sample_size", "correct", "incorrect", "flagged_unresolvable"} <= data.keys():
        return dict(result, reason="incomplete_counts", next="Supply all four fictional counts.")
    n, correct, flagged = data["sample_size"], data["correct"], data["flagged_unresolvable"]
    if correct + data["incorrect"] + flagged != n:
        raise ValueError("Counts must sum to sample_size")

    # The least integer c meeting 10000*c >= denominator*threshold_bps.
    readings = {}
    for name, size in (("all_sampled", n), ("exclude_flagged", n - flagged)):
        if size == 0:
            readings[name] = {"denominator": 0, "reason": "zero_denominator"}
            continue
        needed = (size * data["threshold_bps"] + 9999) // 10000
        readings[name] = {
            "denominator": size, "minimum_correct": needed,
            "correct_minus_minimum": correct - needed,
            "reachable_with_fixed_flags": needed <= n - flagged,
        }
    choice = data["denominator"]
    cap = n * data["max_flagged_bps"] // 10000
    result.update(readings=readings, flagged_minus_permitted=flagged - cap)
    if choice == "unspecified":
        return dict(result, reason="ambiguous_denominator", next="Agree which records to include.")
    if readings[choice]["denominator"] == 0:
        return dict(result, reason="zero_denominator", next="Resolve the empty comparison set.")
    return dict(result, status="ILLUSTRATION_ONLY", selected=choice,
                next="Check both the accuracy margin and flag cap against the agreed case in Piepowder.")
