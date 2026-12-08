# Installation

> **New here?** Before copying anything into an agent host, run `python tools/first_run_check.py` from the repository root. It proves the repository-local path without changing your real skill folders or requiring an API key. Then use `--dry-run` below before the first install.

The **AI Social Media Toolkit** uses portable `SKILL.md` packages so the same creator workflows can be reused across multiple AI-agent environments.

## Fastest route

For environments supported by the open Skills CLI:

```bash
npx skills add alptugharun/ai-social-media-toolkit
```

Browse before installing:

```bash
npx skills add alptugharun/ai-social-media-toolkit --list
```

Install an individual skill:

```bash
npx skills add alptugharun/ai-social-media-toolkit --skill viral-content-radar
```

## Downloaded release bundles

If you have **only** an extracted `agent-skills-*.zip` (not a Git checkout), open `skills/README.md`, then `docs/HOW-TO-USE-EVERYTHING.md` and `docs/START-FROM-ZERO.md` or `docs/START-FROM-ZERO_TR.md`. Choose one skill, read its `SKILL.md` and try the guide's safe synthetic request in your agent host. Confirm that the host loaded the intended skill and inspect the result before using private material. No API key is needed to read these local guides. The `python tools/first_run_check.py` and `python tools/install_skills.py` commands elsewhere in this guide need the **full source checkout**; they are not shipped inside the skills ZIP. Archive extraction proves neither installation nor host runtime compatibility.


Release ZIPs built from the current packaging code are designed to remain understandable after extraction, without requiring the Git checkout just to discover the next step.

The all-skills bundle includes:

- `skills/README.md`;
- English and Turkish zero-to-first-result Agent Skills guides;
- the full usage guide and installation guide;
- the runtime verification matrix and report template for reading offline; the actual host verification commands require the full source checkout;
- the creator-context synthetic example and shared references;
- the direct root-relative Markdown references used by the current skill instructions, including the evidence policy and research/commercial playbooks (dated guidance, not current live data); source-checkout Python tools are not included;
- the three direct `plugin-mcp-architect` first-read resources at their original paths (`learning/`, `integrations/`, `prompts/`); additional links in those resources may require the full source checkout;
- the applicable `skills/LICENSE`, repository `LICENSE.md`, and `THIRD-PARTY-NOTICES.md`.

The narrow `creator-context-builder` archive carries the skills MIT license as `LICENSE`, the repository license and notices for shared material, and the local context template and synthetic example at their original `references/` and `examples/` paths. After extraction, open `creator-context-builder/README.md` or `creator-context-builder/README_TR.md` from the archive root. The guides work without cloning the repository; agent-host activation still needs separate verification. The Creator Frame Studio archive carries the tools MIT license beside the app as `creator-frame-studio/LICENSE`.

A package containing a license file does **not** prove runtime compatibility, vulnerability status, or successful installation. It makes the applicable distribution terms and first-use route available inside the downloaded artifact.

> Historical `v0.3.0-alpha.1` ZIPs were built before this packaging contract. Do not assume those already-published bytes contain the newer self-contained guide/license layout.

Maintainers can verify the current-source packaging contract with:

```bash
python -m unittest tests.test_release_assets tests.test_plugin_package -v
```

## Runtime paths

The repository also ships a dependency-free installer for direct placement into native skill directories.

```bash
python tools/install_skills.py --target agents --scope user
```

Installer placement targets (not a host-support guarantee):

| Target | User scope | Project scope |
| --- | --- | --- |
| Portable Agent Skills | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| GitHub Copilot | `~/.copilot/skills/` | `.github/skills/` |
| Legacy `codex` target | `~/.codex/skills/` | `.codex/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| Grok | `~/.grok/skills/` | `.grok/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

Use `--skill <name>` to install only selected skills.

Use `--dry-run` to inspect planned changes.

Use `--force` only when you intentionally want to replace an existing installed skill.

## GitHub Copilot

GitHub Copilot supports project skills in `.github/skills/`, `.claude/skills/` or `.agents/skills/`, and personal skills in `~/.copilot/skills/` or `~/.agents/skills/`.

With GitHub CLI 2.90.0 or later, preview a skill before installing it:

```bash
gh skill preview alptugharun/ai-social-media-toolkit signal-to-content
gh skill install alptugharun/ai-social-media-toolkit signal-to-content
```

Or use the repository installer:

```bash
python tools/install_skills.py --target copilot --scope user
```

`gh skill` is currently a GitHub public-preview feature, so verify its current CLI behavior before scripting it into production automation.

## Gemini CLI native install

The repository includes a root `gemini-extension.json`, so Gemini CLI can install the toolkit as a first-class extension and automatically discover the bundled `skills/` directory:

```bash
gemini extensions install https://github.com/alptugharun/ai-social-media-toolkit
```

Gemini CLI copies extensions into its extension directory. Pull future toolkit updates with:

```bash
gemini extensions update ai-social-media-toolkit
```

If you prefer skill-only installation rather than the extension package, Gemini CLI also supports installing skills directly from Git repositories:

```bash
gemini skills install https://github.com/alptugharun/ai-social-media-toolkit.git --consent
```

Gemini CLI also recognizes the portable `.agents/skills/` alias.

## OpenAI Codex

Current [OpenAI skills documentation](https://developers.openai.com/codex/skills), checked 2026-10-01, documents repository and user `.agents/skills/` discovery. Use the portable target for the verification path:

```bash
python tools/install_skills.py --target agents --scope project --skill signal-to-content --dry-run
python tools/install_skills.py --target agents --scope project --skill signal-to-content
```

Run from the intended project root, or explicitly pass `--project-root`. The existing `--target codex` implementation still writes to legacy `.codex/skills/`; it has not been silently changed. File placement there is not evidence of discovery in your Codex version.

Follow [one complete Codex verification test](RUNTIME-VERIFICATION.md#codex-one-reproducible-test) and record the exact runtime/version, discovery, invocation and output. Use [the report template](RUNTIME-VERIFICATION-TEMPLATE.md). Downloading or copying a skill does not create a verified runtime result.

## Claude Code

Claude Code uses skill directories containing `SKILL.md` and supports plugin packages with a `.claude-plugin/plugin.json` manifest.

For direct skill installation:

```bash
python tools/install_skills.py --target claude --scope user
```

The repository also includes a Claude Code plugin manifest so the repository can be loaded or packaged as a plugin-compatible skill collection.

## Grok

The repository has a `grok` placement target. Actual discovery depends on the specific host and version and remains unverified here; do not assume the consumer Grok chat or an API request loads local skill folders.

To inspect the planned placement first:

```bash
python tools/install_skills.py --target grok --scope user --dry-run
```

## Security

Agent Skills are instructions with potential access to tools, files, shell commands, APIs, and credentials.

Before installing third-party skills, inspect them.

This repository includes:

[Agent Skill Safety Auditor](../skills/agent-skill-safety-auditor/SKILL.md)

Never treat popularity alone as a security guarantee.

## Runtime verification status

Installer paths and manifests are repository-tested, but real host behavior can differ by runtime/version. See [Runtime Verification Matrix](RUNTIME-VERIFICATION.md) before treating a documented path as independently verified compatibility.

External runtime reports are welcome through [issue #38](https://github.com/alptugharun/ai-social-media-toolkit/issues/38). Real host access is a prerequisite; it is not a no-account beginner task.

## Verification

After installation, use the runtime's own skill listing / inspection command when available.

For this repository itself, GitHub Actions validates the skill package structure and runs installer tests on relevant changes.
