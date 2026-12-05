# Creator Context Builder: ilk sonuç

[English](README.md) | [Skill talimatları](SKILL.md)

Bu skill, tekrarlanan içerik işleri için gizliliği gözeten ortak bir çalışma özeti hazırlamaya yarar. Üslup, hedef kitle ve onay kurallarını bir arada tutar. Canlı analiz verisi toplayan veya yayın yapan bir servis değildir; tek seferlik işler için zorunlu değildir.

## Git deposunu indirmeden başlayın

Context-builder ZIP dosyasını çıkarın ve klasör yapısını koruyun. Tam kaynak depoda bu ortak dosyalar depo köküne, dar kapsamlı ZIP'te ise çıkarma klasörünün köküne göre bulunur:

- `references/CREATOR-CONTEXT-TEMPLATE.md`: boş şablon.
- `examples/CREATOR-CONTEXT-EXAMPLE.md`: hayalî doldurulmuş örnek; metrikleri gerçek kanıt değildir.

Önce şablonu ve örneği açın. Dosyaları okumak veya şablonu elle doldurmak için hesap, API anahtarı ya da ücretli API gerekmez. Ajan kullanacaksanız skill biçimini destekleyen ortamın yükleme talimatlarını izleyin; ortamın ayrı maliyetleri olabilir. Ajanın ortak dosyaları okuyabildiğini kontrol edin veya açık içeriklerini doğrudan verin. Yayınlama izni vermeyin.

## Güvenli sentetik ilk istek

> Hayalî tasarım eğitmeni Studio Oak için bir bağlam hazırla. Tercih: yeni başlayanlara kısa İngilizce eğitimler; yayın öncesi sahip onayı. Hipotez: kısa eğitimler faydalı olabilir. Analiz verisi ve yazı örneği yok. Şablonu kullan, eksik kanıtları belirt ve yalnızca Markdown döndür; dosya kaydetme veya yayınlama yapma.

Beklenen: NEW durumunda bir bağlam; verilen tercihler ve hipotez, kullanıcının verdiği olgulardan ayrı; eksik kanıtlar açıkça işaretlenmiş; en fazla üç sonraki skill önerisi. Metrik uydurulmadığını, dosya ve hesapların değiştirilmediğini kontrol edin. Kullanıcının verdiği bilgi bağımsız dış doğrulama değildir.

## Sınırlar, sık hatalar ve yardım

Ajan şablonu okuyamıyorsa çıkarılan dosyaların yollarını koruyun veya açık metni doğrudan verin; başarılı yükleme iddiasında bulunmayın. Metrik uydurursa ya da hipotezi olgu gibi sunarsa sonucu FAIL olarak işaretleyin ve kullanmadan önce düzeltin. Parola, anahtar, çerez, özel müşteri bilgisi ve gereksiz hassas veri bu özette tutulmamalıdır. Gerçek bağlamı yalnızca kullanıcının onayladığı konuma kaydedin; mevcut dosyayı değiştirmeden önce kontrol edin. Bu iş akışı olgusal doğrulama veya çalışma ortamı uyumluluğu kanıtı değildir.

Dar ZIP'te skill için geçerli MIT lisansı `LICENSE`, ortak materyal için depo `LICENSE.md` ve `THIRD-PARTY-NOTICES.md` dosyaları bulunur. Yeniden dağıtmadan önce geçerli koşulları okuyun. Gizli bilgi içermeyen hata adımlarını (ortam/sürüm, beklenen ve gözlenen sonuç) [sorun kayıtlarında](https://github.com/alptugharun/ai-social-media-toolkit/issues) paylaşın; hassas bulgular için depo güvenlik politikasını kullanın.
