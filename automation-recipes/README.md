# Automation Recipes

These are **workflow blueprints**, not evidence that a specific account is connected or publishing.

## Research → Brief

```text
source signal
→ date/source capture
→ evidence extraction
→ opportunity score
→ brief
→ human review
```

## Source → Multi-Platform Pack

```text
approved source
→ core message
→ platform routing
→ native drafts
→ QA
→ approval
```

Do not auto-cross-post identical copy.

## Weekly Performance Review

```text
analytics export
→ own baseline
→ outlier detection
→ qualitative review
→ next experiments
```

## Release Watch

```text
official release source
→ change detection
→ relevance filter
→ concise summary
→ content opportunity
→ notify only if material
```

## Approval-Gated Publisher

```text
final asset
→ metadata validation
→ destination/rights check
→ explicit approval
→ schedule/publish
→ read-back
→ evidence log
```

Never treat "queued" as "published verified".

### Recover an unknown write without creating a second post

For creators and automation builders designing an approval-gated publisher, a timeout is not proof that a destination rejected a write. Before the first attempt, retain the stable request ID bound to the approved payload and exact destination. A provider receipt may also identify the attempt if the provider supports it and its destination and request association are established. Do not infer that two posts with similar text are the same request.

If the response is lost, enter an unknown-write state, pause automatic writes and reconcile through a supported destination lookup. Keep the original approval and ID; do not generate a replacement ID or blindly retry.

| Evidence from destination | Outcome |
| --- | --- |
| No approval | `approval_required`: no write |
| Exactly one matching published record and independently verified destination permalink | `published_verified` |
| Exactly one matching queued or scheduled record | `scheduled_unverified`: wait for publication evidence |
| Unavailable lookup, no match, wrong ID/destination, multiple records or unverified permalink | `needs_review`: stop automatic retry |

A missing match can reflect delayed visibility; it does not establish non-delivery. A later manual decision requires fresh destination evidence and the applicable approval. If the provider cannot correlate an attempt reliably, keep it in review. Do not invent provider idempotency or lookup capabilities.

**Try it offline:** From the repository root, with Python 3.10+ installed, run:

```sh
python tests/test_publisher_reconciliation.py -v
```

The synthetic request uses `synthetic-request-001` and `synthetic-destination`. The mock stores one record before dropping its response. Expect 11 passing tests: approved safe paths make one write and store one record, no approval makes zero writes, and an intentionally unsafe negative control makes two writes and two records even though lookup returns only one permalink. The counts are essential: a single returned link alone cannot exclude duplicates.

This is a small, dependency-free teaching fixture, not a publisher, production idempotency service or proof of any live platform behavior. There are no network calls, real accounts, secrets or charges. In real implementations use only authorized lookups, protect request identifiers and payloads, and keep non-sensitive state/evidence in logs rather than credentials or private content. For errors, report the failing test and sanitized output via [Support](../SUPPORT.md).

### Türkçe: Zaman aşımından sonra çift paylaşımı önleme

İçerik üreticileri ve otomasyon geliştiricileri için: Yanıt alınamadığında işlemin başarısız olduğunu varsayma. Onaylanan içerik ve hedefe bağlı sabit istek kimliğini ilk yazmadan önce sakla. Sağlayıcı destekliyorsa ve ilişki doğrulanabiliyorsa aynı hedefe bağlı işlem makbuzunu kullan. Belirsiz yazma durumunda otomatik tekrarları durdur ve orijinal isteği hedefte sorgula.

- Onay yoksa `approval_required`: sıfır yazma.
- Tek, kimliği ve hedefi eşleşen yayımlanmış kayıt ile doğrulanmış kalıcı bağlantı varsa `published_verified`.
- Tek eşleşen kayıt sırada veya zamanlanmışsa `scheduled_unverified`: yayın kanıtını bekle.
- Sorgu yoksa, eşleşme bulunamazsa, kimlik/hedef farklıysa, birden fazla kayıt varsa veya bağlantı doğrulanamıyorsa `needs_review`: otomatik tekrar yok.

Kayıt bulunamaması, paylaşım yapılmadığının kanıtı değildir. Sonraki manuel karar için güncel hedef kanıtı ve geçerli onay gerekir. Sağlayıcının desteklemediği sorgu veya tekilleştirme yeteneğini varsayma.

Depo kökünde Python 3.10+ ile `python tests/test_publisher_reconciliation.py -v` komutunu çalıştır. Sentetik girdi: `synthetic-request-001` ve `synthetic-destination`. Beklenen: 11 başarılı test; güvenli onaylı akışlarda bir yazma/bir kayıt, onaysız akışta sıfır yazma/sıfır kayıt, kasıtlı güvensiz tekrar örneğinde iki yazma/iki kayıt. Tek bağlantı dönmesi çift paylaşımı dışlamaz.

Ek paket, ücret, hesap, ağ erişimi veya anahtar gerekmez. Bu örnek canlı yayın aracı veya gerçek platform garantisi değildir. Gerçek sistemde yalnız yetkili sorgular kullan, gizli bilgileri ve özel içeriği kanıt kayıtlarına ekleme. Hata durumunda test adını ve hassas bilgilerden arındırılmış çıktıyı [destek yolundan](../SUPPORT.md) bildir.

## Failure Guardian

```text
failed run
→ collect logs
→ classify
→ transient? bounded retry
→ persistent? incident
→ root-cause fix
→ tests
→ review
```

Never weaken tests to make recovery look successful.
