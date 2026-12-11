# Publish Proof / Yayın Kanıtı

**An experimental, offline editorial preflight by Alptuğ Harun.**

Turn a draft's evidence ledger into a reproducible PASS / REVIEW / BLOCK report before editorial approval. News, evergreen articles and creator posts have different freshness needs. Publication dates must not be silently rewritten.

## Run the demo (Python 3.10+)

All examples are fictional; example.org is not a verified news source. No package installation, API key, or network request is necessary.

```sh
python labs/publish-proof/scripts/check.py labs/publish-proof/examples/ready.json --as-of 2026-12-08T13:00:00Z
python labs/publish-proof/scripts/check.py labs/publish-proof/examples/review.json --as-of 2026-12-08T13:00:00Z
python labs/publish-proof/scripts/check.py labs/publish-proof/examples/blocked.json --as-of 2026-12-08T13:00:00Z
```

Exit codes: 0 = structural PASS; 1 = REVIEW; 2 = BLOCK. The blocked example contains a changed original publication date, an unlinked claim and unresolved image rights.

The review example reports `source_check_before_publication` at `sources[0].checked_at` (exit 1). When an optional source publication date is supplied, a check time earlier than that date needs editor review: it might be an incorrect timestamp, or legitimate advance/embargoed access. Verify the actual dates and evidence; do not invent or reset them to obtain PASS. Omitted source publication dates remain allowed, and timestamps representing the same instant in different offsets are equal. Other BLOCK findings still take precedence.

## Use with an agent

Inspect SKILL.md and copy this directory into the skills location documented by your Agent Skills-compatible host. The command-line checker also works independently. Host-specific integration tests for ChatGPT/Codex, Claude and Gemini have not been performed. This lab is not yet part of the released 19-skill bundle.

## Türkçe

Bir yazıyı yayımlamadan önce önemli iddiaları kaynaklarla eşleştir, ilk yayın tarihini koru, eski manşetleri ve belirsiz görsel haklarını işaretle. Araç sadece verdiğin JSON dosyasının yapısını denetler. Gerçek kaynağı okuyup iddiayı doğrulamaz; AdSense onayı, arama sıralaması veya trafik garantisi vermez. Editörün tüm taslağı ayrıca incelemesi gerekir.

Yukarıdaki üç sentetik örneği sırasıyla çalıştır: beklenen çıkış kodları 0 (PASS), 1 (REVIEW), 2 (BLOCK). `review.json` örneğinde kaynak kontrol zamanı 11.00 UTC, kaynak yayın zamanı 12.30 UTC; araç `source_check_before_publication` bulgusunu verir. Önceden erişim veya ambargo mümkün olduğundan bu durum otomatik engel değil, editör incelemesidir. Gerçek tarihleri ve kanıtı kontrol et; PASS almak için tarihleri değiştirme. Kaynak yayın tarihi bilinmiyorsa bu isteğe bağlı alanı boş bırak (alanı ekleme). Farklı saat dilimlerinde aynı an eşit kabul edilir. Diğer BLOCK bulguları önceliklidir.

## Limitations

This is not a fact checker, copyright opinion, crawler, CMS publisher, or SEO scoring engine. Timestamps and rights evidence are supplied by the caller. A structural PASS cannot prove a source was actually checked or every draft claim was represented.

MIT license; see LICENSE.
