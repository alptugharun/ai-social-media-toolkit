# Creator Context Builder: first result

[Türkçe](README_TR.md) | [Skill instructions](SKILL.md)

Use this skill to prepare a reusable, privacy-aware brief for repeated creator work. It is useful for shared voice, audience and approval rules, not a live analytics collector, publishing service or necessary setup for a one-off task.

## Start without a Git checkout

Extract the context-builder ZIP and keep its directories together. In a full source checkout, the same shared files are relative to the repository root. In the extracted narrow ZIP they are relative to the extraction root:

- `references/CREATOR-CONTEXT-TEMPLATE.md`: blank structure.
- `examples/CREATOR-CONTEXT-EXAMPLE.md`: fictional worked example; its metrics are not real evidence.

Open the template and example first. No account, API key or paid API is needed to read them or fill the template manually. If using an agent, use a host that supports the skill format and follow its import instructions; host access may have separate costs. Confirm the host can read the shared files, or supply their public contents explicitly. Do not grant publishing permissions.

## Safe synthetic first request

> Build a context for fictional Studio Oak, a design educator. Preference: concise English tutorials for beginners; owner approval before publishing. Hypothesis: short tutorials may help. No analytics or writing samples are available. Use the template, mark missing evidence, and return Markdown only; do not save or publish anything.

Expected: a NEW context with the supplied preferences and hypothesis separated from user-supplied facts, missing evidence clearly marked, and at most three next-skill suggestions. Verify that no metrics were invented and no files or accounts changed. A user-supplied fact is not independent external verification.

## Limitations, common errors and help

If the agent cannot access the template, keep the extracted paths intact or supply the public text directly; do not claim successful host activation. If it invents metrics or treats a hypothesis as fact, mark the result FAIL and correct it before reuse. No passwords, keys, cookies, private client information or unnecessary sensitive data belong in this brief. Only save a real context to a user-approved location; check existing files before replacing anything. This workflow is not fact checking or proof of runtime compatibility.

The narrow ZIP includes the applicable skill MIT license as `LICENSE` and the repository `LICENSE.md` and `THIRD-PARTY-NOTICES.md` for shared material. Read the applicable terms before redistribution. Report public-safe reproductions (host/version, expected and observed results) in the [issue tracker](https://github.com/alptugharun/ai-social-media-toolkit/issues); use the repository security policy for sensitive findings.
