# Kısa sap bağlama: perde, makam ve çalım paketi

**Miras-ı Saz için hazırlanmış açık bir katkı paketidir.** Yusuf Ziya Kaya · Aralık 2026 · Lisans: CC0 (koşulsuz kullanım)

Bu paket, Türk halk müziği nota ve makam çalışmaları için geliştirdiğim *Makamist* projesinin
bağlamaya ait birikimini bir araya getiriyor. İçinde şunlar var:

- **Ölçülmüş perde yerleri:** Kendi kısa sap bağlamamda kayıt ve akort cihazıyla ölçüldü.
- **25 THM makamı:** Diziler bağlamanın perdelerine oturtuldu.
- **Çalım kuralları:** Deneme yanılmayla bulundu.
- **Perde kayıtları:** La ve Do karar için gerçek kayıtlar.
- **Panel:** Bunların hepsini dinleyip görebileceğiniz bir sayfa.

Miras-ı Saz'ı görünce kendi çalışmamı burada bırakmaya ve elimdekini size sunmaya karar verdim.

**Panel:** <https://yzkaya7-rgb.github.io/baglama-perde-paketi/>

---

## 1. Kısaca: sistemin üç ilkesi

### 1.1 Yazım kararı La'dır
Perdenin adı ve portedeki yeri, sazın akordu ne olursa olsun La kararda akortlu bağlamanın adıyla yazılır.

Bağlama en çok La ile Do arasındaki kararlara akort edilir: La, Si♭, Si, Do. Ama tek başına çalan
bir bağlamacı, sazı Si'ye akortlu olsa da notayı La kararda çalıyormuş gibi okur ve perdelere öyle basar.
La karar ayrıca öteki çalgılarla uyumun da ortak noktasıdır.

Bu yüzden:
- Notada **karar La = La4** yazılır (sol anahtarı, 2. aralık).
- **Duyulan ses ise seçilen karara göre değişir.** Projede amacımız şuydu: öğrenci sistemi kendi
  sazıyla birlikte çalabilsin. Bunun için her karar akordunun perdeleri ayrıca kaydedilecekti.
  Öğrenci kendi kararını seçince ses **transpoze edilmeden**, o kararın kendi kaydıyla duyulacaktı.
  Şu an La ve Do karar setleri var (bkz. §4).
- Kelepçeyle Re gibi başka kararlarda da çalınır. Ancak esas karar La'dır.

### 1.2 Birim 53'lük komadır ve perdeler ölçülmüştür
Bir sekizli 53 komadır. 1 koma = 1200/53 ≈ 22,64 sent ve f = f_açık · 2^(koma/53).

Kısa sap bağlamada bir sekizlide **17 perde** vardır. Açık telden uzaklıkları (koma) şöyledir:

```
4 · 7 · 9 · 13 · 16 · 18 · 22 · 26 · 29 · 31 · 35 · 38 · 40 · 44 · 48 · 51 · 53
```

