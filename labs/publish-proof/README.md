# Publish Proof / Yayın Kanıtı

**An experimental, offline editorial preflight by Alptuğ Harun.**

Turn a draft's evidence ledger into a reproducible PASS / REVIEW / BLOCK report before editorial approval. News, evergreen articles and creator posts have different freshness needs. Publication dates must not be silently rewritten.

## Run the demo (Python 3.10+)

All examples are fictional; example.org is not a verified news source. No package installation, API key, or network request is necessary.

```sh
python labs/publish-proof/scripts/check.py labs/publish-proof/examples/ready.json --as-of 2026-12-08T13:00:00Z
python labs/publish-proof/scripts/check.py labs/publish-proof/examples/blocked.json --as-of 2026-12-08T13:00:00Z
```

Exit codes: 0 = structural PASS; 1 = REVIEW; 2 = BLOCK. The blocked example contains a changed original publication date, an unlinked claim and unresolved image rights.

## Use with an agent

Inspect SKILL.md and copy this directory into the skills location documented by your Agent Skills-compatible host. The command-line checker also works independently. Host-specific integration tests for ChatGPT/Codex, Claude and Gemini have not been performed. This lab is not yet part of the released 19-skill bundle.

## Türkçe

Bir yazıyı yayımlamadan önce önemli iddiaları kaynaklarla eşleştir, ilk yayın tarihini koru, eski manşetleri ve belirsiz görsel haklarını işaretle. Araç sadece verdiğin JSON dosyasının yapısını denetler. Gerçek kaynağı okuyup iddiayı doğrulamaz; AdSense onayı, arama sıralaması veya trafik garantisi vermez. Editörün tüm taslağı ayrıca incelemesi gerekir.

## Limitations

This is not a fact checker, copyright opinion, crawler, CMS publisher, or SEO scoring engine. Timestamps and rights evidence are supplied by the caller. A structural PASS cannot prove a source was actually checked or every draft claim was represented.

MIT license; see LICENSE.
