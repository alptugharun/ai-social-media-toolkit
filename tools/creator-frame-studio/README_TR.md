# Creator Frame Studio

**İçerik üreticileri için tarayıcıda çalışan kadraj, iç alan kontrolü ve çoklu format dışa aktarma çalışma alanı.**

[⚡ Canlı demoyu aç](https://alptugharun.github.io/ai-social-media-toolkit/) · [English README](README.md) · [Yol haritası](ROADMAP.md) · [Test notları](TESTING.md) · [İçerik paketi](CONTENT-PACK.md)

> **Durum:** v0.3.0 beta. Araç kullanılabilir durumdadır; fakat resmî Instagram doğrulayıcısı veya “AI tasarım hakemi” olarak sunulmaz.

## Hangi sorunu çözüyor?

Bir tasarım editörde güzel görünüp başka bir yüzeye uyarlandığında başlık, yüz veya CTA etkisini kaybedebilir. Creator Frame Studio tek bir yerel çalışma alanında şunları yapar:

- kaynak görseli yeniden üretmeden yerleştirme ve kadrajlama,
- farklı sosyal medya tuvalleri arasında önizleme,
- düzenlenebilir metin katmanları,
- ihtiyatlı iç alan kılavuzları,
- yaygın kırpma görünümlerinin simülasyonu,
- tek dosya veya çoklu format ZIP çıktısı,
- projeyi dosya olarak kaydetme ve yeniden açma.

## Hazır tuvalller

| Platform | Biçim | Tuval |
| --- | --- | ---: |
| Instagram | Portre / carousel | 1080 × 1350 · 4:5 |
| Instagram | Uzun portre | 1080 × 1440 · 3:4 |
| Instagram | Kare | 1080 × 1080 · 1:1 |
| Instagram | Yatay | 1080 × 566 · ≈1.91:1 |
| Instagram | Hikâye | 1080 × 1920 · 9:16 |
| Instagram | Reels kapak tuvali | 1080 × 1920 · 9:16 |
| Instagram | Profil / Öne Çıkan çalışma tuvali | 1080 × 1080 + daire önizlemesi |
| Pinterest | Standart Pin | 1000 × 1500 · 2:3 |
| YouTube | Video thumbnail | 3840 × 2160 · 16:9 |
| YouTube | Shorts thumbnail tuvali | 2160 × 3840 · 9:16 |
| YouTube | Hafif thumbnail tuvali | 1280 × 720 · 16:9 |
| Her yer | Özel ölçü | Araç sınırları içinde 64–4096 px / kenar |

Bunlar **çalışma tuvalleri**dir. Her paylaşım yolunun her oranı kabul ettiği iddia edilmez; platform arayüzleri ve kırpmaları değişebilir.

## İndirilen ZIP ile ilk sonuç (Git gerekmez)

1. Arşivin tamamını yerel bir klasöre çıkar. `creator-frame-studio/index.html` dosyasını modern bir tarayıcıda aç. `styles.css` ve `app.js` aynı klasörde kalmalı. Bu çevrimdışı örnek için kurulum, hesap, API anahtarı veya ücretli hizmet gerekmez.
2. Gerekiyorsa **TR** seç, ardından **Örnek projeyi aç** düğmesine bas. Kaydedilmemiş çalışman varsa projeyi değiştirmeden önce kaydet. Oluşturulan örnek üç sayfa içerir; kişisel görsel gerekmez.
3. İlk sayfayı ve varsayılan Instagram 4:5 tuvalini koru. **Dosya biçimi** alanında PNG seç ve **Bu görseli dışa aktar** düğmesine bas.
4. İndirilen PNG'yi görsel görüntüleyicide aç. Gerçek boyutunun 1080 × 1350 piksel olduğunu, görsel ve metnin editör kontrolleri veya kılavuz çizgileri olmadan çıktığını kontrol et. Dosya adında `1080x1350` bulunur; dosya adı tek başına görsel boyutunu kanıtlamaz.

Editör biçimsiz görünüyorsa veya tepki vermiyorsa üç uygulama dosyasının birlikte çıkarıldığını kontrol et. PNG gelmezse tarayıcının indirme izinlerini/geçmişini kontrol edip yeniden dene; tarayıcı güvenliğini kapatma. Tekrarlanabilir sorunları [geri bildirim kaydına](https://github.com/alptugharun/ai-social-media-toolkit/issues/169), tarayıcı/sürüm ve hatanın oluştuğu adımla, kişisel görsel paylaşmadan bildir.

Bu, elle uygulanan ilk kullanım kontrolüdür; her tarayıcı veya platformla uyumluluğu kanıtlamaz. ZIP geliştirme testlerini içermez; bunlar tam kaynak kodundadır. Uygulama sosyal medyada paylaşım yapmaz.

## Yerelde çalıştır

```bash
git clone https://github.com/alptugharun/ai-social-media-toolkit.git
cd ai-social-media-toolkit/tools/creator-frame-studio
```

Sonra `index.html` dosyasını modern bir tarayıcıda aç. API anahtarı veya hesap girişi gerekmez.

## Gizlilik yaklaşımı

- model/API çağrısı yok,
- sosyal hesap girişi yok,
- analytics isteği yok,
- dosya yükleme sunucusu yok,
- kaynak görseli yeniden üretme yok.

Sayfanın Content Security Policy ayarı ağ bağlantılarını engeller. Proje ve çıktı dosyaları tarayıcı içinde oluşturulur.

## Mevcut sınırlar

- Kılavuzlar editöryal/ihtiyatlı öneridir; **evrensel resmî güvenli alan değildir**.
- Yüklenmiş görselin içine gömülü yazılar otomatik algılanmaz veya taşınmaz.
- OCR, yüz algılama, estetik puanı, viral puanı veya otomatik paylaşım yoktur.
- Story/Reels arayüz katmanları temsili simülasyondur; son kontrol gerçek yayın ekranında yapılmalıdır.
- Çoklu format paketi kompozisyonu yeniden kadrajlar; her çıktı gözle kontrol edilmelidir.

**Alptuğ Harun** tarafından geliştiriliyor.

## v0.3 creator iş akışı geliştirmesi

v0.3 sürümünde Hook / Alt başlık / CTA hızlı metin stilleri, Dengeli / Hook odaklı / CTA odaklı editöryal kılavuz profilleri ve deterministik yayın öncesi durum kartı eklendi. Bunlar estetik kalite, yüz, görsele gömülü metin veya algoritmik performans puanı üretmez.
