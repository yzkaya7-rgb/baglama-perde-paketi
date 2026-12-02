#!/usr/bin/env python3
"""Miras-ı Saz bağlama paketi — veri dosyalarını üretir.

Kaynak: Makamist projesinin usul-prototip deposu (YALNIZ OKUNUR).
Çıktı: bu paketin veri/ ve sesler/ klasörleri.

Çalıştırma (MKMST kökünden):
    python3 paylasim/miras-i-saz/araclar/paket-kur.py

Müzik değeri burada üretilmez: perde komaları, ölçülen frekanslar ve makam
dizileri kaynak sözlüklerden aynen alınır. Yalnız ölçülen Hz'den koma/cent
hesabı yapılır (koma = 53 · log2(f / f_açık)).
"""
import json, math, shutil, sys
from pathlib import Path

import yaml

PAKET = Path(__file__).resolve().parents[1]
KOK = PAKET.parents[1]                       # MKMST
KAYNAK = KOK / "depolar" / "usul-prototip"
SOZLUK = KAYNAK / "data" / "sozluk"
UV = KAYNAK / "uygulama-verisi"
SES = KAYNAK / "public" / "sesler"

KOMA_SENT = 1200 / 53
TARIH = "2026-12-03"

# Miras-ı Saz demo sayfasındaki değerler (https://mirasisaz.com/demo/baglama/demo.js?v=2,
# OKTAV_PERDE ve DUZENLER sabitleri; 2026-12-03'te okundu). Karşılaştırma içindir.
MIRAS_OKTAV_PERDE = [4, 8, 9, 13, 17, 18, 22, 26, 27, 31, 35, 39, 40, 44, 48, 49, 53]

