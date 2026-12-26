#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Birlesik Maliyet — YAPISAL kalibrasyon (kalip kok -> kural uygulamasi).

Hukuk ailesi yapisal kalibrasyon turu. Paketin 60 sorusunun TAMAMI yeniden
yazildi. tools/sgs/yapisal_pipeline.py ile uretildi.

Maliyet muhasebesi tablolu tur. Gercek sinavin 10 birlesik maliyet sorusunun 4'u katsayi (esdeger urun) yontemiyle; eski pakette bu yontem hic yoktu. 35 soru korundu (mutlak ifadeli celdiriciler yenilendi); 25 yeni soru, her biri kendi verisiyle: katsayi yontemi (pay, birim maliyet, katsayiyi bulma, miktar yontemiyle karsilastirma), yuzde esit + kalani katsayi/miktar karma dagitim, satis degeri ve net satis hasilati yontemleri (birim pay, toplam pay, ek maliyetli birim maliyet, stok degeri, brut kar ve kar orani, ters hesapla ortak maliyet), kac kati, yan urun (miktar yontemi ve NGD dusulmesi), ilave isleme kararlari. Tutarlar Fraction ile hesaplandi.

IKI KAPI: §5 boy (beraberlik + oncul secicileri DAHIL) · §1 bilissel duzey
(60'lik pakette duzey 0 <=6, duzey 0+1 <=24, duzey 2 >=24, duzey 3 >=12).

Dayanak: Maliyet muhasebesi - birlesik (ortak) urun maliyetlemesi
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
APP_ROOT = ROOT.parent / "smmm_sgs_pratik" / "assets"
RELATIVE_PATH = "content/maliyet_muhasebesi/birlesik_maliyet.json"
STYLE_REF = 'SGS Maliyet Muhasebesi (tablolu çok adımlı; gerçek sınav profiline kalibre)'
ONEK = "mmuh-birlesik-gen-"


def patch(stem, options, answer, solution, ref='Maliyet muhasebesi - birleşik maliyet'):
    return {
        "stem": stem, "options": options, "answer": answer, "solution": solution,
        "source": {"kind": "generated", "styleRef": STYLE_REF,
                   "legislationRef": ref},
        "validYear": 2026, "mockExamId": None,
    }


_PATCHES = {
    '0001': patch(
        'Bir işletme 300.000 ₺ birleşik maliyetle A ve B ürünlerini elde etmektedir. Dönem başında stok yoktur ve ayrılma noktasından sonra ek maliyet oluşmamaktadır. Dönemin üretim, satış ve fiyat bilgileri aşağıdadır:\n\n| Bilgi | A | B |\n|---|---|---|\n| Üretim (kg) | 3.000 | 2.000 |\n| Satış (kg) | 3.000 | 1.500 |\n| Fiyat (₺/kg) | 100 | 50 |\n\nİşletme birleşik maliyeti üretim miktarı yöntemiyle dağıtmış ve dönem kârını buna göre hesaplamıştır. Stoklar maliyet bedeliyle değerlenmekte, stok değer düşüklüğü dikkate alınmamaktadır.\n\nÜretilen miktarların satış değerini esas alan satış değeri yöntemi kullanılsaydı dönemin brüt satış kârı nasıl değişirdi?',
        {
            'A': '11.250 ₺ artardı',
            'B': '18.750 ₺ azalırdı',
            'C': '33.750 ₺ artardı',
            'D': '45.000 ₺ azalırdı',
            'E': '11.250 ₺ azalırdı',
        },
        'E',
        "Üretim miktarı yönteminde kg maliyeti 60 ₺, 500 kg B stoku 30.000 ₺'dir. Satış değerleri 300.000 ₺ ve 100.000 ₺ olduğundan B'nin payı 75.000 ₺, kg maliyeti 37,50 ₺, stoku 18.750 ₺ olur. Stokta kalan maliyet 11.250 ₺ düşer; satış maliyeti aynı tutarda artar ve kâr **11.250 ₺ azalırdı**. Yalnız B'nin satış maliyetine bakmak, A'nın payındaki 45.000 ₺ artışı gözden kaçırır.",
        'Maliyet muhasebesi: dağıtım yönteminin stok ve kâra etkisi',
    ),
    '0002': patch(
        "Bir yağ fabrikasında tek süreçten A ve B ana ürünleri ile Y yan ürünü elde edilmekte ve dönemin birleşik maliyeti 738.000 ₺ olmaktadır. Yan üründen 1.200 kg üretilmiştir; satış fiyatı 25 ₺/kg, satılabilmesi için gereken ek işleme maliyeti 8.000 ₺ ve satış gideri 4.000 ₺'dir. Ana ürünlerin bilgileri şöyledir:\n\n| Ürün | Üretim (kg) | Fiyat (₺/kg) |\n|---|---|---|\n| A | 4.000 | 150 |\n| B | 6.000 | 50 |\n\nYan ürünün net geliri birleşik maliyetten düşülmekte, kalan tutar ana ürünlere satış değeri yöntemiyle dağıtılmaktadır.\n\nBuna göre A ürününün kg başına maliyeti kaç ₺'dir?",
        {
            'A': '72',
            'B': '118',
            'C': '120',
            'D': '123',
            'E': '126',
        },
        'C',
        "Yan ürünün net geliri 1.200 × 25 − 8.000 − 4.000 = 18.000 ₺; dağıtılacak maliyet 738.000 − 18.000 = 720.000 ₺'dir. Satış değerleri A 600.000 ₺, B 300.000 ₺ olduğundan A'nın payı 720.000 × 2/3 = 480.000 ₺, kg başına **120 ₺**'dir. Yan ürünün 30.000 ₺ brüt satış tutarını düşmek, ek işleme ve satış giderini gözden kaçırmaktır.",
        'Maliyet muhasebesi: yan ürün geliri, satış değeri yöntemi',
    ),
    '0003': patch(
        "Bir işletme 240.000 ₺ birleşik maliyetle 2.000 kg S ve 4.000 kg T ürünü elde etmiştir. S ürününün satış fiyatı 90 ₺/kg, T ürününün satış fiyatı 30 ₺/kg'dır. Ayrılma noktasından sonra ek maliyet yoktur ve üretimin tamamı dönem içinde satılmıştır. İşletme birleşik maliyeti üretim miktarı yöntemiyle dağıtmakta, satış değeri yöntemine geçmeyi değerlendirmektedir.\n\nI. Üretim miktarı yöntemine göre T ürününün satışından 40.000 ₺ brüt zarar doğar.\n\nII. Satış değeri yöntemine göre S ürününün kg başına maliyeti 60 ₺'dir.\n\nIII. Satış değeri yöntemine geçilirse T ürününün brüt sonucu 64.000 ₺ iyileşir.\n\nBuna göre yukarıdaki ifadelerden hangileri doğrudur?",
        {
            'A': 'Yalnız I',
            'B': 'I ve II',
            'C': 'I ve III',
            'D': 'II ve III',
            'E': 'I, II ve III',
        },
        'C',
        "Üretim miktarı yönteminde kg payı 240.000 ÷ 6.000 = 40 ₺'dir; T'nin sonucu 120.000 − 160.000 = 40.000 ₺ zarardır (I doğru). Satış değerleri S 180.000 ₺, T 120.000 ₺ olduğundan S'nin payı 144.000 ₺, kg maliyeti 72 ₺'dir (II yanlış). T'nin payı 96.000 ₺'ye iner; sonuç 64.000 ₺ iyileşir (III doğru). Doğru ifadeler **I ve III**. T'nin zararı yönteme bağlıdır; toplam kâr iki yöntemde de 60.000 ₺'dir.",
        'Maliyet muhasebesi: dağıtım yönteminin ürün kârına etkisi',
    ),
    '0004': patch(
        'Bir işletme 250.000 ₺ birleşik maliyetle A ve B ürünlerini üretmektedir. Ürünler ayrılma noktasında satılabildiği gibi ek işlemden sonra da satılabilmektedir. Dönemin verileri aşağıdadır:\n\n| Bilgi | A | B |\n|---|---|---|\n| Üretim (kg) | 2.000 | 4.500 |\n| F₁ (₺/kg) | 60 | 40 |\n| F₂ (₺/kg) | 150 | 50 |\n| Ek maliyet (₺) | 30.000 | 45.000 |\n\nF₁: ayrılma noktasındaki satış fiyatı · F₂: ek işlem sonrası satış fiyatı\n\nİşletme, ayrılma noktasındaki satış değeri yöntemi yerine net satış değeri (son satış değeri − ek maliyet) yöntemini uygulamaya karar vermiştir.\n\nBuna göre A ürününün birleşik maliyet payı kaç ₺ artar?',
        {
            'A': '20.000',
            'B': '50.000',
            'C': '80.000',
            'D': '100.000',
            'E': '150.000',
        },
        'B',
        "Ayrılma noktasında satış değerleri A 120.000 ₺, B 180.000 ₺; A'nın payı 250.000 × %40 = 100.000 ₺'dir. Net satış değerleri A 300.000 − 30.000 = 270.000 ₺, B 225.000 − 45.000 = 180.000 ₺; A'nın payı 250.000 × %60 = 150.000 ₺ olur. Artış **50.000 ₺**. Ek maliyet A'nın kendi maliyetidir; birleşik maliyet payındaki değişime eklenmez.",
        'Maliyet muhasebesi: satış değeri ve net satış değeri yöntemlerinin farkı',
    ),
    '0005': patch(
        "Bir tuz işletmesinde A, B ve C ürünleri aynı süreçten elde edilmekte, birleşik maliyet satış değeri yöntemiyle dağıtılmaktadır. Ayrılma noktasından sonra ek maliyet yoktur ve ürünlerin tamamı satılmıştır. Dönemin üretim ve fiyat bilgileri şöyledir:\n\n| Ürün | Üretim (kg) | Fiyat (₺/kg) |\n|---|---|---|\n| A | 5.000 | 80 |\n| B | 3.000 | 60 |\n| C | 4.000 | 30 |\n\nBirleşik maliyetin 265.000 ₺'si direkt ilk madde, 95.000 ₺'si direkt işçilik, kalanı genel üretim gideridir. Dağıtım sonunda A ürününün kg başına brüt satış kârı 24 ₺ bulunmuştur.\n\nBuna göre dönemin genel üretim gideri kaç ₺'dir?",
        {
            'A': '130.000',
            'B': '210.000',
            'C': '312.000',
            'D': '340.000',
            'E': '490.000',
        },
        'A',
        "A'nın kg maliyeti 80 − 24 = 56 ₺, yani satış fiyatının %70'idir. Satış değeri yönteminde bu oran bütün ürünlerde aynıdır. Toplam satış değeri 400.000 + 180.000 + 120.000 = 700.000 ₺, birleşik maliyet 490.000 ₺'dir. Genel üretim gideri 490.000 − 265.000 − 95.000 = **130.000 ₺**. 56 ₺'yi üç ürüne de uygulamak, üretim miktarı yöntemi gibi davranmaktır.",
        'Maliyet muhasebesi: satış değeri yöntemi, eksik gider kalemi',
    ),
    '0006': patch(
        "Bir kargo işletmesi aylık taşıma giderlerini koli türlerine katsayı (eşdeğer birim) yöntemiyle dağıtmaktadır. Ayın giderleri personel 128.000 ₺, araç amortismanı 62.000 ₺, depo kirası 45.000 ₺ ve tutarı kayıtlardan okunamayan akaryakıt gideridir. Taşınan koliler ve katsayıları şöyledir:\n\n| Koli | Miktar (adet) | Katsayı |\n|---|---|---|\n| Küçük | 5.000 | 1 |\n| Orta | 3.000 | 1,8 |\n| Büyük | 1.000 | 3,6 |\n\nDört gider kaleminin tamamı dağıtılmış ve orta boy bir kolinin birim maliyeti 45 ₺ olarak hesaplanmıştır.\n\nBuna göre ayın akaryakıt gideri kaç ₺'dir?",
        {
            'A': '115.000',
            'B': '160.000',
            'C': '170.000',
            'D': '350.000',
            'E': '395.000',
        },
        'A',
        "Eşdeğer birim 5.000 + 3.000 × 1,8 + 1.000 × 3,6 = 14.000'dir. Orta kolinin katsayısı 1,8 olduğundan eşdeğer birim maliyeti 45 ÷ 1,8 = 25 ₺, toplam gider 14.000 × 25 = 350.000 ₺'dir. Akaryakıt 350.000 − (128.000 + 62.000 + 45.000) = **115.000 ₺**. 45 ₺'yi doğrudan 14.000 ile çarpmak, orta kolinin katsayısını iki kez hesaba katar.",
        'Maliyet muhasebesi: katsayı yöntemi, hizmet işletmesi, eksik gider',
    ),
    '0007': patch(
        "Bir işletme P, R, S ve T ortak ürünlerinin 600.000 ₺ birleşik giderinin %25'ini dört ürüne eşit olarak, kalanını katsayı (eşdeğer birim) yöntemiyle dağıtmaktadır. Ayrılma noktasından sonra ek maliyet yoktur. Dönemin üretim bilgileri şöyledir:\n\n| Ürün | Üretim (adet) | Katsayı |\n|---|---|---|\n| P | 1.500 | 2 |\n| R | 2.500 | 1,2 |\n| S | 1.000 | 3 |\n| T | 3.000 | 2 |\n\nİşletme, giderin tamamını katsayı yöntemiyle dağıtmayı düşünmektedir.\n\nGiderin tamamı katsayı yöntemiyle dağıtılsaydı S ürününün birim maliyeti mevcut uygulamaya göre nasıl değişirdi?",
        {
            'A': '37,50 ₺ azalırdı',
            'B': '7,50 ₺ azalırdı',
            'C': '30 ₺ artardı',
            'D': '7,50 ₺ artardı',
            'E': '52,50 ₺ azalırdı',
        },
        'B',
        "Eşdeğer birim 3.000 + 3.000 + 3.000 + 6.000 = 15.000'dir. Mevcut durumda S: 150.000 ÷ 4 = 37.500 ₺ eşit pay ile 450.000 × 3/15 = 90.000 ₺; toplam 127.500 ₺, birim 127,50 ₺. Tamamı katsayıyla dağıtılırsa 600.000 × 3/15 = 120.000 ₺, birim 120 ₺. Birim maliyet **7,50 ₺ azalırdı**. Eşit payı silip 150.000 ₺'yi yeniden dağıtmamak azalışı fazla gösterir.",
        'Maliyet muhasebesi: karma dağıtım ile katsayı yönteminin farkı',
    ),
    '0008': patch(
        "Birleşik maliyeti 180.000 ₺ olan süreçte A ve B ürünleri elde edilir. A: nihai satış 200.000 ₺, ayrım sonrası ilave işleme 50.000 ₺; B: nihai satış 120.000 ₺, ilave işleme 30.000 ₺. Ürünler için ayrıca satış gideri yapılmamaktadır.\n\nNet gerçekleşebilir değer (NGD) esasına göre A'ya düşen pay kaç ₺'dir?",
        {
            'A': '67.500',
            'B': '90.000',
            'C': '112.500',
            'D': '120.000',
            'E': '150.000',
        },
        'C',
        'NGD, satış tutarından ilave işleme maliyeti ve varsa satış gideri düşülerek bulunur. A NGD = 200.000 − 50.000 = 150.000 ₺; B NGD = 120.000 − 30.000 = 90.000 ₺; toplam 240.000 ₺. A payı = 180.000 × (150.000 ÷ 240.000) = **112.500 ₺**.',
        'Maliyet muhasebesi - birleşik maliyet (çok adımlı)',
    ),
    '0009': patch(
        "Özel bir laboratuvar, aylık 420.000 ₺ ortak hizmet giderini test türlerine katsayı (eşdeğer birim) yöntemiyle dağıtmaktadır. Katsayılar testlerin işlem süresine göre belirlenmiştir. Testlere doğrudan yüklenen başka bir maliyet yoktur. Ayın test sayıları ve katsayıları şöyledir:\n\n| Test | Sayı (adet) | Katsayı |\n|---|---|---|\n| A | 3.000 | 1 |\n| B | 2.000 | 2,5 |\n| C | 500 | 4 |\n\nTest başına satış fiyatları A için 60 ₺, B için 130 ₺ ve C için 150 ₺'dir.\n\nBuna göre aşağıdakilerden hangisi doğrudur?",
        {
            'A': "C testinin ortak giderden aldığı pay 21.000 ₺'dir.",
            'B': 'C testinin birim maliyeti, satış fiyatını 18 ₺ aşmaktadır.',
            'C': 'B testinin birim satış kârı 88 ₺ olarak gerçekleşmiştir.',
            'D': "A testinin satışından elde edilen toplam kâr 126.000 ₺'dir.",
            'E': "B testinin ortak giderden aldığı pay 140.000 ₺'dir.",
        },
        'B',
        "Eşdeğer birim 3.000 + 5.000 + 2.000 = 10.000, eşdeğer birim maliyeti 42 ₺'dir. Birim maliyetler A 42 ₺, B 105 ₺, C 168 ₺ olur. C'nin fiyatı 150 ₺ olduğundan maliyet fiyatı **18 ₺ aşar**. B'nin payı 210.000 ₺, birim kârı 25 ₺; C'nin payı 84.000 ₺; A'nın toplam kârı 54.000 ₺'dir. 42 ₺'yi bütün testlerin birim maliyeti saymak katsayıları yok sayar.",
        'Maliyet muhasebesi: katsayı yöntemi, hizmet işletmesi',
    ),
    '0010': patch(
        "Defne İşletmesi, yaprakları tek bir damıtma sürecinden geçirerek D1, D2 ve D3 yağlarını elde etmektedir. Ayrılma noktasına kadar olan üretim giderleri ile dönemin diğer giderleri aşağıdadır:\n\n| Gider | Tutar (₺) |\n|---|---|\n| Direkt madde | 312.000 |\n| Direkt işçilik | 96.000 |\n| Genel üretim | 132.000 |\n| Pazarlama | 45.000 |\n| Genel yönetim | 60.000 |\n\nÜretim D1'den 4.500 kg, D2'den 2.700 kg, D3'ten 1.800 kg'dır. D3 ayrıldıktan sonra 27.000 ₺ ek üretim maliyetiyle tamamlanmıştır. Birleşik maliyet üretim miktarı yöntemine göre dağıtılmaktadır.\n\nBuna göre D3 ürününün toplam üretim maliyeti kaç ₺'dir?",
        {
            'A': '108.000',
            'B': '135.000',
            'C': '147.000',
            'D': '156.000',
            'E': '207.000',
        },
        'B',
        "Birleşik maliyet yalnız üretim giderleridir: 312.000 + 96.000 + 132.000 = 540.000 ₺. Toplam üretim 9.000 kg olduğundan kg başına pay 60 ₺'dir. D3'ün payı 1.800 × 60 = 108.000 ₺; ek maliyetle birlikte 108.000 + 27.000 = **135.000 ₺**. Pazarlama ve genel yönetim giderleri dönem gideridir; birleşik maliyete katılması payı şişirir.",
        'Maliyet muhasebesi: üretim miktarı yöntemi, ek maliyet',
    ),
    '0011': patch(
        'Bir işletme 360.000 ₺ birleşik maliyetle A, B ve C ürünlerini elde etmektedir. Ayrılma noktasından sonra ek maliyet ve satış gideri yoktur; ürünlerin tamamı satılmıştır. Dönemin bilgileri şöyledir:\n\n| Ürün | Üretim (kg) | Fiyat (₺/kg) |\n|---|---|---|\n| A | 4.000 | 50 |\n| B | 6.000 | 40 |\n| C | 2.000 | 80 |\n\nİşletme birleşik maliyeti satış değeri yöntemiyle dağıtmakta, üretim miktarı yöntemine geçmeyi değerlendirmektedir.\n\nBuna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'A ürününün payı iki yöntemde de 120.000 ₺ olur.',
            'B': 'Üretim miktarı yönteminde B ürününün payı 36.000 ₺ artar.',
            'C': 'Satış değeri yönteminde üç ürünün brüt kâr oranı %40 olur.',
            'D': 'Üretim miktarı yönteminde C ürününün kg maliyeti 18 ₺ artar.',
            'E': 'Üretim miktarı yönteminde C ürününün payı 60.000 ₺ olur.',
        },
        'D',
        "Satış değerleri 200.000, 240.000 ve 160.000 ₺, toplam 600.000 ₺'dir. Satış değeri yönteminde paylar 120.000, 144.000 ve 96.000 ₺ olur; her üründe maliyet satışın %60'ı, kâr %40'ıdır. Üretim miktarı yönteminde kg başına 360.000 ÷ 12.000 = 30 ₺ düşer: paylar 120.000, 180.000 ve 60.000 ₺. C'nin kg maliyeti 48 ₺'den 30 ₺'ye iner, yani **18 ₺ azalır**.",
        'Maliyet muhasebesi: birleşik maliyet, dağıtım yöntemlerinin karşılaştırılması',
    ),
    '0012': patch(
        "Bir maden işletmesi tek bir ayrıştırma sürecinden A, B ve C cevherlerini elde etmektedir. Dönemin birleşik maliyeti 560.000 ₺ olup işletme bu tutarı satış değeri yöntemiyle dağıtmaktadır. Ayrılma noktasından sonra ek maliyet yoktur. C cevherinin satış fiyatı tabloya yazılmamıştır:\n\n| Ürün | Üretim (kg) | Fiyat (₺/kg) |\n|---|---|---|\n| A | 2.000 | 100 |\n| B | 1.500 | 160 |\n| C | 750 | ? |\n\nDağıtım sonunda A cevherine birleşik maliyetten 140.000 ₺ pay düştüğü görülmüştür.\n\nBuna göre C cevherinin kg başına satış fiyatı kaç ₺'dir?",
        {
            'A': '160',
            'B': '336',
            'C': '480',
            'D': '560',
            'E': '800',
        },
        'C',
        "A'nın satış değeri 200.000 ₺, payının oranı 140.000 ÷ 560.000 = %25'tir. Toplam satış değeri 200.000 ÷ 0,25 = 800.000 ₺ olur. C'nin satış değeri 800.000 − 200.000 − 240.000 = 360.000 ₺, kg fiyatı 360.000 ÷ 750 = **480 ₺**'dir. Satış değerlerini 560.000 ₺'den düşmek, maliyet toplamını satış değeri toplamıyla karıştırmaktır.",
        'Maliyet muhasebesi: satış değeri yöntemi, eksik satış fiyatı',
    ),
    '0013': patch(
        "Birleşik bir süreçten R ürünü 12.000 litre, S ürünü 4.000 litre ve T ürünü 2.000 litre olarak elde edilmektedir. Ürünlerin yoğunluk ve işçilik özelliklerine göre belirlenen katsayılar sırasıyla 1, 2 ve 4'tür. Dönemin birleşik gideri 504.000 ₺ olduğuna göre katsayı yöntemine göre S ürününün litre başına maliyeti kaç ₺'dir?",
        {
            'A': '2',
            'B': '16',
            'C': '18',
            'D': '28',
            'E': '36',
        },
        'E',
        "Eşdeğer miktar = 12.000 × 1 + 4.000 × 2 + 2.000 × 4 = 28.000. Eşdeğer birim başına gider = 504.000 ÷ 28.000 = 18 ₺. S'nin bir litresi 2 eşdeğer birim sayıldığından birim maliyeti 18 × 2 = **36 ₺**.",
        'Maliyet muhasebesi - birleşik maliyet (katsayı yöntemi)',
    ),
    '0014': patch(
        "Bir işletme A, B ve C mamullerini 324.000 ₺ ortak maliyete katlanarak üretmekte; mamullerin üretimini ayrılma noktasından sonra ek maliyetlerle tamamlamaktadır. Döneme ait veriler şöyledir:\n\n| Mamul | Üretim (birim) | Satış fiyatı (₺) | Ek maliyet (₺) |\n|---|---|---|---|\n| A | 1.000 | 150 | 30.000 |\n| B | 2.000 | 180 | 60.000 |\n| C | 1.500 | 240 | 60.000 |\n\nNet satış hasılatı yöntemine göre A mamulünün ortak maliyetten birim başına aldığı pay kaç ₺'dir?",
        {
            'A': '54',
            'B': '67,50',
            'C': '72',
            'D': '84',
            'E': '90',
        },
        'A',
        'Net satış hasılatı = satış değeri − ek maliyet: A 150.000 − 30.000 = 120.000; B 300.000; C 300.000; toplam 720.000 ₺. Oran 324.000 ÷ 720.000 = 0,45. A payı 120.000 × 0,45 = 54.000 ₺; birim başına 54.000 ÷ 1.000 = **54 ₺**. Ek maliyet ortak maliyet payına dahil değildir.',
        'Maliyet muhasebesi - birleşik maliyet (net satış hasılatı yöntemi)',
    ),
    '0015': patch(
        "Birleşik gideri 512.000 ₺ olan bir süreçten X ana ürünü 3.000 kg, Y ana ürünü 2.000 kg ve Z yan ürünü 800 kg olarak elde edilmiştir. Z'nin satış fiyatı kg başına 18 ₺ olup satışı için 2.400 ₺ pazarlama gideri yapılacaktır. İşletme yan ürünün net gerçekleşebilir değerini birleşik giderden düşmekte, kalanı ana ürünlere üretim miktarı yöntemiyle dağıtmaktadır. Buna göre Y ürününün birleşik gider payı kaç ₺'dir?",
        {
            'A': '100.000',
            'B': '188.000',
            'C': '195.200',
            'D': '199.040',
            'E': '200.000',
        },
        'E',
        "Z'nin net gerçekleşebilir değeri = 800 × 18 − 2.400 = 12.000 ₺. Ana ürünlere kalan = 512.000 − 12.000 = 500.000 ₺. Y payı = 500.000 × 2.000 ÷ 5.000 = **200.000 ₺**. Pazarlama giderini düşmemek 199.040 ₺ verir.",
        'Maliyet muhasebesi - birleşik maliyet (yan ürün)',
    ),
    '0016': patch(
        "Bir ortak üretim sürecinde dönemin giderleri şöyledir:\n\n| Gider | Tutar (₺) |\n|---|---|\n| Direkt ilk madde ve malzeme | 280.000 |\n| Direkt işçilik | 150.000 |\n| Genel üretim | 170.000 |\n\nSüreçten A ürünü 2.000 kg (150 ₺/kg), B ürünü 3.000 kg (100 ₺/kg) ve C ürünü 1.000 kg (400 ₺/kg) olarak elde edilmiştir. Satış değeri yöntemine göre C ürününün kg başına maliyeti kaç ₺'dir?",
        {
            'A': '100',
            'B': '112',
            'C': '172',
            'D': '240',
            'E': '400',
        },
        'D',
        'Ortak maliyet = 280.000 + 150.000 + 170.000 = 600.000 ₺. Satış değerleri A 300.000, B 300.000, C 400.000; toplam 1.000.000 ₺. C payı = 600.000 × 0,40 = 240.000 ₺; kg başına **240 ₺**. Ortak maliyet üç unsurun toplamıdır; genel üretim gideri dışarıda bırakılamaz.',
        'Maliyet muhasebesi - birleşik maliyet (satış değeri yöntemi)',
    ),
    '0017': patch(
        "150.000 ₺ birleşik maliyetle X ürünü 1.000 kg (satış fiyatı 90 ₺/kg) ve Y ürünü 2.000 kg (satış fiyatı 30 ₺/kg) olarak üretilmiştir. Buna göre aşağıdaki ifadelerden hangileri doğrudur?\n\nI. Üretim miktarı yöntemine göre Y ürününün payı 60.000 ₺'dir.\n\nII. Satış değeri yöntemine göre X ürününün payı 90.000 ₺'dir.\n\nIII. Satış değeri yöntemine göre Y ürününün kg başına maliyeti 50 ₺'dir.",
        {
            'A': 'I, II ve III',
            'B': 'Yalnız II',
            'C': 'I ve II',
            'D': 'II ve III',
            'E': 'Yalnız I',
        },
        'B',
        "**I yanlıştır:** miktar yönteminde Y payı 150.000 × 2/3 = 100.000 ₺'dir; 60.000 ₺ satış değeri yönteminin sonucudur. **II doğrudur:** satış değerleri X 90.000, Y 60.000; X payı 150.000 × 90/150 = 90.000 ₺. **III yanlıştır:** satış değeri yönteminde Y payı 60.000 ₺, kg başına 30 ₺'dir. Doğru cevap **Yalnız II**.",
        'Maliyet muhasebesi - birleşik maliyet (yöntem karşılaştırması)',
    ),
    '0018': patch(
        "300.000 ₺ ortak maliyetle üretilen A, B ve C mamulleri ayrılma noktasından sonra ek maliyetlerle tamamlanmaktadır:\n\n| Mamul | Üretim (birim) | Satış fiyatı (₺) | Ek maliyet (₺) |\n|---|---|---|---|\n| A | 2.000 | 90 | 30.000 |\n| B | 1.600 | 150 | 40.000 |\n| C | 1.000 | 250 | 100.000 |\n\nNet satış hasılatı yöntemine göre B mamulünün birim başına toplam üretim maliyeti kaç ₺'dir?",
        {
            'A': '100',
            'B': '125',
            'C': '150',
            'D': '175',
            'E': '200',
        },
        'A',
        "Net satış hasılatları: A 150.000, B 200.000, C 150.000; toplam 500.000 ₺. B'nin ortak maliyet payı 300.000 × 0,40 = 120.000 ₺. Toplam üretim maliyeti = ortak pay + ek maliyet = 120.000 + 40.000 = 160.000 ₺; birim başına **100 ₺**.",
        'Maliyet muhasebesi - birleşik maliyet (net satış hasılatı yöntemi)',
    ),
    '0019': patch(
        '180.000 ₺ ortak maliyetle üretilen K ve L ürünleri ayrılma noktasında satılabileceği gibi ilave işlemden sonra da satılabilmektedir:\n\n| Ürün | SD₁ (₺) | SD₂ (₺) | İİM (₺) |\n|---|---|---|---|\n| K | 200.000 | 260.000 | 70.000 |\n| L | 80.000 | 150.000 | 40.000 |\n\nSD₁: ayrılma noktasındaki satış değeri · SD₂: ilave işlem sonrası satış değeri · İİM: ilave işleme maliyeti\n\nBuna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Her iki ürün de ilave işlemden geçirilirse toplam kâr 140.000 ₺ olur.',
            'B': 'En kârlı kararla toplam kâr 130.000 ₺ olur.',
            'C': 'L ürününün ilave işlenmesi kârı 30.000 ₺ artırır.',
            'D': 'Karar verilirken 180.000 ₺ ortak maliyet dikkate alınmaz.',
            'E': 'K ürünü ayrılma noktasında satılmalıdır.',
        },
        'A',
        "İkisi de işlenirse kâr = 190.000 + 110.000 − 180.000 = 120.000 ₺'dir; 140.000 ₺ yanlıştır. Diğerleri doğrudur: K'nin ek geliri 60.000 < ek maliyet 70.000 (ayrılma noktasında satılır); L'nin net katkısı 70.000 − 40.000 = 30.000 ₺; en iyi kâr 200.000 + 110.000 − 180.000 = 130.000 ₺; ortak maliyet batık maliyettir.",
        'Maliyet muhasebesi - birleşik maliyet (ilave işleme kararı)',
    ),
    '0020': patch(
        "Satış değeri yöntemini kullanan bir işletmenin ortak üretim sürecinden elde ettiği ürünler şöyledir:\n\n| Ürün | Üretim (adet) | Satış fiyatı (₺) |\n|---|---|---|\n| A | 2.000 | 75 |\n| B | 1.000 | 150 |\n| C | 500 | 200 |\n\nA ürününe ortak maliyetten 120.000 ₺ pay düştüğüne göre dönemin toplam ortak maliyeti kaç ₺'dir?",
        {
            'A': '320.000',
            'B': '360.000',
            'C': '370.000',
            'D': '400.000',
            'E': '430.000',
        },
        'A',
        "Satış değerleri A 150.000, B 150.000, C 100.000; toplam 400.000 ₺. A'nın oranı 150.000 ÷ 400.000 = %37,5. Toplam ortak maliyet = 120.000 ÷ 0,375 = **320.000 ₺**.",
        'Maliyet muhasebesi - birleşik maliyet (satış değeri yöntemi)',
    ),
    '0021': patch(
        "Bir seramik işletmesi aynı fırınlama sürecinden T1, T2 ve T3 karolarını elde etmekte, birleşik maliyeti ortalama birim maliyet yöntemiyle dağıtmaktadır. Dönemde direkt madde 268.000 ₺, direkt işçilik 122.000 ₺, genel üretim 150.000 ₺ ve pazarlama gideri 36.000 ₺ olmuştur. Ortalama birim maliyet 36 ₺ olarak hesaplanmıştır.\n\n| Ürün | Üretim (adet) | Fiyat (₺) |\n|---|---|---|\n| T1 | 7.500 | 44 |\n| T2 | ? | 52 |\n| T3 | 3.000 | 60 |\n\nDönem başında stok yoktur ve üretilen ürünlerin tamamı satılmıştır.\n\nBuna göre T2 ürününden elde edilen brüt satış kârı kaç ₺'dir?",
        {
            'A': '36.000',
            'B': '72.000',
            'C': '80.000',
            'D': '162.000',
            'E': '234.000',
        },
        'B',
        'Birleşik maliyet 268.000 + 122.000 + 150.000 = 540.000 ₺; toplam üretim 540.000 ÷ 36 = 15.000 adettir. T2 üretimi 15.000 − 7.500 − 3.000 = 4.500 adet, birim kârı 52 − 36 = 16 ₺ olduğundan brüt kâr 4.500 × 16 = **72.000 ₺**. Pazarlama gideri faaliyet gideridir; brüt satış kârından düşülmez.',
        'Maliyet muhasebesi: ortalama birim maliyet, eksik üretim miktarı',
    ),
    '0022': patch(
        'Bir et işleme tesisinde aynı süreçten A, B ve C ürünleri elde edilmekte ve dönemin birleşik maliyeti 640.000 ₺ olmaktadır. Ürünler ayrılma noktasında satılmakta, ek maliyet oluşmamaktadır. Dönemin üretim ve fiyat bilgileri aşağıdadır:\n\n| Ürün | Üretim (kg) | Fiyat (₺/kg) |\n|---|---|---|\n| A | 3.600 | 50 |\n| B | 2.400 | 200 |\n| C | 2.000 | 170 |\n\nİşletme birleşik maliyeti üretim miktarı yöntemiyle dağıtmaktadır; satış değeri yöntemine geçmenin etkisini görmek istemektedir.\n\nBuna göre satış değeri yönteminin B ürününe vereceği pay, üretim miktarı yönteminin verdiği paydan kaç ₺ fazladır?',
        {
            'A': '57.600',
            'B': '115.200',
            'C': '172.800',
            'D': '192.000',
            'E': '307.200',
        },
        'B',
        "Üretim miktarı: 640.000 × 2.400/8.000 = 192.000 ₺. Satış değerleri 180.000 + 480.000 + 340.000 = 1.000.000 ₺ olduğundan satış değeri yönteminde B'nin payı 640.000 × %48 = 307.200 ₺'dir. Fark 307.200 − 192.000 = **115.200 ₺**. Tek bir yöntemin payını yanıt saymak, istenen karşılaştırmayı yapmamaktır.",
        'Maliyet muhasebesi: üretim miktarı ve satış değeri yöntemlerinin farkı',
    ),
    '0023': patch(
        "Tam maliyet yöntemini ve Tekdüzen Hesap Planı'nda 7/A seçeneğini uygulayan bir işletme, 500.000 ₺ birleşik maliyetle A ve B ürünlerini üretmiştir. Birleşik maliyet, ayrılma noktasındaki satış değeri yöntemiyle dağıtılmaktadır:\n\n| Bilgi | A | B |\n|---|---|---|\n| Üretim (adet) | 4.000 | 3.000 |\n| Fiyat (₺/adet) | 75 | 150 |\n\nTablodaki fiyatlar ayrılma noktasına aittir. B ürünü daha sonra 36.000 ₺ ek üretim maliyetiyle tamamlanıp mamul stoklarına alınmıştır. Dönem başı stoku yoktur; B'nin 2.400 adedi satılmıştır.\n\nBuna göre B ürününün satış maliyeti kaydında aşağıdakilerden hangisi yer alır?",
        {
            'A': '152 Mamuller hesabına 268.800 ₺ borç',
            'B': '152 Mamuller hesabına 67.200 ₺ alacak',
            'C': '620 Satılan Mamuller Maliyeti hesabına 268.800 ₺ borç',
            'D': '620 Satılan Mamuller Maliyeti hesabına 336.000 ₺ borç',
            'E': '620 Satılan Mamuller Maliyeti hesabına 240.000 ₺ borç',
        },
        'C',
        "Satış değerleri A 300.000 ₺, B 450.000 ₺; B'nin payı 500.000 × 450/750 = 300.000 ₺'dir. Ek maliyetle 336.000 ₺, birim başına 112 ₺ olur. Satılan 2.400 adedin maliyeti 268.800 ₺'dir; kayıtta **620 hesabı 268.800 ₺ borçlanır**, 152 Mamuller hesabı aynı tutarla alacaklanır. 336.000 ₺ üretilen mamulün maliyetidir; 600 adet stokta kaldığından tamamı gider yazılmaz.",
        'Maliyet muhasebesi: satış değeri yöntemi, satış maliyeti kaydı (MSUGT, 152 ve 620)',
    ),
    '0024': patch(
        "Bir işletme A ve B ürünlerini 400.000 ₺ birleşik maliyetle elde etmekte ve bu tutarı satış değeri yöntemiyle dağıtmaktadır. Dönemde 2.000 kg A ürünü üretilmiş olup satış fiyatı 100 ₺/kg'dır. B ürününün satış fiyatı 120 ₺/kg'dır; üretim miktarı ise kayıtlarda bulunamamıştır.\n\nDağıtım sonunda B ürününün birleşik maliyetten 240.000 ₺ pay aldığı, ayrılma noktasından sonra ek maliyete katlanılmadığı bilinmektedir. İşletme B ürününün üretim miktarını bu bilgilerden yararlanarak bulmak istemektedir.\n\nB ürününün kg cinsinden üretim miktarı x ile gösterilirse x aşağıdaki denklemlerden hangisiyle bulunur?",
        {
            'A': 'x ÷ (2.000 + x) = 240.000 ÷ 400.000',
            'B': '120x ÷ (400.000 + 120x) = 240.000 ÷ 400.000',
            'C': '120x ÷ (200.000 + 120x) = 240.000 ÷ 400.000',
            'D': '120x ÷ 200.000 = 240.000 ÷ 400.000',
            'E': '200.000 ÷ (200.000 + 120x) = 240.000 ÷ 400.000',
        },
        'C',
        "Satış değeri yönteminde ürünün satış değerinin toplam satış değerine oranı, payının birleşik maliyete oranına eşittir. A'nın satış değeri 200.000 ₺, B'ninki 120x olduğundan **120x ÷ (200.000 + 120x) = 240.000 ÷ 400.000** yazılır. Buradan 120x = 300.000 ve x = 2.500 kg bulunur. Paydaya yalnız A'nın satış değerini yazmak, B'yi toplamın dışında bırakır.",
        'Maliyet muhasebesi: satış değeri yöntemi, denklem kurma',
    ),
    '0025': patch(
        'Bir un fabrikasında A ve B ana ürünleri ile Z yan ürünü tek süreçten elde edilmekte, dönemin birleşik maliyeti 620.000 ₺ olmaktadır. Z yan ürününden 500 kg üretilip 44 ₺/kg fiyatla satılmış ve 2.000 ₺ satış gideri yapılmıştır. Ana ürünlerin tamamı satılmıştır:\n\n| Ürün | Üretim (kg) | Fiyat (₺/kg) |\n|---|---|---|\n| A | 8.000 | 55 |\n| B | 4.000 | 90 |\n\nYan ürünün net geliri birleşik maliyetten düşülmekte, kalan tutar ana ürünlere satış değeri yöntemiyle dağıtılmaktadır. Ek maliyet yoktur.\n\nBuna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': "Birleşik maliyetten düşülen net gelir 20.000 ₺'dir.",
            'B': "A ürününün birleşik maliyet payı 330.000 ₺'dir.",
            'C': "A ürününün kg başına brüt kârı 13,75 ₺'dir.",
            'D': "B ürününün kg başına maliyeti 67,50 ₺'dir.",
            'E': "Ana ürünlerin toplam brüt satış kârı 180.000 ₺'dir.",
        },
        'E',
        "Net gelir 500 × 44 − 2.000 = 20.000 ₺, dağıtılacak maliyet 600.000 ₺'dir. Satış değerleri A 440.000 ₺, B 360.000 ₺; paylar 330.000 ₺ ve 270.000 ₺, kg maliyetleri 41,25 ₺ ve 67,50 ₺'dir. Ana ürünlerin brüt kârı 800.000 − 600.000 = **200.000 ₺** olduğundan 180.000 ₺ yazan ifade yanlıştır. 180.000 ₺, yan ürün gelirinin maliyetten düşülmediği hesabın sonucudur.",
        'Maliyet muhasebesi: yan ürün geliri, satış değeri yöntemi',
    ),
    '0026': patch(
        "Bir kimya işletmesinde X ve Z ürünleri 480.000 ₺ birleşik maliyetle elde edilmekte, iki ürün de ayrılma noktasından sonra ek işlemle tamamlanmaktadır. Birleşik maliyet net satış değeri (satış değeri − ek maliyet) yöntemiyle dağıtılmaktadır. Dönemin kayıtlarında X ürününün ek maliyeti okunamamaktadır:\n\n| Bilgi | X | Z |\n|---|---|---|\n| Üretim (birim) | 3.000 | 5.000 |\n| Fiyat (₺/birim) | 110 | 100 |\n| Ek maliyet (₺) | ? | 50.000 |\n\nX ürününe birleşik maliyetten 180.000 ₺ pay verildiği bilinmektedir.\n\nBuna göre X ürününün birim başına ek maliyeti kaç ₺'dir?",
        {
            'A': '10',
            'B': '20',
            'C': '50',
            'D': '60',
            'E': '90',
        },
        'B',
        "Z'nin net satış değeri 5.000 × 100 − 50.000 = 450.000 ₺, payı 480.000 − 180.000 = 300.000 ₺'dir. Paylar net değerlerle orantılı olduğundan X'in net değeri 450.000 × 180/300 = 270.000 ₺ olur. Ek maliyet 330.000 − 270.000 = 60.000 ₺, birim başına **20 ₺**'dir. Satış değerinden 180.000 ₺ payı düşmek ek maliyeti değil, ek maliyet öncesi farkı verir.",
        'Maliyet muhasebesi: net satış değeri yöntemi, eksik ek maliyet',
    ),
    '0027': patch(
        "Bir gübre işletmesi A ve B ürünlerini 1.000.000 ₺ birleşik maliyetle elde etmekte, iki ürünü de ayrılma noktasından sonra ek işlemden geçirmektedir. Dönem başı stoku yoktur ve üretimin tamamı satılmıştır. Dönemin verileri şöyledir:\n\n| Bilgi | A | B |\n|---|---|---|\n| Üretim (ton) | 400 | 600 |\n| Fiyat (₺/ton) | 2.500 | 1.600 |\n| Ek maliyet (₺/ton) | 300 | 400 |\n\nBirleşik maliyet net satış değeri (satış değeri − ek maliyet) yöntemiyle dağıtılmaktadır.\n\nBuna göre B ürününün ton başına brüt satış kârı kaç ₺'dir?",
        {
            'A': '450',
            'B': '825',
            'C': '850',
            'D': '1.150',
            'E': '1.200',
        },
        'A',
        "Net satış değerleri: A 400 × 2.200 = 880.000 ₺, B 600 × 1.200 = 720.000 ₺. B'nin payı 1.000.000 × 720/1.600 = 450.000 ₺, ton başına 750 ₺'dir. Ek maliyetle ton maliyeti 750 + 400 = 1.150 ₺, brüt kâr 1.600 − 1.150 = **450 ₺** olur. Ek maliyeti yalnız dağıtım anahtarında kullanıp ürün maliyetine eklememek kârı 400 ₺ fazla gösterir.",
        'Maliyet muhasebesi: net satış değeri yöntemi, ton başına satış kârı',
    ),
    '0028': patch(
        "Bir mobilya işletmesi L, M ve N panellerini aynı preste üretmekte, 288.000 ₺ birleşik maliyeti katsayı (eşdeğer birim) yöntemiyle dağıtmaktadır. Katsayılar panellerin pres süresine göre belirlenmekte ve L panelinin katsayısı 1 kabul edilmektedir:\n\n| Panel | Üretim (adet) | Süre (dk/adet) |\n|---|---|---|\n| L | 6.000 | 2 |\n| M | 4.000 | 3 |\n| N | 1.600 | 5 |\n\nDönem başı stoku ve ek maliyet yoktur. Dönem sonunda M panelinden 500 adet, N panelinden 200 adet satılmadan kalmış, L panelinin tamamı satılmıştır.\n\nBuna göre dönem sonu mamul stokunun toplam maliyeti kaç ₺'dir?",
        {
            'A': '9.000',
            'B': '12.600',
            'C': '13.500',
            'D': '18.000',
            'E': '22.500',
        },
        'E',
        "Katsayılar L 1, M 3/2 = 1,5, N 5/2 = 2,5'tir. Eşdeğer birim 6.000 + 6.000 + 4.000 = 16.000, eşdeğer birim maliyeti 18 ₺ olur. Birim maliyetler M 27 ₺, N 45 ₺'dir. Stok 500 × 27 + 200 × 45 = 13.500 + 9.000 = **22.500 ₺**. Stoktaki 700 adedi doğrudan 18 ₺ ile çarpmak, M ve N'nin katsayılarını yok sayar.",
        'Maliyet muhasebesi: katsayı yöntemi, dönem sonu stok maliyeti',
    ),
    '0029': patch(
        "Boya üreten bir işletmede A, B ve C ortak ürünleri için 450.000 ₺ birleşik gider toplanmıştır. İşletme bu giderin bir bölümünü üç ürüne eşit olarak, kalanını ise katsayı (eşdeğer birim) yöntemiyle dağıtmaktadır. Dönemin üretim bilgileri aşağıdaki gibidir:\n\n| Ürün | Üretim (adet) | Katsayı |\n|---|---|---|\n| A | 2.000 | 3 |\n| B | 3.000 | 2 |\n| C | 8.000 | 1 |\n\nDağıtım sonunda C ürününün birleşik giderden aldığı toplam pay 170.000 ₺ olarak hesaplanmıştır.\n\nBuna göre birleşik giderin ürünlere eşit olarak dağıtılan bölümünün toplamı kaç ₺'dir?",
        {
            'A': '10.000',
            'B': '50.000',
            'C': '120.000',
            'D': '150.000',
            'E': '300.000',
        },
        'D',
        "Eşdeğer birimler 6.000, 6.000 ve 8.000; C'nin oranı 8/20 = %40'tır. Eşit dağıtılan bölüm x ise x/3 + 0,40 × (450.000 − x) = 170.000 olur. Buradan 180.000 − x/15 = 170.000 ve x = **150.000 ₺** bulunur. Sağlama: 50.000 + 120.000 = 170.000 ₺. 50.000 ₺ yalnız bir ürünün eşit payıdır, bölümün toplamı değildir.",
        'Maliyet muhasebesi: eşit ve katsayılı karma dağıtım',
    ),
    '0030': patch(
        "Plastik parça üreten bir işletmede E, F ve G ürünleri ortak bir süreçten elde edilmektedir. Dönem içinde ayrılma noktasından sonra ek maliyet oluşmamıştır. Ürünlerin üretim miktarları ile hammadde ve işçilik yoğunluğuna göre belirlenen katsayıları şöyledir:\n\n| Ürün | Üretim (adet) | Katsayı |\n|---|---|---|\n| E | 4.000 | 1 |\n| F | 3.000 | 2 |\n| G | 1.000 | 5 |\n\nBirleşik maliyet katsayı (eşdeğer birim) yöntemiyle dağıtıldığında G ürününün payı, üretim miktarı yöntemine göre bulunan payından 90.000 ₺ fazla çıkmaktadır.\n\nBuna göre dönemin birleşik maliyeti kaç ₺'dir?",
        {
            'A': '54.000',
            'B': '144.000',
            'C': '270.000',
            'D': '288.000',
            'E': '432.000',
        },
        'E',
        "Katsayı yönteminde G'nin oranı 5.000/15.000 = 1/3, üretim miktarı yönteminde 1.000/8.000 = 1/8'dir. Oranların farkı 8/24 − 3/24 = 5/24 olduğundan birleşik maliyet 90.000 × 24/5 = **432.000 ₺**'dir. Sağlama: 144.000 − 54.000 = 90.000 ₺. 90.000 ₺ bir pay değil, iki pay arasındaki farktır; tek orana bölünmesi yanlış sonuç verir.",
        'Maliyet muhasebesi: katsayı ve üretim miktarı yöntemlerinin farkı, geriye çözüm',
    ),
    '0031': patch(
        "Bir baharat işletmesinde 10.000 kg hammadde tek süreçte işlenmekte, girdinin %10'u normal fire olmaktadır. Firenin satış değeri yoktur ve maliyeti sağlam ürünlere yüklenmektedir. Birleşik sürecin maliyet bilgileri aşağıdadır:\n\n| Kalem | Bilgi |\n|---|---|\n| Hammadde | 27 ₺/kg |\n| Direkt işçilik | 600 saat |\n| Saat ücreti | 120 ₺ |\n| Genel üretim | İşçiliğin %150'si |\n\nSüreç sonunda A ürününden 5.000 kg, B ürününden 3.000 kg, C ürününden 1.000 kg elde edilmiştir. Birleşik maliyet üretim miktarı yöntemiyle dağıtılmaktadır.\n\nBuna göre A ürününün birleşik maliyet payı kaç ₺'dir?",
        {
            'A': '135.000',
            'B': '150.000',
            'C': '190.000',
            'D': '225.000',
            'E': '250.000',
        },
        'E',
        "Hammadde 10.000 × 27 = 270.000 ₺, işçilik 600 × 120 = 72.000 ₺, genel üretim 72.000 × 1,5 = 108.000 ₺; birleşik maliyet 450.000 ₺'dir. Sağlam çıktı 9.000 kg olduğundan kg maliyeti 50 ₺, A'nın payı 5.000 × 50 = **250.000 ₺**'dir. Maliyeti 10.000 kg girdiye bölmek, normal firenin maliyetini açıkta bırakır.",
        'Maliyet muhasebesi: üretim miktarı yöntemi, normal fire',
    ),
    '0032': patch(
        'Birleşik ve yan ürün maliyetleri ile ilgili aşağıdaki ifadelerden hangileri doğrudur?\n\nI. Net gerçekleşebilir değer, tahmini satış tutarından ayrılma noktası sonrası işleme maliyeti ile satış giderinin düşülmesiyle bulunur.\n\nII. Yan ürünün net değeri, ana ürünün birleşik maliyetine eklenerek ana ürünün maliyeti artırılır.\n\nIII. İlave işleme kararında birleşik maliyet batık maliyet olup dikkate alınmaz.',
        {
            'A': 'I ve III',
            'B': 'I ve II',
            'C': 'Yalnız I',
            'D': 'I, II ve III',
            'E': 'II ve III',
        },
        'A',
        '**II yanlıştır:** Yan ürünün net (gerçekleşebilir) değeri ana ürünün birleşik maliyetine EKLENMEZ; tersine ana ürünün maliyetinden DÜŞÜLÜR (ya da diğer gelir yazılır) ve ana ürün maliyetini AZALTIR. **I** net gerçekleşebilir değerin işleme maliyeti ve satış gideri düşülerek bulunması ve **III** ilave işleme kararında birleşik maliyetin batık (dikkate alınmaz) olması doğrudur. Doğru cevap **I ve III**.',
        'Maliyet muhasebesi - birleşik/yan ürün',
    ),
    '0033': patch(
        "Bir işletmede M1, M2 ve M3 ortak ürünleri için toplanan birleşik gider 300.000 ₺'dir. Ürünlerin üretim miktarları sırasıyla 4.000, 3.000 ve 2.000 adet; katsayıları 1, 2 ve 3'tür. İşletme birleşik giderin %40'ını ürünlere eşit olarak dağıtmakta, kalanını katsayı yöntemiyle dağıtmaktadır. Buna göre M3 ürününün birleşik gider payı kaç ₺'dir?",
        {
            'A': '67.500',
            'B': '80.000',
            'C': '100.000',
            'D': '102.500',
            'E': '107.500',
        },
        'E',
        'Eşit dağıtılan kısım 300.000 × %40 = 120.000 ₺ → ürün başına 40.000 ₺. Kalan 180.000 ₺ katsayıyla: eşdeğer miktar 4.000 + 6.000 + 6.000 = 16.000; M3 payı 180.000 × 6.000 ÷ 16.000 = 67.500 ₺. Toplam 40.000 + 67.500 = **107.500 ₺**.',
        'Maliyet muhasebesi - birleşik maliyet (katsayı yöntemi)',
    ),
    '0034': patch(
        "70.000 ₺ ortak maliyete katlanılarak toplam 1.000 kg üretim yapılan bir işletmede fiziksel miktarlara göre dağıtım yapıldığında ortak maliyetin %80'inin satış fiyatı 60 ₺ olan A ürününe, %20'sinin ise satış fiyatı 40 ₺ olan B ürününe ait olduğu hesaplanmıştır. Satış değeri yöntemi benimsenirse A ürününün ortak maliyetten alacağı pay, B ürününün alacağı payın kaç katı olur?",
        {
            'A': '1',
            'B': '1,5',
            'C': '3',
            'D': '4',
            'E': '6',
        },
        'E',
        "Fiziksel paylardan miktarlar bulunur: A 800 kg, B 200 kg. Satış değerleri: A 800 × 60 = 48.000 ₺, B 200 × 40 = 8.000 ₺. Paylar satış değeriyle orantılıdır: 48.000 ÷ 8.000 = **6 katı** (A 60.000 ₺, B 10.000 ₺). Fiziksel yöntemde oran 4, yalnız fiyat oranı 1,5'tir.",
        'Maliyet muhasebesi - birleşik maliyet (yöntem karşılaştırması)',
    ),
    '0035': patch(
        'Bir işletme ortak üretim sürecinden A, B ve C ürünlerini elde etmektedir. Ürünler ayrılma noktasında satılabileceği gibi ilave işlemden geçirilerek de satılabilmektedir:\n\n| Ürün | SD₁ (₺) | SD₂ (₺) | İİM (₺) |\n|---|---|---|---|\n| A | 90.000 | 140.000 | 40.000 |\n| B | 120.000 | 150.000 | 35.000 |\n| C | 60.000 | 100.000 | 30.000 |\n\nSD₁: ayrılma noktasındaki satış değeri · SD₂: ilave işlem sonrası satış değeri · İİM: ilave işleme maliyeti\n\nKârı en yüksek kılmak isteyen işletme hangi ürünleri ilave işlemden geçirmelidir?',
        {
            'A': 'A, B ve C ürünlerinin üçü',
            'B': 'B ürünü',
            'C': 'A ürünü',
            'D': 'A ve C ürünleri',
            'E': 'B ve C ürünleri',
        },
        'D',
        'Karar ek gelir ile ek maliyetin karşılaştırılmasına dayanır (ortak maliyet batık maliyettir): A 140.000 − 90.000 = 50.000 > 40.000 → +10.000 ₺; B 30.000 < 35.000 → −5.000 ₺; C 40.000 > 30.000 → +10.000 ₺. İlave işlenmesi gerekenler **A ve C**; B ayrılma noktasında satılmalıdır.',
        'Maliyet muhasebesi - birleşik maliyet (ilave işleme kararı)',
    ),
    '0036': patch(
        'Katsayı yöntemini kullanan bir işletmede 180.000 ₺ birleşik gider K, L ve M ortak ürünlerine dağıtılmaktadır. K ürününden 3.000 adet (katsayı 2), L ürününden 2.000 adet, M ürününden 1.000 adet (katsayı 4) üretilmiştir. L ürününün birleşik gider payı 67.500 ₺ olarak hesaplandığına göre L ürününün katsayısı kaçtır?',
        {
            'A': '1,5',
            'B': '2',
            'C': '2,5',
            'D': '3',
            'E': '4',
        },
        'D',
        "Eşdeğer birim başına gider g, L'nin katsayısı x olsun. K ve M'nin eşdeğeri 6.000 + 4.000 = 10.000; bunlara düşen pay 180.000 − 67.500 = 112.500 ₺ → g = 112.500 ÷ 10.000 = 11,25 ₺. L'nin eşdeğeri 67.500 ÷ 11,25 = 6.000 → x = 6.000 ÷ 2.000 = **3**.",
        'Maliyet muhasebesi - birleşik maliyet (katsayı yöntemi)',
    ),
    '0037': patch(
        'Bir ortak üretim sürecinde direkt ilk madde ve malzeme 200.000 ₺, direkt işçilik 120.000 ₺ ve genel üretim 160.000 ₺ gider oluşmuş; P ürünü 4.000 kg (60 ₺/kg) ve R ürünü 2.000 kg (180 ₺/kg) olarak elde edilmiştir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': "Üretim miktarı yöntemine göre P ürününün kg başına maliyeti 120 ₺'dir.",
            'B': "Üretim miktarı yöntemine göre R ürününün payı 160.000 ₺'dir.",
            'C': "Satış değeri yöntemine göre P ürününün payı 192.000 ₺'dir.",
            'D': "Ürünlerin toplam satış değeri 600.000 ₺'dir.",
            'E': "Satış değeri yöntemine göre R ürününün kg başına maliyeti 144 ₺'dir.",
        },
        'A',
        "Ortak maliyet 480.000 ₺. Üretim miktarı yönteminde kg başına maliyet 480.000 ÷ 6.000 = 80 ₺'dir; 120 ₺ yanlıştır. Diğerleri doğrudur: satış değerleri 240.000 + 360.000 = 600.000 ₺; P payı 480.000 × 0,40 = 192.000 ₺; R payı 288.000 ₺ → kg başına 144 ₺; miktar yönteminde R 480.000 × 2/6 = 160.000 ₺.",
        'Maliyet muhasebesi - birleşik maliyet (yöntem karşılaştırması)',
    ),
    '0038': patch(
        "XYZ İşletmesinde A, B ve C mamulleri ortak maliyetlere katlanılarak üretilmektedir. Dönemin ortak maliyeti 480.000 ₺ olup diğer veriler aşağıdaki gibidir:\n\n| Mamul | Üretim miktarı | Satış fiyatı |\n|---|---|---|\n| A | 1.500 kg | 120 ₺/kg |\n| B | 2.500 kg | 90 ₺/kg |\n| C | 1.000 kg | 195 ₺/kg |\n\nSatış değeri yöntemine göre C mamulünün ortak maliyetten aldığı pay kaç ₺'dir?",
        {
            'A': '156.000',
            'B': '160.000',
            'C': '168.000',
            'D': '195.000',
            'E': '216.000',
        },
        'A',
        'Satış değerleri: A 180.000, B 225.000, C 195.000; toplam 600.000 ₺. Oran 480.000 ÷ 600.000 = 0,80. C payı = 195.000 × 0,80 = **156.000 ₺**.',
        'Maliyet muhasebesi - birleşik maliyet (satış değeri yöntemi)',
    ),
    '0039': patch(
        "Bir işletmenin ortak üretim sürecinden elde ettiği A ve B ürünleri, ayrılma noktasından sonra ayrı ayrı ek işlemden geçirilmektedir. Üretilen ürünlerin tamamı dönem içinde satılmıştır; dönem başı stoku yoktur. Satış ve ek maliyet bilgileri aşağıdadır:\n\n| Bilgi | A | B |\n|---|---|---|\n| Satış tutarı (₺) | 400.000 | 270.000 |\n| Ek maliyet (₺) | 70.000 | 50.000 |\n\nBirleşik maliyet net satış değeri (satış tutarı − ek maliyet) yöntemiyle dağıtılmıştır. Dağıtım sonunda A ürününün brüt satış kârı 84.000 ₺ olarak bulunmuştur.\n\nBuna göre dönemin toplam birleşik maliyeti kaç ₺'dir?",
        {
            'A': '140.000',
            'B': '164.000',
            'C': '246.000',
            'D': '330.000',
            'E': '410.000',
        },
        'E',
        "A'nın net satış değeri 330.000 ₺, B'nin 220.000 ₺; A'nın oranı 330/550 = %60'tır. A'nın brüt kârı 330.000 − pay = 84.000 olduğundan payı 246.000 ₺'dir. Birleşik maliyet 246.000 ÷ 0,60 = **410.000 ₺** olur. 246.000 ₺ yalnız A'ya düşen paydır; toplam için A'nın oranına bölünmelidir.",
        'Maliyet muhasebesi: net satış değeri yöntemi, birleşik maliyeti bulma',
    ),
    '0040': patch(
        "216.000 ₺ ortak maliyetle A ve B ürünleri üretilmiştir. A ayrılma noktasında birim başına 50 ₺'den satılmakta (3.000 birim); B ise 30.000 ₺ ek maliyetle tamamlanıp birim başına 120 ₺'den satılmaktadır (2.000 birim). İşletme net satış hasılatı yöntemini kullanmaktadır. Dönem sonunda B ürününden 400 birim satılmadan kaldığına göre bu stokun maliyeti kaç ₺'dir?",
        {
            'A': '6.000',
            'B': '25.200',
            'C': '31.200',
            'D': '37.200',
            'E': '48.000',
        },
        'C',
        "Net satış hasılatları: A 150.000, B 240.000 − 30.000 = 210.000; toplam 360.000 ₺. B'nin ortak maliyet payı 216.000 × 210.000 ÷ 360.000 = 126.000 ₺; ek maliyetle birlikte 156.000 ₺ → birim 78 ₺. 400 birimlik stok = 400 × 78 = **31.200 ₺**.",
        'Maliyet muhasebesi - birleşik maliyet (net satış hasılatı yöntemi)',
    ),
    '0041': patch(
        "Birleşik bir süreçten elde edilen N ürününden 2.000 kg üretilmiş ve birleşik maliyetten 72.000 ₺ pay verilmiştir. N, ayrılma noktasında 45 ₺/kg fiyatla satılabilmektedir. İşletme ürünü işlemeye devam ederse girdinin %10'u normal fire olacak ve aşağıdaki ek maliyetler oluşacaktır:\n\n| Ek maliyet | Tutar |\n|---|---|\n| Değişken (girdi kg başına) | 14 ₺ |\n| Sabit (toplam) | 8.000 ₺ |\n\nSabit ek maliyet, ürün işlenmezse ortaya çıkmayacaktır. Firenin satış değeri yoktur.\n\nBuna göre işlemeye devam etmenin ayrılma noktasında satmaktan daha az kâr getirmemesi için işlenmiş ürünün kg fiyatı en az kaç ₺ olmalıdır?",
        {
            'A': '20',
            'B': '60',
            'C': '63',
            'D': '70',
            'E': '110',
        },
        'D',
        "Vazgeçilen satış 2.000 × 45 = 90.000 ₺, ek maliyet 2.000 × 14 + 8.000 = 36.000 ₺'dir. Fireden sonra 1.800 kg kaldığından en düşük fiyat (90.000 + 36.000) ÷ 1.800 = **70 ₺**'dir. 72.000 ₺ birleşik maliyet payı iki seçenekte de değişmeyen batık maliyettir; hesaba katılırsa gereken fiyat yanlış bulunur.",
        'Maliyet muhasebesi: ayrılma noktasında satış ya da işlemeye devam',
    ),
    '0042': patch(
        'Aşağıdaki üretim–yan ürün eşleştirmelerinden hangisi YANLIŞTIR?',
        {
            'A': 'Şeker üretimi → melas (yan ürün)',
            'B': 'Kereste işleme → talaş (yan ürün)',
            'C': 'Ayçiçeği yağı → küspe (yan ürün)',
            'D': 'Petrol rafinerisi → benzin (yan ürün)',
            'E': 'Un üretimi → kepek (yan ürün)',
        },
        'D',
        'Melas, kepek, talaş, küspe düşük değerli **yan ürünlerdir**. Petrol rafinerisinde **benzin** düşük değerli bir yan ürün değil, önemli bir **ana üründür**; eşleştirme yanlıştır.',
        'Maliyet muhasebesi - yan ürün',
    ),
    '0043': patch(
        "Bir taş ocağında tek bir kırma süreci sonunda A, B ve C mıcırları elde edilmektedir. Dönemde direkt madde 260.000 ₺, direkt işçilik 140.000 ₺, genel üretim 160.000 ₺ ve satış gideri 40.000 ₺ olmuştur. Ayrılma noktasından sonra ek maliyet yoktur. Üretilen ürünlerin tamamı satılmıştır:\n\n| Ürün | Üretim (ton) | Fiyat (₺/ton) |\n|---|---|---|\n| A | 300 | 600 |\n| B | 300 | 1.200 |\n| C | 100 | 2.600 |\n\nİşletme birleşik maliyeti satış değeri yöntemiyle dağıtmaktadır.\n\nBuna göre C ürününün ton başına brüt satış kârı kaç ₺'dir?",
        {
            'A': '360',
            'B': '650',
            'C': '780',
            'D': '1.800',
            'E': '1.820',
        },
        'C',
        "Birleşik maliyet 260.000 + 140.000 + 160.000 = 560.000 ₺; toplam satış değeri 180.000 + 360.000 + 260.000 = 800.000 ₺'dir. C'nin payı 560.000 × 260/800 = 182.000 ₺, ton başına 1.820 ₺'dir. Brüt kâr 2.600 − 1.820 = **780 ₺**. Satış gideri birleşik maliyete katılmaz; katılırsa ton kârı düşük çıkar.",
        'Maliyet muhasebesi: satış değeri yöntemi, birim satış kârı',
    ),
    '0044': patch(
        "Bir cam işletmesinde K, L ve M ürünleri aynı üretim sürecinden elde edilmekte ve birleşik maliyet katsayı (eşdeğer birim) yöntemiyle dağıtılmaktadır. Dönemin birleşik maliyeti 396.000 ₺'dir ve ayrılma noktasından sonra ek maliyet yoktur. L ürününün üretim miktarı kayıtlarda eksiktir:\n\n| Ürün | Üretim (adet) | Katsayı |\n|---|---|---|\n| K | 4.500 | 1 |\n| L | ? | 1,5 |\n| M | 1.200 | 2,5 |\n\nDağıtım sonunda K ürününün birleşik maliyetten aldığı toplam pay 148.500 ₺ olarak hesaplanmıştır.\n\nBuna göre dönemde L ürününden kaç adet üretilmiştir?",
        {
            'A': '3.000',
            'B': '4.200',
            'C': '4.500',
            'D': '6.300',
            'E': '6.750',
        },
        'A',
        "K'nin katsayısı 1 olduğundan eşdeğer birim maliyeti 148.500 ÷ 4.500 = 33 ₺, toplam eşdeğer birim 396.000 ÷ 33 = 12.000'dir. L'nin eşdeğer birimi 12.000 − 4.500 − 1.200 × 2,5 = 4.500, üretimi 4.500 ÷ 1,5 = **3.000 adet**tir. 4.500 eşdeğer birimdir; adede geçmek için katsayıya bölünür.",
        'Maliyet muhasebesi: katsayı yöntemi, eksik üretim miktarı',
    ),
    '0045': patch(
        "Aynı hammaddeden M ve N reçinelerini üreten bir işletmede ayrılma noktasına kadar 900.000 ₺ birleşik maliyet oluşmuştur. İki ürün de ayrıldıktan sonra ek işlem görmektedir. Dönemin verileri aşağıdadır:\n\n| Bilgi | M | N |\n|---|---|---|\n| Üretim (kg) | 5.000 | 12.000 |\n| Fiyat (₺/kg) | 120 | 80 |\n| Ek işlem (₺/kg) | 20 | 15 |\n| Satış gideri (₺/kg) | 4 | 5 |\n\nBirleşik maliyet net gerçekleşebilir değer yöntemiyle dağıtılmakta; bu değer, satış fiyatından ek işlem maliyeti ve satış gideri düşülerek bulunmaktadır.\n\nBuna göre M ürününün kg başına toplam üretim maliyeti kaç ₺'dir?",
        {
            'A': '60',
            'B': '72',
            'C': '76',
            'D': '92',
            'E': '96',
        },
        'D',
        "Net değerler: M 5.000 × (120 − 20 − 4) = 480.000 ₺, N 12.000 × (80 − 15 − 5) = 720.000 ₺. M'nin payı 900.000 × 480/1.200 = 360.000 ₺, kg başına 72 ₺'dir. Ek işlem maliyetiyle 72 + 20 = **92 ₺** olur. Satış gideri dağıtım anahtarını etkiler, ancak dönem gideri olduğundan üretim maliyetine eklenmez.",
        'Maliyet muhasebesi: net gerçekleşebilir değer yöntemi',
    ),
    '0046': patch(
        'Birleşik maliyeti 240.000 ₺ olan bir süreçte P ürününden 4.000 birim (birim fiyat 75 ₺), Q ürününden 1.000 birim (birim fiyat 100 ₺) üretilmiştir. Satış değeri esasına göre dağıtım yapıldığında Q ürününün BİRİM maliyeti, P ürününün birim maliyetinden kaç ₺ FAZLADIR?',
        {
            'A': '15',
            'B': '30',
            'C': '45',
            'D': '60',
            'E': '105',
        },
        'A',
        'Satış değerleri: P = 4.000 × 75 = 300.000 ₺; Q = 1.000 × 100 = 100.000 ₺; toplam 400.000 ₺. P payı = 240.000 × (300.000 ÷ 400.000) = 180.000 ₺ → P birim = 180.000 ÷ 4.000 = 45 ₺. Q payı = 60.000 ₺ → Q birim = 60.000 ÷ 1.000 = 60 ₺. Fark = 60 − 45 = **15 ₺** (Q daha yüksek).',
        'Maliyet muhasebesi - birleşik maliyet (çok adımlı)',
    ),
    '0047': patch(
        "Bir süt işletmesi ortak üretim sürecinden K ve L ürünlerini elde etmektedir. Dönemin birleşik maliyeti 700.000 ₺'dir ve ayrılma noktasından sonra ek maliyet yoktur. Dönem başında mamul stoku bulunmamaktadır. Döneme ait bilgiler aşağıdadır:\n\n| Bilgi | K | L |\n|---|---|---|\n| Üretim (kg) | 6.000 | 4.000 |\n| Satış (kg) | 5.000 | 3.500 |\n| Fiyat (₺/kg) | 80 | 130 |\n\nİşletme birleşik maliyeti, üretilen miktarların satış değerini esas alan satış değeri yöntemiyle dağıtmaktadır.\n\nBuna göre dönem sonundaki K ve L mamul stoklarının toplam maliyeti kaç ₺'dir?",
        {
            'A': '45.500',
            'B': '56.000',
            'C': '101.500',
            'D': '105.000',
            'E': '145.000',
        },
        'C',
        "Satış değerleri: K 6.000 × 80 = 480.000 ₺, L 4.000 × 130 = 520.000 ₺. Paylar 336.000 ₺ ve 364.000 ₺; kg maliyetleri 56 ₺ ve 91 ₺'dir. Stoklar K 1.000 kg, L 500 kg olduğundan 56.000 + 45.500 = **101.500 ₺**. Kg maliyetini iki üründe de 70 ₺ almak, satış değeri yerine üretim miktarı yöntemini uygulamak olur.",
        'Maliyet muhasebesi: satış değeri yöntemi, dönem sonu stok maliyeti',
    ),
    '0048': patch(
        "Bir içecek işletmesinde K ve L ana ürünleri ile P yan ürünü tek süreçten elde edilmekte, dönemin birleşik maliyeti 510.000 ₺ olmaktadır. P yan ürününün satış tutarı 12.000 ₺, taşıma gideri 2.000 ₺'dir; net geliri birleşik maliyetten düşülmektedir. Kalan maliyet ana ürünlere katsayı (eşdeğer birim) yöntemiyle dağıtılmaktadır:\n\n| Ürün | Üretim (adet) | Katsayı |\n|---|---|---|\n| K | 3.000 | 2 |\n| L | 8.000 | 0,5 |\n\nDönem başı stoku yoktur. K ürününün %80'i, tanesi 135 ₺'den satılmıştır.\n\nBuna göre K ürününden elde edilen brüt satış kârı kaç ₺'dir?",
        {
            'A': '79.200',
            'B': '84.000',
            'C': '94.000',
            'D': '105.000',
            'E': '204.000',
        },
        'B',
        "Dağıtılacak maliyet 510.000 − (12.000 − 2.000) = 500.000 ₺; eşdeğer birim 6.000 + 4.000 = 10.000, eşdeğer birim maliyeti 50 ₺'dir. K'nin birim maliyeti 50 × 2 = 100 ₺, satılan miktar 2.400 adettir. Brüt kâr 2.400 × (135 − 100) = **84.000 ₺**. Yan ürün geliri maliyeti azaltmıştır; ayrıca kâra eklenirse iki kez sayılır.",
        'Maliyet muhasebesi: yan ürün geliri, katsayı yöntemi',
    ),
    '0049': patch(
        'Bir işletme 210.000 ₺ birleşik maliyetle P ve R sıvılarını üretmektedir. Ürünler ayrılma noktasında satılabildiği gibi ek işlemden geçirilerek de satılabilmektedir. İşlem sırasında fire oluşmamakta, ek maliyetler ürün işlenmezse ortaya çıkmamaktadır. Dönemin verileri aşağıdadır:\n\n| Bilgi | P | R |\n|---|---|---|\n| Üretim (litre) | 4.000 | 2.500 |\n| F₁ (₺/litre) | 30 | 52 |\n| F₂ (₺/litre) | 42 | 70 |\n| Ek maliyet (₺) | 40.000 | 50.000 |\n\nF₁: ayrılma noktasındaki satış fiyatı · F₂: ek işlem sonrası satış fiyatı\n\nÜretimin tamamı satıldığına göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Her ürün için en kârlı karar verildiğinde toplam kâr 43.000 ₺ olur.',
            'B': 'İki ürün de ayrılma noktasında satılırsa toplam kâr 250.000 ₺ olur.',
            'C': 'P ürününün işlenmesi, ayrılma noktasında satılmasına göre kârı 48.000 ₺ artırır.',
            'D': 'R ürününün işlenmesi, ayrılma noktasında satılmasına göre kârı 45.000 ₺ artırır.',
            'E': 'İki ürün de işlenirse toplam kâr, ayrılma noktasında satışa göre 3.000 ₺ artar.',
        },
        'E',
        "P işlenirse gelir 48.000 ₺, maliyet 40.000 ₺ artar: kâr +8.000 ₺. R işlenirse gelir 45.000 ₺, maliyet 50.000 ₺ artar: kâr −5.000 ₺. İkisi birden işlenirse kâr 8.000 − 5.000 = **3.000 ₺ artar** (40.000 ₺'den 43.000 ₺'ye). En kârlı karar P'yi işleyip R'yi hemen satmaktır (48.000 ₺). Gelir artışını kâr artışı saymak ek maliyeti unutmaktır.",
        'Maliyet muhasebesi: ayrılma noktasında satış ya da işlemeye devam',
    ),
    '0050': patch(
        "Bir otel, oda hizmetinin ortak giderlerini oda türlerine katsayı (eşdeğer birim) yöntemiyle dağıtmaktadır. Aylık ortak giderler personel 210.000 ₺, temizlik 96.000 ₺, enerji 114.000 ₺ ve amortisman 60.000 ₺'dir. Ayrıca 64.000 ₺ reklam gideri yapılmıştır; bu tutar hizmet maliyetine girmemektedir.\n\n| Oda türü | Satılan gece | Katsayı |\n|---|---|---|\n| Tek | 1.200 | 1 |\n| Çift | 900 | 1,5 |\n| Suit | 250 | 2,6 |\n\nSuit odada, ortak giderler dışında gece başına 70 ₺ ikram maliyeti doğrudan oluşmaktadır.\n\nBuna göre suit odanın bir gecelik toplam hizmet maliyeti kaç ₺'dir?",
        {
            'A': '220',
            'B': '390',
            'C': '442',
            'D': '460',
            'E': '512',
        },
        'D',
        'Dağıtılacak gider 210.000 + 96.000 + 114.000 + 60.000 = 480.000 ₺. Eşdeğer gece 1.200 + 900 × 1,5 + 250 × 2,6 = 3.200; eşdeğer gece başına 150 ₺ düşer. Suit için 150 × 2,6 = 390 ₺ ve 70 ₺ ikramla **460 ₺** bulunur. 150 ₺ eşdeğer birimin maliyetidir; suit gecesi için katsayıyla çarpılmalıdır.',
        'Maliyet muhasebesi: katsayı yöntemi, hizmet işletmesi',
    ),
    '0051': patch(
        "Bir kereste işletmesinde ortak üretim sürecinden A ve B ana ürünleri ile talaş yan ürünü elde edilmektedir. Dönemin birleşik maliyeti 465.000 ₺'dir. A ürününden 3.000 kg, B ürününden 4.500 kg, talaştan 600 kg üretilmiştir. Talaşın tamamı satılmış ve bunun için 3.000 ₺ satış gideri yapılmıştır.\n\nİşletme talaşın net gelirini (satış tutarı − satış gideri) birleşik maliyetten düşmekte, kalanı yalnız ana ürünlere üretim miktarı yöntemiyle dağıtmaktadır. Bu uygulama sonunda A ürününün birleşik maliyet payı 180.000 ₺ olarak bulunmuştur.\n\nBuna göre talaşın kg başına satış fiyatı kaç ₺'dir?",
        {
            'A': '20',
            'B': '25',
            'C': '30',
            'D': '35',
            'E': '40',
        },
        'C',
        "A'nın kg başına payı 180.000 ÷ 3.000 = 60 ₺; ana ürünlere dağıtılan tutar 7.500 × 60 = 450.000 ₺'dir. Talaşın net geliri 465.000 − 450.000 = 15.000 ₺, satış tutarı 15.000 + 3.000 = 18.000 ₺ ve kg fiyatı 18.000 ÷ 600 = **30 ₺**'dir. 15.000 ₺ net gelirdir; fiyatı bulmak için satış gideri geri eklenmelidir.",
        'Maliyet muhasebesi: yan ürün geliri, geriye çözüm',
    ),
    '0052': patch(
        "Bir işletmede K, L ve M ortak ürünleri üretilmektedir. Bir esas üretim gider yerinde toplanan birleşik giderler 264.000 ₺'dir. Ürünlere ilişkin bilgiler şöyledir:\n\n| Ürün | Üretim miktarı (adet) | Katsayı |\n|---|---|---|\n| K | 6.000 | 1 |\n| L | 5.000 | 2 |\n| M | 1.000 | 6 |\n\nBirleşik giderler katsayı (eşdeğer ürün miktarı) yöntemiyle dağıtıldığına göre L ürününün birleşik gider payı kaç ₺'dir?",
        {
            'A': '60.000',
            'B': '72.000',
            'C': '110.000',
            'D': '120.000',
            'E': '144.000',
        },
        'D',
        'Eşdeğer ürün miktarları: K 6.000 × 1 = 6.000; L 5.000 × 2 = 10.000; M 1.000 × 6 = 6.000; toplam 22.000. Eşdeğer birim başına gider = 264.000 ÷ 22.000 = 12 ₺. L payı = 10.000 × 12 = **120.000 ₺**. Katsayıyı unutup adetle çarpmak 60.000 ₺ verir.',
        'Maliyet muhasebesi - birleşik maliyet (katsayı yöntemi)',
    ),
    '0053': patch(
        "A, B ve C ürünleri 252.000 ₺ ortak maliyete katlanılarak üretilmektedir. Döneme ait veriler şöyledir:\n\n| Ürün | Üretim miktarı | Satış fiyatı |\n|---|---|---|\n| A | 3.000 kg | 40 ₺/kg |\n| B | 1.000 kg | 120 ₺/kg |\n| C | 4.000 kg | 45 ₺/kg |\n\nİşletme ortak maliyetleri satış değeri yöntemiyle dağıttığına göre B ürününün ortak maliyetten kg başına alacağı pay kaç ₺'dir?",
        {
            'A': '24',
            'B': '27',
            'C': '31,50',
            'D': '72',
            'E': '120',
        },
        'D',
        'Satış değerleri: A 120.000, B 120.000, C 180.000; toplam 420.000 ₺. Dağıtım oranı 252.000 ÷ 420.000 = 0,60. B payı 120.000 × 0,60 = 72.000 ₺; kg başına 72.000 ÷ 1.000 = **72 ₺**.',
        'Maliyet muhasebesi - birleşik maliyet (satış değeri yöntemi)',
    ),
    '0054': patch(
        "A ve B ana ürünleri ile Z yan ürününün elde edildiği bir süreçte ortak maliyetler şöyledir: direkt ilk madde ve malzeme 420.000 ₺, direkt işçilik 300.000 ₺, genel üretim 180.000 ₺. Ayrılma noktasından sonra ek maliyete katlanılmamaktadır. Ürün bilgileri şöyledir:\n\n| Ürün | Üretim miktarı | Satış fiyatı |\n|---|---|---|\n| A | 4.000 ton | 250 ₺/ton |\n| B | 5.000 ton | 200 ₺/ton |\n| Z (yan ürün) | 100 ton | 20 ₺/ton |\n\nYan ürüne maliyetten pay vermeyen işletme üretim miktarları yöntemini kullandığına göre, tamamı satılan B ürününün ton başına satış kârı kaç ₺'dir?",
        {
            'A': '90',
            'B': '100',
            'C': '110',
            'D': '120',
            'E': '200',
        },
        'B',
        "Ortak maliyet = 420.000 + 300.000 + 180.000 = 900.000 ₺. Yan ürün pay almadığından yalnız ana ürünlerin miktarı esas alınır: 4.000 + 5.000 = 9.000 ton → ton başına 100 ₺. B'nin ton başına kârı = 200 − 100 = **100 ₺**.",
        'Maliyet muhasebesi - birleşik maliyet (yan ürün)',
    ),
    '0055': patch(
        '160.000 ₺ ortak maliyetle üretilen P ve Q ürünlerine ilişkin bilgiler şöyledir:\n\n| Ürün | SD₁ (₺) | SD₂ (₺) | İİM (₺) |\n|---|---|---|---|\n| P | 150.000 | 210.000 | 45.000 |\n| Q | 90.000 | 130.000 | 50.000 |\n\nSD₁: ayrılma noktasındaki satış değeri · SD₂: ilave işlem sonrası satış değeri · İİM: ilave işleme maliyeti\n\nİşletme her ürün için en kârlı kararı verirse toplam kârı kaç ₺ olur?',
        {
            'A': '15.000',
            'B': '70.000',
            'C': '80.000',
            'D': '85.000',
            'E': '95.000',
        },
        'E',
        "P: ek gelir 60.000 > ek maliyet 45.000 → işlenir, net 165.000 ₺. Q: ek gelir 40.000 < 50.000 → ayrılma noktasında 90.000 ₺'ye satılır. Toplam kâr = 165.000 + 90.000 − 160.000 = **95.000 ₺**.",
        'Maliyet muhasebesi - birleşik maliyet (ilave işleme kararı)',
    ),
    '0056': patch(
        "Ortak maliyeti 390.000 ₺ olan bir süreçten A ve B ürünleri elde edilmektedir. Ürünler ayrılma noktasından sonra ek işlemden geçirilerek satılmaktadır:\n\n| Ürün | Üretim (birim) | Satış fiyatı (₺) | Ek maliyet (₺) |\n|---|---|---|---|\n| A | 5.000 | 80 | 50.000 |\n| B | 2.500 | 160 | 100.000 |\n\nNet satış hasılatı yöntemi kullanıldığına göre tamamı satılan A ürününün brüt satış kârı kaç ₺'dir?",
        {
            'A': '90.000',
            'B': '140.000',
            'C': '155.000',
            'D': '190.000',
            'E': '260.000',
        },
        'B',
        "Net satış hasılatları: A 400.000 − 50.000 = 350.000; B 400.000 − 100.000 = 300.000. A payı = 390.000 × 350.000 ÷ 650.000 = 210.000 ₺. A'nın toplam maliyeti 210.000 + ek 50.000 = 260.000 ₺; kâr = 400.000 − 260.000 = **140.000 ₺**.",
        'Maliyet muhasebesi - birleşik maliyet (net satış hasılatı yöntemi)',
    ),
    '0057': patch(
        "Birleşik gideri 200.000 ₺ olan bir işletme E, F ve G ürünlerini üretmektedir. Üretim miktarları sırasıyla 2.000, 2.000 ve 1.000 birim, ağırlık katsayıları ise 1, 2 ve 4'tür. İşletme katsayı yöntemi yerine üretim miktarı yöntemini kullansaydı G ürününün birleşik gider payı nasıl değişirdi?",
        {
            'A': '40.000 ₺ azalırdı',
            'B': '20.000 ₺ azalırdı',
            'C': '80.000 ₺ azalırdı',
            'D': 'Değişmezdi',
            'E': '40.000 ₺ artardı',
        },
        'A',
        "Katsayı yöntemi: eşdeğer miktar 2.000 + 4.000 + 4.000 = 10.000 → birim eşdeğere 20 ₺; G payı 4.000 × 20 = 80.000 ₺. Miktar yöntemi: 200.000 × 1.000 ÷ 5.000 = 40.000 ₺. G'nin payı **40.000 ₺ azalır**; yüksek katsayılı ürün katsayı yönteminde daha çok pay alır.",
        'Maliyet muhasebesi - birleşik maliyet (katsayı yöntemi)',
    ),
    '0058': patch(
        "Bir işletme A, B ve C mamullerini 640.000 ₺ ortak maliyete katlanarak üretmektedir. Ocak ayı verileri şöyledir:\n\n| Mamul | Üretim miktarı | Toplam satış değeri (₺) |\n|---|---|---|\n| A | 2.500 kg | 320.000 |\n| B | 3.500 kg | 384.000 |\n| C | 2.000 kg | 576.000 |\n\nÜretim miktarı yöntemine göre B mamulünün ortak maliyetten aldığı pay kaç ₺'dir?",
        {
            'A': '160.000',
            'B': '192.000',
            'C': '200.000',
            'D': '280.000',
            'E': '384.000',
        },
        'D',
        'Üretim miktarı yönteminde satış değerleri kullanılmaz. Toplam miktar 2.500 + 3.500 + 2.000 = 8.000 kg → kg başına 640.000 ÷ 8.000 = 80 ₺. B payı = 3.500 × 80 = **280.000 ₺**. Satış değeri yöntemi 192.000 ₺ verirdi.',
        'Maliyet muhasebesi - birleşik maliyet (üretim miktarı yöntemi)',
    ),
    '0059': patch(
        "Bir işletme 360.000 ₺ birleşik maliyetin %30'unu A, B ve C ürünlerine eşit olarak, kalanını ise üretim miktarlarına göre dağıtmaktadır. Ürünlerin üretim miktarları sırasıyla 5.000, 3.000 ve 2.000 kg'dır. Buna göre C ürününün birleşik maliyet payı kaç ₺'dir?",
        {
            'A': '50.400',
            'B': '72.000',
            'C': '86.400',
            'D': '108.000',
            'E': '120.000',
        },
        'C',
        'Eşit kısım 360.000 × %30 = 108.000 ₺ → ürün başına 36.000 ₺. Kalan 252.000 ₺ miktarla: C payı 252.000 × 2.000 ÷ 10.000 = 50.400 ₺. Toplam 36.000 + 50.400 = **86.400 ₺**.',
        'Maliyet muhasebesi - birleşik maliyet (karma dağıtım)',
    ),
    '0060': patch(
        "Ortak maliyeti 360.000 ₺ olan bir süreçten A ürünü 4.000 birim (90 ₺'den) ve B ürünü 2.000 birim (120 ₺'den) elde edilmiş ve tamamı satılmıştır. Ek maliyet yoktur. Ortak maliyet satış değeri yöntemiyle dağıtıldığına göre A ürününün brüt kâr oranı (brüt kâr ÷ satışlar) yüzde kaçtır?",
        {
            'A': '%25',
            'B': '%36',
            'C': '%40',
            'D': '%50',
            'E': '%60',
        },
        'C',
        "Toplam satış değeri 360.000 + 240.000 = 600.000 ₺; ortak maliyet satışların 360.000 ÷ 600.000 = %60'ıdır. Satış değeri yönteminde her ürünün maliyeti kendi satışının %60'ı olduğundan tüm ürünlerin brüt kâr oranı eşittir: **%40**.",
        'Maliyet muhasebesi - birleşik maliyet (satış değeri yöntemi)',
    ),
}

