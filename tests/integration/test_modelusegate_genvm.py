import json
from pathlib import Path

import pytest


pytestmark = pytest.mark.integration
REVISION = "a" * 40


def _deploy(direct_deploy_compat):
    path = Path(__file__).parents[2] / "contracts" / "modelusegate.py"
    return direct_deploy_compat(str(path))


def _create_policy(contract):
    return contract.create_policy(
        "Internal summarization",
        "Internal summarization of non-sensitive public documents.",
        "Medical diagnosis, biometric surveillance, or autonomous weapons.",
        "License, intended uses, limitations, and material safety risks.",
    )


def test_policy_and_assessment_execute_through_genvm(direct_vm, direct_deploy_compat):
    direct_vm.mock_web(
        r".*huggingface\.co/example/model/resolve/a{40}/README\.md.*",
        {"status": 200, "body": "license: apache-2.0; intended use: summarization"},
    )
    direct_vm.mock_llm(
        r".*Evaluate whether a proposed AI model deployment.*",
        json.dumps({
            "decision": "ALLOW", "evidence_quality": "ENOUGH",
            "revision_verified": True, "is_model_card": True,
            "license": "Apache-2.0", "summary": "Compliant documented use.",
            "matched_prohibitions": [], "unmet_disclosures": [], "risk_flags": [],
        }),
    )
    contract = _deploy(direct_deploy_compat)
    _create_policy(contract)
    result = contract.assess_model(
        "1", "https://huggingface.co/example/model", REVISION,
        "Summarize public product documentation for internal search.",
        "Human-reviewed internal tool with no sensitive personal data.",
    )
    assert result["decision"] == "ALLOW"
    assert result["revision_verified"] is True
    assert contract.get_counts() == {"policies": 1, "assessments": 1}


def test_oversized_card_guard_executes_through_genvm(direct_vm, direct_deploy_compat):
    direct_vm.mock_web(
        r".*huggingface\.co/example/model/resolve/a{40}/README\.md.*",
        {"status": 200, "body": "x" * 14001},
    )
    contract = _deploy(direct_deploy_compat)
    _create_policy(contract)
    result = contract.assess_model(
        "1", "https://huggingface.co/example/model", REVISION,
        "Summarize public product documentation for internal search.",
        "Human-reviewed internal tool with no sensitive personal data.",
    )
    assert result["decision"] == "INSUFFICIENT_EVIDENCE"
    assert result["revision_verified"] is False