Perdeler arasındaki aralıklar 4-3-2 / 4 / 3-2-4 / 4-3-2 / 4 / 3-2-4 / 4-3-2 sırasıyla gelir (Yener'in dizilişi).
Bu tablo sazımda iki yoldan doğrulandı:
1. **Dizi kaydı:** Üç telde 38 perde kaydedildi. Tablodan ortalama sapma **0,52 koma**, en büyük sapma 1,9 koma.
2. **Akort cihazı:** Perdeler tek tek okundu. Örnekler: Si♭2 = B −45 sent, Mi♭2 = D♯ +45 sent, Si♭ = A♯ 0 sent.

### 1.3 Rakamlı işaretler perde adıdır
Halk müziği yazımında (TRT notaları) bemol ya da diyezin yanındaki rakam, sesin kaç koma pesleştiğini
ya da tizleştiğini gösterir:

| THM işareti | Anlamı | Bağlamada |
|---|---|---|
| ♭2 | 2 koma pes (≈ −45 sent) | kendi perdesi var (Si♭2, Mi♭2, La♭2) |
| ♯3 | 3 koma tiz (≈ +68 sent) | kendi perdesi var (Fa♯3; Do♯3 için bkz. Kural D) |
| ♭4, ♭5, düz ♭ | normal bemol | ≈ yarım ses perdesi |
| ♯4, ♯5, düz ♯ | normal diyez | ≈ yarım ses perdesi |

**AEU ile ilişkisi:** AEU yazımında yalnız 1, 4, 5 ve 8 komalık işaretler vardır. ♭2 ve ♯3'ün karşılığı yoktur.
Sanat müziği aynı perdeyi ♭1 (segâh) diye yazar, halk müziği ♭2 diye. Benzer biçimde THM'nin ♯3'ünü AEU eviç (+4) diye yazar.
**Bağlamada bu perdeler AEU'daki yerlerinde değil, ♭2 / ♯3 yerlerinde durur.** Aşağıdaki farkların kaynağı budur.

---

## 2. Miras-ı Saz demo sayfasıyla farklar

Değerler `mirasisaz.com/demo/baglama/demo.js` (OKTAV_PERDE) dosyasından 3 Aralık 2026'da okundu.

### 2.1 Perde yerleri (açık telden koma)

| Perde | Ad (açık tel La iken) | Bu paket | Ölçülen ortalama | Demo | Fark |
|---|---|---|---|---|---|
| 2 | Si♭2 | **7** | 6,52 | 8 | −1 |
| 5 | Do♯3 | **16** | 15,59 | 17 | −1 |
| 9 | Mi♭2 | **29** | 28,79 | 27 | +2 |
| 12 | Fa♯3 | **38** | 37,70 | 39 | −1 |
| 16 | La♭2 | **51** | 50,82 | 49 | +2 |

Öteki 12 perde aynıdır. Farklı olan beş perde de komalı perdelerdir. Demo bu perdeleri AEU değerleriyle
yerleştirmiş, ölçüm ise THM'nin ♭2 / ♯3 yerlerini gösteriyor. Ayrıntılı tablo `veri/perdeler.json` dosyasında.

### 2.2 Tel adları ve düzen

| Düzen | Alt tel | Orta tel | Üst tel |
|---|---|---|---|
| Demo — bozuk düzen | La | Re | Sol |
| Demo — bağlama düzeni | La | Re | Mi |
| **Bu paket — bağlama düzeni (kısa sap düzeni), karar La** | **Re** (ezgi) | **Sol** | **La** (bam, dem) |
| Bozuk düzen (kara düzen) | Re | Sol | Re |

Bu paketteki sistem **bağlama düzenidir** (kısa sap düzeni). Üst tel bamdır (La). Ezgi orta telin
boşundaki Sol'den başlar, alt tele (Re) geçer.

**Bozuk düzen (kara düzen)**, bağlama düzeninde üst teldeki La'nın Re'ye akort edilmesiyle oluşur: Re · Sol · Re.
Bu düzen için perde haritası ve kayıtlar henüz hazırlanmadı; sıradaki planlarım arasındaydı.

### 2.3 Sapta perde sayısı
Kısa sap bağlamada sapta **19**, uzun sapta **23** perde bulunur (demo sayfası sapı 23 perdeyle çiziyor).
Sazımda ölçülen ezgi aralığı alt telde 19. perdeye (Mi6) kadardır. Sekizlinin üstünde 18. perde
57 komada, 19. perde 62 komadadır (ölçüm).

---

## 3. Çalım kuralları

Bu kurallar bir notanın kısa sap bağlamada **hangi konumdan** çalınacağını belirler. Müzik değerine dokunmaz,
yalnız konum seçer. Bütün kurallar `veri/calim-kurallari.json` dosyasındadır.

**Temel akış:** Makam dizisi orta telin boşundan (Sol) başlar ve orta telde 9. perdeye kadar çıkar.
Oradan alt tele geçilir. Orta telin 10. perdesi alt telin boşuyla aynı notadır, bu yüzden orta telde 0–9 kullanılır.
Üst tel (bam) dem verir.

| Kural | Ne olur | Neden |
|---|---|---|
| **A · Pes notalar** | Portede Sol4'ün altına inen notalar alt telde aynı adlı perdeden, **bir sekizli tizden** çalınır: Re → boş, Mi♭ → 1, Mi♭2 → 2, Mi → 3, Fa → 4, Fa♯3 → 5, Fa♯ → 6. El alt telin 7. perdesindeki Sol'den boş Re'ye doğru iner. | **Pratik bir icra yaklaşımıdır.** Bu kural olmadan portede Sol'ün altına inen türküler kısa sapta çalınamaz. Ezginin çizgisi korunur, yalnız bu sesler bir sekizli tiz duyulur. |
| **B · Do** | Orta telin 7. perdesi yerine **üst telin 4. perdesi** kullanılır (bir sekizli pes). | Çalımda kulağa daha hoş gelir. Kısa sap icracıları bu konumu yeğler. |
| **C · Do♯** | Orta telin 8. perdesi yerine **üst telin 6. perdesi** kullanılır (bir sekizli pes). | B ile aynı. |
| **D · Do♯3** | Kuramdaki Do♯3 (16 koma) ezgi tellerinde yoktur. İcrada **Do♯ perdesi** basılır. Notadaki ad Do♯3 kalır. | Akort cihazı: orta 8 ve alt 15 = C♯ 0 sent. Bir üstteki perde doğal duyulmaz. |
| **Oturtma** | Düz ♭ ya da ♯ ile hesaplanan yer bir perdenin en çok 1 koma yanına düşüyorsa o perdeye oturur. Örnekler: Sol♯ 49 → 48, Saba'da Re♭ 17 → 18. İki perdeye eşit uzaksa oturtulmaz. | Halk müziği yazımında düz ♭/♯ her zaman 5 koma değildir. |

---

## 4. Dosyalar

```
index.html                 panel (tek dosya, kütüphanesiz; kaynak kodu da budur)
veri/
  perdeler.json            17 perde: kuramsal ve ölçülen yer, demo değeri, fark
  ses-haritasi.json        3 tel × perde: nota, yazılı yer, ölçülen Hz, kayıt dosyası
  makamlar.json            25 makam: dizi, iniş farkı, güçlü, yeden, donanım, seyir
  calim-kurallari.json     çalım kuralları A–D, rakamlı işaretler, oturtma
  README.md                alanların açıklaması
sesler/
  la-karar/                38 perde kaydı, karar La (WAV)
  do-karar/                38 perde kaydı, karar Do (WAV)
araclar/paket-kur.py       veri dosyalarını Makamist kaynaklarından üreten betik
```

**Kayıtlar hakkında:** Kayıtlar ev stüdyomda kondanser mikrofonla, deneme amacıyla alındı.
İsterseniz daha temiz perde kayıtları ve başka karar setleri (Si♭, Si) alıp gönderebilirim.

**Panel:** Bir makam seçince perdeleri sapta renklenir. *Seyri çal* düğmesi diziyi çıkıp inerek,
çalım kurallarıyla ve gerçek kayıtlarla çalar. Kayıt setini La ya da Do seçebilirsiniz.
*Miras-ı Saz demo perdelerini göster* seçeneği demonun perde bağlarını kırmızı kesik çizgiyle sapın üstüne çizer.

---

## 5. Sınırlar ve açık sorular

- **Ölçümler tek saza aittir.** İcracı perdeyi 1–2 koma kaydırabilir. Örneğin Uşşak'ta Si inici ezgide biraz pes basılır.
- **Makam dizileri kaynaklıdır, ama hepsi icrayla sınanmadı.** Her kaydın `guven` alanı bunu söyler.
  `bati` alanındaki eşlik akorları **tahmindir**. Misket taslaktır.
- Açık sorular:
  - Hüseyni 6. derece: tabloda +3 koma, ölçümde +2,3.
  - Uşşak 2. derece yöne bağlı olabilir.
  - Hüzzam 5. derece Fa♯ mi Fa♯3 mü.
- Dayanaklar:
  - Yakup Fikret Kutluğ, *Türk Musikisinde Makamlar* (2000)
  - TRT nota taramaları
  - Yusuf Ziya Kaya'nın sazında yapılan ölçümler (Kasım 2026)

---

## 6. Lisans

Bu paketteki her şey **CC0 1.0** ile kamuya bırakılmıştır: veri, kayıtlar, kod ve metin.
İzin istemeden, kaynak göstermeden, değiştirerek ya da olduğu gibi kullanabilirsiniz.
Bkz. `LICENSE`.

Sorular ve düzeltmeler için deponun *Issues* bölümünü kullanabilir ya da bana yazabilirsiniz. — Yusuf Ziya Kaya
