#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Standart Maliyet — YAPISAL kalibrasyon (kalip kok -> kural uygulamasi).

Hukuk ailesi yapisal kalibrasyon turu. Paketin 60 sorusunun TAMAMI yeniden
yazildi. tools/sgs/yapisal_pipeline.py ile uretildi.

Maliyet muhasebesi tablolu tur. Gercek sinavin 18 standart maliyet sorusu tersine hesap (fiili ucret, uretim miktari, standart gider), 710-713/720-723/730-734 kapanis kayitlari, GUG farklari ve farklarin 151/152/620'ye dagitimini soruyor; eski paketin yarisi formul ezberiydi. 26 soru korundu (lehte/aleyhte -> sinavin olumlu/olumsuz terimi; mutlak ifadeli celdiriciler yenilendi); 34 yeni soru, her biri kendi verisiyle: DIMM toplam/fiyat/miktar farki, dakika-saat donusumlu sure farki, fiili ucret/uretim miktari/standart fiyat/fiili sure/birim standart sure tersine sorulari, GUG toplam ve uclu analiz (butce, verimlilik, kapasite), eksik farklar tablosu, DIMM/DIG/GUG kapanis kayitlari, farklarin bakiyeler oraninda dagitimi, yari mamul esdegeriyle standart sure, standart maliyet karti. Tutarlar Fraction ile hesaplandi; her veri setinde fark toplamlari assert edildi.