def yaz(yol: Path, veri) -> None:
    yol.parent.mkdir(parents=True, exist_ok=True)
    yol.write_text(json.dumps(veri, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("yazıldı:", yol.relative_to(PAKET))

def r(x, n=2):
    return round(x, n)

# ---------------------------------------------------------------- perdeler
perde_soz = yaml.safe_load((SOZLUK / "perdeler.yaml").read_text(encoding="utf-8"))
akort = next(a for a in perde_soz["akortlar"] if a["id"] == "baglama-17")
harita = json.loads((UV / "baglama-ses-haritasi.json").read_text(encoding="utf-8"))

# Ölçülen sapmalar: her telde perde k'nın açık tele göre ölçülen koması.
olculen = {}   # perdeNo -> [(tel, koma)]
for tel in harita["teller"]:
    acik = tel["perdeler"][0]["hz"]
    for p in tel["perdeler"][1:]:
        if p.get("hz"):
            k = 53 * math.log2(p["hz"] / acik)
            olculen.setdefault(p["perde"], []).append((tel["ad"], k))

kuram = [0] + [p["koma"] for p in akort["perdeler"][1:]] + [53]
perdeler = []
for no in range(1, 18):
    koma = kuram[no]
    ad = akort["perdeler"][no]["ad"] if no < 17 else "La (sekizli)"
    olc = olculen.get(no, [])
    ort = sum(k for _, k in olc) / len(olc) if olc else None
    perdeler.append({
        "perde": no,
        "komaAciktan": koma,
        "sentAciktan": r(koma * KOMA_SENT, 1),
        "adAcikTelLaIken": ad,
        "olculenKomaOrtalama": r(ort) if ort is not None else None,
        "olcumSayisi": len(olc),
        "mirasisazKoma": MIRAS_OKTAV_PERDE[no - 1],
        "fark": koma - MIRAS_OKTAV_PERDE[no - 1],
    })

yaz(PAKET / "veri" / "perdeler.json", {
    "aciklama": "Kısa sap bağlamanın bir sekizlideki 17 perdesi. Koma, açık telden uzaklıktır (53'lük koma; 1 koma = 22,64 sent). Bütün tellerde aynı perde bağı aynı aralığı verir.",
    "birim": {"oktav": 53, "komaSent": r(KOMA_SENT, 4), "frekans": "f = f_açık · 2^(koma/53)"},
    "dizilis": "Perde aralıkları (koma): 4,3,2,4,3,2,4,4,3,2,4,3,2,4,4,3,2 — Yener'in dizilişi",
    "guven": "ölçüldü — Yusuf Ziya Kaya'nın kısa sap bağlamasında dizi kaydı (38 perde, tablodan ortalama sapma 0,52 koma) ve akort cihazı okuması",
    "sekizlidenSonra": "18. perdeden sonra aynı diziliş bir sekizli tizde tekrar eder (koma + 53).",
    "alanlar": {
        "komaAciktan": "kuramsal yer (ölçümle doğrulandı)",
        "adAcikTelLaIken": "açık tel La'ya akortluyken bu perdenin THM adı; rakam koma sayısıdır (Si♭2 = Si'den 2 koma pes)",
        "olculenKomaOrtalama": "üç teldeki kayıtlardan hesaplanan ortalama (koma = 53·log2(f/f_açık)); kayıtta o perde yoksa null",
        "mirasisazKoma": "Miras-ı Saz demo sayfasındaki değer (demo.js, OKTAV_PERDE)",
        "fark": "komaAciktan − mirasisazKoma",
    },
    "perdeler": perdeler,
    "kaynak": "Makamist / usul-prototip: data/sozluk/perdeler.yaml (baglama-17) + baglama-ses-haritasi",
    "tarih": TARIH,
})

# ---------------------------------------------------------------- ses haritası
KIT = {"La": "sesler/la-karar/", "Do": "sesler/do-karar/"}
def ses_yolu(eski: str | None) -> str | None:
    if not eski:
        return None
    ad = eski.split("/")[-1]
    return (KIT["La"] if "baglama-kayit-la/" in eski else KIT["Do"]) + ad

teller = []
for tel in harita["teller"]:
    t = {
        "id": tel["id"], "ad": tel["ad"], "rol": tel.get("rol"),
        "acikNota": tel.get("acikNota"), "acikHz": tel.get("acikHz"),
        "ezgideKullanilanPerdeler": tel.get("kullanilanPerdeler"),
        "perdeler": [],
    }
    for p in tel["perdeler"]:
        kit = p.get("kitler") or {}
        t["perdeler"].append({
            "perde": p["perde"],
            "nota": p["nota"],
            "bilimsel": p.get("bilimsel"),
            "ariza": p.get("ariza"),
            "yaziliKoma": p.get("yaziliKoma"),
            "hzOlculen": p.get("hz"),
            "kayit": {k: ses_yolu(v) for k, v in kit.items()} or {"La": ses_yolu(p.get("ses"))},
        })
    teller.append(t)

calim_kural_kaynak = harita.get("konumIkameleri", [])
yaz(PAKET / "veri" / "ses-haritasi.json", {
    "aciklama": "Hangi telin hangi perdesi hangi notayı ve hangi frekansı verir. Frekanslar kayıttan ölçülmüştür (karar La kiti). Yazım kararı La sabittir: nota adları La kararda akortlu bağlamanın adlarıdır.",
    "yazimKurali": harita.get("yazimKurali"),
    "karar": harita.get("karar"),
    "kararFrekansiYazim": harita.get("kararFrekansi"),
    "olculenKararHz": harita.get("olculenKarar"),
    "yaziliKoma": "portedeki yazılı yerin La4'ten (karar) koma uzaklığı. Kayıtlar duyulan tizlikte olduğu için yazılı ve duyulan oktav ayrışabilir.",
    "duzen": "Bozuk düzen, karar La: en üst tel (bam) La · orta tel Sol · en alt tel Re",
    "esses": harita.get("kural"),
    "kayitliKararlar": harita.get("kayitliKararlar"),
    "teller": teller,
    "kaynak": "Makamist / usul-prototip: data/sozluk/baglama-ses-haritasi.yaml",
    "tarih": TARIH,
})

# ---------------------------------------------------------------- makamlar
mk = json.loads((UV / "makamlar.json").read_text(encoding="utf-8"))["makamlar"]
yaz(PAKET / "veri" / "makamlar.json", {
    "aciklama": "THM'de yaygın 25 makam; diziler bağlamanın 17 perdesine oturtulmuştur (koma, karardan).",
    "alanlar": {
        "dizi": "karardan koma (53'lük); karar değişse de aynı kalır",
        "inisFarki": "inişte değişen derece {çıkıştaki: inişteki}",
        "guclu / yeden": "karardan koma",
        "donanim": "notada donanım yoksa uygulanacak işaretler (derece = karardan koma)",
        "ornekKarar / ornekPerdeler": "THM notalarında en sık görülen yazım kararıyla perde adları",
        "bati": "en yakın mod ve eşlik önerisi — TAHMİN, çalarak doğrulanmalı",
        "guven": "kaynakta-var | tahmin | olculen | dogrulandi",
        "taslak": "true ise dizi tamamlanmadı, kullanılmamalı",
    },
    "dayanak": "Yakup Fikret Kutluğ, Türk Musikisinde Makamlar (2000) THM özeti; TRT nota taramaları; AEU tariflerinin bağlama perdelerine oturtulması",
    "makamlar": mk,
    "kaynak": "Makamist / usul-prototip: data/sozluk/makamlar.yaml (sürüm 4)",
    "tarih": TARIH,
})

# ---------------------------------------------------------------- çalım kuralları
def harita_konum(tel_ad, perde):
    tel = next(t for t in harita["teller"] if t["ad"] == tel_ad)
    return next(p for p in tel["perdeler"] if p["perde"] == perde)

alt = next(t for t in harita["teller"] if t["id"] == "alt")
pes_ikame = []
for p in alt["perdeler"]:
    if p["perde"] > 6:
        break
    pes_ikame.append({
        "yaziliNota": p["notaAdi"] + ("" if p["ariza"] == "natürel" else "") ,
        "yaziliKoma": p["yaziliKoma"] - 53,
        "hedef": {"tel": "En alt tel", "perde": p["perde"], "yaziliKoma": p["yaziliKoma"]},
        "not": "bir sekizli tizden çalınır",
    })
# notaAdi yalnız harf; arızalı adı ses haritasının 'nota' alanı taşır
for e, p in zip(pes_ikame, alt["perdeler"]):
    e["yaziliNota"] = p["nota"]

do_hedef = harita_konum("En üst tel", 4)
dod_hedef = harita_konum("En üst tel", 6)
yaz(PAKET / "veri" / "calim-kurallari.json", {
    "aciklama": "Bir notayı kısa sap bağlamada HANGİ KONUMDAN çalacağımız. Kurallar Yusuf Ziya Kaya'nın icrasından ve deneme-yanılmayla bulunmuştur. Müzik değeri üretmez; yalnız konum seçer.",
    "ezgiTelleri": ["Orta tel (0–9. perde)", "En alt tel (0–19. perde)"],
    "bamTeli": "En üst tel ezgi çalımında dem verir; ezgi için yalnız aşağıdaki istisnalarda kullanılır.",
    "dizi": "Makam dizisi orta telin boşundan (Sol) başlar, orta telde 9. perdeye kadar çıkar, sonra en alt tele geçer. Orta telin 10. perdesi en alt telin boşuyla aynı notadır; bu yüzden orta telde 0–9 kullanılır.",
    "kurallar": [
        {
            "id": "A", "ad": "Sol'ün altındaki pes notalar",
            "kural": "Portede Sol4'ün (orta telin boşu) altında kalan notalar en alt telde aynı adlı perdeden, bir sekizli tizden çalınır. El, en alt telin 7. perdesindeki Sol'den boş Re'ye doğru iner.",
            "gerekce": "Pratik bir icra yaklaşımıdır: bu kural olmadan portede Sol'ün altına inen türküler kısa sap bağlamada seslendirilemez. Ezginin çizgisi korunur, yalnız bu sesler bir sekizli tiz duyulur.",
            "ikameler": pes_ikame,
        },
        {
            "id": "B", "ad": "Do — orta tel 7. perde yerine bam",
            "kural": "Orta telin 7. perdesindeki Do, en üst (La) telin 4. perdesinden çalınır (bir sekizli pes).",
            "kaynak": {"tel": "Orta tel", "perde": 7},
            "hedef": {"tel": "En üst tel", "perde": 4, "hzOlculen": do_hedef.get("hz")},
            "gerekce": "Çalımda kulağa daha hoş gelir; kısa sap icracıları bu konumu yeğler.",
        },
        {
            "id": "C", "ad": "Do♯ — orta tel 8. perde yerine bam",
            "kural": "Orta telin 8. perdesindeki Do♯, en üst (La) telin 6. perdesinden çalınır (bir sekizli pes).",
            "kaynak": {"tel": "Orta tel", "perde": 8},
            "hedef": {"tel": "En üst tel", "perde": 6, "hzOlculen": dod_hedef.get("hz")},
            "gerekce": "Çalımda kulağa daha hoş gelir; kısa sap icracıları bu konumu yeğler.",
        },
        {
            "id": "D", "ad": "Do♯3 icrada Do♯ perdesinden",
            "kural": "Kuramdaki Do♯3 (karardan 16 koma) ezgi tellerinde yoktur; icrada normal Do♯ perdesi basılır. Notadaki ad Do♯3 kalır, duyulan ses Do♯'tir.",
            "gerekce": "Akort cihazı ölçümü: orta 8 ve alt 15 = C♯ 0 sent. Bir üstteki perde doğal duyulmaz.",
        },
    ],
    "rakamliIsaretler": {
        "♭2 / ♯3": "2 koma pes / 3 koma tiz; bağlamada kendi perdeleri vardır (♭2'yi ♭1'e ya da ♭4'e yuvarlamayın)",
        "♭4, ♭5, düz ♭": "bağlamada normal bemol perdesine düşer (≈ yarım ses)",
        "♯4, ♯5, düz ♯": "normal diyez perdesine düşer",
        "oturtma": "düz ♭/♯ ile hesaplanan yer bir perdenin en çok 1 koma yanındaysa o perdeye oturur (ör. Sol♯ 49 → 48)",
    },
    "kaynak": "Makamist / usul-prototip: src/motor/calimDizilisi.ts, baglama-ses-haritasi (konumIkameleri), perdeler.yaml (icra_eslemesi); A ve C kuralları 2026-12-03'te eklendi",
    "tarih": TARIH,
})

# ---------------------------------------------------------------- sesler
if "--sessiz" not in sys.argv:
    for karar, klasor in (("La", "baglama-kayit-la"), ("Do", "baglama-kayit")):
        hedef = PAKET / KIT[karar]
        hedef.mkdir(parents=True, exist_ok=True)
        n = 0
        for f in sorted((SES / klasor).glob("*.wav")):
            shutil.copy2(f, hedef / f.name)
            n += 1
        print(f"kopyalandı: {n} kayıt → {KIT[karar]}")
print("bitti")
