# veri/ — alanların açıklaması

Bütün dosyalar UTF-8 JSON'dur. Birim **53'lük koma** (1 koma = 22,6415 sent). Kaynak sözlükler
`araclar/paket-kur.py` ile üretildi; elle düzeltmek yerine betiği yeniden çalıştırın.

## perdeler.json
Bir sekizlideki 17 perde. Her kayıt:

| Alan | Anlamı |
|---|---|
| `perde` | perde bağının numarası (1–17) |
| `komaAciktan` | açık telden uzaklık (kuramsal, ölçümle doğrulandı) |
| `sentAciktan` | aynısının sent karşılığı |
| `adAcikTelLaIken` | açık tel La'ya akortluyken perdenin THM adı |
| `olculenKomaOrtalama` | üç teldeki kayıtlardan: `53 · log2(f / f_açık)` ortalaması |
| `olcumSayisi` | ortalamaya giren kayıt sayısı |
| `mirasisazKoma` | Miras-ı Saz demo sayfasındaki değer |
| `fark` | `komaAciktan − mirasisazKoma` |

## ses-haritasi.json
Üç tel (`ust` bam La, `orta` Sol, `alt` Re) ve her telin ezgide kullanılan perdeleri.

| Alan | Anlamı |
|---|---|
| `perde` | 0 = boş tel |
| `nota` | THM adı (Si♭2, Fa♯3 …) |
| `bilimsel` | yazılı yer (La4 = karar) |
| `yaziliKoma` | portedeki yerin La4'ten koma uzaklığı |
| `hzOlculen` | La karar kaydından ölçülen frekans |
| `kayit` | karar → WAV yolu (`La`, `Do`) |

Not: Kayıtlar duyulan tizliktedir. Yazılı yer ile duyulan oktav ayrışabilir, çünkü yazım kararı La sabittir.

## makamlar.json
| Alan | Anlamı |
|---|---|
| `dizi` | karardan koma (karar değişse de aynı) |
| `inisFarki` | inişte değişen derece: `{çıkıştaki: inişteki}` |
| `guclu`, `yeden` | karardan koma |
| `donanim` | notada donanım yoksa uygulanacak işaretler |
| `ornekKarar`, `ornekPerdeler` | THM notalarında en sık yazım kararı ve perde adları |
| `diziKaynagi` | seyir varyantı; diziyi bu makamdan alır |
| `seyir` | çıkıcı / inici / inici-çıkıcı |
| `bati` | en yakın mod ve eşlik akorları — **tahmin** |
| `guven` | kaynakta-var · tahmin · olculen · dogrulandi |
| `taslak` | `true` ise kullanılmamalı |

Örnek: Hüseyni, karar La: `dizi [0, 7, 13, 22, 31, 38, 44]` → La · Si♭2 · Do · Re · Mi · Fa♯3 · Sol; inişte Fa♯3 (38) → Fa (35).

## calim-kurallari.json
Kural A (Sol'ün altındaki pes notalar alt telden), B (Do → üst 4), C (Do♯ → üst 6),
D (Do♯3 icrada Do♯ perdesi), rakamlı işaretler ve oturtma. Açıklamalar dosyanın içinde.

## Koma → sent → AEU
| THM | koma | sent | AEU yazımı |
|---|---|---|---|
| ♭2 | −2 | −45,3 | segâh türü (♭1, −1 koma) — **bağlamada perde ♭2 yerinde** |
| ♭4 / ♭5 / ♭ | −4 / −5 | −90,6 / −113,2 | bakiye (−4) / küçük mücenneb (−5) |
| ♯3 | +3 | +67,9 | eviç türü (+4) — **bağlamada perde ♯3 yerinde** |
| ♯4 / ♯5 / ♯ | +4 / +5 | +90,6 / +113,2 | bakiye / küçük mücenneb |
