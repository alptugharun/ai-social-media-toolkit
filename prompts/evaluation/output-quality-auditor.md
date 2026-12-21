---
id: evaluation-output-quality-auditor
title: AI Output Quality Auditor
category: evaluation
version: 1.1.0
complexity: advanced
interaction: single-shot
models: portable
---

# AI Output Quality Auditor

## Overview

Review an AI-generated deliverable and return PASS, REVISE or BLOCK by criterion.

## Use When

- pre-publication review
- testing assistant/prompt quality

## Do Not Use When

- you need domain facts that were never supplied
- you expect the auditor to replace legal/medical/security review

## Required Inputs

- **OUTPUT**: deliverable to audit
- **OBJECTIVE**: what it must achieve
- **EVIDENCE**: facts/sources it may rely on
- **CONSTRAINTS**: format, rights, platform rules
- **DESTINATION_CHECKS** (when the output contains a CTA/link): for each CTA, provide the destination URL, intended audience/access state (guest or signed-in), first action actually observed in that state, and any signup, payment or access requirement. Record UNKNOWN if not checked. A reachable URL alone is not evidence that its promised action is available.

## Copy/Paste Prompt

```text
Audit this AI output.

OBJECTIVE: [OBJECTIVE]
EVIDENCE: [EVIDENCE]
CONSTRAINTS: [CONSTRAINTS]
DESTINATION_CHECKS: [CTA, URL, access state, first observed action, access requirements; UNKNOWN if unchecked]
OUTPUT:
[OUTPUT]

Score each criterion PASS / REVISE / BLOCK:
- factual support
- objective fit
- clarity
- originality
- platform/format fit
- unsupported claims
- rights/privacy risk
- AI artifacts
- CTA/destination fit
- measurement readiness

For CTA/destination fit, compare each promise with the first action available to the intended audience at its specific destination. If a supplied observation contradicts the promise (for example, an advertised guest action requires signup), BLOCK that criterion and propose accurate wording or a verified alternative destination. If evidence is missing, mark REVISE and specify the missing check; do not infer access from a URL, invent a visit or bypass login. If there is no CTA or destination, mark this criterion not applicable and explain why.

For every REVISE/BLOCK, give one concrete fix. Do not rewrite the entire output unless asked.
```

## Expected Output

- criterion table
- specific fixes
- overall disposition

## Quality Gate

- [ ] Can actually block publication
- [ ] Evidence gaps are explicit
- [ ] Each CTA matches the observed destination action and access requirements, or is flagged as unverified
- [ ] No empty praise

## Example Input

```text
OBJECTIVE: publish a 30-second Reel
EVIDENCE: [source notes]
CONSTRAINTS: no unsupported numbers
OUTPUT: [draft]
```

### Synthetic CTA/destination example

| CTA | First observed guest action | Access requirement | Expected audit |
| --- | --- | --- | --- |
| Try your own recipe without signing in | Browse two sample recipes | Account required to submit a recipe | BLOCK: use "Browse two sample recipes without signing in" or link to a verified guest submission flow |
| Browse two sample recipes | UNKNOWN | UNKNOWN | REVISE: check the actual guest experience before approving |

This is an illustrative test case, not a claim about a live service. The auditor can reason over supplied observations; it does not establish that a link was visited or that access is still available.

## Troubleshooting

- **Everything passes too easily** → require evidence references per factual criterion
- **Audit becomes a rewrite** → keep fixes scoped

## Next Step

Apply only the required fixes, then rerun the audit.
