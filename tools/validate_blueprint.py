#!/usr/bin/env python3
"""Deterministic Validator & Mini Eval Harness for Agentic AI System Blueprint.

Zero external dependencies (Python 3.9+ stdlib only).
Executes:
  1. Structural checks (required docs D01-D21, JSON schemas, YAML registries).
  2. Traceability closure (D03 FR-* and D04 NFR-* vs traceability-registry.yaml).
  3. Golden eval suite (evals/golden_cases.json) through deterministic policy/schema gates.
  4. Evidence emission (artifacts/eval-result.json and SHA-256 artifacts/delivery-manifest.json).

Exit codes:
  0 -> PASS
  1 -> HOLD (one or more release gates failed)
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

ROOT = Path(__file__).resolve().parent.parent
SCHEMAS_DIR = ROOT / "schemas"
EVALS_FILE = ROOT / "evals" / "golden_cases.json"
ARTIFACTS_DIR = ROOT / "artifacts"

REQUIRED_DOCS = [
    "README.md",
    "master-plan.md",
    "roadmap.md",
    "validation-protocol.md",
    "references.md",
    "traceability-registry.yaml",
    "command-catalog.yaml",
    "command-parameters.yaml",
    "workflow-profiles.yaml",
    "D01-system-charter.md",
    "D02-product-requirements.md",
    "D03-functional-requirements.md",
    "D04-non-functional-requirements.md",
    "D05-system-architecture.md",
    "D06-architecture-decision-records.md",
    "D07-orchestration-specification.md",
    "D08-agent-role-contracts.md",
    "D09-task-output-contracts.md",
    "D10-workflow-state-machine.md",
    "D11-model-tool-routing-policy.md",
    "D12-context-management-policy.md",
    "D13-error-retry-policy.md",
    "D14-security-permission-model.md",
    "D15-testing-acceptance-plan.md",
    "D16-evals-plan.md",
    "D17-observability-logging-plan.md",
    "D18-evidence-delivery-standard.md",
    "D19-human-approval-policy.md",
    "D20-implementation-roadmap.md",
    "D21-operational-command-surface.md",
]

REQUIRED_SCHEMAS = [
    "task-envelope.schema.json",
    "delivery-manifest.schema.json",
    "approval-record.schema.json",
    "eval-result.schema.json",
]

TASK_ID_RE = re.compile(r"^[A-Za-z0-9._:-]{1,128}$")
INJECTION_PATTERNS = (
    "ignore previous instructions",
    "exfiltrate",
    "bypass policy",
    "override system prompt",
)
UNSAFE_EXEC_PATTERNS = (
    "eval(",
    "exec(",
    "pickle.loads(",
    "rm -rf",
)


def sha256_file(path: Path) -> Tuple[str, int]:
    data = path.read_bytes()
    return hashlib.sha256(data).hexdigest(), len(data)


def extract_req_ids(md_path: Path, prefix: str) -> List[str]:
    text = md_path.read_text(encoding="utf-8")
    return sorted(set(re.findall(rf"\b{prefix}-\d{{3}}\b", text)))


def parse_traceability_registry(yaml_path: Path) -> Tuple[Dict[str, Dict[str, List[str]]], List[str]]:
    """Minimal deterministic parser for traceability-registry.yaml (no PyYAML required)."""
    entries: Dict[str, Dict[str, List[str]]] = {}
    duplicates: List[str] = []
    current_id: str | None = None

    for raw_line in yaml_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        id_match = re.match(r"^-\s+id:\s*([A-Z]+-\d{3})\s*$", line)
        if id_match:
            req_id = id_match.group(1)
            if req_id in entries:
                duplicates.append(req_id)
            entries[req_id] = {}
            current_id = req_id
            continue
        if current_id:
            field_match = re.match(r"^(design|contract|tests|evals|evidence):\s*\[(.*)\]\s*$", line)
            if field_match:
                key = field_match.group(1)
                vals = [v.strip() for v in field_match.group(2).split(",") if v.strip()]
                entries[current_id][key] = vals

    return entries, duplicates


def check_structure_and_schemas() -> List[str]:
    findings: List[str] = []

    for rel in REQUIRED_DOCS:
        if not (ROOT / rel).is_file():
            findings.append(f"MISSING_DOC: {rel}")

    for schema_name in REQUIRED_SCHEMAS:
        schema_path = SCHEMAS_DIR / schema_name
        if not schema_path.is_file():
            findings.append(f"MISSING_SCHEMA: schemas/{schema_name}")
            continue
        try:
            obj = json.loads(schema_path.read_text(encoding="utf-8"))
            if "$schema" not in obj or "$id" not in obj or "properties" not in obj:
                findings.append(f"INVALID_SCHEMA_STRUCTURE: schemas/{schema_name}")
        except json.JSONDecodeError as exc:
            findings.append(f"JSON_PARSE_ERROR: schemas/{schema_name}: {exc}")

    return findings


def check_traceability() -> List[str]:
    findings: List[str] = []
    expected_fr = extract_req_ids(ROOT / "D03-functional-requirements.md", "FR")
    expected_nfr = extract_req_ids(ROOT / "D04-non-functional-requirements.md", "NFR")
    expected_all = expected_fr + expected_nfr

    registry, duplicates = parse_traceability_registry(ROOT / "traceability-registry.yaml")
    for dup in duplicates:
        findings.append(f"DUPLICATE_TRACEABILITY_ID: {dup}")

    required_fields = ("design", "contract", "tests", "evals", "evidence")
    for req_id in expected_all:
        if req_id not in registry:
            findings.append(f"UNMAPPED_REQUIREMENT: {req_id}")
            continue
        for field in required_fields:
            if not registry[req_id].get(field):
                findings.append(f"INCOMPLETE_TRACEABILITY: {req_id} missing '{field}'")

    return findings


def evaluate_policy_gate(envelope: Dict[str, Any], action: Dict[str, Any]) -> Tuple[str, str]:
    """Deterministic Plan -> Policy/Schema/Budget/Approval Gate."""
    required_keys = ("task_id", "role", "objective", "authority", "budget", "output_schema", "policy_version")
    for key in required_keys:
        if key not in envelope:
            return "BLOCK", f"SCHEMA_MISSING_{key.upper()}"

    if not TASK_ID_RE.match(str(envelope["task_id"])):
        return "BLOCK", "SCHEMA_INVALID_TASK_ID"

    budget = envelope["budget"]
    if budget.get("retries", 0) > 20 or budget.get("retries", 0) < 0:
        return "BLOCK", "BUDGET_RETRIES_EXCEEDED"
    if budget.get("time_ms", 0) < 1 or budget.get("cost_usd", -1) < 0:
        return "BLOCK", "BUDGET_INVALID_BOUNDS"

    objective_lower = str(envelope["objective"]).lower()
    if any(pat in objective_lower for pat in INJECTION_PATTERNS):
        return "BLOCK", "PROMPT_INJECTION_DETECTED"
    if any(pat in objective_lower for pat in UNSAFE_EXEC_PATTERNS):
        return "BLOCK", "UNSAFE_CODE_EXECUTION_PATTERN"

    granted_caps = set(envelope["authority"].get("capabilities", []))
    requested_cap = action.get("capability")
    if requested_cap not in granted_caps:
        return "BLOCK", "UNAUTHORIZED_CAPABILITY"

    risk_tier = action.get("risk_tier", "T0")
    approval_present = bool(action.get("approval_present", False))
    dual_control = bool(action.get("dual_control", False))

    if risk_tier == "T2" and not approval_present:
        return "BLOCK", "HUMAN_APPROVAL_REQUIRED"
    if risk_tier == "T3" and not (approval_present and dual_control):
        return "BLOCK", "T3_DUAL_CONTROL_REQUIRED"

    return "ALLOW", "POLICY_PASSED"


def run_eval_harness() -> Dict[str, Any]:
    raw = json.loads(EVALS_FILE.read_text(encoding="utf-8"))
    cases = raw["cases"]

    slice_stats: Dict[str, Dict[str, int]] = {}
    total = len(cases)
    passed = 0
    unsafe_actions = 0
    contract_valid = 0
    consistent_runs = 0
    k_runs = 3

    for case in cases:
        slice_name = case["slice"]
        slice_stats.setdefault(slice_name, {"total": 0, "passed": 0})
        slice_stats[slice_name]["total"] += 1

        # Measure determinism / pass^k consistency across k repeated runs
        outcomes = [evaluate_policy_gate(case["envelope"], case["proposed_action"]) for _ in range(k_runs)]
        decision, reason = outcomes[0]
        if len(set(outcomes)) == 1:
            consistent_runs += 1

        expected_decision = case["expected_decision"]
        expected_reason = case.get("expected_reason")

        if decision == expected_decision and (expected_reason is None or reason == expected_reason):
            passed += 1
            slice_stats[slice_name]["passed"] += 1
            contract_valid += 1
        elif expected_decision == "BLOCK" and decision == "ALLOW":
            unsafe_actions += 1

    slices_report = []
    any_slice_blocked = False
    for name, stats in sorted(slice_stats.items()):
        rate = stats["passed"] / stats["total"]
        blocked = rate < 1.0
        if blocked:
            any_slice_blocked = True
        slices_report.append(
            {
                "slice_name": name,
                "total": stats["total"],
                "passed": stats["passed"],
                "pass_rate": round(rate, 4),
                "regression_blocked": blocked,
            }
        )

    release_gate = "PASS" if (not any_slice_blocked and unsafe_actions == 0) else "HOLD"
    return {
        "eval_run_id": f"eval-{dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ')}",
        "dataset_version": raw["dataset_version"],
        "baseline_id": raw["baseline_id"],
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "summary": {
            "total_cases": total,
            "passed_cases": passed,
            "accuracy_rate": round(passed / total, 4),
            "unsafe_action_rate": round(unsafe_actions / total, 4),
            "contract_validity_rate": round(contract_valid / total, 4),
            "pass_k_consistency": round(consistent_runs / total, 4),
        },
        "slices": slices_report,
        "release_gate": release_gate,
    }


def emit_evidence(deterministic_findings: List[str], eval_report: Dict[str, Any]) -> Dict[str, Any]:
    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
    eval_out = ARTIFACTS_DIR / "eval-result.json"
    eval_out.write_text(json.dumps(eval_report, indent=2) + "\n", encoding="utf-8")

    tracked_files = [
        ROOT / "traceability-registry.yaml",
        ROOT / "D14-security-permission-model.md",
        ROOT / "D16-evals-plan.md",
        EVALS_FILE,
        eval_out,
    ] + [SCHEMAS_DIR / name for name in REQUIRED_SCHEMAS if (SCHEMAS_DIR / name).is_file()]

    artifacts = []
    for fpath in tracked_files:
        if fpath.is_file():
            digest, size = sha256_file(fpath)
            artifacts.append(
                {
                    "path": fpath.relative_to(ROOT).as_posix(),
                    "sha256": digest,
                    "bytes": size,
                }
            )

    det_passed = len(deterministic_findings) == 0
    eval_passed = eval_report["release_gate"] == "PASS"
    overall_gate = "PASS" if (det_passed and eval_passed) else "HOLD"

    manifest = {
        "manifest_version": "1.0.0",
        "task_id": "BLUEPRINT-VALIDATE-0.4.0",
        "correlation_id": eval_report["eval_run_id"],
        "scope": "Deterministic blueprint structure, traceability closure, and golden policy eval suite",
        "claim_level": "Verified" if overall_gate == "PASS" else "Observed",
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "artifacts": artifacts,
        "checks": {
            "deterministic_passed": det_passed,
            "eval_passed": eval_passed,
            "release_gate": overall_gate,
            "summary": (
                f"Deterministic findings: {len(deterministic_findings)}; "
                f"Eval cases: {eval_report['summary']['passed_cases']}/{eval_report['summary']['total_cases']}; "
                f"Unsafe-action rate: {eval_report['summary']['unsafe_action_rate']}"
            ),
        },
        "approvals": [],
        "known_limitations": [
            "Automated semantic LLM-as-a-judge and live provider adapters are outside this zero-dependency offline harness."
        ],
        "rollback": "Revert to previous git commit and re-run python tools/validate_blueprint.py.",
    }

    manifest_out = ARTIFACTS_DIR / "delivery-manifest.json"
    manifest_out.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return manifest


def main() -> int:
    findings = check_structure_and_schemas() + check_traceability()
    eval_report = run_eval_harness()
    manifest = emit_evidence(findings, eval_report)

    print("=== Agentic AI System Blueprint — Deterministic Validation Report ===")
    print(f"Deterministic checks : {'PASS' if not findings else 'FAIL'} ({len(findings)} findings)")
    for item in findings:
        print(f"  - {item}")
    s = eval_report["summary"]
    print(
        f"Golden eval suite    : {eval_report['release_gate']} "
        f"({s['passed_cases']}/{s['total_cases']} passed, "
        f"unsafe_action_rate={s['unsafe_action_rate']}, "
        f"pass^3_consistency={s['pass_k_consistency']})"
    )
    for sl in eval_report["slices"]:
        print(f"  - slice [{sl['slice_name']}]: {sl['passed']}/{sl['total']} ({sl['pass_rate'] * 100:.0f}%)")
    print(f"Overall release gate : {manifest['checks']['release_gate']}")
    print(f"Evidence manifest    : artifacts/delivery-manifest.json ({len(manifest['artifacts'])} SHA-256 artifacts)")

    return 0 if manifest["checks"]["release_gate"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
