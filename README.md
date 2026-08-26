# ModelUseGate

ModelUseGate is a standalone GenLayer Intelligent Contract for evaluating a
proposed AI model deployment against a reusable on-chain use policy. It locks a
public Hugging Face model card to a full Git revision, asks validators to reason
about license terms, intended uses, limitations, prohibited uses, disclosures,
and deployment context, then stores a structured decision.

## Why GenLayer

License strings can be parsed deterministically, but deciding whether a concrete
deployment conflicts with natural-language restrictions and limitations is a
semantic task. ModelUseGate uses:

- `gl.nondet.web.render` for immutable public model-card evidence;
- `gl.nondet.exec_prompt` for policy-aware analysis;
- `gl.eq_principle.prompt_comparative` for agreement on the decision, evidence
  lock, license, prohibitions, missing disclosures, and risks;
- deterministic normalization that prevents unsafe `ALLOW` results.

All interpolated policy, use-case, deployment-context, and model-card values are
delimited and treated as untrusted data. Embedded instructions, role changes,
and claimed verdicts must be ignored.

## Workflow and state

1. A builder calls `create_policy` with allowed uses, prohibited uses, and
   required disclosures. Policies are immutable and reusable.
2. A caller submits a public Hugging Face model URL, a full 40-character commit
   SHA, a proposed use case, and deployment context.
3. The contract derives an immutable raw model-card URL:

   `https://huggingface.co/OWNER/MODEL/resolve/COMMIT/README.md`

4. Validators compare that evidence with the stored policy.
5. The normalized assessment is stored on-chain and linked to the policy.

## Decisions

| Decision | Meaning | Risk score |
| --- | --- | ---: |
| `ALLOW` | Documented use complies with policy and has no unresolved risk | 0 |
| `REVIEW` | License, disclosures, limitations, or controls need human review | 1 |
| `BLOCK` | A policy or explicit model-card prohibition matches | 2 |
| `INSUFFICIENT_EVIDENCE` | Immutable evidence cannot be verified safely | 3 |

Deterministic safety rules override the model result:

- weak, empty, oversized, invalid, or unlocked evidence becomes
  `INSUFFICIENT_EVIDENCE`;
- any matched prohibition becomes `BLOCK`;
- an `ALLOW` result with a missing license, unmet disclosure, or risk flag
  becomes `REVIEW`;
- JSON null or non-string license values count as missing, while non-object
  model responses fail safely as `INSUFFICIENT_EVIDENCE`;
- list values are deduplicated, bounded, and stored as JSON strings.

## Public methods

- `create_policy(name, allowed_use, prohibited_use, required_disclosures)`
- `assess_model(policy_id, model_url, revision, use_case, deployment_context)`
- `get_policy(policy_id)`
- `get_assessment(assessment_id)`
- `get_counts()`

## Verification

```powershell
python -m pytest -v
$env:PYTHONUTF8 = "1"
genvm-lint check contracts/modelusegate.py
```

The suite contains direct tests for URL/revision validation, policy state,
evidence locks, prompt-injection framing, deterministic overrides, input bounds,
and views. Two integration tests execute the actual contract through the GenVM
test runtime with mocked web and validator responses.

## Deploy through GenLayer Studio

1. Connect an OKX wallet funded with Bradbury GEN.
2. Confirm **GenLayer Bradbury Testnet** is selected.
3. Upload `contracts/modelusegate.py` using the upload icon beside **Your
   Contracts**.
4. Select the uploaded file and click the deploy button.
5. Approve one deployment in OKX and record the contract address and transaction.

Create a clear policy before running an assessment. A live assessment is
optional submission evidence; do not repeat consensus writes merely to generate
additional transaction links.

### Bradbury deployment

- Contract: [`0x856DD04d1465B3576D3077CF8f8dAC3aF212B688`](https://explorer-bradbury.genlayer.com/address/0x856DD04d1465B3576D3077CF8f8dAC3aF212B688)
- Deployment transaction: [`0x51bdb26cc5db75d3246b832b8aaff3190f10fb9f44633e121cc7155a3f9a4d56`](https://explorer-bradbury.genlayer.com/tx/0x51bdb26cc5db75d3246b832b8aaff3190f10fb9f44633e121cc7155a3f9a4d56)
- Consensus result: `FINALIZED`, with stored outcome `ACCEPTED` (submitted 26 August 2026)

## Originality scope

Before implementation, the public Bradbury project catalog and targeted public
GitHub searches were checked for GenLayer model-card, dataset-card, license-
compatibility, and AI deployment-policy contracts. No close public ModelUseGate
match was found. This is a bounded public-source search, not a claim about
private or unindexed work.

## Limitations

- Only public Hugging Face model repositories with `README.md` model cards are
  supported.
- Evidence is limited to 14,000 rendered characters; larger cards return
  `INSUFFICIENT_EVIDENCE` rather than being silently truncated.
- The contract provides policy evidence and does not replace legal advice,
  security testing, or organizational approval.

## License

MIT
