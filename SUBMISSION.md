# GenLayer Portal Submission

## Contribution

**Type:** Builder -> Intelligent Contracts

**Title:** ModelUseGate - Consensus-Based AI Deployment Policy

## Description

ModelUseGate is a reusable GenLayer Intelligent Contract that evaluates proposed AI model deployments against immutable on-chain use policies. Builders store allowed uses, prohibited uses, and required disclosures, then assess a public Hugging Face model card locked to a full 40-character Git revision. Validators use comparative consensus to evaluate license terms, intended uses, limitations, policy conflicts, missing disclosures, and deployment risks. The contract stores ALLOW, REVIEW, BLOCK, or INSUFFICIENT_EVIDENCE with structured reasons. Deterministic safeguards override unsafe outputs: matched prohibitions always block; missing licenses, disclosures, or unresolved risks prevent ALLOW; weak, empty, oversized, or unlocked evidence becomes INSUFFICIENT_EVIDENCE. The primitive is useful for agents, DAOs, registries, and application teams that need auditable model-adoption controls rather than a centralized reviewer.

## Evidence

- GitHub repository: add after publishing
- Immutable contract source: add after publishing
- Tests and README: add after publishing
- Bradbury contract: add after deployment
- Deployment transaction: add after deployment

## Reviewer path

1. Confirm policies are immutable, reusable records rather than prompt-only inputs.
2. Confirm model cards are derived from full 40-character Hugging Face revisions.
3. Inspect the untrusted-evidence framing and comparative equivalence principle.
4. Confirm deterministic overrides prevent contradictory `ALLOW` results.
5. Confirm empty or oversized evidence fails safely without partial comparison.
6. Run `python -m pytest -v`.
7. Run `genvm-lint check contracts/modelusegate.py` with UTF-8 enabled on Windows.

## Current verification

- Tests: 36 passed (34 direct and 2 GenVM-runtime integration tests)
- GenVM lint: passed (3 checks)
- Contract validation: passed
- Public methods: 5 (two write, three view)
- Deployment: not yet performed