IKI KAPI: §5 boy (beraberlik + oncul secicileri DAHIL) · §1 bilissel duzey
(60'lik pakette duzey 0 <=6, duzey 0+1 <=24, duzey 2 >=24, duzey 3 >=12).

Dayanak: Maliyet muhasebesi - standart maliyet sistemi ve fark analizi · Tekduzen Hesap Plani 7/A
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
APP_ROOT = ROOT.parent / "smmm_sgs_pratik" / "assets"
RELATIVE_PATH = "content/maliyet_muhasebesi/standart_maliyet.json"
STYLE_REF = 'SGS Maliyet Muhasebesi (tablolu çok adımlı; gerçek sınav profiline kalibre)'
ONEK = "mmuh-standart-gen-"


def patch(stem, options, answer, solution, ref='Maliyet muhasebesi - standart maliyet'):
    return {
        "stem": stem, "options": options, "answer": answer, "solution": solution,
        "source": {"kind": "generated", "styleRef": STYLE_REF,
                   "legislationRef": ref},
        "validYear": 2026, "mockExamId": None,
    }


_PATCHES = {
    '0001': patch(
        "Vinç halatı üreten ve standart maliyet sistemini uygulayan bir işletmenin genel üretim giderleri (GÜG) için yaptığı kapanış kaydının tutarları aşağıdadır; 734 hesabının tutarı okunamamaktadır:\n\n| Hesap | Borç (₺) | Alacak (₺) |\n|---|---|---|\n| 731 | 336.000 |  |\n| 732 | 8.000 |  |\n| 734 | ? |  |\n| 730 |  | 345.000 |\n| 733 |  | 14.000 |\n\n732 bütçe, 733 verimlilik, 734 kapasite farkı hesabıdır. Yükleme oranı direkt işçilik saati (DİS) başına 56 ₺, bunun sabit kısmı 20 ₺'dir. Verimlilik farkı toplam oranla, kapasite farkı normal ve fiili DİS arasındaki fark üzerinden sabit oranla hesaplanmaktadır.\n\nBuna göre işletmenin normal kapasitesi kaç DİS'tir?",
        {
            'A': '5.000',
            'B': '5.800',
            'C': '6.500',
            'D': '6.750',
            'E': '7.000',
        },
        'C',
        "734'ün borcu = 345.000 + 14.000 − 336.000 − 8.000 = 15.000 ₺ (olumsuz). Standart süre 336.000 ÷ 56 = 6.000 DİS. 733 alacaklandığı için fark olumludur: 14.000 ÷ 56 = 250 DİS az çalışılmış, fiili süre 5.750 DİS. Normal kapasite = 5.750 + 15.000 ÷ 20 = **6.500 DİS**. Sık yapılan hata, atıl süreyi standart süreye eklemektir.",
        'Maliyet muhasebesi: GÜG kapanış kaydından yorum (MSUGT 7/A, 730-734)',
    ),
    '0002': patch(
        'Bir mobilya atölyesinde mamul başına standart malzeme tüketimi 5 kg, standart alış fiyatı kg başına 10 ₺ olarak belirlenmiştir. Ay içinde 1.000 birim üretilirken depodan 5.200 kg malzeme çekilmiş; tedarikçi faturasında kg fiyatı 11 ₺ görünmektedir. İşletme fiyat sapmasını fiili kullanım miktarı üzerinden hesaplamaktadır.\n\nBuna göre malzeme fiyat sapması ne kadardır ve yönü nedir?',
        {
            'A': '5.000 ₺ olumsuz',
            'B': '5.200 ₺ olumsuz',
            'C': '2.000 ₺ olumsuz',
            'D': '5.200 ₺ olumlu',
            'E': '7.200 ₺ olumsuz',
        },
        'B',
        'Fiyat sapması = (fiili fiyat − standart fiyat) × **fiili miktar** = (11 − 10) × 5.200 = **5.200 ₺ olumsuz**. Kökte fiili kullanım miktarı esas alındığından standart miktarla (5.000 kg) bulunan 5.000 ₺ bu işletmenin fiyat sapması değildir.',
        'Maliyet muhasebesi - standart maliyet ve sapma analizi (çok adımlı)',
    ),
    '0003': patch(
        "Diş protezi malzemesi üreten bir işletme standart maliyet sistemini uygulamakta, genel üretim giderlerini (GÜG) direkt işçilik saatine (DİS) göre yüklemektedir. Esnek bütçeye göre toplam GÜG 4.000 DİS'te 220.000 ₺, 6.000 DİS'te 280.000 ₺'dir. Diğer bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Normal kapasite | 5.000 DİS |\n| Üretilen miktar | 1.150 birim |\n| Standart süre | 4 DİS/birim |\n| Fiili süre | 4.750 DİS |\n\nSabit gider yükleme oranı normal kapasiteye göre belirlenmektedir. Verimlilik farkı, sabit ve değişken giderleri içeren standart yükleme oranıyla hesaplanmaktadır.\n\nBuna göre GÜG verimlilik farkı aşağıdakilerden hangisidir?",
        {
            'A': '7.500 ₺ olumsuz',
            'B': '12.500 ₺ olumsuz',
            'C': '5.000 ₺ olumsuz',
            'D': '4.500 ₺ olumlu',
            'E': '4.500 ₺ olumsuz',
        },
        'A',
        "Değişken oran = 60.000 ÷ 2.000 = 30 ₺/DİS; sabit GÜG = 220.000 − 120.000 = 100.000 ₺, sabit oran 100.000 ÷ 5.000 = 20 ₺. Yükleme oranı 50 ₺/DİS'tir. Standart süre 4.600 DİS olduğundan verimlilik farkı (4.750 − 4.600) × 50 = **7.500 ₺ olumsuz**. Sık yapılan hata, yalnız değişken oranı kullanmaktır; kök toplam oranı istemektedir.",
        'Maliyet muhasebesi: GÜG verimlilik farkı (MSUGT 7/A, 733)',
    ),
    '0004': patch(
        'Standart maliyet sistemini uygulayan bir işletme ofis koltuğu üretmektedir. Direkt işçilik iki bölümde gerçekleşmektedir. Dönemde 2.000 koltuk üretilmiş olup yarı mamul yoktur. Bölümlere ait bilgiler şöyledir:\n\n| Bilgi | Kesim | Montaj |\n|---|---|---|\n| Adet başına standart süre (saat) | 0,50 | 1,25 |\n| Standart ücret (₺/saat) | 120 | 100 |\n| Fiili süre (saat) | 1.060 | 2.440 |\n| Fiili ücret (₺/saat) | 122 | 101 |\n\nSüre farkı her bölümün kendi standart ücreti, ücret farkı ise fiili süresi üzerinden hesaplanmaktadır.\n\nBuna göre iki bölümün toplam direkt işçilik süre farkı aşağıdakilerden hangisidir?',
        {
            'A': '13.200 ₺ olumlu',
            'B': '4.560 ₺ olumsuz',
            'C': '13.200 ₺ olumsuz',
            'D': '5.760 ₺ olumsuz',
            'E': '1.200 ₺ olumsuz',
        },
        'E',
        'Kesimde standart süre 1.000 saat: (1.060 − 1.000) × 120 = 7.200 ₺ olumsuz. Montajda standart süre 2.500 saat: (2.440 − 2.500) × 100 = 6.000 ₺ olumlu. Toplam süre farkı **1.200 ₺ olumsuz**. Toplam saat standarda eşit olsa da ücretler farklı olduğundan fark sıfırlanmaz. Sık yapılan hata, iki farkı yönüne bakmadan toplamaktır.',
        'Maliyet muhasebesi: direkt işçilik süre farkı (MSUGT 7/A, 723)',
    ),
    '0005': patch(
        'Standart maliyet sistemini uygulayan bir işletme müzik aleti üretmektedir. Dönem başı yarı mamul yoktur. Dönemde 1.500 çalgı tamamlanmış, 400 çalgı direkt işçilik açısından %50 tamamlanmış yarı mamul olarak kalmıştır. Direkt işçiliğe ait bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Fiili süre | 6.300 saat |\n| Fiili gider | 793.800 ₺ |\n| Ücret farkı | 37.800 ₺ olumsuz |\n| Süre farkı | 60.000 ₺ olumlu |\n\nÜcret farkı fiili süre, süre farkı standart ücret üzerinden hesaplanmaktadır. Sonuçlar gerektiğinde iki ondalığa yuvarlanacaktır.\n\nBuna göre bir çalgı için belirlenen standart direkt işçilik süresi kaç saattir?',
        {
            'A': '3,41',
            'B': '3,58',
            'C': '3,71',
            'D': '4',
            'E': '4,53',
        },
        'D',
        'Standart ücret = (793.800 − 37.800) ÷ 6.300 = 120 ₺. Süre farkı 60.000 ÷ 120 = 500 saat; olumlu olduğundan standart süre fiiliden uzundur: 6.800 saat. Eşdeğer üretim 1.500 + 200 = 1.700 çalgı. Birim standart süre = 6.800 ÷ 1.700 = **4 saat**. Sık yapılan hata, yarı mamulde yapılan işi eşdeğer üretime katmamaktır.',
        'Maliyet muhasebesi: farktan standart süreyi bulma (MSUGT 7/A, 722-723)',
    ),
    '0006': patch(
        'Standart maliyet sistemini uygulayan bir işletmenin fark hesaplarının dönem sonu tutarları şöyledir:\n\n| Fark | Tutar |\n|---|---|\n| 712 Fiyat farkı | 14.000 ₺ olumsuz |\n| 713 Miktar farkı | 9.000 ₺ olumlu |\n| 722 Ücret farkı | 21.000 ₺ olumsuz |\n| 723 Süre farkı | 4.000 ₺ olumlu |\n| 732-734 toplamı | 8.000 ₺ olumsuz |\n\nÜretim normal kapasitede gerçekleşmiş, atıl kapasite ve normalin üzerinde fire oluşmamıştır. Farklar önemli olduğundan stoklara ve satışların maliyetine, hesapların borç bakiyeleri oranında dağıtılacaktır. Dağıtımdan önce 151 Yarı Mamuller – Üretim 50.000 ₺, 152 Mamuller 150.000 ₺, 620 Satılan Mamuller Maliyeti 300.000 ₺ borç bakiyesi vermektedir.\n\nBuna göre dağıtımdan sonra 152 Mamuller hesabının borç bakiyesi kaç ₺ olur?',
        {
            'A': '141.000',
            'B': '153.000',
            'C': '159.000',
            'D': '166.800',
            'E': '168.000',
        },
        'C',
        "Net fark = 14.000 + 21.000 + 8.000 − 9.000 − 4.000 = 30.000 ₺ olumsuzdur. 152'nin payı 150.000 ÷ 500.000 = %30, yani 9.000 ₺. Olumsuz fark fiili maliyetin standardı aştığını gösterdiğinden bakiyeye eklenir: 150.000 + 9.000 = **159.000 ₺**. Sık yapılan hata, olumlu farkları netleştirmeden bütün tutarları toplamaktır.",
        'Maliyet muhasebesi: farkların dağıtımı (MSUGT 7/A, 712-734 fark hesapları; TMS 2 p.13)',
    ),
    '0007': patch(
        "Tarım makinesi dişlisi üreten bir işletme standart maliyet sistemini uygulamakta, genel üretim giderlerini (GÜG) direkt işçilik saati (DİS) esasına göre yüklemektedir. Döneme ait bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Üretilen dişli | 2.600 adet |\n| Standart süre | 2 DİS/adet |\n| Normal kapasite | 5.000 DİS |\n| Standart GÜG yükleme oranı | 46 ₺/DİS |\n| Verimlilik farkı | 9.200 ₺ olumsuz |\n| Kapasite farkı | 12.000 ₺ olumlu |\n\nVerimlilik farkı fiili ve standart DİS farkının toplam yükleme oranıyla, kapasite farkı normal ve fiili DİS farkının sabit yükleme oranıyla çarpımıdır.\n\nBuna göre dönem için bütçelenen sabit GÜG kaç ₺'dir?",
        {
            'A': '80.000',
            'B': '150.000',
            'C': '156.000',
            'D': '162.000',
            'E': '230.000',
        },
        'B',
        "Standart süre 5.200 DİS'tir. Verimlilik farkı 9.200 ÷ 46 = 200 saat fazla çalışmayı gösterir; fiili süre 5.400 DİS. Fiili süre normal kapasiteyi 400 DİS aştığı için kapasite farkı olumludur; sabit oran 12.000 ÷ 400 = 30 ₺/DİS. Bütçelenen sabit GÜG = 30 × 5.000 = **150.000 ₺**. Sık yapılan hata, sabit oranı fiili süreyle çarpmaktır.",
        'Maliyet muhasebesi: farktan sabit gideri bulma (MSUGT 7/A, 733-734)',
    ),
    '0008': patch(
        'Standart maliyet sistemini uygulayan bir işletme, bebek arabası üretiminde standarttan ucuz bir kumaş kullanmıştır. Kumaşın kalitesi düşük olduğu için hem kumaş kullanımı hem işçilik süresi artmıştır. Dönemde 4.000 araba üretilmiş olup yarı mamul yoktur. Bilgiler şöyledir:\n\n| Bilgi | Standart | Fiili |\n|---|---|---|\n| Kumaş | 3 m/adet | 12.600 m |\n| Kumaş fiyatı | 50 ₺/m | 47 ₺/m |\n| Süre | 0,5 saat/adet | 2.150 saat |\n| Ücret | 140 ₺/saat | 140 ₺/saat |\n\nFiyat farkı fiili miktar, miktar ve süre farkları standart fiyat ve ücret üzerinden hesaplanmaktadır.\n\nBuna göre bu tercihin yol açtığı farkların net toplamı ve yönü aşağıdakilerden hangisidir?',
        {
            'A': '13.200 ₺ olumsuz',
            'B': '88.800 ₺ olumlu',
            'C': '88.800 ₺ olumsuz',
            'D': '7.800 ₺ olumlu',
            'E': '16.800 ₺ olumlu',
        },
        'A',
        'Fiyat farkı (50 − 47) × 12.600 = 37.800 ₺ olumlu. Miktar farkı (12.600 − 12.000) × 50 = 30.000 ₺ olumsuz. Süre farkı (2.150 − 2.000) × 140 = 21.000 ₺ olumsuz. Net: 51.000 − 37.800 = **13.200 ₺ olumsuz**; ucuz kumaş maliyeti artırmıştır. Sık yapılan hata, işçilikteki artışı karara bağlamayıp yalnız kumaş farklarına bakmaktır.',
        'Maliyet muhasebesi: farkların birlikte yorumu (MSUGT 7/A, 712-713-723)',
    ),
    '0009': patch(
        'Bir üründe standart direkt işçilik 4 saat/birim ve standart ücret 30 ₺/saat olarak belirlenmiştir. Dönemde 1.000 birim üretilmiş; fiilen 4.200 saat çalışılmış ve saat başına 28 ₺ ödenmiştir. Toplam (net) direkt işçilik sapması ne kadardır ve yönü nedir?',
        {
            'A': '200 ₺ olumlu',
            'B': '8.400 ₺ olumlu',
            'C': '6.000 ₺ olumsuz',
            'D': '2.400 ₺ olumsuz',
            'E': '2.400 ₺ olumlu',
        },
        'E',
        'Standart DİG = 1.000 × 4 × 30 = 120.000 ₺; fiili DİG = 4.200 × 28 = 117.600 ₺. Toplam sapma = 117.600 − 120.000 = **2.400 ₺ olumlu**. (Kontrol: ücret sapması (28 − 30) × 4.200 = 8.400 ₺ olumlu; süre sapması (4.200 − 4.000) × 30 = 6.000 ₺ olumsuz; net 2.400 ₺ olumlu.)',
        'Maliyet muhasebesi - standart maliyet ve sapma analizi (çok adımlı)',
    ),
    '0010': patch(
        'Standart maliyet sistemini uygulayan bir işletmenin standart maliyet kartına göre bir birim mamul için 4 kg direkt ilk madde kullanılması ve bir birim mamulün direkt ilk madde giderinin 480 ₺ olması gerekmektedir. Dönemde 61.500 kg direkt ilk madde kullanılarak 15.000 birim mamul üretilmiş ve direkt ilk madde gideri toplam 7.564.500 ₺ olarak gerçekleşmiştir. Fiyat farkı fiili kullanım miktarı, miktar farkı standart fiyat üzerinden hesaplanmaktadır.\n\nBuna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Direkt ilk maddenin fiili birim fiyatı 123 ₺/kg olarak gerçekleşmiştir.',
            'B': 'Direkt ilk madde fiyat farkı 180.000 ₺ olumsuzdur.',
            'C': "Fiili üretim için standart direkt ilk madde miktarı 60.000 kg'dır.",
            'D': 'Direkt ilk madde miktar farkı 180.000 ₺ olumsuzdur.',
            'E': "Mamullere yüklenmesi gereken standart gider 7.200.000 ₺'dir.",
        },
        'B',
        'Fiyat farkı **fiili miktar** üzerinden hesaplanır: (123 − 120) × 61.500 = 184.500 ₺ olumsuz; 180.000 ₺ ancak standart miktarla bulunur. Diğerleri doğrudur: standart miktar 15.000 × 4 = 60.000 kg; miktar farkı (61.500 − 60.000) × 120 = 180.000 ₺ olumsuz; fiili fiyat 7.564.500 ÷ 61.500 = 123 ₺; standart gider 60.000 × 120 = 7.200.000 ₺.',
        'Maliyet muhasebesi - standart maliyet (DİMM farkları)',
    ),
    '0011': patch(
        "Standart maliyet sistemini uygulayan bir işletmede direkt işçilik standartları şöyledir:\n\n| Standart | Değer |\n|---|---|\n| Standart direkt işçilik süresi | 45 dakika/birim |\n| Standart direkt işçilik ücreti | 16 ₺/saat |\n\nDönemde üretilen 8.000 birim için gerçekleşen direkt işçilik süresi 372.000 dakika, gerçekleşen saat ücreti 17 ₺'dir. Buna göre direkt işçilik süre (zaman) farkı aşağıdakilerden hangisidir?",
        {
            'A': '3.400 ₺ olumsuz',
            'B': '6.200 ₺ olumsuz',
            'C': '3.200 ₺ olumsuz',
            'D': '192.000 ₺ olumsuz',
            'E': '3.200 ₺ olumlu',
        },
        'C',
        'Süreler saate çevrilir: standart 8.000 × 45 dk = 360.000 dk = 6.000 saat; fiili 372.000 dk = 6.200 saat. Süre farkı = (6.200 − 6.000) × standart ücret 16 = **3.200 ₺ olumsuz**. Dakikayı saate çevirmeden saat ücretiyle çarpmak 192.000 ₺ gibi anlamsız bir sonuç verir.',
        'Maliyet muhasebesi - standart maliyet (DİG süre farkı)',
    ),
    '0012': patch(
        'Standart maliyet yöntemini uygulayan bir işletme bir adet mamul için standart olarak 6 direkt işçilik saati (DİS) çalışılması ve DİS ücretinin 30 ₺ olması gerektiğini belirlemiştir. Dönemde üretilen 20.000 adet mamul için 126.000 DİS harcanmış ve 252.000 ₺ olumsuz direkt işçilik ücret farkı ortaya çıkmıştır. Buna göre direkt işçilik toplam farkı aşağıdakilerden hangisidir?',
        {
            'A': '180.000 ₺ olumsuz',
            'B': '72.000 ₺ olumsuz',
            'C': '444.000 ₺ olumsuz',
            'D': '432.000 ₺ olumlu',
            'E': '432.000 ₺ olumsuz',
        },
        'E',
        'Standart süre = 20.000 × 6 = 120.000 DİS. Süre farkı = (126.000 − 120.000) × 30 = 180.000 ₺ olumsuz. Toplam = ücret farkı 252.000 + süre farkı 180.000 = **432.000 ₺ olumsuz**. Kontrol: fiili 126.000 × 32 = 4.032.000 ₺ − standart 3.600.000 ₺.',
        'Maliyet muhasebesi - standart maliyet (DİG farkları)',
    ),
    '0013': patch(
        'Genel üretim giderlerini mamullere direkt işçilik saati (DİS) esasına göre yükleyen ve standart maliyet sistemini uygulayan bir işletmenin bilgileri şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Birim başına standart DİS | 1,5 saat |\n| GÜG yükleme oranı | 40 ₺/DİS |\n| Dönemde üretilen | 2.000 birim |\n| Gerçekleşen DİS | 3.100 saat |\n| Fiili genel üretim giderleri | 118.000 ₺ |\n\nBuna göre genel üretim giderleri toplam farkı aşağıdakilerden hangisidir?',
        {
            'A': '2.000 ₺ olumsuz',
            'B': '2.000 ₺ olumlu',
            'C': '6.000 ₺ olumsuz',
            'D': '4.000 ₺ olumsuz',
            'E': '6.000 ₺ olumlu',
        },
        'B',
        'Mamullere yüklenen (standart) GÜG = standart süre × oran = (2.000 × 1,5 = 3.000 DİS) × 40 = 120.000 ₺. Toplam fark = fiili 118.000 − 120.000 = **2.000 ₺ olumlu**. Fiili DİS ile (124.000 ₺) karşılaştırmak yanlıştır; yükleme fiili üretimin standart süresiyle yapılır.',
        'Maliyet muhasebesi - standart maliyet (GÜG farkı)',
    ),
    '0014': patch(
        'Standart maliyet sistemini kullanan bir üretim işletmesinin genel üretim giderlerine ilişkin bütçe ve dönem verileri aşağıda ayrı ayrı gösterilmiştir:\n\n| Bütçe verisi | Tutar |\n|---|---|\n| Normal kapasite | 8.000 DİS |\n| Sabit GÜG | 96.000 ₺ |\n| Değişken GÜG | 8 ₺/DİS |\n| Standart süre | 2 DİS/birim |\n\n| Dönem verisi | Tutar |\n|---|---|\n| Üretim | 4.100 birim |\n| Fiili çalışma | 7.900 DİS |\n| Fiili GÜG | 162.000 ₺ |\n\nİşletme GÜG farklarını bütçe, verimlilik ve kapasite farkı olarak üçe ayırmakta; verimlilik farkını standart yükleme oranıyla, bütçe farkını fiili çalışma saatine göre esnek bütçeyle hesaplamaktadır. Buna göre GÜG verimlilik farkı ne kadardır?',
        {
            'A': '6.000 ₺ olumsuz',
            'B': '2.400 ₺ olumlu',
            'C': '6.000 ₺ olumlu',
            'D': '3.600 ₺ olumlu',
            'E': '2.000 ₺ olumsuz',
        },
        'C',
        'Standart süre = 4.100 × 2 = 8.200 DİS; standart oran 12 + 8 = 20 ₺/DİS. Verimlilik farkı = (fiili 7.900 − standart 8.200) × 20 = **6.000 ₺ olumlu**. Fiili süre standarttan 300 saat az olduğundan işçilik verimli çalışmış, fark olumlu çıkmıştır.',
        'Maliyet muhasebesi - standart maliyet (GÜG verimlilik farkı)',
    ),
    '0015': patch(
        'Rüzgâr türbini kanadı parçası üreten bir işletme standart maliyet sistemini uygulamakta ve genel üretim giderlerini (GÜG) direkt işçilik saati (DİS) esasına göre yüklemektedir. Döneme ait bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Normal kapasite | 8.000 DİS |\n| Bütçelenen sabit GÜG | 224.000 ₺ |\n| Değişken GÜG oranı | 22 ₺/DİS |\n| Standart süre | 2 DİS/birim |\n| Fiili GÜG | 375.000 ₺ |\n| GÜG toplam farkı | 15.000 ₺ olumsuz |\n\nSabit GÜG yükleme oranı normal kapasiteye göre belirlenmiştir. Dönem başı ve sonunda yarı mamul yoktur.\n\nBuna göre dönemde üretilen parça sayısı kaçtır?',
        {
            'A': '3.600',
            'B': '3.750',
            'C': '3.900',
            'D': '4.000',
            'E': '7.200',
        },
        'A',
        'Yükleme oranı = 224.000 ÷ 8.000 + 22 = 50 ₺/DİS. Fark olumsuz olduğundan yüklenen standart gider fiiliden düşüktür: 375.000 − 15.000 = 360.000 ₺. Standart süre 360.000 ÷ 50 = 7.200 DİS, üretim 7.200 ÷ 2 = **3.600 birim**. Sık yapılan hata, olumsuz farkı fiili gidere eklemektir.',
        'Maliyet muhasebesi: farktan üretim miktarını bulma (MSUGT 7/A, 730-731)',
    ),
    '0016': patch(
        "Standart maliyet sistemini uygulayan bir işletmenin direkt işçilik farklarının toplamı 80.000 ₺ olumsuzdur. Dönem sonunda 151 Yarı Mamuller – Üretim hesabının borç bakiyesi 60.000 ₺, 152 Mamuller hesabının borç bakiyesi 140.000 ₺, 620 Satılan Mamuller Maliyeti hesabının borç bakiyesi 600.000 ₺'dir. Fark önemli tutarda olduğundan bu hesapların bakiyeleri oranında dağıtılacaktır. Buna göre 620 hesabıyla ilgili kayıt aşağıdakilerden hangisidir?",
        {
            'A': '620 hesabı 80.000 ₺ borçlandırılır.',
            'B': '620 hesabı 74.000 ₺ alacaklandırılır.',
            'C': '620 hesabı 60.000 ₺ alacaklandırılır.',
            'D': '620 hesabı 60.000 ₺ borçlandırılır.',
            'E': '620 hesabı 14.000 ₺ borçlandırılır.',
        },
        'D',
        "Dağıtım anahtarı: 60.000 + 140.000 + 600.000 = 800.000 ₺. 620'nin payı = 80.000 × 600.000 ÷ 800.000 = 60.000 ₺. Olumsuz fark maliyeti artırır; fark hesabı alacaklandırılırken 151 (6.000 ₺), 152 (14.000 ₺) ve **620 (60.000 ₺) borçlandırılır**.",
        'Maliyet muhasebesi - standart maliyet (farkların kapatılması)',
    ),
    '0017': patch(
        "Tek malzemeden tek işçilik operasyonuyla tek çeşit mamul üreten ve standart maliyet sistemini kullanan bir işletmede dönem sonunda üretim giderlerine ilişkin toplam fark 12.000 ₺ olumsuzdur. Direkt ilk madde ve malzeme toplam farkı 18.000 ₺ olumlu, genel üretim giderleri toplam farkı 21.000 ₺ olumsuzdur. Dönemde 900 direkt işçilik saati çalışılmış; fiili üretim için standart süre 750 saattir. Direkt işçilik ücret farkı sıfır olduğuna göre standart saat ücreti kaç ₺'dir?",
        {
            'A': '10',
            'B': '12',
            'C': '20',
            'D': '40',
            'E': '60',
        },
        'E',
        'Toplam fark = DİMM + DİG + GÜG → 12.000 (olumsuz) = −18.000 + DİG + 21.000 → DİG = 12.000 + 18.000 − 21.000 = 9.000 ₺ olumsuz. Ücret farkı sıfır olduğundan DİG farkının tamamı süre farkıdır: (900 − 750) × SÜ = 9.000 → SÜ = 9.000 ÷ 150 = **60 ₺**.',
        'Maliyet muhasebesi - standart maliyet (tersine)',
    ),
    '0018': patch(
        'Bir işletmenin standart maliyet kartı aşağıdaki gibidir:\n\n| Maliyet unsuru | Standart miktar | Standart fiyat |\n|---|---|---|\n| Direkt ilk madde ve malzeme | 2,5 kg | 40 ₺/kg |\n| Direkt işçilik | 1,2 DİS | 50 ₺/DİS |\n| Genel üretim gideri | 1,2 DİS | 35 ₺/DİS |\n\nDönemde 3.000 birim mamul üretilmiş, 3.700 DİS çalışılmış ve fiili genel üretim giderleri 131.000 ₺ olarak gerçekleşmiştir. Buna göre genel üretim giderleri toplam farkı aşağıdakilerden hangisidir?',
        {
            'A': '5.000 ₺ olumlu',
            'B': '1.500 ₺ olumsuz',
            'C': '5.000 ₺ olumsuz',
            'D': '26.000 ₺ olumsuz',
            'E': '3.500 ₺ olumsuz',
        },
        'C',
        'Yüklenen standart GÜG = 3.000 birim × 1,2 DİS × 35 = 126.000 ₺ (birim 42 ₺). Toplam fark = 131.000 − 126.000 = **5.000 ₺ olumsuz**. Fiili DİS ile yüklemek (129.500 ₺) yanlıştır.',
        'Maliyet muhasebesi - standart maliyet (GÜG farkı)',
    ),
    '0019': patch(
        "Standart maliyet sistemini uygulayan bir işletmede dönemde 1.500 birim mamul üretilmiştir. Standart süre 0,4 saat/birim, standart saat ücreti 900 ₺'dir. Dönemde toplam 640 saat çalışılmış ve direkt işçilik giderleri 569.600 ₺ olarak gerçekleşmiştir. Buna göre direkt işçilik ücret farkı aşağıdakilerden hangisidir?",
        {
            'A': '29.600 ₺ olumsuz',
            'B': '36.000 ₺ olumsuz',
            'C': '6.000 ₺ olumlu',
            'D': '6.400 ₺ olumsuz',
            'E': '6.400 ₺ olumlu',
        },
        'E',
        'Fiili saat ücreti = 569.600 ÷ 640 = 890 ₺. Ücret farkı = (890 − 900) × fiili süre 640 = **6.400 ₺ olumlu**. Süre farkı (640 − 600) × 900 = 36.000 ₺ olumsuz ayrı bir farktır.',
        'Maliyet muhasebesi - standart maliyet (DİG ücret farkı)',
    ),
    '0020': patch(
        'Standart maliyet sistemini kullanan bir işletmede dönemde 2.500 birim mamul üretilmiş, 5.300 saat direkt işçilik çalışılmıştır. Standart saat ücreti 40 ₺ olup 12.000 ₺ olumsuz süre farkı hesaplanmıştır. Buna göre birim başına standart direkt işçilik süresi kaç saattir?',
        {
            'A': '0,12',
            'B': '2',
            'C': '2,12',
            'D': '2,20',
            'E': '2,24',
        },
        'B',
        'Süre farkı = (fiili − standart) × standart ücret → 12.000 = (5.300 − SS) × 40 → 5.300 − SS = 300 → SS = 5.000 saat. Birim başına standart süre = 5.000 ÷ 2.500 = **2** saat. Fark olumsuz olduğundan fiili süre standarttan fazladır.',
        'Maliyet muhasebesi - standart maliyet (tersine)',
    ),
    '0021': patch(
        "Süt soğutma tankı üreten bir işletme standart maliyet sistemini uygulamakta, genel üretim giderlerini (GÜG) direkt işçilik saati (DİS) esasına göre yüklemektedir. Döneme ait bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Normal kapasite | 6.000 DİS |\n| Bütçelenen sabit GÜG | 180.000 ₺ |\n| Değişken GÜG oranı | 20 ₺/DİS |\n| Kapasite farkı | 9.000 ₺ olumsuz |\n| Bütçe farkı | 5.600 ₺ olumlu |\n\nKapasite farkı, normal kapasite ile fiili DİS arasındaki farkın sabit yükleme oranıyla çarpımıdır. Bütçe farkı ise fiili GÜG ile fiili DİS'e göre düzenlenen esnek bütçenin karşılaştırılmasıyla bulunmaktadır.\n\nBuna göre dönemin fiili GÜG tutarı kaç ₺'dir?",
        {
            'A': '279.400',
            'B': '288.400',
            'C': '294.400',
            'D': '299.600',
            'E': '300.400',
        },
        'B',
        'Sabit oran 180.000 ÷ 6.000 = 30 ₺/DİS. Kapasite farkı 9.000 ÷ 30 = 300 DİS eksik çalışmayı gösterir; fiili süre 5.700 DİS. Esnek bütçe = 180.000 + 5.700 × 20 = 294.000 ₺. Bütçe farkı olumlu olduğundan fiili GÜG daha düşüktür: 294.000 − 5.600 = **288.400 ₺**. Sık yapılan hata, sabit gideri fiili süreye göre azaltmaktır.',
        "Maliyet muhasebesi: farktan fiili GÜG'ü bulma (MSUGT 7/A, 732-734)",
    ),
    '0022': patch(
        "Bir mamulün birim başına standart direkt işçilik süresi 2 saat, standart saat ücreti 20 ₺'dir. Dönemde 1.000 birim üretilmiş; fiilen 2.100 saat çalışılmış ve saat başına 22 ₺ ödenmiştir. Direkt işçilik ÜCRET (fiyat) sapması ne kadardır ve yönü nedir?",
        {
            'A': '4.200 ₺ olumsuz',
            'B': '4.200 ₺ olumlu',
            'C': '6.200 ₺ olumsuz',
            'D': '2.000 ₺ olumsuz',
            'E': '4.000 ₺ olumsuz',
        },
        'A',
        'Ücret sapması = (fiili ücret − standart ücret) × **fiili süre** = (22 − 20) × 2.100 = **4.200 ₺ olumsuz**. Standart süre (2.000 saat) ile hesaplamak 4.000 ₺ verir ve yanlıştır; ücret sapmasında fiili süre esas alınır.',
        'Maliyet muhasebesi - standart maliyet ve sapma analizi (çok adımlı)',
    ),
    '0023': patch(
        "Standart maliyet sistemini uygulayan bir işletme, ürettiği yangın söndürme tüpünde iki direkt ilk madde kullanmaktadır. Dönemde 2.500 tüp üretilmiştir. Standart kullanım tüp başına A maddesinden 3,5 kg, B maddesinden 1,2 kg'dır. Diğer bilgiler şöyledir:\n\n| Bilgi | A | B |\n|---|---|---|\n| Standart fiyat (₺/kg) | 64 | 45 |\n| Fiili fiyat (₺/kg) | 66 | 42 |\n| Fiili kullanım (kg) | 8.600 | 3.100 |\n\nFiyat farkı fiili kullanım miktarı, miktar farkı standart fiyat üzerinden hesaplanmaktadır.\n\nBuna göre iki maddenin toplam fiyat farkı ne kadardır ve yönü nedir?",
        {
            'A': '8.500 ₺ olumsuz',
            'B': '26.500 ₺ olumsuz',
            'C': '2.800 ₺ olumsuz',
            'D': '2.800 ₺ olumlu',
            'E': '7.900 ₺ olumsuz',
        },
        'E',
        'A maddesi: (66 − 64) × 8.600 = 17.200 ₺ olumsuz. B maddesi: (42 − 45) × 3.100 = 9.300 ₺ olumlu. Toplam fiyat farkı 17.200 − 9.300 = **7.900 ₺ olumsuz**. Fiili fiyatı standardı aşan madde olumsuz, altında kalan olumlu fark verir. Sık yapılan hata, iki farkı yönüne bakmadan toplamaktır.',
        'Maliyet muhasebesi: DİMM fiyat farkı (MSUGT 7/A, 712)',
    ),
    '0024': patch(
        "Bir atölyede üretilen 500 birim mamul için malzeme standardı birim başına 2 kg, standart fiyat ise kg başına 20 ₺'dir. Dönem sonu kayıtları 1.100 kg tüketim ve kg başına 18 ₺ alış fiyatı göstermektedir. Malzeme açısından standart maliyet ile fiili maliyet arasındaki NET fark ne kadardır ve yönü nedir?",
        {
            'A': '200 ₺ olumlu',
            'B': '4.200 ₺ olumlu',
            'C': '200 ₺ olumsuz',
            'D': '2.000 ₺ olumsuz',
            'E': '2.200 ₺ olumlu',
        },
        'A',
        'Standart maliyet = 500 × 2 × 20 = 20.000 ₺; fiili maliyet = 1.100 × 18 = 19.800 ₺. Toplam sapma = 19.800 − 20.000 = **200 ₺ olumlu**. (Kontrol: 2.200 ₺ olumlu fiyat + 2.000 ₺ olumsuz miktar sapması = 200 ₺ olumlu.)',
        'Maliyet muhasebesi - standart maliyet ve sapma analizi (çok adımlı)',
    ),
    '0025': patch(
        "Hastane yatağı üreten bir işletme standart maliyet sistemini uygulamakta, genel üretim giderlerini (GÜG) direkt işçilik saati (DİS) esasına göre yüklemektedir. Dönem başı yarı mamul yoktur. Dönemde 2.000 yatak tamamlanmış, 500 yatak GÜG açısından %60 tamamlanmış yarı mamul olarak kalmıştır. Diğer bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Normal kapasite | 4.000 DİS |\n| Bütçelenen sabit GÜG | 120.000 ₺ |\n| Değişken GÜG oranı | 14 ₺/DİS |\n| Standart süre | 1,5 DİS/yatak |\n| Fiili süre | 3.600 DİS |\n| Fiili GÜG | 160.000 ₺ |\n\nBuna göre dönem sonunda 731 Genel Üretim Giderleri Yansıtma hesabında izlenen standart gider tutarı kaç ₺'dir?",
        {
            'A': '103.500',
            'B': '132.000',
            'C': '151.800',
            'D': '158.400',
            'E': '160.000',
        },
        'C',
        'Eşdeğer üretim = 2.000 + 500 × 0,60 = 2.300 yatak; standart süre 2.300 × 1,5 = 3.450 DİS. Yükleme oranı = 120.000 ÷ 4.000 + 14 = 44 ₺/DİS. Yansıtılan standart gider = 3.450 × 44 = **151.800 ₺**. Sık yapılan hata, oranı fiili 3.600 saatle çarpmaktır; standart sistemde fiili üretimin standart süresi esas alınır.',
        'Maliyet muhasebesi: yansıtma tutarı (MSUGT 7/A, 731)',
    ),
    '0026': patch(
        "Bir işletme 1.200 birim mamul üretmiştir; birim başına standart direkt işçilik süresi 3 saat ve standart saat ücreti 25 ₺'dir. Dönemde fiilen 3.500 saat çalışılmış ve saat başına 26 ₺ ödenmiştir. Toplam (net) direkt işçilik sapması ne kadardır ve yönü nedir?",
        {
            'A': '1.000 ₺ olumlu',
            'B': '1.000 ₺ olumsuz',
            'C': '3.500 ₺ olumsuz',
            'D': '2.500 ₺ olumlu',
            'E': '6.000 ₺ olumsuz',
        },
        'B',
        'Standart DİG = 1.200 × 3 × 25 = 90.000 ₺; fiili DİG = 3.500 × 26 = 91.000 ₺. Toplam sapma = 91.000 − 90.000 = **1.000 ₺ olumsuz**. (Kontrol: 3.500 ₺ olumsuz ücret + 2.500 ₺ olumlu süre sapması = 1.000 ₺ olumsuz.)',
        'Maliyet muhasebesi - standart maliyet ve sapma analizi (çok adımlı)',
    ),
    '0027': patch(
        "Beton direk üreten bir işletme standart maliyet sistemini uygulamakta, genel üretim giderlerini (GÜG) direkt işçilik saatine (DİS) göre yüklemektedir. Döneme ait bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Normal kapasite | 9.000 DİS |\n| Bütçelenen sabit GÜG | 270.000 ₺ |\n| Değişken GÜG oranı | 18 ₺/DİS |\n| Standart süre | 3 DİS/birim |\n| Üretilen miktar | 2.900 birim |\n| Fiili süre | 8.900 DİS |\n| Fiili GÜG | 434.000 ₺ |\n\nBütçe farkı fiili DİS'e göre esnek bütçeyle, verimlilik farkı standart yükleme oranıyla (sabit + değişken), kapasite farkı ise normal ve fiili DİS arasındaki farkla hesaplanmaktadır.\n\nBuna göre aşağıdakilerden hangisi doğrudur?",
        {
            'A': 'Kapasite farkı 3.000 ₺ olumsuzdur.',
            'B': 'Bütçe farkı 3.800 ₺ olumludur.',
            'C': 'GÜG toplam farkı 2.000 ₺ olumsuzdur.',
            'D': 'Verimlilik farkı 3.600 ₺ olumsuzdur.',
            'E': "Mamullere yüklenen standart GÜG 427.200 ₺'dir.",
        },
        'A',
        'Sabit oran 30, toplam oran 48 ₺/DİS; standart süre 8.700 DİS. Bütçe: 434.000 − (270.000 + 160.200) = 3.800 ₺ olumsuz. Verimlilik: 200 × 48 = 9.600 ₺ olumsuz. Kapasite: (9.000 − 8.900) × 30 = **3.000 ₺ olumsuz**. Toplam 16.400 ₺, yani 434.000 − 417.600. Sık yapılan hata, standart gideri fiili süreyle hesaplamaktır.',
        'Maliyet muhasebesi: GÜG üçlü fark analizi (MSUGT 7/A, 732-734)',
    ),
    '0028': patch(
        "Standart maliyet sistemini uygulayan bir işletme, dönem için 4.000 adet elektrikli ısıtıcı üretmeyi planlamış ancak 3.600 adet üretmiştir. Isıtıcı başına standart kullanım 2,5 kg sac, standart fiyat 48 ₺/kg'dır. Sac stokuna ait bilgiler şöyledir:\n\n| Bilgi | Miktar |\n|---|---|\n| Dönem başı sac stoku | 1.400 kg |\n| Dönemde satın alınan | 9.000 kg |\n| Dönem sonu sac stoku | 1.250 kg |\n\nKullanılan sacın fiili fiyatı 49 ₺/kg'dır. Fiyat farkı fiili kullanım miktarı, miktar farkı standart fiyat üzerinden hesaplanmaktadır.\n\nBuna göre direkt ilk madde ve malzeme miktar farkı aşağıdakilerden hangisidir?",
        {
            'A': '7.200 ₺ olumsuz',
            'B': '7.200 ₺ olumlu',
            'C': '9.150 ₺ olumsuz',
            'D': '40.800 ₺ olumlu',
            'E': '7.350 ₺ olumsuz',
        },
        'A',
        'Fiili kullanım = 1.400 + 9.000 − 1.250 = 9.150 kg. Standart miktar fiili üretime göre bulunur: 3.600 × 2,5 = 9.000 kg. Miktar farkı = (9.150 − 9.000) × 48 = **7.200 ₺ olumsuz**. Sık yapılan hata, standart miktarı planlanan 4.000 adede göre hesaplamaktır; bu durumda 850 kg tasarruf varmış gibi görünür.',
        'Maliyet muhasebesi: DİMM miktar farkı (MSUGT 7/A, 713)',
    ),
    '0029': patch(
        'Standart maliyet sistemini uygulayan bir işletme dönemde 4.500 adet su sayacı üretmiştir. Dönem başında ve sonunda yarı mamul yoktur. Direkt giderlere ait bilgiler şöyledir:\n\n| Bilgi | Malzeme | İşçilik |\n|---|---|---|\n| Standart miktar | 3 kg | 0,8 saat |\n| Standart fiyat | 40 ₺ | 110 ₺ |\n| Fiili miktar | 13.900 kg | 3.500 saat |\n| Fiili fiyat | 39 ₺ | 114 ₺ |\n\nStandart miktarlar bir adet sayaç içindir; fiyatlar kg ve saat başınadır.\n\nBuna göre malzeme ve işçilik farklarının toplamı ne kadardır ve yönü nedir?',
        {
            'A': '5.100 ₺ olumlu',
            'B': '900 ₺ olumsuz',
            'C': '5.100 ₺ olumsuz',
            'D': '100 ₺ olumsuz',
            'E': '5.000 ₺ olumsuz',
        },
        'C',
        'Malzeme: fiili 13.900 × 39 = 542.100 ₺, standart 4.500 × 3 × 40 = 540.000 ₺; fark 2.100 ₺ olumsuz. İşçilik: fiili 3.500 × 114 = 399.000 ₺, standart 4.500 × 0,8 × 110 = 396.000 ₺; fark 3.000 ₺ olumsuz. Toplam **5.100 ₺ olumsuz**. Yalnız fiyat ve ücret farklarını toplamak 100 ₺, yalnız miktar ve süre farklarını toplamak 5.000 ₺ verir; toplam fark ikisini de içerir.',
        'Maliyet muhasebesi: malzeme ve işçilik toplam farkı',
    ),
    '0030': patch(
        "Bir işletmede mamul başına standart direkt işçilik süresi 36 dakika, standart saat ücreti 20 ₺'dir. Dönemde 10.000 birim üretilmiş; toplam 369.000 dakika çalışılmış ve saat başına 19 ₺ ödenmiştir. Buna göre direkt işçilik toplam farkı aşağıdakilerden hangisidir?",
        {
            'A': '6.150 ₺ olumlu',
            'B': '3.150 ₺ olumsuz',
            'C': '9.150 ₺ olumsuz',
            'D': '3.150 ₺ olumlu',
            'E': '3.000 ₺ olumsuz',
        },
        'D',
        'Süreler saate çevrilir: standart 10.000 × 36 dk = 6.000 saat; fiili 369.000 dk = 6.150 saat. Fiili gider 6.150 × 19 = 116.850 ₺; standart gider 6.000 × 20 = 120.000 ₺. Toplam fark = **3.150 ₺ olumlu**. Ayrıştırma: ücret farkı (19 − 20) × 6.150 = 6.150 ₺ olumlu; süre farkı (6.150 − 6.000) × 20 = 3.000 ₺ olumsuz. Farklar ters yönlü olduğu için birbirini kısmen dengeler.',
        'Maliyet muhasebesi - standart maliyet (DİG farkları)',
    ),
    '0031': patch(
        'Standart maliyet yöntemini uygulayan bir işletmeye ait bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Olumsuz direkt ilk madde ve malzeme miktar farkı | 2.000.000 ₺ |\n| Toplam fiili tüketim | 15.000 kg |\n| Standart fiyat | 2.000 ₺/kg |\n| Standart miktar | 8 kg/mamul |\n\nBu bilgilere göre dönemde üretilen mamul miktarı kaç adettir?',
        {
            'A': '125',
            'B': '1.000',
            'C': '1.750',
            'D': '1.875',
            'E': '2.000',
        },
        'C',
        'Miktar farkı = (fiili miktar − standart miktar) × standart fiyat → 2.000.000 = (15.000 − SM) × 2.000 → 15.000 − SM = 1.000 → SM = 14.000 kg. Fark olumsuz olduğu için standart miktar fiiliden azdır. Üretim = 14.000 ÷ 8 = **1.750** adet.',
        'Maliyet muhasebesi - standart maliyet (tersine)',
    ),
    '0032': patch(
        "Standart maliyet sistemini uygulayan bir işletme genel üretim giderlerini (GÜG) direkt işçilik saati (DİS) esasına göre yüklemektedir. Döneme ait bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Normal kapasite | 5.000 DİS |\n| Bütçelenen sabit GÜG | 100.000 ₺ |\n| Değişken GÜG oranı | 12 ₺/DİS |\n| Birim başına standart süre | 2 DİS |\n| Dönemde üretilen | 2.200 birim |\n| Gerçekleşen süre | 4.600 DİS |\n| Fiili GÜG | 158.000 ₺ |\n\nFarklar üçlü analizle incelenmektedir: bütçe farkı fiili DİS'e göre esnek bütçeyle, verimlilik farkı standart GÜG yükleme oranıyla hesaplanmaktadır. Buna göre GÜG bütçe farkı aşağıdakilerden hangisidir?",
        {
            'A': '2.800 ₺ olumlu',
            'B': '17.200 ₺ olumsuz',
            'C': '2.000 ₺ olumlu',
            'D': '5.200 ₺ olumsuz',
            'E': '2.800 ₺ olumsuz',
        },
        'E',
        "Fiili DİS'e göre esnek bütçe = sabit 100.000 + değişken 12 × 4.600 = 155.200 ₺. Bütçe farkı = fiili 158.000 − 155.200 = **2.800 ₺ olumsuz**. Harcamanın, fiilen çalışılan saat için öngörülenden fazla olduğunu gösterir.",
        'Maliyet muhasebesi - standart maliyet (GÜG bütçe farkı)',
    ),
    '0033': patch(
        "Standart maliyet sistemini uygulayan ve elektrik panosu üreten bir işletme genel üretim giderlerini (GÜG) direkt işçilik saati (DİS) esasına göre yüklemektedir. Döneme ait bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Normal kapasite | 6.500 DİS |\n| Bütçelenen sabit GÜG | 195.000 ₺ |\n| Değişken GÜG oranı | 20 ₺/DİS |\n| Standart süre | 1,6 DİS/adet |\n| Üretilen pano | 3.900 adet |\n| Fiili süre | 6.300 DİS |\n| Fiili GÜG | 317.000 ₺ |\n\nBütçe farkı fiili DİS'e göre esnek bütçeyle, verimlilik farkı standart yükleme oranıyla, kapasite farkı ise normal ve fiili DİS arasındaki farkla hesaplanmaktadır.\n\nBuna göre aşağıdakilerden hangisi yanlıştır?",
        {
            'A': 'GÜG bütçe farkı 4.000 ₺ olumludur.',
            'B': 'GÜG kapasite farkı 7.800 ₺ olumsuzdur.',
            'C': 'GÜG verimlilik farkı 3.000 ₺ olumsuzdur.',
            'D': 'GÜG toplam farkı 5.000 ₺ olumsuzdur.',
            'E': "Mamullere yüklenen GÜG 312.000 ₺'dir.",
        },
        'B',
        'Sabit oran 30, toplam oran 50 ₺/DİS; standart süre 6.240 DİS. Kapasite farkı (6.500 − 6.300) × 30 = **6.000 ₺ olumsuzdur**; 7.800 ₺ standart süre kullanılınca çıkar. Bütçe: 317.000 − (195.000 + 126.000) = 4.000 ₺ olumlu. Verimlilik: 60 × 50 = 3.000 ₺ olumsuz. Yüklenen 6.240 × 50 = 312.000 ₺, toplam fark 5.000 ₺ olumsuz.',
        'Maliyet muhasebesi: GÜG farkları (MSUGT 7/A, 732-734)',
    ),
    '0034': patch(
        'Standart maliyet sistemini kullanan bir işletmede dönem sonunda fiili ve standart maliyetlerin karşılaştırılması sonucunda toplam fark 4.600 ₺ olumsuz olarak hesaplanmıştır. Farkların bir kısmı aşağıdaki tabloda verilmiştir; negatif değerler olumsuz farkı göstermektedir.\n\n| Fark | DİMM | Direkt işçilik | GÜG |\n|---|---|---|---|\n| Fiyat farkı | −8.000 |  |  |\n| Miktar farkı | 6.000 |  |  |\n| Ücret farkı |  | ? |  |\n| Zaman farkı |  | −7.000 |  |\n| Bütçe farkı |  |  | ? |\n| Verim farkı |  |  | 2.400 |\n| Kapasite farkı |  |  | −2.000 |\n| Toplam |  | −3.500 |  |\n\nBuna göre ücret farkı ve bütçe farkı sırasıyla aşağıdakilerin hangisinde doğru verilmiştir?',
        {
            'A': '3.500 ₺ olumlu ve 5.300 ₺ olumlu',
            'B': '3.500 ₺ olumlu ve 500 ₺ olumlu',
            'C': '3.500 ₺ olumsuz ve 500 ₺ olumsuz',
            'D': '3.500 ₺ olumlu ve 900 ₺ olumlu',
            'E': '10.500 ₺ olumsuz ve 500 ₺ olumlu',
        },
        'B',
        'DİG: toplam −3.500 = ücret + zaman (−7.000) → ücret = +3.500, yani **3.500 ₺ olumlu**. DİMM toplamı = −8.000 + 6.000 = −2.000. GÜG toplamı = genel toplam −4.600 − DİMM (−2.000) − DİG (−3.500) = +900. Bütçe = +900 − verim (+2.400) − kapasite (−2.000) = +500, yani **500 ₺ olumlu**.',
        'Maliyet muhasebesi - standart maliyet (farklar tablosu)',
    ),
    '0035': patch(
        "Standart maliyet yöntemini uygulayan bir üretim işletmesinin dönemin fiili direkt işçilik giderleri toplamı 900.000 ₺, standart direkt işçilik giderleri toplamı 860.000 ₺'dir. Bu giderlerle ilgili 30.000 ₺ olumlu ücret farkı ve 70.000 ₺ olumsuz süre farkı ortaya çıkmıştır. Buna göre dönem sonunda yapılacak kapanış kaydıyla ilgili aşağıdakilerden hangisi yanlıştır?",
        {
            'A': '721 Direkt İşçilik Giderleri Yansıtma hesabı 860.000 ₺ borçlandırılır.',
            'B': 'Kaydın borç ve alacak toplamı 930.000 ₺ olarak eşitlenir.',
            'C': '723 Direkt İşçilik Süre Farkları hesabı 70.000 ₺ borçlandırılır.',
            'D': '722 Direkt İşçilik Ücret Farkları hesabı 30.000 ₺ borçlandırılır.',
            'E': '720 Direkt İşçilik Giderleri hesabı 900.000 ₺ alacaklandırılır.',
        },
        'D',
        "Olumlu fark kapanış kaydında **alacak** tarafına yazılır; 722'nin 30.000 ₺ borçlandırılması yanlıştır. Doğru kayıt: 721 860.000 B, 723 70.000 B / 720 900.000 A, 722 30.000 A. Borç 930.000 = alacak 930.000 ₺.",
        'Maliyet muhasebesi - standart maliyet (kapanış kaydı)',
    ),
    '0036': patch(
        "Standart maliyet sistemini uygulayan ve dönem başı yarı mamulü bulunmayan bir işletmede dönemde 1.100 adet mamul tamamlanmış, 400 adet yarı mamul direkt işçilik açısından %50 tamamlanmış olarak kalmıştır. Standart süre 0,4 DİS/adet, standart ücret 25 ₺/DİS'tir. Dönemde 530 DİS çalışılmış ve saat başına 24 ₺ ödenmiştir. Buna göre direkt işçilik toplam farkı aşağıdakilerden hangisidir?",
        {
            'A': '280 ₺ olumsuz',
            'B': '2.280 ₺ olumlu',
            'C': '530 ₺ olumlu',
            'D': '280 ₺ olumlu',
            'E': '1.720 ₺ olumsuz',
        },
        'D',
        'Eşdeğer üretim = 1.100 + (400 × %50) = 1.300 adet; standart süre 1.300 × 0,4 = 520 DİS; standart gider 520 × 25 = 13.000 ₺. Fiili gider 530 × 24 = 12.720 ₺. Toplam fark = **280 ₺ olumlu** = ücret farkı 530 ₺ olumlu + süre farkı (530 − 520) × 25 = 250 ₺ olumsuz.',
        'Maliyet muhasebesi - standart maliyet (eşdeğer üretim)',
    ),
    '0037': patch(
        "Bir işletmenin standart maliyet kartı aşağıdaki gibidir:\n\n| Maliyet unsuru | Standart miktar | Standart fiyat |\n|---|---|---|\n| Direkt ilk madde ve malzeme | 2,5 kg | 40 ₺/kg |\n| Direkt işçilik | 1,2 DİS | 50 ₺/DİS |\n| Genel üretim gideri | 1,2 DİS | 35 ₺/DİS |\n\nBuna göre bir birim mamulün standart maliyeti kaç ₺'dir?",
        {
            'A': '125',
            'B': '160',
            'C': '195',
            'D': '202',
            'E': '244',
        },
        'D',
        'DİMM 2,5 × 40 = 100 ₺; direkt işçilik 1,2 × 50 = 60 ₺; GÜG 1,2 DİS × 35 = 42 ₺. Birim standart maliyet **202 ₺**. GÜG, yükleme esası olan DİS ile çarpılmadan toplanamaz.',
        'Maliyet muhasebesi - standart maliyet kartı',
    ),
    '0038': patch(
        'Standart maliyet sistemini uygulayan bir işletmede standart direkt işçilik saat ücreti 150 ₺/DİS, standart süre 0,8 DİS/adettir. 2.500 adet mamulün üretildiği dönemde 2.100 DİS çalışılmış ve direkt işçilik gideri olarak 310.800 ₺ ödenmiştir. Buna göre direkt işçilik süre farkı ve yönü aşağıdakilerden hangisidir?',
        {
            'A': '15.000 ₺ olumlu',
            'B': '14.800 ₺ olumsuz',
            'C': '15.000 ₺ olumsuz',
            'D': '4.200 ₺ olumlu',
            'E': '10.800 ₺ olumsuz',
        },
        'C',
        'Standart süre = 2.500 × 0,8 = 2.000 DİS. Süre farkı = (2.100 − 2.000) × standart ücret 150 = **15.000 ₺ olumsuz**. Fiili ücret (310.800 ÷ 2.100 = 148 ₺) yalnız ücret farkında kullanılır: (148 − 150) × 2.100 = 4.200 ₺ olumlu.',
        'Maliyet muhasebesi - standart maliyet (DİG süre farkı)',
    ),
    '0039': patch(
        "Bir işletmede K mamulünün bir kg'ını üretmek için standart olarak 3 direkt işçilik saati (DİS) harcanacağı ve standart saat ücretinin 20 ₺ olacağı planlanmıştır. Ay içinde üretilen 9.000 kg K mamulü için 28.000 DİS harcanmış, gerçekleşen direkt işçilik gideri 574.000 ₺ olmuştur. Buna göre direkt işçilik süre farkı kaç ₺'dir?",
        {
            'A': '14.000',
            'B': '20.000',
            'C': '20.500',
            'D': '34.000',
            'E': '380.000',
        },
        'B',
        'Standart süre = 9.000 × 3 = 27.000 DİS. Süre farkı = (28.000 − 27.000) × standart ücret 20 = **20.000 ₺** (olumsuz). Fiili ücret 20,50 ₺ yalnız ücret farkında kullanılır (14.000 ₺ olumsuz).',
        'Maliyet muhasebesi - standart maliyet (DİG süre farkı)',
    ),
    '0040': patch(
        'Standart maliyet sisteminin muhasebeleştirilmesiyle ilgili aşağıdaki ifadelerden hangileri doğrudur?\n\nI. Olumlu fark veren fark hesapları, gider ve yansıtma hesaplarının kapanış kaydında borçlandırılır.\n\nII. Olumlu fark veren fark hesapları, gider ve yansıtma hesaplarının kapanış kaydında alacaklandırılır.\n\nIII. Olumsuz fark veren fark hesapları, gider ve yansıtma hesaplarının kapanış kaydında borçlandırılır.',
        {
            'A': 'I, II ve III',
            'B': 'Yalnız II',
            'C': 'I ve III',
            'D': 'II ve III',
            'E': 'Yalnız I',
        },
        'D',
        'Kapanışta yansıtma hesabı standart tutarla borçlandırılır, gider hesabı fiili tutarla alacaklandırılır. Fiili standarttan büyükse (olumsuz fark) eksik kalan borç tarafı fark hesabının **borcuyla** (III doğru), fiili standarttan küçükse (olumlu fark) eksik kalan alacak tarafı fark hesabının **alacağıyla** (II doğru) tamamlanır. **I yanlıştır.** Doğru cevap **II ve III**.',
        'Maliyet muhasebesi - standart maliyet (kapanış kaydı)',
    ),
    '0041': patch(
        "Standart maliyet sistemini uygulayan ve kamp çadırı üreten bir işletmede dönemin fiili üretim giderleri 752.000 ₺, maliyetlere yüklenen standart giderler 800.000 ₺'dir. Dönemin net satışları 900.000 ₺'dir. Farklar dağıtılmadan önce hesapların borç bakiyeleri şöyledir:\n\n| Hesap | Tutar (₺) |\n|---|---|\n| 151 Yarı Mamuller – Üretim | 80.000 |\n| 152 Mamuller | 160.000 |\n| 620 Satılan Mamuller Maliyeti | 560.000 |\n\nİşletme toplam farkı bu üç hesaba bakiyeleri oranında dağıtmıştır.\n\nFarkın tamamı yalnız 620 hesabına aktarılsaydı brüt satış kârı, yapılan dağıtıma göre nasıl değişirdi?",
        {
            'A': '33.600 ₺ artardı',
            'B': '14.400 ₺ azalırdı',
            'C': '33.600 ₺ azalırdı',
            'D': '48.000 ₺ artardı',
            'E': '14.400 ₺ artardı',
        },
        'E',
        "Toplam fark 800.000 − 752.000 = 48.000 ₺ olumludur. Dağıtımda 620'nin payı 560.000 ÷ 800.000 = %70, yani 33.600 ₺'dir. Farkın tamamı 620'ye aktarılsaydı satışların maliyeti 48.000 − 33.600 = 14.400 ₺ daha azalır, brüt kâr **14.400 ₺ artardı**. Sık yapılan hata, dağıtımla zaten verilen 33.600 ₺'yi düşmemektir.",
        'Maliyet muhasebesi: farkların dağıtımının kâra etkisi (MSUGT 7/A; TMS 2 p.21)',
    ),
    '0042': patch(
        "Standart maliyet sistemini uygulayan bir işletmede dönemin fiili direkt ilk madde ve malzeme gideri 520.000 ₺, direkt işçilik gideri 310.000 ₺, genel üretim gideri 268.000 ₺ ve pazarlama satış dağıtım gideri 45.000 ₺'dir. Dönem sonunda hesaplanan farklar şöyledir:\n\n| Fark | Tutar |\n|---|---|\n| Fiyat farkı | 12.000 ₺ olumsuz |\n| Miktar farkı | 7.000 ₺ olumlu |\n| Ücret farkı | 9.000 ₺ olumsuz |\n| Süre farkı | 6.000 ₺ olumsuz |\n| Bütçe farkı | 4.000 ₺ olumlu |\n| Verimlilik farkı | 3.000 ₺ olumsuz |\n| Kapasite farkı | 11.000 ₺ olumsuz |\n\nBuna göre dönemde mamul maliyetlerine yüklenen standart üretim gideri toplamı kaç ₺'dir?",
        {
            'A': '1.046.000',
            'B': '1.057.000',
            'C': '1.068.000',
            'D': '1.098.000',
            'E': '1.113.000',
        },
        'C',
        'Fiili üretim gideri = 520.000 + 310.000 + 268.000 = 1.098.000 ₺; pazarlama gideri dönem gideridir. Olumsuz farklar 41.000, olumlu farklar 11.000 ₺; net fark 30.000 ₺ olumsuzdur. Olumsuz fark fiilinin standardı aşan kısmıdır: 1.098.000 − 30.000 = **1.068.000 ₺**. Sık yapılan hata, olumlu farkları da fiili giderden düşmektir.',
        'Maliyet muhasebesi: yüklenen standart gider (MSUGT 7/A, 711-721-731)',
    ),
    '0043': patch(
        "Deri çanta üreten bir işletme standart maliyet sistemini uygulamaktadır. Bir çanta için standart direkt işçilik süresi 3 saattir. Dönemde 1.800 çanta üretilmiş olup dönem başı ve sonunda yarı mamul yoktur. Direkt işçiliğe ait diğer bilgiler şöyledir:\n\n| Bilgi | Tutar |\n|---|---|\n| Fiili direkt işçilik gideri | 436.800 ₺ |\n| Direkt işçilik toplam farkı | 4.800 ₺ olumsuz |\n| Direkt işçilik ücret farkı | 20.800 ₺ olumsuz |\n\nÜcret farkı fiili süre, süre farkı standart ücret üzerinden hesaplanmaktadır.\n\nBuna göre dönemde ödenen fiili saat ücreti kaç ₺'dir?",
        {
            'A': '76',
            'B': '80',
            'C': '80,89',
            'D': '83,85',
            'E': '84',
        },
        'E',
        "Standart gider = 436.800 − 4.800 = 432.000 ₺; standart süre 5.400 saat, standart ücret 80 ₺'dir. Fiili sürenin standart ücretle tutarı 436.800 − 20.800 = 416.000 ₺, fiili süre 416.000 ÷ 80 = 5.200 saattir. Fiili ücret = 436.800 ÷ 5.200 = **84 ₺**. Sık yapılan hata, ücret farkını fiili süre yerine standart süreye bölmektir.",
        'Maliyet muhasebesi: farktan fiili ücreti bulma (MSUGT 7/A, 722-723)',
    ),
    '0044': patch(
        "Bir imalatçıda mamul başına malzeme standardı 4 kg olup standart fiyat 15 ₺/kg'dır. Dönem boyunca 1.500 birim imal edilmiş, depo kayıtlarına göre 6.300 kg malzeme çıkışı yapılmış ve malzeme kg başına 14 ₺'ye temin edilmiştir. Standart maliyet ile fiili maliyet karşılaştırıldığında ortaya çıkan net sapma ne kadardır ve yönü nedir?",
        {
            'A': '10.800 ₺ olumlu',
            'B': '1.800 ₺ olumlu',
            'C': '6.300 ₺ olumlu',
            'D': '4.500 ₺ olumsuz',
            'E': '1.800 ₺ olumsuz',
        },
        'B',
        'Standart maliyet = 1.500 × 4 × 15 = 90.000 ₺; fiili maliyet = 6.300 × 14 = 88.200 ₺. Toplam sapma = 88.200 − 90.000 = **1.800 ₺ olumlu**. (Kontrol: 6.300 ₺ olumlu fiyat + 4.500 ₺ olumsuz miktar = 1.800 ₺ olumlu.)',
        'Maliyet muhasebesi - standart maliyet ve sapma analizi (çok adımlı)',
    ),
    '0045': patch(
        'Fiyat sapmasını üretimde kullanılan miktar üzerinden hesaplayan bir işletmenin direkt ilk madde ve malzeme (DİMM) sapmalarıyla ilgili aşağıdaki ifadelerden hangileri doğrudur?\n\nI. Fiili fiyat standart fiyatın altında kalırsa fiyat sapması olumludur.\n\nII. Kullanılan miktar, fiili üretimin standart miktarını aşarsa miktar sapması olumsuzdur.\n\nIII. Toplam DİMM sapması, fiili DİMM gideri ile fiili üretimin standart DİMM gideri arasındaki farktır.',
        {
            'A': 'II ve III',
            'B': 'Yalnız I',
            'C': 'I ve II',
            'D': 'I, II ve III',
            'E': 'I ve III',
        },
        'D',
        'Üçü de doğrudur. **I**: malzeme standarttan ucuza alındığında gider azalır, fark olumludur. **II**: fazla kullanım gideri artırır, fark olumsuzdur. **III**: fiyat sapması (fiili fiyat − standart fiyat) × kullanılan miktar, miktar sapması (kullanılan − standart miktar) × standart fiyattır; ikisinin toplamı fiili gider ile standart gider arasındaki farkı verir. Doğru cevap **I, II ve III**.',
        'Maliyet muhasebesi: DİMM sapmaları',
    ),
    '0046': patch(
        "Standart maliyet sistemini uygulayan bir işletme çelik raf üretmektedir. Direkt ilk madde ve malzemeye (DİMM) ait dönem bilgileri şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Üretilen raf | 3.000 adet |\n| Standart kullanım | 4 kg/adet |\n| Standart fiyat | 75 ₺/kg |\n| Miktar farkı | 30.000 ₺ olumsuz |\n| DİMM toplam farkı | 7.200 ₺ olumlu |\n\nMiktar farkı standart fiyat, fiyat farkı ise fiili kullanım miktarı üzerinden hesaplanmaktadır. Dönem başı ve dönem sonunda yarı mamul yoktur.\n\nBuna göre dönemde kullanılan malzemenin fiili fiyatı kaç ₺/kg'dır?",
        {
            'A': '71,90',
            'B': '72',
            'C': '73,10',
            'D': '74,40',
            'E': '78',
        },
        'B',
        "Standart miktar 12.000 kg'dır. Miktar farkı 30.000 ÷ 75 = 400 kg fazla kullanımı gösterir; fiili miktar 12.400 kg. Toplam 7.200 ₺ olumlu olduğuna göre fiyat farkı 7.200 + 30.000 = 37.200 ₺ olumludur. Kg başına 37.200 ÷ 12.400 = 3 ₺; fiili fiyat 75 − 3 = **72 ₺**. Sık yapılan hata, farkı standart miktara bölmektir.",
        'Maliyet muhasebesi: farktan fiili fiyatı bulma (MSUGT 7/A, 712-713)',
    ),
    '0047': patch(
        'Standart maliyet sistemini uygulayan ve kol saati kutusu üreten bir işletme, ay sonunda 720 ile 721 numaralı hesapları karşılıklı kapatmakta, farkları aynı kayıtta 722 ve 723 numaralı hesaplara almaktadır. Direkt işçiliğe ait bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Üretilen kutu | 3.200 adet |\n| Standart süre | 0,75 saat/adet |\n| Standart ücret | 90 ₺/saat |\n| Fiili süre | 2.350 saat |\n| Fiili gider | 218.550 ₺ |\n\nÜcret farkı fiili süre, süre farkı standart ücret üzerinden hesaplanmaktadır. Yarı mamul yoktur.\n\nBuna göre 720 ve 721 numaralı hesapları kapatan bu kayıtla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': '723 Direkt İşçilik Süre Farkları hesabı 4.500 ₺ alacaklandırılır.',
            'B': '722 Direkt İşçilik Ücret Farkları hesabı 7.050 ₺ alacaklandırılır.',
            'C': '722 Direkt İşçilik Ücret Farkları hesabı 7.200 ₺ borçlandırılır.',
            'D': '721 Direkt İşçilik Giderleri Yansıtma hesabı 218.550 ₺ borçlandırılır.',
            'E': '720 Direkt İşçilik Giderleri hesabı 216.000 ₺ alacaklandırılır.',
        },
        'A',
        "Standart süre 2.400 saat, standart gider 216.000 ₺'dir. Fiili ücret 218.550 ÷ 2.350 = 93 ₺; ücret farkı 3 × 2.350 = 7.050 ₺ olumsuz. Süre farkı 50 × 90 = 4.500 ₺ olumlu. Kayıtta 721 216.000 ve 722 7.050 ₺ borçlanır; 720 218.550 ve **723 4.500 ₺ alacaklanır**. Sık yapılan hata, 720 ile 721'in tutarlarını karıştırmaktır.",
        'Maliyet muhasebesi: işçilik kapanış kaydı (MSUGT 7/A, 720-723)',
    ),
    '0048': patch(
        "Standart maliyet sistemini uygulayan ve aylık raporlama yapan bir işletme bahçe hortumu üretmektedir. Direkt ilk madde ve malzeme (DİMM) hesapları için ay sonunda yapılan kapanış kaydının tutarları aşağıdadır; 711 hesabının tutarı okunamamaktadır:\n\n| Hesap | Borç (₺) | Alacak (₺) |\n|---|---|---|\n| 711 | ? |  |\n| 712 | 18.000 |  |\n| 710 |  | 642.000 |\n| 713 |  | 26.000 |\n\n710 DİMM giderleri, 711 yansıtma, 712 fiyat farkı, 713 miktar farkı hesabıdır. Standart fiyat 52 ₺/kg'dır. Fiyat farkı fiili miktar, miktar farkı standart fiyat üzerinden hesaplanmaktadır.\n\nBuna göre ayda kullanılan malzemenin fiili fiyatı kaç ₺/kg'dır?",
        {
            'A': '50,50',
            'B': '51,36',
            'C': '53,44',
            'D': '53,50',
            'E': '54,17',
        },
        'D',
        "711'in borcu = 642.000 + 26.000 − 18.000 = 650.000 ₺; standart miktar 650.000 ÷ 52 = 12.500 kg. 713 alacaklandığı için miktar farkı olumludur: 26.000 ÷ 52 = 500 kg az kullanılmıştır, fiili miktar 12.000 kg. Fiili fiyat = 642.000 ÷ 12.000 = **53,50 ₺**. Sık yapılan hata, fiili gideri standart miktara bölmektir.",
        'Maliyet muhasebesi: kapanış kaydından yorum (MSUGT 7/A, 710-713)',
    ),
    '0049': patch(
        "Standart maliyet sistemini uygulayan bir işletme bakır boru üretmektedir. Bir boruda kalması gereken net bakır 4 kg'dır. Üretime verilen bakırın %20'si işleme sırasında kaçınılmaz olarak fire olmakta, standart kullanım miktarı bu fireyi de kapsamaktadır. Döneme ait bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Üretilen boru | 1.600 adet |\n| Standart fiyat | 36 ₺/kg |\n| Fiili kullanım | 8.250 kg |\n| Fiili bakır gideri | 292.875 ₺ |\n\nMiktar farkı standart fiyat üzerinden hesaplanmaktadır.\n\nBuna göre direkt ilk madde ve malzeme miktar farkı aşağıdakilerden hangisidir?",
        {
            'A': '8.875 ₺ olumsuz',
            'B': '9.000 ₺ olumlu',
            'C': '20.520 ₺ olumsuz',
            'D': '66.600 ₺ olumsuz',
            'E': '9.000 ₺ olumsuz',
        },
        'E',
        "Net 4 kg, üretime verilen bakırın %80'idir; standart kullanım 4 ÷ 0,80 = 5 kg/adet. Standart miktar 1.600 × 5 = 8.000 kg. Miktar farkı = (8.250 − 8.000) × 36 = **9.000 ₺ olumsuz**; fazla kullanım maliyeti artırır. Sık yapılan hata, fireyi net miktarın %20'si alıp standardı 4,8 kg bulmaktır.",
        'Maliyet muhasebesi: fireli standart miktar (MSUGT 7/A, 713)',
    ),
    '0050': patch(
        'Standart maliyet sistemini uygulayan ve boya kutusu üreten bir işletme, dönem sonunda 710 ile 711 numaralı hesapları karşılıklı kapatmakta, farkları aynı kayıtta 712 ve 713 numaralı hesaplara almaktadır. Direkt ilk madde ve malzemeye (DİMM) ait bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Üretilen kutu | 8.000 adet |\n| Standart kullanım | 2,5 kg/adet |\n| Standart fiyat | 90 ₺/kg |\n| Fiili kullanım | 19.400 kg |\n| Fiili gider | 1.804.200 ₺ |\n\nFiyat farkı fiili kullanım miktarı, miktar farkı standart fiyat üzerinden hesaplanmaktadır. Yarı mamul yoktur.\n\nBuna göre bu kayıtla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': '711 numaralı DİMM yansıtma hesabı 1.804.200 ₺ borçlandırılır.',
            'B': '712 numaralı DİMM fiyat farkı hesabı 58.200 ₺ alacaklandırılır.',
            'C': '710 numaralı DİMM giderleri hesabı 1.800.000 ₺ alacaklandırılır.',
            'D': '713 numaralı DİMM miktar farkı hesabı 54.000 ₺ alacaklandırılır.',
            'E': '713 numaralı DİMM miktar farkı hesabı 55.800 ₺ borçlandırılır.',
        },
        'D',
        "Standart miktar 20.000 kg, standart gider 1.800.000 ₺'dir. Fiili fiyat 1.804.200 ÷ 19.400 = 93 ₺; fiyat farkı 3 × 19.400 = 58.200 ₺ olumsuz. Miktar farkı 600 × 90 = 54.000 ₺ olumlu. Kayıtta 711 1.800.000 ₺ ve 712 58.200 ₺ borçlanır; 710 1.804.200 ₺ ve **713 54.000 ₺ alacaklanır**. İki taraf da 1.858.200 ₺'dir. Olumlu fark alacak, olumsuz fark borç tarafına yazılır.",
        'Maliyet muhasebesi: DİMM kapanış kaydı (MSUGT 7/A, 710-713)',
    ),
    '0051': patch(
        'Standart maliyet sistemini uygulayan bir işletme ofis koltuğu üretmektedir. Dönem başında ve sonunda yarı mamul yoktur. Direkt işçiliğe ait dönem bilgileri şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Standart süre | 2,5 saat/adet |\n| Standart ücret | 64 ₺/saat |\n| Fiili süre | 18.900 saat |\n| Fiili gider | 1.247.400 ₺ |\n| Süre farkı | 38.400 ₺ olumlu |\n\nÜcret farkı fiili süre, süre farkı ise standart ücret üzerinden hesaplanmaktadır. Dönemde üretilen koltuk sayısı kayıtlarda bulunamamıştır.\n\nBuna göre dönemde kaç koltuk üretilmiştir?',
        {
            'A': '7.320',
            'B': '7.560',
            'C': '7.800',
            'D': '8.160',
            'E': '19.500',
        },
        'C',
        'Süre farkı standart ücretle hesaplandığından 38.400 ÷ 64 = 600 saattir. Fark olumlu olduğu için fiili süre standart süreden kısadır: standart süre 18.900 + 600 = 19.500 saat. Üretim 19.500 ÷ 2,5 = **7.800 adet**. Farkın yönünü ters alıp 600 saati düşmek 7.320 adet verir. Fiili gider ücret farkı için gereklidir, bu soruda kullanılmaz.',
        'Maliyet muhasebesi: direkt işçilik süre farkı',
    ),
    '0052': patch(
        "Standart maliyet sistemini kullanan bir işletmede dönemde 2.000 adet mamulün üretimi tamamlanmıştır. Mamul başına standart direkt ilk madde miktarı 6 kg'dır. Dönemde kg'ı 18 ₺'den 13.000 kg direkt ilk madde tüketilmiş ve 20.000 ₺ olumsuz miktar farkı hesaplanmıştır. Buna göre mamullerin tamamı için yüklenmesi gereken standart direkt ilk madde ve malzeme gideri kaç ₺'dir?",
        {
            'A': '214.000',
            'B': '216.000',
            'C': '234.000',
            'D': '240.000',
            'E': '260.000',
        },
        'D',
        'Standart miktar = 2.000 × 6 = 12.000 kg. Miktar farkı (13.000 − 12.000) × SF = 20.000 → SF = 20.000 ÷ 1.000 = 20 ₺/kg. Standart gider = 12.000 kg × 20 = **240.000 ₺**. Fiili fiyat (18 ₺) standart gideri belirlemez.',
        'Maliyet muhasebesi - standart maliyet (tersine)',
    ),
    '0053': patch(
        "Bir fabrikada genel üretim giderleri direkt işçilik saati esasına göre mamullere yüklenmektedir. 6.000 DİS olarak belirlenen normal kapasite için sabit GÜG bütçesi 150.000 ₺, değişken GÜG oranı ise saat başına 10 ₺'dir. Mamul başına standart süre 3 DİS'tir. Dönemde 1.500 birim mamul üretilmiş, 4.800 DİS çalışılmış ve 205.000 ₺ fiili genel üretim gideri oluşmuştur. Üçlü analizde bütçe farkı fiili DİS'e göre esnek bütçeyle, verimlilik farkı standart yükleme oranıyla bulunmaktadır. Buna göre kapasite farkının tutarı ve yönü aşağıdakilerden hangisidir?",
        {
            'A': '47.500 ₺ olumsuz',
            'B': '30.000 ₺ olumsuz',
            'C': '30.000 ₺ olumlu',
            'D': '10.500 ₺ olumsuz',
            'E': '37.500 ₺ olumsuz',
        },
        'B',
        'Standart yükleme oranı = sabit oran 150.000 ÷ 6.000 = 25 + değişken 10 = 35 ₺/DİS. Esnek bütçe (fiili DİS) = 150.000 + 10 × 4.800 = 198.000 ₺. Kapasite farkı = 198.000 − (4.800 × 35 = 168.000) = **30.000 ₺ olumsuz**. Aynı sonuç: kullanılmayan kapasite (6.000 − 4.800) × sabit oran 25 = 30.000 ₺.',
        'Maliyet muhasebesi - standart maliyet (GÜG kapasite farkı)',
    ),
    '0054': patch(
        "Standart maliyet sistemini uygulayan bir işletme genel üretim giderlerini (GÜG) direkt işçilik saati (DİS) esasına göre yüklemektedir. Döneme ait bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Normal kapasite | 8.000 DİS |\n| Bütçelenen sabit GÜG | 160.000 ₺ |\n| Değişken GÜG oranı | 15 ₺/DİS |\n| Birim başına standart süre | 3 DİS |\n| Dönemde üretilen | 2.400 birim |\n| Gerçekleşen süre | 7.500 DİS |\n| Fiili GÜG | 268.000 ₺ |\n\nFarklar üçlü analizle incelenmektedir: bütçe farkı fiili DİS'e göre esnek bütçeyle, verimlilik farkı standart GÜG yükleme oranıyla hesaplanmaktadır. Dönem sonunda 730 ve 731 hesapları farklar ayrıştırılarak birbirine kapatılmaktadır. Buna göre kapanış kaydıyla ilgili aşağıdakilerden hangisi doğrudur?",
        {
            'A': '731 Genel Üretim Giderleri Yansıtma hesabı 252.000 ₺ borçlandırılır.',
            'B': '732 GÜG Bütçe Farkları hesabı 4.500 ₺ borçlandırılır.',
            'C': '734 GÜG Kapasite Farkları hesabı 10.000 ₺ alacaklandırılır.',
            'D': '731 Genel Üretim Giderleri Yansıtma hesabı 268.000 ₺ borçlandırılır.',
            'E': '733 GÜG Verimlilik Farkları hesabı 10.500 ₺ alacaklandırılır.',
        },
        'A',
        "Standart oran = 160.000 ÷ 8.000 + 15 = 35 ₺/DİS; yüklenen GÜG = 2.400 × 3 × 35 = 252.000 ₺ (731'in alacağında birikmiştir, kapanışta borçlandırılır). Bütçe farkı = 268.000 − (160.000 + 15 × 7.500) = −4.500 ₺, olumlu (732 alacak). Verimlilik farkı = (7.500 − 7.200) × 35 = 10.500 ₺ olumsuz (733 borç). Kapasite farkı = (8.000 − 7.500) × 20 = 10.000 ₺ olumsuz (734 borç). 730 268.000 ₺ alacaklandırılır. Sağlama: 252.000 − 4.500 + 10.500 + 10.000 = 268.000 ₺.",
        'Maliyet muhasebesi - standart maliyet (kapanış kaydı)',
    ),
    '0055': patch(
        'Aylık raporlama yapan ve standart maliyet yöntemini uygulayan bir işletme direkt işçilik giderleriyle ilgili aşağıdaki kapanış kaydını yapmıştır:\n\n| Hesap | Borç (₺) | Alacak (₺) |\n|---|---|---|\n| 721 Direkt İşçilik Giderleri Yansıtma | 480.000 |  |\n| 722 Direkt İşçilik Ücret Farkları | 36.000 |  |\n| 720 Direkt İşçilik Giderleri |  | 500.000 |\n| 723 Direkt İşçilik Süre Farkları |  | 16.000 |\n\nBuna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Fiili direkt işçilik gideri 480.000 ₺ olup toplam fark 20.000 ₺ olumludur.',
            'B': 'Ücret farkı 36.000 ₺ olumlu, süre farkı 16.000 ₺ olumsuzdur.',
            'C': 'Fiili direkt işçilik gideri 500.000 ₺ olup süre farkı 16.000 ₺ olumludur.',
            'D': 'Toplam direkt işçilik farkı 52.000 ₺ olumsuz olarak gerçekleşmiştir.',
            'E': 'Standart direkt işçilik gideri 500.000 ₺ olup ücret farkı 36.000 ₺ olumsuzdur.',
        },
        'C',
        '720 fiili gideri taşır ve kapanışta alacaklandırılır: fiili gider 500.000 ₺. 721 standart gideri (480.000 ₺) gösterir. Olumsuz farklar borç, olumlu farklar alacak tarafına yazılır: 722 ücret farkı 36.000 ₺ olumsuz, 723 süre farkı **16.000 ₺ olumlu**. Toplam fark = 500.000 − 480.000 = 20.000 ₺ olumsuz (= 36.000 − 16.000).',
        'Maliyet muhasebesi - standart maliyet (kapanış kaydı)',
    ),
    '0056': patch(
        'Tek mamul üreten ve dönem başı yarı mamulü bulunmayan bir işletmede dönemde 900 adet mamul tamamlanmış, 300 adet yarı mamul olarak kalmıştır. Yarı mamuller direkt işçilik açısından %40 tamamlanmıştır. Direkt işçiliğe ilişkin veriler şöyledir:\n\n| Veri | Değer |\n|---|---|\n| Standart süre | 0,5 DİS/adet |\n| Standart ücret | 20 ₺/DİS |\n| Fiili ücret | 22 ₺/DİS |\n| Fiili süre | 540 DİS |\n\nBuna göre direkt işçilik süre farkı aşağıdakilerden hangisidir?',
        {
            'A': '600 ₺ olumlu',
            'B': '1.800 ₺ olumsuz',
            'C': '660 ₺ olumsuz',
            'D': '600 ₺ olumsuz',
            'E': '1.200 ₺ olumlu',
        },
        'D',
        'Standart süre fiili üretimin **eşdeğeri** üzerinden bulunur: 900 + (300 × %40) = 1.020 eşdeğer adet × 0,5 = 510 DİS. Süre farkı = (540 − 510) × 20 = **600 ₺ olumsuz**. Yarı mamulü tam saymak (600 DİS) ya da hiç saymamak (450 DİS) standart süreyi bozar.',
        'Maliyet muhasebesi - standart maliyet (eşdeğer üretim)',
    ),
    '0057': patch(
        "Bir işletmenin standart maliyet kartı aşağıdaki gibidir:\n\n| Maliyet unsuru | Standart miktar | Standart fiyat |\n|---|---|---|\n| Direkt ilk madde ve malzeme | 2,5 kg | 40 ₺/kg |\n| Direkt işçilik | 1,2 DİS | 50 ₺/DİS |\n| Genel üretim gideri | 1,2 DİS | 35 ₺/DİS |\n\nDönemde 3.000 birim mamul üretilmiş, kg'ı 42 ₺'den 7.800 kg direkt ilk madde kullanılmıştır. Buna göre direkt ilk madde miktar farkı aşağıdakilerden hangisidir?",
        {
            'A': '12.000 ₺ olumsuz',
            'B': '12.600 ₺ olumsuz',
            'C': '27.600 ₺ olumsuz',
            'D': '15.600 ₺ olumsuz',
            'E': '12.000 ₺ olumlu',
        },
        'A',
        'Standart miktar = 3.000 × 2,5 = 7.500 kg. Miktar farkı = (7.800 − 7.500) × standart fiyat 40 = **12.000 ₺ olumsuz**. Fiyat farkı ayrıca (42 − 40) × 7.800 = 15.600 ₺ olumsuzdur.',
        'Maliyet muhasebesi - standart maliyet (DİMM farkları)',
    ),
    '0058': patch(
        "Standart maliyet sistemini kullanan bir işletme dönemde 4.000 birim mamul üretmiştir. Mamulde kullanılan hammaddenin standart tüketimi birim başına 5 kg, standart fiyatı kg başına 14 ₺'dir. Dönemde 21.000 kg hammadde kullanılmış ve hammadde maliyeti 283.500 ₺ olarak gerçekleşmiştir. Buna göre direkt ilk madde ve malzeme fiyat farkı ve yönü aşağıdakilerden hangisidir?",
        {
            'A': '3.500 ₺ olumsuz',
            'B': '10.500 ₺ olumsuz',
            'C': '10.500 ₺ olumlu',
            'D': '14.000 ₺ olumsuz',
            'E': '10.000 ₺ olumlu',
        },
        'C',
        'Fiili fiyat = 283.500 ÷ 21.000 = 13,50 ₺/kg. Fiyat farkı = (13,50 − 14) × fiili miktar 21.000 = **10.500 ₺ olumlu** (hammadde standarttan ucuza alınmış). Miktar farkı ise (21.000 − 20.000) × 14 = 14.000 ₺ olumsuzdur.',
        'Maliyet muhasebesi - standart maliyet (DİMM fiyat farkı)',
    ),
    '0059': patch(
        "Standart maliyet sistemini uygulayan bir işletmede birim başına standart direkt işçilik süresi 2 saat, standart saat ücreti 45 ₺'dir. Dönemde 5.000 birim mamul üretilmiş ve 18.000 ₺ olumlu direkt işçilik süre farkı hesaplanmıştır. Buna göre dönemde fiilen çalışılan süre kaç saattir?",
        {
            'A': '400',
            'B': '9.200',
            'C': '9.600',
            'D': '10.000',
            'E': '10.400',
        },
        'C',
        'Standart süre = 5.000 × 2 = 10.000 saat. Süre farkı = (fiili − standart) × standart ücret → −18.000 = (x − 10.000) × 45 → x − 10.000 = −400 → x = **9.600** saat. Fark olumlu olduğundan standarttan az çalışılmıştır.',
        'Maliyet muhasebesi - standart maliyet (tersine)',
    ),
    '0060': patch(
        'Genel üretim gideri farklarının üçlü analizi ile ilgili aşağıdaki ifadelerden hangileri doğrudur?\n\nI. Kapasite farkı, fiili çalışılan süre ile fiili üretim için izin verilen standart süre arasındaki farktan doğar.\n\nII. Bütçe farkı, fiili GÜG ile fiili faaliyet düzeyine göre hazırlanan esnek bütçe arasındaki farktır.\n\nIII. Verimlilik farkı, normal kapasite ile fiilen kullanılan kapasite arasındaki farktan doğar.',
        {
            'A': 'I ve III',
            'B': 'Yalnız I',
            'C': 'I, II ve III',
            'D': 'Yalnız II',
            'E': 'II ve III',
        },
        'D',
        '**II doğrudur:** bütçe (harcama) farkı fiili GÜG ile fiili faaliyet düzeyindeki esnek bütçe arasındaki farktır. **I ve III yer değiştirmiştir:** fiili süre ile standart süre arasındaki farktan doğan **verimlilik** farkıdır; normal kapasite ile fiili kapasite arasındaki farktan doğan ise **kapasite** farkıdır. Doğru cevap **Yalnız II**.',
        'Maliyet muhasebesi - standart maliyet (GÜG farkları)',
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
    print(f"1 paket / {len(PATCHES)} soru ('Standart Maliyet' yapisal kalibrasyon) iki repoda dogrulandi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