PATCHES = {ONEK + k: v for k, v in _PATCHES.items()}


def apply_or_check(path, write):
    data = json.loads(path.read_text(encoding="utf-8"))
    questions = data["questions"] if isinstance(data, dict) else data
    by_id = {q["id"]: q for q in questions}
    fark = []
    for qid, alanlar in PATCHES.items():
        q = by_id.get(qid)
        if q is None:
            raise SystemExit(f"Soru bulunamadi: {path}::{qid}")
        for alan, beklenen in alanlar.items():
            if q.get(alan) != beklenen:
                fark.append(f"{path}::{qid}.{alan}")
                if write:
                    q[alan] = beklenen
        if write:
            if len(set(q["options"].values())) != 5:
                raise SystemExit(f"Secenek cakismasi: {path}::{qid}")
            if q["answer"] not in q["options"]:
                raise SystemExit(f"Cevap secenekte yok: {path}::{qid}")
    if write:
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return fark


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true")
    g.add_argument("--write", action="store_true")
    args = ap.parse_args()
    fark = []
    for path in (ROOT / RELATIVE_PATH, APP_ROOT / RELATIVE_PATH):
        fark.extend(apply_or_check(path, args.write))
    if args.check and fark:
        print("Eslesmeyen alanlar:")
        for f in fark[:20]:
            print(f"- {f}")
        return 1
    print(f"1 paket / {len(PATCHES)} soru ('Birlesik Maliyet' yapisal kalibrasyon) iki repoda dogrulandi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
