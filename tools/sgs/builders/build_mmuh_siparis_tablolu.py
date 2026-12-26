#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Siparis Maliyeti — YAPISAL kalibrasyon (kalip kok -> kural uygulamasi).

Hukuk ailesi yapisal kalibrasyon turu. Paketin 60 sorusunun TAMAMI yeniden
yazildi. tools/sgs/yapisal_pipeline.py ile uretildi.

Maliyet muhasebesi tablolu tur. Gercek sinavin 20 siparis sorusu cok siparisli tablolar, iki gider yerinde farkli yukleme esasi, puantajdan direkt iscilik ayrimi, donem basi yari mamullu siparisler ve tahmini yukleme farki soruyor; eski paketin tamami tek siparisli ve kisa kokluydu (medyan 169). 30 soru korundu; 30 yeni soru her biri kendi verisiyle: DIMM/DIG/MS/DIS esasli fiili dagitim, tahmini yukleme + fiili dagitim farki, bolum yuzdeleri, Pres/Montaj ve Kesim/Dikim iki gider yeri, fiili GUG kalemleri (endirekt iscilik dahil), tek sipariste iki urun, puantaj, DBYM'li siparis, ters hesap (GUG/DIG orani), 151/152/620 akisi, onemli farkin dagitimi, bolum orani ile fabrika geneli oran, malzeme iadesi, musteri kaynakli fazla mesai, bozuk birim hurda degeri, satis fiyatinin kar marjindan hesabi. Tutarlar Fraction ile hesaplandi.

IKI KAPI: §5 boy (beraberlik + oncul secicileri DAHIL) · §1 bilissel duzey
(60'lik pakette duzey 0 <=6, duzey 0+1 <=24, duzey 2 >=24, duzey 3 >=12).

Dayanak: Maliyet muhasebesi - siparis maliyeti sistemi
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
APP_ROOT = ROOT.parent / "smmm_sgs_pratik" / "assets"
RELATIVE_PATH = "content/maliyet_muhasebesi/siparis_maliyeti.json"
STYLE_REF = 'SGS Maliyet Muhasebesi (tablolu çok adımlı; gerçek sınav profiline kalibre)'
ONEK = "mmuh-siparis-gen-"


def patch(stem, options, answer, solution, ref='Maliyet muhasebesi - sipariş maliyeti sistemi'):
    return {
        "stem": stem, "options": options, "answer": answer, "solution": solution,
        "source": {"kind": "generated", "styleRef": STYLE_REF,
                   "legislationRef": ref},
        "validYear": 2026, "mockExamId": None,
    }


_PATCHES = {
    '0001': patch(
        'Hastane yatağı üreten bir işletmede genel üretim giderleri makine saati (MS) başına 80 ₺ oranıyla yüklenmektedir. Tamamı bu dönemde başlatılan siparişlerin bilgileri şöyledir:\n\n| Sipariş | Direkt (₺) | MS |\n|---|---|---|\n| B-1 | 64.000 | 200 |\n| B-2 | 45.000 | 150 |\n| B-3 | 38.000 | 125 |\n| B-4 | 26.000 | 50 |\n\n(Direkt: direkt malzeme ve direkt işçilik toplamı)\n\nB-1 tamamlanıp müşteriye teslim edilmiştir. B-2 ve B-4 tamamlanmış, henüz teslim edilmemiştir. B-3 üzerinde çalışma sürmektedir. Dönem başında stok yoktur ve yükleme farkı oluşmamıştır.\n\nBuna göre 151, 152 ve 620 hesaplarının dönem sonu kalanları aşağıdakilerden hangisidir?',
        {
            'A': '151: 48.000 ₺; 152: 87.000 ₺; 620: 80.000 ₺',
            'B': '151: 38.000 ₺; 152: 71.000 ₺; 620: 64.000 ₺',
            'C': '151: 78.000 ₺; 152: 57.000 ₺; 620: 80.000 ₺',
            'D': '151: 48.000 ₺; 152: 30.000 ₺; 620: 137.000 ₺',
            'E': '151: 87.000 ₺; 152: 48.000 ₺; 620: 80.000 ₺',
        },
        'A',
        "Toplam maliyetler: B-1 64.000 + 16.000 = 80.000 ₺; B-2 45.000 + 12.000 = 57.000 ₺; B-3 38.000 + 10.000 = 48.000 ₺; B-4 26.000 + 4.000 = 30.000 ₺.\n\nSüren sipariş B-3 151'de: **48.000 ₺**. Tamamlanıp teslim edilmeyen B-2 ve B-4 152'de: **87.000 ₺**. Teslim edilen B-1 620'de: **80.000 ₺**.\n\nYaygın hata, tamamlanan siparişi teslim edilmediği için yarı mamul saymaktır.",
        'Maliyet muhasebesi: siparişlerin stok ve satış maliyeti hesaplarına dağılımı; MSUGT 7/A, 151-152-620',
    ),
    '0002': patch(
        "Özel vitrin üreten bir işletme genel üretim giderlerini (GÜG) tahmini oranla siparişlere yüklemektedir. Dönemin fiili GÜG'ü 230.000 ₺'dir. Dönem başı stoku yoktur. Yükleme farkı dağıtılmadan önce hesapların kalanları ve bu kalanların içindeki yüklenmiş GÜG şöyledir:\n\n| Hesap | Kalan (₺) | GÜG (₺) |\n|---|---|---|\n| 151 | 90.000 | 24.000 |\n| 152 | 150.000 | 36.000 |\n| 620 | 360.000 | 140.000 |\n\nİşletme yükleme farkını, bu üç hesabın kalanlarında yer alan yüklenmiş GÜG tutarları oranında dağıtmaktadır. (151: Yarı Mamuller – Üretim · 152: Mamuller · 620: Satılan Mamuller Maliyeti)\n\nBuna göre dağıtımdan sonra 620 hesabının kalanı kaç ₺ olur?",
        {
            'A': '339.000',
            'B': '342.000',
            'C': '378.000',
            'D': '381.000',
            'E': '390.000',
        },
        'D',
        'Yüklenen GÜG: 24.000 + 36.000 + 140.000 = 200.000 ₺.\n\nEksik yükleme: 230.000 − 200.000 = 30.000 ₺.\n\n620 payı: 30.000 × 140.000 ÷ 200.000 = 21.000 ₺.\n\nDüzeltilmiş kalan: 360.000 + 21.000 = **381.000 ₺**.\n\nYaygın hata, farkı hesapların toplam kalanlarına göre dağıtmaktır; kökte anahtar olarak kalanların içindeki GÜG verilmiştir. Eksik yükleme maliyeti artırır.',
        'Maliyet muhasebesi: yükleme farkının dağıtımı; MSUGT 7/A, 730-731, 151-152-620',
    ),
    '0003': patch(
        "Laboratuvar tezgâhı üreten bir işletmenin 200 adetlik V-20 siparişi dönem içinde başlanıp tamamlanmış, 160 adedi müşteriye tanesi 1.100 ₺'den (KDV hariç) teslim edilmiştir. Dönem başında stok yoktur. Sipariş kartındaki bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Direkt malzeme | 80.000 ₺ |\n| Direkt işçilik | 50.000 ₺ |\n| İşçilik süresi | 400 saat |\n\nGenel üretim giderleri (GÜG) direkt işçilik saati başına 100 ₺ olarak yüklenmektedir. Dönemde yükleme farkı oluşmamıştır.\n\nBuna göre aşağıdakilerden hangisi yanlıştır?",
        {
            'A': "152 Mamuller hesabında kalan tutar 34.000 ₺'dir.",
            'B': "Direkt işçilik ile GÜG'ün toplamı 90.000 ₺'dir.",
            'C': "Siparişe yüklenen genel üretim gideri 40.000 ₺'dir.",
            'D': "620 hesabına aktarılan maliyet 136.000 ₺'dir.",
            'E': "Teslimattan elde edilen brüt satış kârı 50.000 ₺'dir.",
        },
        'E',
        'GÜG: 400 × 100 = 40.000 ₺; işçilikle birlikte 90.000 ₺.\n\nToplam maliyet: 80.000 + 50.000 + 40.000 = 170.000 ₺; birim maliyet 850 ₺.\n\nTeslim edilen: 160 × 850 = 136.000 ₺ (620). Stokta kalan: 40 × 850 = 34.000 ₺ (152).\n\nBrüt satış kârı: 160 × (1.100 − 850) = **40.000 ₺**; 50.000 ₺ ifadesi yanlıştır.\n\nYaygın hata, kârı teslim edilen 160 adet yerine üretilen 200 adet üzerinden hesaplamaktır.',
        'Maliyet muhasebesi: sipariş maliyet kartının yorumu; MSUGT 7/A, 152-620',
    ),
    '0004': patch(
        "Fuar standı üreten bir işletme, S-9 siparişi için fiyatı tahmini üretim maliyetine bu maliyetin %20'si kadar kâr ekleyerek belirlemiş ve sözleşmeyi bu fiyattan imzalamıştır. Genel üretim giderleri (GÜG) hem tahminde hem fiili hesaplamada direkt işçiliğin %90'ı oranında yüklenmektedir. Direkt giderler şöyledir:\n\n| Gider (₺) | Tahmini | Fiili |\n|---|---|---|\n| Malzeme | 70.000 | 77.000 |\n| İşçilik | 40.000 | 45.000 |\n\nSipariş tamamlanıp teslim edilmiş, teslim için 5.000 ₺ taşıma gideri yapılmıştır. Satış fiyatı değişmemiştir ve yükleme farkı yoktur.\n\nBuna göre S-9 siparişinden elde edilen brüt satış kârı kaç ₺'dir?",
        {
            'A': '7.700',
            'B': '12.700',
            'C': '17.200',
            'D': '22.200',
            'E': '29.200',
        },
        'B',
        "Tahmini maliyet: 70.000 + 40.000 + 36.000 = 146.000 ₺. Satış fiyatı: 146.000 × 1,20 = 175.200 ₺.\n\nFiili maliyet: 77.000 + 45.000 + 45.000 × %90 = 162.500 ₺.\n\nBrüt satış kârı: 175.200 − 162.500 = **12.700 ₺**.\n\nYaygın hata, işçilik artarken GÜG'ü 36.000 ₺'de bırakmaktır. Taşıma gideri satış gideridir, brüt satış kârını etkilemez.",
        'Maliyet muhasebesi: tahmini maliyetle fiyat, fiili maliyetle kâr; MSUGT 7/A, 730-760',
    ),
    '0005': patch(
        "Sipariş üzerine torna parçası üreten bir atölyede iki direkt işçinin 45 saatlik haftalık puantajı aşağıdadır. İşveren payları dâhil saat maliyeti Usta için 200 ₺, Kalfa için 160 ₺'dir.\n\n| İş | Usta (saat) | Kalfa (saat) |\n|---|---|---|\n| R-1 | 18 | 20 |\n| R-2 | 15 | 12 |\n| Bakım | 7 | 4 |\n| Boş zaman | 5 | 9 |\n\nBoş zaman, üretim akışı içinde normal sayılan beklemelerden oluşmakta ve işletme bu sürenin ücretini genel üretim gideri saymaktadır. Atölyedeki ustabaşının aynı haftaya ait ücreti 9.600 ₺ olup ustabaşı bütün siparişleri gözetmektedir.\n\nBuna göre bu haftanın işçilik giderlerinden 730 Genel Üretim Giderleri hesabına kaydedilecek tutar kaç ₺'dir?",
        {
            'A': '4.480',
            'B': '11.640',
            'C': '12.040',
            'D': '14.080',
            'E': '14.120',
        },
        'D',
        'Bakım ve normal boş zaman siparişe yüklenmez, endirekt işçilik olarak 730 hesabında izlenir.\n\nUsta: (7 + 5) × 200 = 2.400 ₺. Kalfa: (4 + 9) × 160 = 2.080 ₺.\n\nUstabaşı bütün siparişlere hizmet ettiğinden ücreti de endirekt işçiliktir: 9.600 ₺.\n\nToplam: 2.400 + 2.080 + 9.600 = **14.080 ₺**.\n\nYaygın hata, boş zamanı direkt işçilik sayıp dışarıda bırakmaktır.',
        'Maliyet muhasebesi: direkt ve endirekt işçilik ayrımı; MSUGT 7/A, 720-730',
    ),
    '0006': patch(
        "Karton stant üreten bir işletmede genel üretim giderleri (GÜG) Kesim bölümünde makine saatine (MS), Paketleme bölümünde direkt işçilik giderlerine (DİG) göre dağıtılmaktadır. Kesim bölümünün GÜG'ü 300.000 ₺, Paketleme bölümünün GÜG'ü 72.000 ₺'dir. Direkt işçilik yalnız Paketleme bölümünde kullanılmaktadır:\n\n| Sipariş | Kesim MS | DİG (₺) |\n|---|---|---|\n| W-1 | 640 | 40.000 |\n| W-2 | ? | 50.000 |\n| W-3 | 560 | 30.000 |\n| Toplam | 2.000 | 120.000 |\n\n250 adetlik W-2 siparişinin direkt malzeme gideri 100.000 ₺'dir. Siparişler dönem içinde başlanıp tamamlanmıştır.\n\nBuna göre W-2 siparişinin birim üretim maliyeti kaç ₺'dir?",
        {
            'A': '600',
            'B': '720',
            'C': '1.080',
            'D': '1.176',
            'E': '1.200',
        },
        'E',
        "W-2'nin Kesim süresi: 2.000 − 640 − 560 = 800 MS.\n\nKesim payı: 300.000 ÷ 2.000 = 150 ₺/MS; 800 × 150 = 120.000 ₺.\n\nPaketleme payı: 72.000 ÷ 120.000 = %60; 50.000 × %60 = 30.000 ₺.\n\nToplam maliyet: 100.000 + 50.000 + 120.000 + 30.000 = 300.000 ₺. Birim maliyet: 300.000 ÷ 250 = **1.200 ₺**.\n\nYaygın hata, Paketleme giderini üç siparişe eşit bölmektir.",
        'Maliyet muhasebesi: iki bölümde farklı dağıtım ölçüsü; MSUGT 7/A, 730',
    ),
    '0007': patch(
        "Yat mobilyası üreten bir işletmede 50 dolaplık C-8 siparişine önceki dönemde başlanmış, sipariş bu dönemde tamamlanmıştır. Genel üretim giderleri (GÜG) direkt işçilik giderlerinin %120'si oranında yüklenmektedir. Sipariş kartının bir satırı okunamamaktadır:\n\n| Kalem | Tutar (₺) |\n|---|---|\n| Dönem başı yarı mamul | 28.000 |\n| Depodan çekilen malzeme | ? |\n| Depoya iade edilen malzeme | 5.000 |\n| Dönemin direkt işçiliği | 45.000 |\n\nBu dönemde yüklenen GÜG karta henüz yazılmamıştır. GÜG de eklendiğinde siparişin birim üretim maliyeti 3.400 ₺ olmaktadır.\n\nBuna göre bu dönemde sipariş için depodan çekilen malzemenin tutarı kaç ₺'dir?",
        {
            'A': '38.000',
            'B': '43.000',
            'C': '48.000',
            'D': '76.000',
            'E': '102.000',
        },
        'C',
        'Toplam maliyet: 50 × 3.400 = 170.000 ₺.\n\nYüklenen GÜG: 45.000 × %120 = 54.000 ₺.\n\nSiparişte kullanılan net malzeme: 170.000 − 28.000 − 45.000 − 54.000 = 43.000 ₺.\n\nNet malzeme, çekilenden iadenin düşülmesiyle bulunur; çekilen malzeme 43.000 + 5.000 = **48.000 ₺**.\n\nYaygın hata, net kullanımı çekilen tutar sanmaktır.',
        'Maliyet muhasebesi: sipariş maliyet kartında eksik kalem; MSUGT 7/A, 710',
    ),
    '0008': patch(
        "Çelik kapı üreten bir işletme genel üretim giderlerini (GÜG) bölüm bazında tahmini oranlarla yüklemektedir. Ölçü, Kalıp bölümünde makine saati (MS), Montaj bölümünde direkt işçilik saatidir (DİS). Dönem başı tahminleri şöyledir:\n\n| Bölüm | GÜG (₺) | Süre |\n|---|---|---|\n| Kalıp | 360.000 | 2.400 MS |\n| Montaj | 180.000 | 3.000 DİS |\n\n40 kapılık K-14 siparişi Kalıp bölümünde 120 MS, Montaj bölümünde 200 DİS kullanmıştır. Siparişin direkt ilk madde ve malzeme gideri 64.000 ₺, direkt işçilik gideri 38.000 ₺'dir. Sipariş dönem içinde başlanıp tamamlanmıştır.\n\nBuna göre K-14 siparişinin birim üretim maliyeti kaç ₺'dir?",
        {
            'A': '2.350',
            'B': '2.550',
            'C': '2.850',
            'D': '3.000',
            'E': '3.300',
        },
        'E',
        'Yükleme oranları: Kalıp 360.000 ÷ 2.400 = 150 ₺/MS, Montaj 180.000 ÷ 3.000 = 60 ₺/DİS.\n\nYüklenen GÜG: 120 × 150 + 200 × 60 = 30.000 ₺.\n\nToplam maliyet: 64.000 + 38.000 + 30.000 = 132.000 ₺. Birim maliyet: 132.000 ÷ 40 = **3.300 ₺**.\n\nYaygın hata, iki bölümden birinin payını atlamaktır; sipariş her iki bölümde de işlem görmüştür.',
        'Maliyet muhasebesi: bölüm bazında GÜG yükleme; MSUGT 7/A, 730-731',
    ),
    '0009': patch(
        "Baskı makinesi üreten bir işletme, genel üretim giderlerini (GÜG) direkt işçilik giderlerinin %90'ı oranında siparişlere yüklemektedir. 151 Yarı Mamuller – Üretim hesabının dönem hareketleri şöyledir:\n\n| Hareket | Tutar (₺) |\n|---|---|\n| Dönem başı kalanı | 48.000 |\n| Direkt malzeme | 210.000 |\n| Direkt işçilik | 140.000 |\n| Yüklenen GÜG | ? |\n| 152'ye devredilen | 460.000 |\n\nDönem sonunda tamamlanmamış tek sipariş N-5'tir. Bu siparişe dönem içinde başlanmış ve sipariş için 26.000 ₺ direkt malzeme kullanılmıştır.\n\nBuna göre N-5 siparişinin direkt işçilik gideri kaç ₺'dir?",
        {
            'A': '18.000',
            'B': '19.000',
            'C': '20.000',
            'D': '34.200',
            'E': '38.000',
        },
        'C',
        "Yüklenen GÜG: 140.000 × %90 = 126.000 ₺.\n\n151 kalanı: 48.000 + 210.000 + 140.000 + 126.000 − 460.000 = 64.000 ₺; bu tutar N-5'in maliyetidir.\n\nİşçilik ve GÜG toplamı: 64.000 − 26.000 = 38.000 ₺.\n\nGÜG işçiliğin %90'ı olduğundan işçilik: 38.000 ÷ 1,90 = **20.000 ₺**.\n\nYaygın hata, 38.000 ₺'nin tamamını işçilik saymaktır; içinde 18.000 ₺ GÜG vardır.",
        'Maliyet muhasebesi: yarı mamul hesabından sipariş maliyetine geçiş; MSUGT 7/A, 151',
    ),
    '0010': patch(
        'Metal raf üreten bir atölyede 10 direkt işçi çalışmaktadır. Bir haftada her işçi 45 saat normal, 9 saat fazla mesai yapmıştır. Normal saat ücreti 180 ₺ olup fazla mesai saatleri %50 zamlı ödenmektedir. Fazla mesai belirli bir siparişten değil, atölyenin genel iş yoğunluğundan kaynaklanmıştır. Toplam 540 saatin 500 saati siparişlerde, 40 saati üretim akışı içinde normal sayılan beklemelerde geçmiştir. İşletme fazla mesai zammını ve boş zaman ücretini genel üretim gideri saymaktadır.\n\nBuna göre haftanın işçilik giderlerinin 720 Direkt İşçilik Giderleri ve 730 Genel Üretim Giderleri hesaplarına dağılımı aşağıdakilerden hangisidir?',
        {
            'A': '720: 97.200 ₺; 730: 8.100 ₺',
            'B': '720: 98.100 ₺; 730: 7.200 ₺',
            'C': '720: 90.000 ₺; 730: 15.300 ₺',
            'D': '720: 81.000 ₺; 730: 24.300 ₺',
            'E': '720: 105.300 ₺; 730: 0 ₺',
        },
        'C',
        "Direkt işçilik: 500 × 180 = 90.000 ₺.\n\nFazla mesai zammı: 10 × 9 = 90 saat; 90 × 180 × %50 = 8.100 ₺.\n\nBoş zaman: 40 × 180 = 7.200 ₺.\n\n730 hesabına: 8.100 + 7.200 = 15.300 ₺. Sonuç: **720'ye 90.000 ₺, 730'a 15.300 ₺**.\n\nYaygın hata, fazla mesai ücretinin tamamını 730'a yazmaktır; genel üretim gideri olan kısım zamdır, saatin normal ücreti yapılan işe göre ayrılır.",
        'Maliyet muhasebesi: fazla mesai zammı ve boş zaman; MSUGT 7/A, 720-730',
    ),
    '0011': patch(
        "Sipariş maliyet sistemini kullanan bir işletmede dönemde Sipariş 11 ve Sipariş 12 üretilmiş ve tamamlanmıştır. Siparişlerin direkt maliyetleri şöyledir:\n\n| Sipariş | DİMM (₺) | Direkt işçilik (₺) |\n|---|---|---|\n| Sipariş 11 | 12.000 | 20.000 |\n| Sipariş 12 | 36.000 | 42.000 |\n\nDönemin genel üretim giderleri 96.000 ₺ olup siparişlere direkt ilk madde ve malzeme giderleri esas alınarak dağıtılmaktadır. Buna göre Sipariş 12'nin toplam maliyeti kaç ₺'dir?",
        {
            'A': '56.000',
            'B': '78.000',
            'C': '124.000',
            'D': '126.000',
            'E': '150.000',
        },
        'E',
        "Dağıtım oranı = 96.000 ÷ (12.000 + 36.000) = 2 ₺/DİMM ₺. Sipariş 12'nin GÜG payı 36.000 × 2 = 72.000 ₺. Toplam maliyet = 36.000 + 42.000 + 72.000 = **150.000 ₺**.",
        'Maliyet muhasebesi - sipariş maliyeti (GÜG dağıtımı)',
    ),
    '0012': patch(
        "Sipariş maliyet sistemini uygulayan bir işletmede 10 ve 11 no.lu siparişler A ve B esas üretim gider yerlerinde üretilmiş ve dönem içinde tamamlanmıştır:\n\n| Bilgi | 10 no.lu sipariş | 11 no.lu sipariş |\n|---|---|---|\n| DİMM (₺) | 18.000 | 9.000 |\n| Direkt işçilik (₺) | 4.000 | 15.000 |\n| EÜGY A (DİS) | 10 | 6 |\n| EÜGY B (MS) | 3 | 10 |\n\nYükleme oranları EÜGY A için 250 ₺/DİS, EÜGY B için 800 ₺/MS'dir. Buna göre iki siparişe yüklenen genel üretim giderlerinin toplamı kaç ₺'dir?",
        {
            'A': '4.000',
            'B': '4.900',
            'C': '9.500',
            'D': '12.750',
            'E': '14.400',
        },
        'E',
        '10 no.lu: 10 × 250 + 3 × 800 = 4.900 ₺. 11 no.lu: 6 × 250 + 10 × 800 = 9.500 ₺. Toplam **14.400 ₺**. Direkt maliyetler GÜG yüklemesini etkilemez.',
        'Maliyet muhasebesi - sipariş maliyeti (iki gider yeri)',
    ),
    '0013': patch(
        "Sipariş maliyet sistemini kullanan bir işletme dönemde XX, XY ve XZ siparişlerini başlatıp tamamlamıştır. Dönemin genel üretim giderleri 24.000 ₺'dir:\n\n| Bilgi | XX | XY | XZ |\n|---|---|---|---|\n| Üretim (adet) | 250 | 100 | 400 |\n| DİMM (₺) | 15.000 | 12.000 | 33.000 |\n| Direkt işçilik (₺) | 7.500 | 6.000 | 16.500 |\n| DİS tüketimi | 120 | 180 | 200 |\n| Makine saati | 90 | 60 | 150 |\n\nGenel üretim giderlerini makine saatine göre yükleyen işletmede XY siparişinin birim üretim maliyeti kaç ₺'dir?",
        {
            'A': '120',
            'B': '180',
            'C': '212',
            'D': '228',
            'E': '266,40',
        },
        'D',
        "Oran 24.000 ÷ 300 MS = 80 ₺/MS; XY'nin GÜG payı 60 × 80 = 4.800 ₺. Toplam 12.000 + 6.000 + 4.800 = 22.800 ₺; birim **228 ₺**. DİS'e göre dağıtmak 266,40 ₺ verirdi.",
        'Maliyet muhasebesi - sipariş maliyeti (GÜG dağıtımı)',
    ),
    '0014': patch(
        "30.000 ₺ genel üretim giderine katlanarak 20 adet A, 8 adet B ve 12 adet C siparişi tamamlayan bir işletmede Kesim EÜGY'nin payı 18.000 ₺, Dikim EÜGY'nin payı 12.000 ₺'dir. Kesim bölümünde makine saati, Dikim bölümünde direkt işçilik saati dağıtım anahtarıdır:\n\n| Bilgi | A | B | C |\n|---|---|---|---|\n| Kesim MS | 200 | 300 | 100 |\n| Kesim DİS | 40 | 50 | 30 |\n| Dikim MS | 100 | 50 | 50 |\n| Dikim DİS | 150 | 90 | 60 |\n\nBuna göre B siparişine yüklenecek genel üretim gideri birim başına kaç ₺'dir?",
        {
            'A': '450',
            'B': '750',
            'C': '1.125',
            'D': '1.312,50',
            'E': '1.575',
        },
        'E',
        'Kesim oranı 18.000 ÷ 600 MS = 30 ₺/MS; Dikim oranı 12.000 ÷ 300 DİS = 40 ₺/DİS. B siparişi: 300 × 30 + 90 × 40 = 9.000 + 3.600 = 12.600 ₺; birim başına 12.600 ÷ 8 = **1.575 ₺**. Anahtarları karıştırmak 1.312,50 ₺ verir.',
        'Maliyet muhasebesi - sipariş maliyeti (iki gider yeri)',
    ),
    '0015': patch(
        "Genel üretim giderlerini direkt işçilik saati (DİS) ölçüsüyle dağıtan bir işletmede dönemin GÜG toplamı 840.000 ₺'dir. Aynı dönemde A mamulü için 2.800 DİS, B mamulü için 1.400 DİS ve C mamulü için 1.800 DİS harcanmıştır. Buna göre B ve C mamullerine yüklenen GÜG toplamı kaç ₺'dir?",
        {
            'A': '196.000',
            'B': '252.000',
            'C': '336.000',
            'D': '392.000',
            'E': '448.000',
        },
        'E',
        'Yükleme oranı = 840.000 ÷ (2.800 + 1.400 + 1.800) = 140 ₺/DİS. B ve C: (1.400 + 1.800) × 140 = **448.000 ₺**.',
        'Maliyet muhasebesi - sipariş maliyeti (yükleme oranı)',
    ),
    '0016': patch(
        "Sipariş maliyet sistemini uygulayan bir işletmede DİMM ve direkt işçilik fiili verilerle, GÜG ise DİMM'in %30'u oranında tahmini olarak yüklenmektedir. Dönemde X ve Y siparişlerine başlanmış; X tamamlanmış, Y ise dönem sonunda tamamlanmamıştır:\n\n| Hesap | X siparişi (₺) | Y siparişi (₺) |\n|---|---|---|\n| 710 Direkt İlk Madde ve Malzeme Giderleri | 500.000 | 900.000 |\n| 720 Direkt İşçilik Giderleri | 350.000 | 250.000 |\n\nBuna göre aşağıdakilerden hangisi yanlıştır?",
        {
            'A': "Siparişlere yüklenen GÜG toplamı 420.000 ₺'dir.",
            'B': 'Y siparişinin maliyeti 151 hesabında 1.420.000 ₺ olarak izlenir.',
            'C': '731 Genel Üretim Giderleri Yansıtma hesabı 420.000 ₺ alacaklandırılır.',
            'D': 'X siparişine 105.000 ₺ genel üretim gideri yüklenir.',
            'E': '152 Mamuller hesabına 1.000.000 ₺ aktarılır.',
        },
        'D',
        "GÜG DİMM'in %30'u olarak yüklenir: X'e 500.000 × %30 = 150.000 ₺; 105.000 ₺ direkt işçiliğin %30'udur, ifade yanlıştır. Diğerleri doğrudur: X = 500.000 + 350.000 + 150.000 = 1.000.000 ₺ → 152; Y = 900.000 + 250.000 + 270.000 = 1.420.000 ₺ → 151; yüklenen GÜG 420.000 ₺ yansıtma hesabının alacağına yazılır.",
        'Maliyet muhasebesi - sipariş maliyeti (hesap akışı)',
    ),
    '0017': patch(
        "Sipariş maliyet sistemini uygulayan bir üretim işletmesinin 12 adet yemek masası siparişi için katlandığı giderler şöyledir: DİMM 63.000 ₺, direkt işçilik 36.000 ₺, endirekt işçilik (GÜG) 9.600 ₺. İşletme endirekt işçilik dışındaki GÜG'ü direkt işçilik giderlerinin %40'ı oranında tahmini olarak yüklemektedir. Buna göre bir masanın birim maliyeti kaç ₺'dir?",
        {
            'A': '8.250',
            'B': '9.050',
            'C': '9.450',
            'D': '10.250',
            'E': '11.150',
        },
        'D',
        "Yüklenen diğer GÜG = 36.000 × %40 = 14.400 ₺. Toplam = 63.000 + 36.000 + 9.600 + 14.400 = 123.000 ₺; birim **10.250 ₺**. Endirekt işçilik GÜG'nin parçasıdır ve oranla yüklenen kısma ek olarak siparişe girer.",
        'Maliyet muhasebesi - sipariş maliyeti (birim maliyet)',
    ),
    '0018': patch(
        "Sipariş maliyet sistemini uygulayan bir işletmede GÜG, direkt işçilik giderinin %75'i oranında yüklenmektedir. Dönem sonunda siparişlerin durumu şöyledir:\n\n| Sipariş | Durum | Maliyet bilgisi |\n|---|---|---|\n| 401 | Tamamlandı ve satıldı | Toplam 80.000 ₺ |\n| 402 | Tamamlandı, depoda | Toplam 55.000 ₺ |\n| 403 | Devam ediyor | DİMM 20.000 ₺, DİG 12.000 ₺ |\n| 404 | Devam ediyor | DİMM 8.000 ₺, DİG 5.000 ₺ |\n\nBuna göre dönem sonunda 151 Yarı Mamuller – Üretim hesabının bakiyesi kaç ₺'dir?",
        {
            'A': '41.000',
            'B': '45.000',
            'C': '57.750',
            'D': '112.750',
            'E': '192.750',
        },
        'C',
        "151 hesabında yalnız tamamlanmamış siparişler kalır. 403: 20.000 + 12.000 + (12.000 × %75 = 9.000) = 41.000 ₺. 404: 8.000 + 5.000 + (5.000 × %75 = 3.750) = 16.750 ₺. Bakiye **57.750 ₺**. 402 152'de, 401 620'dedir.",
        'Maliyet muhasebesi - sipariş maliyeti (hesap akışı)',
    ),
    '0019': patch(
        "Yangın merdiveni üreten bir işletmenin dönem genel üretim giderleri (GÜG) toplamı 340.000 ₺'dir. Siparişe özel giderler doğrudan ilgili siparişe, ortak giderler makine saatine (MS) göre yüklenmektedir. Dönemde üç sipariş üzerinde çalışılmıştır:\n\n| Sipariş | MS | Özel (₺) |\n|---|---|---|\n| Y-1 | 300 | 36.000 |\n| Y-2 | 240 | 0 |\n| Y-3 | 160 | ? |\n\n(Özel: siparişe özel genel üretim gideri)\n\nY-2 siparişine toplam 96.000 ₺ GÜG yüklenmiştir.\n\nBuna göre Y-3 siparişine özel genel üretim gideri kaç ₺'dir?",
        {
            'A': '24.000',
            'B': '60.000',
            'C': '64.000',
            'D': '88.000',
            'E': '208.000',
        },
        'A',
        "Y-2'nin özel gideri olmadığından 96.000 ₺ tümüyle ortak gider payıdır: 96.000 ÷ 240 = 400 ₺/MS.\n\nOrtak GÜG: 400 × (300 + 240 + 160) = 280.000 ₺.\n\nÖzel giderler toplamı: 340.000 − 280.000 = 60.000 ₺.\n\nY-3'e özel gider: 60.000 − 36.000 = **24.000 ₺**.\n\nYaygın hata, 160 × 400 = 64.000 ₺'yi özel gider sanmaktır; bu tutar Y-3'ün ortak gider payıdır.",
        'Maliyet muhasebesi: ortak ve siparişe özel GÜG; MSUGT 7/A, 730',
    ),
    '0020': patch(
        "Bir işletmede A bölümünün GÜG yükleme oranı 50 ₺/DİS, B bölümünün 70 ₺/MS'dir. 61 no.lu sipariş A bölümünde 40 DİS, B bölümünde 30 MS; 62 no.lu sipariş A bölümünde 60 DİS, B bölümünde 20 MS kullanmıştır. Buna göre aşağıdaki ifadelerden hangileri doğrudur?\n\nI. 61 no.lu siparişe yüklenen GÜG 4.200 ₺'dir.\n\nII. 62 no.lu siparişe B bölümünden yüklenen GÜG 1.200 ₺'dir.\n\nIII. İki siparişe toplam 8.500 ₺ GÜG yüklenir.",
        {
            'A': 'II ve III',
            'B': 'Yalnız III',
            'C': 'I ve II',
            'D': 'Yalnız I',
            'E': 'I, II ve III',
        },
        'B',
        '**I yanlıştır:** 40 × 50 + 30 × 70 = 2.000 + 2.100 = 4.100 ₺. **II yanlıştır:** 20 MS × 70 = 1.400 ₺. **III doğrudur:** 62 no.lu 60 × 50 + 1.400 = 4.400 ₺; toplam 4.100 + 4.400 = 8.500 ₺. Doğru cevap **Yalnız III**.',
        'Maliyet muhasebesi - sipariş maliyeti (iki gider yeri)',
    ),
    '0021': patch(
        "Bir işletmenin dönem başında bütçelediği genel üretim gideri 600.000 ₺, tahmini makine saati 30.000'dir. 101 no'lu siparişin maliyet kartında DİMM 50.000 ₺, DİG 30.000 ₺ yer almakta olup sipariş 1.000 makine saati kullanmıştır. Siparişin toplam üretim maliyeti kaç ₺'dir?",
        {
            'A': '80.000',
            'B': '90.000',
            'C': '100.000',
            'D': '120.000',
            'E': '680.000',
        },
        'C',
        "Yükleme oranı = bütçelenen GÜG ÷ tahmini makine saati = 600.000 ÷ 30.000 = 20 ₺/saat. Siparişe yüklenen GÜG = 1.000 × 20 = 20.000 ₺. Toplam maliyet = DİMM + DİG + yüklenen GÜG = 50.000 + 30.000 + 20.000 = **100.000 ₺**. (GÜG'ü atlamak 80.000 ₺ verir.)",
        'Maliyet muhasebesi - sipariş maliyeti (çok adımlı)',
    ),
    '0022': patch(
        "Çocuk parkı ekipmanı üreten bir işletme genel üretim giderlerini (GÜG) direkt işçilik giderlerinin %150'si oranında tahmini olarak yüklemekte, yükleme farkının tamamını dönem sonunda satılan mamullerin maliyetine aktarmaktadır. Döneme ilişkin bilgiler şöyledir:\n\n| Bilgi | Tutar (₺) |\n|---|---|\n| Net satışlar | 900.000 |\n| 620 kalanı (fark öncesi) | 610.000 |\n| Direkt işçilik | 160.000 |\n| 730 kalanı | 252.000 |\n| Pazarlama gideri | 40.000 |\n\nFabrika binasının 14.000 ₺ tutarındaki dönem amortismanı 730 hesabına henüz kaydedilmemiştir.\n\nBuna göre amortisman ve yükleme farkı kayıtlarından sonra dönemin brüt satış kârı kaç ₺'dir?",
        {
            'A': '224.000',
            'B': '264.000',
            'C': '278.000',
            'D': '290.000',
            'E': '316.000',
        },
        'B',
        'Yüklenen GÜG: 160.000 × %150 = 240.000 ₺.\n\nFiili GÜG: 252.000 + 14.000 = 266.000 ₺. Eksik yükleme: 26.000 ₺.\n\nSatılan mamullerin maliyeti: 610.000 + 26.000 = 636.000 ₺.\n\nBrüt satış kârı: 900.000 − 636.000 = **264.000 ₺**.\n\nYaygın hata, kaydedilmemiş fabrika amortismanını atlamaktır. Pazarlama gideri brüt satış kârından sonra düşülür.',
        'Maliyet muhasebesi: yükleme farkının brüt satış kârına etkisi; MSUGT 7/A, 730-731-620',
    ),
    '0023': patch(
        "Sipariş üzerine deri çanta üreten bir atölyede 80 adetlik F-6 siparişi dönem içinde başlanıp tamamlanmıştır. Çanta başına üretim maliyeti 3.000 ₺'dir. Siparişin maliyet yapısına ilişkin bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Direkt malzeme | Toplam maliyetin %45'i |\n| Genel üretim gideri | Direkt işçiliğin %120'si |\n| İşçilik saat ücreti | 150 ₺ |\n\nSiparişte çalışan işçilerin saat ücreti aynıdır; siparişte fazla mesai yapılmamış, boş zaman oluşmamıştır.\n\nBuna göre F-6 siparişi için harcanan direkt işçilik süresi kaç saattir?",
        {
            'A': '400',
            'B': '440',
            'C': '480',
            'D': '720',
            'E': '880',
        },
        'A',
        "Toplam maliyet: 80 × 3.000 = 240.000 ₺.\n\nDirekt malzeme: 240.000 × %45 = 108.000 ₺; işçilik ve GÜG toplamı 132.000 ₺.\n\nGÜG işçiliğin 1,20 katı olduğundan direkt işçilik: 132.000 ÷ 2,20 = 60.000 ₺.\n\nSüre: 60.000 ÷ 150 = **400 saat**.\n\nYaygın hata, 132.000 ₺'nin tamamını işçilik sayıp saat ücretine bölmektir.",
        'Maliyet muhasebesi: maliyet yapısından işçilik süresine geçiş; MSUGT 7/A, 720-730',
    ),
    '0024': patch(
        'Sipariş üzerine kompresör üreten bir işletmenin dönem sonu kalanları, yükleme farkı işlenmeden önce şöyledir:\n\n| Hesap | Kalan (₺) |\n|---|---|\n| 151 Yarı Mamuller | 40.000 (borç) |\n| 152 Mamuller | 60.000 (borç) |\n| 620 Satılan Mamuller Maliyeti | 400.000 (borç) |\n| 730 Genel Üretim Giderleri | 318.000 (borç) |\n| 731 Genel Üretim Giderleri Yansıtma | 300.000 (alacak) |\n\nİşletme yükleme farkını 151, 152 ve 620 hesaplarına, bu hesapların tablodaki kalanları oranında dağıtacaktır.\n\nBuna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Dağıtımdan sonra 620 hesabının kalanı 385.600 ₺ olur.',
            'B': 'Dağıtımdan sonra 152 hesabının kalanı 62.160 ₺ olur.',
            'C': 'Farktan 151 hesabına düşen pay 2.160 ₺ olarak hesaplanır.',
            'D': 'Kapanış kaydında 731 hesabı 318.000 ₺ borçlandırılır.',
            'E': 'Dönemde 18.000 ₺ tutarında fazla yükleme yapılmıştır.',
        },
        'B',
        "Eksik yükleme: 318.000 − 300.000 = 18.000 ₺.\n\nKalanlar toplamı 500.000 ₺; paylar 151 için %8, 152 için %12, 620 için %80'dir.\n\n151: 1.440 ₺, 152: 2.160 ₺, 620: 14.400 ₺.\n\nEksik yükleme kalanları artırır: 152 hesabı 60.000 + 2.160 = **62.160 ₺**, 620 hesabı 414.400 ₺ olur. 731 ise kendi kalanı olan 300.000 ₺ ile kapanır.\n\nYaygın hata, farkı kalanlardan düşmektir.",
        'Maliyet muhasebesi: hesap kalanlarından yükleme farkı; MSUGT 7/A, 730-731, 151-152-620',
    ),
    '0025': patch(
        'Sipariş maliyeti sistemini uygulayan bir işletme, genel üretim giderlerini (GÜG) siparişlere dönem başında belirlediği tahmini bir oranla yüklemektedir.\n\nOranın fiili gider yerine tahmini tutarlarla belirlenmesinin temel nedeni aşağıdakilerden hangisidir?',
        {
            'A': "GÜG'ün üretim maliyetine girmeyip dönem gideri sayılması",
            'B': "GÜG'ün her siparişe belge üzerinden doğrudan izlenebilmesi",
            'C': "GÜG'ün üretim miktarı değişse de aynı tutarda kalması",
            'D': 'Direkt işçiliğin siparişlere tahmini tutarla yüklenmesi',
            'E': 'Fiili GÜG toplamının ancak dönem sonunda kesinleşmesi',
        },
        'E',
        'GÜG endirekt ve ortak niteliktedir; siparişlere bir yükleme oranıyla dağıtılır. Fiili toplam ancak dönem sonunda bilindiği için oran tahmini tutarlarla baştan belirlenir. Böylece **dönem içinde biten siparişin maliyeti beklemeden hesaplanır**; fiili giderle oluşan fark dönem sonunda düzeltilir.',
        'Maliyet muhasebesi: tahmini yükleme oranı',
    ),
    '0026': patch(
        "Cam ev sistemi üreten bir işletme genel üretim giderlerini (GÜG) Pres bölümünde makine saatine (MS), Montaj bölümünde direkt işçilik saatine (DİS) göre sabit oranlarla yüklemektedir. İki siparişe yüklenen toplam GÜG, C-1 için 23.000 ₺, C-2 için 21.000 ₺'dir. Siparişlerin kullandığı süreler şöyledir:\n\n| Sipariş | Pres MS | Montaj DİS |\n|---|---|---|\n| C-1 | 100 | 50 |\n| C-2 | 60 | 90 |\n| C-3 | 40 | 110 |\n\nC-3 siparişinin direkt malzeme gideri 34.000 ₺, direkt işçilik gideri 22.000 ₺'dir. Üç siparişte de aynı bölüm oranları kullanılmaktadır.\n\nBuna göre C-3 siparişinin toplam üretim maliyeti kaç ₺'dir?",
        {
            'A': '76.000',
            'B': '78.000',
            'C': '79.500',
            'D': '81.500',
            'E': '100.000',
        },
        'A',
        "Pres oranı P, Montaj oranı M olsun: 100P + 50M = 23.000 ve 60P + 90M = 21.000.\n\nİlk denklemden M = 460 − 2P. Yerine konunca 60P + 41.400 − 180P = 21.000; P = 170 ₺, M = 120 ₺.\n\nC-3'ün GÜG'ü: 40 × 170 + 110 × 120 = 20.000 ₺.\n\nToplam maliyet: 34.000 + 22.000 + 20.000 = **76.000 ₺**.\n\nYaygın hata, her siparişte toplam 150 saat bulunduğu için GÜG'lerin ortalamasını almaktır.",
        'Maliyet muhasebesi: bölüm oranlarının denklemle bulunması; MSUGT 7/A, 730-731',
    ),
    '0027': patch(
        "Güneş paneli taşıyıcısı üreten bir işletme genel üretim giderlerini (GÜG) makine saatine göre yüklemektedir. Yıl başı tahminleri ile yıl sonunda gerçekleşen tutarlar şöyledir:\n\n| Bilgi | Tahmini | Fiili |\n|---|---|---|\n| GÜG (₺) | 480.000 | 504.000 |\n| Süre | 6.000 | 5.600 |\n\n(Süre: makine saati)\n\n50 adetlik D-3 siparişi 650 makine saati kullanmıştır. Siparişin direkt malzeme ve direkt işçilik giderleri toplamı 91.500 ₺'dir. İşletme yıl sonunda siparişin maliyetini tahmini oran yerine fiili yükleme oranına göre yeniden hesaplamıştır.\n\nBuna göre D-3 siparişinin fiili orana göre birim üretim maliyeti kaç ₺'dir?",
        {
            'A': '1.830',
            'B': '2.870',
            'C': '2.922',
            'D': '3.000',
            'E': '3.990',
        },
        'D',
        "Fiili oran, fiili giderin fiili saate bölünmesiyle bulunur: 504.000 ÷ 5.600 = 90 ₺.\n\nD-3'ün GÜG'ü: 650 × 90 = 58.500 ₺.\n\nToplam maliyet: 91.500 + 58.500 = 150.000 ₺. Birim maliyet: 150.000 ÷ 50 = **3.000 ₺**.\n\nYaygın hata, fiili gideri tahmini 6.000 saate bölmektir; pay ile payda aynı esasa dayanmalıdır.",
        'Maliyet muhasebesi: tahmini ve fiili yükleme oranı; MSUGT 7/A, 730-731',
    ),
    '0028': patch(
        "Sahne ekipmanı üreten bir işletmede dönemin genel üretim giderleri (GÜG) 180.000 ₺'dir ve siparişlere direkt ilk madde ve malzeme giderlerine (DİMM) göre dağıtılmaktadır. İşletme, dağıtımı makine saatine (MS) göre yapmanın sonuçlarını incelemektedir. Dönemde başlanıp tamamlanan siparişlerin bilgileri şöyledir:\n\n| Sipariş | DİMM (₺) | MS |\n|---|---|---|\n| E-1 | 90.000 | 500 |\n| E-2 | 60.000 | 700 |\n| E-3 | 150.000 | 800 |\n\nE-2 siparişi 30 adettir.\n\nGÜG makine saatine göre dağıtılsaydı E-2 siparişinin birim üretim maliyeti nasıl değişirdi?",
        {
            'A': '2.100 ₺ artardı',
            'B': '900 ₺ artardı',
            'C': '300 ₺ azalırdı',
            'D': '900 ₺ azalırdı',
            'E': '27.000 ₺ artardı',
        },
        'B',
        "DİMM'e göre E-2 payı: 180.000 × 60.000 ÷ 300.000 = 36.000 ₺.\n\nMakine saatine göre E-2 payı: 180.000 × 700 ÷ 2.000 = 63.000 ₺.\n\nToplam maliyet farkı: 63.000 − 36.000 = 27.000 ₺ artış.\n\nBirim fark: 27.000 ÷ 30 = **900 ₺ artış**.\n\nYaygın hata, siparişin toplam maliyetindeki 27.000 ₺'lik artışı birim maliyetin değişimi sanmaktır.",
        'Maliyet muhasebesi: dağıtım ölçüsünün birim maliyete etkisi; MSUGT 7/A, 730',
    ),
    '0029': patch(
        "Asansör kabini üreten bir işletme genel üretim giderlerini (GÜG) makine saati başına 60 ₺ tahmini oranla yüklemektedir. Dönemin fiili GÜG'ü 432.000 ₺'dir. Tamamı bu dönemde başlatılan siparişlerin durumu şöyledir:\n\n| Sipariş | Makine saati | Durum |\n|---|---|---|\n| A-1 | 1.200 | Sürüyor |\n| A-2 | 2.000 | Depoda |\n| A-3 | 4.800 | Satıldı |\n\nA-2 siparişi tamamlanmıştır. İşletme yükleme farkını, siparişlere yüklenen GÜG oranında yarı mamul, mamul ve satılan mamul maliyetine dağıtmıştır.\n\nFarkın tamamı 620 Satılan Mamuller Maliyeti hesabına aktarılsaydı, dönemin brüt satış kârı mevcut uygulamaya göre nasıl değişirdi?",
        {
            'A': '28.800 ₺ artardı',
            'B': '28.800 ₺ azalırdı',
            'C': '48.000 ₺ artardı',
            'D': '19.200 ₺ azalırdı',
            'E': '19.200 ₺ artardı',
        },
        'E',
        "Yüklenen GÜG: 8.000 × 60 = 480.000 ₺. Fazla yükleme: 480.000 − 432.000 = 48.000 ₺.\n\nDağıtımda satılan siparişin payı: 48.000 × 4.800 ÷ 8.000 = 28.800 ₺; satış maliyeti bu kadar azalmıştır.\n\nTamamı 620'ye aktarılsaydı maliyet 48.000 ₺ azalırdı. Brüt satış kârı 48.000 − 28.800 = **19.200 ₺ artardı**.\n\nYaygın hata, 48.000 ₺'yi değişimin kendisi sanmaktır; 28.800 ₺'si zaten kâra yansımıştır.",
        'Maliyet muhasebesi: yükleme farkının dağıtımı ve kâra etkisi; MSUGT 7/A, 731-620',
    ),
    '0030': patch(
        "Vinç aksamı üreten bir işletmenin dönem genel üretim giderleri (GÜG) toplamı 252.000 ₺'dir. Bu tutarın 14.000 ₺'si Z-1 siparişi için kiralanan özel kalıba, 28.000 ₺'si Z-2 siparişi için yaptırılan özel dayanım testine aittir. Kalan giderler ortak olup makine saatine (MS) göre dağıtılmaktadır. Siparişlerin süreleri şöyledir:\n\n| Sipariş | Makine saati |\n|---|---|\n| Z-1 | 500 MS |\n| Z-2 | 300 MS |\n| Z-3 | 600 MS |\n\nİşletme, siparişe özel giderleri doğrudan ilgili siparişe yüklemektedir. 20 adetlik Z-2 siparişinin direkt malzeme gideri 60.000 ₺, direkt işçilik gideri 37.000 ₺'dir.\n\nBuna göre Z-2 siparişinin birim üretim maliyeti kaç ₺'dir?",
        {
            'A': '7.100',
            'B': '7.550',
            'C': '7.800',
            'D': '8.500',
            'E': '8.950',
        },
        'D',
        "Ortak GÜG: 252.000 − 14.000 − 28.000 = 210.000 ₺.\n\nOran: 210.000 ÷ 1.400 = 150 ₺/MS. Z-2'nin ortak payı: 300 × 150 = 45.000 ₺.\n\nZ-2'nin GÜG'ü: 45.000 + 28.000 = 73.000 ₺.\n\nToplam maliyet: 60.000 + 37.000 + 73.000 = 170.000 ₺. Birim maliyet: 170.000 ÷ 20 = **8.500 ₺**.\n\nYaygın hata, özel giderleri de makine saatiyle bütün siparişlere yaymaktır.",
        'Maliyet muhasebesi: siparişe özel gider ile ortak giderin ayrılması; MSUGT 7/A, 730',
    ),
    '0031': patch(
        "Sipariş maliyet sistemini kullanan bir işletmenin siparişlerine ilişkin bilgiler şöyledir:\n\n| Bilgi | Sipariş 10 | Sipariş 11 |\n|---|---|---|\n| DİMM giderleri | 9.000 ₺ | 12.000 ₺ |\n| Direkt işçilik giderleri | 15.000 ₺ | 25.000 ₺ |\n| Makine saati | 350 MS | 450 MS |\n\nDönem içinde genel üretim giderleri her siparişe direkt işçilik giderlerinin %60'ı oranında tahmini olarak yüklenmektedir. Dönem sonunda fiili GÜG 28.000 ₺ olarak gerçekleşmiş ve siparişlere makine saatine göre dağıtılmıştır. Buna göre Sipariş 11 için GÜG yükleme farkı aşağıdakilerden hangisidir?",
        {
            'A': '750 ₺ eksik yüklenmiştir',
            'B': '2.500 ₺ eksik yüklenmiştir',
            'C': '4.000 ₺ eksik yüklenmiştir',
            'D': '750 ₺ fazla yüklenmiştir',
            'E': '3.250 ₺ eksik yüklenmiştir',
        },
        'A',
        "Tahmini yükleme: Sipariş 11 = 25.000 × %60 = 15.000 ₺. Fiili pay (makine saati): 28.000 × 450 ÷ 800 = 15.750 ₺. Fark = 15.750 − 15.000 = **750 ₺ eksik yükleme** (fiili, yüklenenden büyük). Dönemin toplam eksik yüklemesi 4.000 ₺'dir.",
        'Maliyet muhasebesi - sipariş maliyeti (yükleme farkı)',
    ),
    '0032': patch(
        "Kesikli üretim yapan bir işletmede genel üretim giderleri gider yerlerine göre tahmini oranlarla yüklenmektedir: Pres bölümünde makine saati (MS) başına 15 ₺, Montaj bölümünde direkt işçilik saati (DİS) başına 20 ₺. Siparişlere ilişkin bilgiler şöyledir:\n\n| Bilgi | Sipariş 21 | Sipariş 22 |\n|---|---|---|\n| DİMM (₺) | 30.000 | 45.000 |\n| Direkt işçilik – Pres (₺) | 6.000 | 8.000 |\n| Direkt işçilik – Montaj (₺) | 4.000 | 5.000 |\n| Pres makine saati | 400 | 600 |\n| Montaj DİS | 300 | 250 |\n\nBuna göre Sipariş 22'nin toplam maliyeti kaç ₺'dir?",
        {
            'A': '52.000',
            'B': '58.000',
            'C': '67.000',
            'D': '72.000',
            'E': '73.750',
        },
        'D',
        'Direkt maliyetler 45.000 + 8.000 + 5.000 = 58.000 ₺. GÜG: Pres 600 MS × 15 = 9.000 ₺; Montaj 250 DİS × 20 = 5.000 ₺. Toplam **72.000 ₺**. Her gider yerinin oranı kendi esasıyla çarpılır.',
        'Maliyet muhasebesi - sipariş maliyeti (iki gider yeri)',
    ),
    '0033': patch(
        "Sipariş maliyet sistemini uygulayan bir işletmede 1453 no.lu sipariş kapsamında A ürününden 400 adet ve B ürününden 600 adet üretilmiştir. Üretim EÜ10 ve EÜ20 esas üretim gider yerlerinde yapılmış, üretim kaybı olmamıştır. Makine saatleri şöyledir:\n\n| Ürün | EÜ10 (MS) | EÜ20 (MS) |\n|---|---|---|\n| A | 40 | 80 |\n| B | 120 | 60 |\n\nSiparişin fiili genel üretim giderleri 90.000 ₺ olup makine saatine göre yüklenmektedir. Buna göre EÜ20 gider yerinde A ürününe yüklenen genel üretim gideri birim başına kaç ₺'dir?",
        {
            'A': '30',
            'B': '40',
            'C': '42',
            'D': '60',
            'E': '90',
        },
        'D',
        "Toplam makine saati 40 + 80 + 120 + 60 = 300 MS → oran 90.000 ÷ 300 = 300 ₺/MS. EÜ20'de A: 80 MS × 300 = 24.000 ₺; birim başına 24.000 ÷ 400 = **60 ₺**.",
        'Maliyet muhasebesi - sipariş maliyeti (iki gider yeri)',
    ),
    '0034': patch(
        "Özel siparişler üzerine üretim yapan bir fabrikada 201, 202 ve 203 no.lu siparişler üretilmektedir. Günde 8 saat çalışan işçilere ilişkin puantaj bilgileri şöyledir:\n\n| İşçi | Saat ücreti | Çalışma dağılımı |\n|---|---|---|\n| Bay A | 120 ₺ | Tüm gün siparişlere malzeme taşımaktadır |\n| Bay B | 140 ₺ | 201: 3 saat · 202: 3 saat · 203: 1 saat · boşa geçen: 1 saat |\n| Bay C | 160 ₺ | 201: 2 saat · 202: 4 saat · 203: 1 saat · makine bakımı: 1 saat |\n\nBuna göre 202 no.lu siparişe işçiliklerden düşen direkt işçilik gideri kaç ₺'dir?",
        {
            'A': '1.060',
            'B': '1.360',
            'C': '1.380',
            'D': '1.400',
            'E': '1.820',
        },
        'A',
        "Direkt işçilik yalnız siparişin üzerinde fiilen çalışılan süredir: Bay B 3 saat × 140 = 420 ₺ + Bay C 4 saat × 160 = 640 ₺ = **1.060 ₺**. Malzeme taşıyan Bay A'nın ücreti, boşa geçen süre ve makine bakımı herhangi bir siparişin üzerinde çalışılan süre değildir; siparişin direkt işçiliğine eklenmez.",
        'Maliyet muhasebesi - sipariş maliyeti (direkt işçilik)',
    ),
    '0035': patch(
        'Sipariş maliyet yöntemini uygulayan bir işletme genel üretim giderlerini makine saati esasıyla tahmini olarak yüklemektedir. Dönem için 101 no.lu sipariş için 250, 102 no.lu sipariş için 350 makine saati öngörülmüş; tahmini GÜG 144.000 ₺ olarak belirlenmiştir. Öngörülen süreler kadar çalışılmış, fakat fiili GÜG 168.000 ₺ olarak gerçekleşmiştir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': '101 no.lu siparişe 60.000 ₺ genel üretim gideri yüklenmiştir.',
            'B': "Tahmini yükleme oranı 240 ₺/MS'dir.",
            'C': 'Dönemde 24.000 ₺ eksik yükleme oluşmuştur.',
            'D': 'Yükleme farkı makine saatine göre dağıtılırsa 101 no.lu siparişin payı 14.000 ₺ olur.',
            'E': "102 no.lu siparişe yüklenen genel üretim gideri 84.000 ₺'dir.",
        },
        'D',
        "Fark (168.000 − 144.000 = 24.000 ₺ eksik yükleme) makine saatine göre dağıtılırsa 101'in payı 24.000 × 250 ÷ 600 = 10.000 ₺ olur; 14.000 ₺ yanlıştır. Diğerleri doğrudur: oran 144.000 ÷ 600 = 240 ₺/MS; 101'e 250 × 240 = 60.000 ₺, 102'ye 350 × 240 = 84.000 ₺.",
        'Maliyet muhasebesi - sipariş maliyeti (yükleme farkı)',
    ),
    '0036': patch(
        "Konser sahnesi platformu üreten bir işletmede 40 adetlik J-2 siparişine geçen dönem başlanmış, sipariş bu dönem tamamlanmıştır. Genel üretim giderleri (GÜG) direkt işçilik giderlerine göre yüklenmekte olup oran geçen dönem %80, bu dönem %110'dur. Siparişe yapılan direkt giderler şöyledir:\n\n| Gider (₺) | Geçen dönem | Bu dönem |\n|---|---|---|\n| Malzeme | 26.000 | 15.000 |\n| İşçilik | 20.000 | 30.000 |\n\nGeçen dönemin yükleme farkı satılan mamul maliyetine aktarılmış, siparişin maliyeti yeni orana göre düzeltilmemiştir.\n\nBuna göre J-2 siparişinin birim üretim maliyeti kaç ₺'dir?",
        {
            'A': '1.950',
            'B': '2.675',
            'C': '3.100',
            'D': '3.275',
            'E': '3.500',
        },
        'E',
        'Geçen dönem: 26.000 + 20.000 + 20.000 × %80 = 62.000 ₺; bu dönemin başında yarı mamul maliyetidir.\n\nBu dönem: 15.000 + 30.000 + 30.000 × %110 = 78.000 ₺.\n\nToplam: 62.000 + 78.000 = 140.000 ₺. Birim maliyet: 140.000 ÷ 40 = **3.500 ₺**.\n\nYaygın hata, işçiliğin tamamına tek oran uygulamaktır; her dönemin işçiliği o dönemin oranıyla GÜG alır.',
        'Maliyet muhasebesi: dönemler arası devreden sipariş; MSUGT 7/A, 151',
    ),
    '0037': patch(
        "Seramik fırını üreten bir işletme tam maliyet yöntemini uygulamakta, genel üretim giderlerini (GÜG) makine saatine (MS) göre tahmini oranla yüklemektedir. Oran, MS başına 60 ₺ değişken kısım ile tahmini sabit giderin 4.000 MS'ye bölünmesiyle bulunan sabit kısımdan oluşmaktadır. Yıl içinde fiilen 3.800 MS çalışılmıştır. Tamamlanan H-9 siparişinin kartı şöyledir:\n\n| Kalem | Değer |\n|---|---|\n| Direkt malzeme | 41.000 ₺ |\n| Direkt işçilik | 26.000 ₺ |\n| Makine süresi | 180 MS |\n| Toplam maliyet | 94.000 ₺ |\n\nBuna göre işletmenin yıl başında tahmin ettiği sabit GÜG toplamı kaç ₺'dir?",
        {
            'A': '240.000',
            'B': '342.000',
            'C': '360.000',
            'D': '600.000',
            'E': '840.000',
        },
        'C',
        "H-9'a yüklenen GÜG: 94.000 − 41.000 − 26.000 = 27.000 ₺.\n\nToplam oran: 27.000 ÷ 180 = 150 ₺/MS. Sabit kısım: 150 − 60 = 90 ₺/MS.\n\nTahmini sabit GÜG: 90 × 4.000 = **360.000 ₺**.\n\nYaygın hata, fiilen çalışılan 3.800 MS ile çarpmaktır; tahmini oran yıl başında öngörülen 4.000 MS üzerinden kurulmuştur.",
        'Maliyet muhasebesi: tahmini yükleme oranının sabit ve değişken kısmı; MSUGT 7/A, 730',
    ),
    '0038': patch(
        'Reklam totemi üreten bir işletmede N-3 siparişi Pres ve Montaj bölümlerinde işlenerek dönem içinde tamamlanmıştır. Genel üretim giderleri (GÜG) Pres bölümünde makine saati (MS) başına 250 ₺, Montaj bölümünde direkt işçilik saati (DİS) başına 125 ₺ olarak yüklenmektedir. Siparişin bilgileri şöyledir:\n\n| Bilgi | Pres | Montaj |\n|---|---|---|\n| Malzeme (₺) | 48.000 | 18.000 |\n| İşçilik (₺) | 22.000 | 32.000 |\n| MS | 100 | 30 |\n| DİS | 90 | 120 |\n\nTablodaki malzeme ve işçilik tutarları siparişe doğrudan yüklenen giderlerdir.\n\nBuna göre direkt giderlerin siparişin toplam üretim maliyeti içindeki payı yüzde kaçtır?',
        {
            'A': '%25',
            'B': '%33,75',
            'C': '%41,25',
            'D': '%58,75',
            'E': '%75',
        },
        'E',
        'Direkt giderler: malzeme 66.000 ₺ + işçilik 54.000 ₺ = 120.000 ₺.\n\nYüklenen GÜG: Pres 100 × 250 = 25.000 ₺, Montaj 120 × 125 = 15.000 ₺; toplam 40.000 ₺.\n\nToplam üretim maliyeti: 160.000 ₺.\n\nDirekt giderlerin payı: 120.000 ÷ 160.000 = **%75**.\n\nYaygın hata, direkt gideri malzemeden ibaret saymaktır; direkt işçilik de siparişe doğrudan yüklenir.',
        'Maliyet muhasebesi: direkt giderlerin toplam maliyetteki payı; MSUGT 7/A, 710-720-730',
    ),
    '0039': patch(
        "71 no.lu sipariş için depodan 48.000 ₺ direkt ilk madde çekilmiş, kullanılmayan 6.000 ₺'lik kısmı depoya iade edilmiştir. Siparişin direkt işçilik gideri 30.000 ₺'dir. GÜG DİMM'in %60'ı oranında yüklenmektedir. Sipariş 120 adet olduğuna göre birim maliyet kaç ₺'dir?",
        {
            'A': '810',
            'B': '840',
            'C': '870',
            'D': '890',
            'E': '1020',
        },
        'A',
        'Net DİMM = 48.000 − 6.000 = 42.000 ₺ (iade sipariş maliyetinden düşülür). GÜG = 42.000 × %60 = 25.200 ₺. Toplam 42.000 + 30.000 + 25.200 = 97.200 ₺; birim **810 ₺**.',
        'Maliyet muhasebesi - sipariş maliyeti (birim maliyet)',
    ),
    '0040': patch(
        "91 no.lu sipariş için 500 adet üretime başlanmış, siparişin özel teknik şartlarından kaynaklanan nedenlerle 20 adet bozuk çıkmıştır. Bozuk birimlerin hurda değeri 1.200 ₺'dir. Bozuk birimlerin maliyeti siparişte bırakılmakta, hurda değeri siparişin maliyetinden düşülmektedir. Siparişin hurda değeri düşülmeden önceki toplam üretim maliyeti 97.200 ₺ olduğuna göre sağlam birimlerin birim maliyeti kaç ₺'dir?",
        {
            'A': '192',
            'B': '194,40',
            'C': '200',
            'D': '202,50',
            'E': '205',
        },
        'C',
        'Bozukluk siparişin özel şartlarından doğduğundan maliyeti siparişte kalır; hurda değeri düşülür: 97.200 − 1.200 = 96.000 ₺. Sağlam birim = 500 − 20 = 480. Birim maliyet 96.000 ÷ 480 = **200 ₺**.',
        'Maliyet muhasebesi - sipariş maliyeti (bozuk mamul)',
    ),
    '0041': patch(
        'Mutfak dolabı üreten bir işletme genel üretim giderlerini (GÜG) makine saatine göre tahmini oranla siparişlere yüklemektedir. Yıl başında GÜG 720.000 ₺, çalışma süresi 12.000 makine saati olarak tahmin edilmiştir. Yıl içinde siparişler için 11.500 makine saati çalışılmış ve şu giderler gerçekleşmiştir:\n\n| Gider | Tutar (₺) |\n|---|---|\n| Endirekt malzeme | 168.000 |\n| Endirekt işçilik | 214.000 |\n| Fabrika enerjisi | 124.000 |\n| Makine amortismanı | 196.000 |\n| Mağaza kirası | 45.000 |\n\nBuna göre yıl sonunda GÜG yükleme farkının tutarı ve yönü aşağıdakilerden hangisidir?',
        {
            'A': '12.000 ₺ eksik yükleme',
            'B': '18.000 ₺ fazla yükleme',
            'C': '30.000 ₺ eksik yükleme',
            'D': '57.000 ₺ eksik yükleme',
            'E': '12.000 ₺ fazla yükleme',
        },
        'A',
        "Tahmini oran: 720.000 ÷ 12.000 = 60 ₺/saat.\n\nYüklenen GÜG: 11.500 × 60 = 690.000 ₺.\n\nFiili GÜG: 168.000 + 214.000 + 124.000 + 196.000 = 702.000 ₺. Mağaza kirası satış gideridir, GÜG'e girmez.\n\nFiili gider yüklenenden büyük olduğundan fark **12.000 ₺ eksik yüklemedir**.\n\nYaygın hata, fiili gideri yüklenen tutar yerine 720.000 ₺'lik bütçeyle karşılaştırmaktır.",
        'Maliyet muhasebesi: eksik ve fazla yükleme; MSUGT 7/A, 730-731',
    ),
    '0042': patch(
        "Tarım römorku üreten bir işletme genel üretim giderlerini (GÜG) direkt işçilik saatine (DİS) göre tahmini oranla yüklemektedir. Yıl başında GÜG 375.000 ₺, süre 7.500 DİS olarak tahmin edilmiştir. Yıl sonunda fiili GÜG 285.000 ₺ olmuş ve 15.000 ₺ fazla yükleme belirlenmiştir. Yıl içinde üç sipariş üzerinde çalışılmıştır:\n\n| Sipariş | Çalışılan süre |\n|---|---|\n| L-1 | 2.400 DİS |\n| L-2 | 2.100 DİS |\n| L-3 | ? |\n\nSiparişlerin tamamına yükleme aynı tahmini oranla yapılmıştır.\n\nBuna göre L-3 siparişinde çalışılan süre kaç DİS'tir?",
        {
            'A': '1.200',
            'B': '1.500',
            'C': '3.000',
            'D': '3.600',
            'E': '6.000',
        },
        'B',
        "Tahmini oran: 375.000 ÷ 7.500 = 50 ₺/DİS.\n\nFazla yüklemede yüklenen tutar fiili giderden büyüktür: 285.000 + 15.000 = 300.000 ₺.\n\nYıl içinde çalışılan süre: 300.000 ÷ 50 = 6.000 DİS.\n\nL-3: 6.000 − 2.400 − 2.100 = **1.500 DİS**.\n\nYaygın hata, fiili GÜG'ü tahmini orana bölmektir; süreyi veren tutar yüklenen GÜG'dür.",
        "Maliyet muhasebesi: yüklenen GÜG'den faaliyet hacmine geçiş; MSUGT 7/A, 730-731",
    ),
    '0043': patch(
        "Sipariş üzerine iş kıyafeti diken bir işletmede M-32 siparişi 80 takımdır ve birim üretim maliyeti 1.450 ₺'dir. Genel üretim giderleri (GÜG) Kesim bölümünde makine saatine, Dikiş bölümünde direkt işçilik saatine göre yüklenmektedir. Sipariş kartındaki bilgiler şöyledir:\n\n| Bilgi | Tutar / süre |\n|---|---|\n| Direkt ilk madde | 46.000 ₺ |\n| Direkt işçilik | 32.000 ₺ |\n| Kesim | 90 makine saati |\n| Dikiş | 250 işçilik saati |\n\nKesim bölümünün yükleme oranı makine saati başına 200 ₺'dir. Siparişin alıcıya teslimi için ayrıca 5.000 ₺ taşıma gideri yapılmıştır.\n\nBuna göre Dikiş bölümünün GÜG yükleme oranı, direkt işçilik saati başına kaç ₺'dir?",
        {
            'A': '60',
            'B': '80',
            'C': '152',
            'D': '208',
            'E': '280',
        },
        'B',
        "Siparişin toplam üretim maliyeti: 80 × 1.450 = 116.000 ₺.\n\nToplam GÜG: 116.000 − 46.000 − 32.000 = 38.000 ₺.\n\nKesim payı: 90 × 200 = 18.000 ₺; Dikiş payı: 38.000 − 18.000 = 20.000 ₺.\n\nDikiş oranı: 20.000 ÷ 250 = **80 ₺**.\n\nYaygın hata, GÜG'ün tamamını Dikiş bölümüne mal etmektir. Taşıma gideri ise satış gideri olduğundan hesaba girmez.",
        'Maliyet muhasebesi: yükleme oranının geriye bulunması; MSUGT 7/A, 730-731',
    ),
    '0044': patch(
        "Endüstriyel pompa üreten bir işletmede genel üretim giderleri (GÜG) Döküm bölümünde makine saati (MS) başına 180 ₺, Torna bölümünde direkt işçilik giderinin (DİG) %80'i, Boya bölümünde direkt işçilik saati (DİS) başına 90 ₺ olarak yüklenmektedir. 25 pompalık T-7 siparişinin bilgileri şöyledir:\n\n| Bölüm | DİG (₺) | Süre |\n|---|---|---|\n| Döküm | 14.000 | 50 MS |\n| Torna | 20.000 | 110 MS |\n| Boya | 9.000 | 60 DİS |\n\nSiparişin direkt ilk madde ve malzeme gideri 52.000 ₺, alıcıya gönderim için yapılan nakliye gideri 8.000 ₺'dir. Satış fiyatı, üretim maliyetine %25 kâr eklenerek bulunmaktadır.\n\nBuna göre bir pompanın satış fiyatı kaç ₺'dir?",
        {
            'A': '6.270',
            'B': '6.670',
            'C': '6.688',
            'D': '7.190',
            'E': '7.260',
        },
        'A',
        'Yüklenen GÜG: Döküm 50 × 180 = 9.000 ₺, Torna 20.000 × %80 = 16.000 ₺, Boya 60 × 90 = 5.400 ₺; toplam 30.400 ₺.\n\nÜretim maliyeti: 52.000 + 43.000 + 30.400 = 125.400 ₺; birim maliyet 5.016 ₺.\n\nSatış fiyatı: 5.016 × 1,25 = **6.270 ₺**.\n\nGönderim nakliyesi pazarlama, satış ve dağıtım gideridir; üretim maliyetine eklenmesi yaygın hatadır.',
        'Maliyet muhasebesi: bölümlere göre farklı yükleme ölçüleri; MSUGT 7/A, 730-760',
    ),
    '0045': patch(
        "Paketleme makinesi üreten bir işletmenin kaynak atölyesinde 6 işçi çalışmaktadır. İşveren payları dâhil aylık işçilik maliyeti kişi başına 36.000 ₺, aylık çalışma süresi kişi başına 200 saattir. Atölyenin aylık toplam süresi şöyle kullanılmıştır:\n\n| Kullanım | Saat |\n|---|---|\n| G-1 siparişi | 400 |\n| G-2 siparişi | 600 |\n| Makine bakımı | 120 |\n| Normal bekleme | 80 |\n\nGenel üretim giderleri (GÜG) direkt işçilik giderlerinin %60'ı oranında yüklenmektedir. 3 makinelik G-2 siparişinin direkt malzeme gideri 132.000 ₺'dir. Sipariş ay içinde başlanıp tamamlanmıştır.\n\nBuna göre G-2 siparişinin birim üretim maliyeti kaç ₺'dir?",
        {
            'A': '80.000',
            'B': '101.600',
            'C': '113.120',
            'D': '116.000',
            'E': '120.800',
        },
        'B',
        "Saat maliyeti: 36.000 ÷ 200 = 180 ₺.\n\nG-2'nin direkt işçiliği: 600 × 180 = 108.000 ₺.\n\nYüklenen GÜG: 108.000 × %60 = 64.800 ₺.\n\nToplam maliyet: 132.000 + 108.000 + 64.800 = 304.800 ₺. Birim maliyet: 304.800 ÷ 3 = **101.600 ₺**.\n\nYaygın hata, bakım ve bekleme ücretini direkt işçiliğe katmaktır; bunlar endirekt işçiliktir ve GÜG oranı içinde siparişe ulaşır.",
        'Maliyet muhasebesi: işçilik süresinin siparişlere dağıtımı; MSUGT 7/A, 720-730',
    ),
    '0046': patch(
        "Tekne pervanesi üreten bir işletmede genel üretim giderleri (GÜG) direkt işçilik giderlerinin (DİG) %75'i oranında yüklenmektedir. Dönemde maliyete eklenen direkt giderler şöyledir:\n\n| Sipariş | Malzeme | DİG |\n|---|---|---|\n| P-1 | 32.000 ₺ | 24.000 ₺ |\n| P-2 | 40.000 ₺ | 36.000 ₺ |\n| P-3 | 27.000 ₺ | 18.000 ₺ |\n\nP-2 siparişi önceki dönemden 22.000 ₺ yarı mamul maliyetiyle devretmiştir; diğerleri bu dönemde başlatılmıştır. P-1 tamamlanıp teslim edilmiştir. 100 adetlik P-2 tamamlanmış, 60 adedi teslim edilmiştir. P-3 devam etmektedir. Dönem başında mamul stoku yoktur.\n\nBuna göre 620 Satılan Mamuller Maliyeti hesabına aktarılan tutar kaç ₺'dir?",
        {
            'A': '74.000',
            'B': '124.000',
            'C': '135.800',
            'D': '149.000',
            'E': '199.000',
        },
        'D',
        "P-1: 32.000 + 24.000 + 18.000 = 74.000 ₺; tamamı satılmıştır.\n\nP-2: 22.000 + 40.000 + 36.000 + 27.000 = 125.000 ₺; teslim edilen kısım 125.000 × 60 ÷ 100 = 75.000 ₺.\n\n620 hesabına aktarılan: 74.000 + 75.000 = **149.000 ₺**.\n\nP-3 151, P-2'nin kalan 40 adedi 152 hesabında izlenir.\n\nYaygın hata, P-2'nin önceki dönemden devreden 22.000 ₺'lik maliyetini unutmaktır.",
        'Maliyet muhasebesi: tamamlanan ve satılan siparişler; MSUGT 7/A, 151-152-620',
    ),
    '0047': patch(
        "7/A seçeneğini uygulayan ve sipariş üzerine tekne koltuğu üreten bir işletme, genel üretim giderlerini direkt işçilik giderlerinin %120'si oranında tahmini olarak yüklemektedir. Dönemde siparişlerin direkt işçilik gideri toplamı 230.000 ₺ olmuş, 730 Genel Üretim Giderleri hesabında 264.000 ₺ fiili gider toplanmıştır. Yükleme kayıtları 731 Genel Üretim Giderleri Yansıtma hesabıyla yapılmıştır. İşletme yükleme farkını, tutarı önemsiz olduğu için fark hesaplarını (732-734) kullanmadan doğrudan 620 Satılan Mamuller Maliyeti hesabına aktarmaktadır.\n\nBuna göre 730 ve 731 hesaplarını kapatan kayıt aşağıdakilerden hangisidir?",
        {
            'A': '731 borç 264.000 ₺; 620 borç 12.000 ₺; 730 alacak 276.000 ₺',
            'B': '731 borç 230.000 ₺; 620 borç 34.000 ₺; 730 alacak 264.000 ₺',
            'C': '731 borç 276.000 ₺; 730 alacak 264.000 ₺; 620 alacak 12.000 ₺',
            'D': '731 borç 276.000 ₺; 730 alacak 230.000 ₺; 620 alacak 46.000 ₺',
            'E': '730 borç 264.000 ₺; 620 borç 12.000 ₺; 731 alacak 276.000 ₺',
        },
        'C',
        "Yüklenen GÜG: 230.000 × %120 = 276.000 ₺; 731 hesabı bu tutarda alacak kalanı verir.\n\nFiili GÜG 264.000 ₺ olup 730 hesabının borç kalanıdır.\n\nFazla yükleme: 276.000 − 264.000 = 12.000 ₺.\n\nKapanışta **731 borçlandırılır (276.000 ₺), 730 alacaklandırılır (264.000 ₺), 620 alacaklandırılır (12.000 ₺)**.\n\nYaygın hata, fazla yüklemede 620'yi borçlandırmaktır; satışların maliyeti fazla hesaplandığı için azaltılır.",
        'Maliyet muhasebesi: yükleme farkının kapatılması; MSUGT 7/A, 730-731-620',
    ),
    '0048': patch(
        "103 no'lu siparişin toplam üretim maliyeti 160.000 ₺ olarak hesaplanmıştır. Siparişin maliyet kartındaki DİMM 80.000 ₺, DİG 40.000 ₺'dir. İşletmede makine saati esaslı genel üretim gideri yükleme oranı 20 ₺/saat olduğuna göre bu sipariş kaç makine saati kullanmıştır?",
        {
            'A': '1.000',
            'B': '2.000',
            'C': '4.000',
            'D': '6.000',
            'E': '800.000',
        },
        'B',
        'Siparişe yüklenen GÜG = toplam maliyet − DİMM − DİG = 160.000 − 80.000 − 40.000 = 40.000 ₺. Kullanılan makine saati = yüklenen GÜG ÷ oran = 40.000 ÷ 20 = **2.000 saat**.',
        'Maliyet muhasebesi - sipariş maliyeti (çok adımlı)',
    ),
    '0049': patch(
        "Otel mobilyası üreten bir işletme, 60 koltuktan oluşan O-5 siparişini koltuk başına 5.000 ₺ (KDV hariç) fiyatla satmıştır. Satış fiyatı, üretim maliyetine bu maliyetin %25'i kadar brüt kâr eklenerek belirlenmiştir. Siparişe ilişkin diğer bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Direkt malzeme | 96.000 ₺ |\n| Direkt işçilik | 500 saat |\n| Saat ücreti | 150 ₺ |\n| Pazarlama gideri | 9.000 ₺ |\n\nSipariş dönem içinde başlanıp tamamlanmış ve tamamı teslim edilmiştir.\n\nBuna göre O-5 siparişine yüklenen genel üretim gideri (GÜG) kaç ₺'dir?",
        {
            'A': '54.000',
            'B': '60.000',
            'C': '69.000',
            'D': '129.000',
            'E': '144.000',
        },
        'C',
        "Satış tutarı: 60 × 5.000 = 300.000 ₺.\n\nKâr maliyet üzerinden %25 olduğundan üretim maliyeti: 300.000 ÷ 1,25 = 240.000 ₺.\n\nDirekt işçilik: 500 × 150 = 75.000 ₺.\n\nGÜG: 240.000 − 96.000 − 75.000 = **69.000 ₺**.\n\nYaygın hata, kârı satış tutarının %25'i olarak düşmektir. Pazarlama gideri dönem gideridir; üretim maliyetinin içinde aranmaz.",
        "Maliyet muhasebesi: satış fiyatından maliyete ve GÜG'e geçiş; MSUGT 7/A, 730-760",
    ),
    '0050': patch(
        "Bir dönemde dört siparişle çalışılmıştır: 101 (100.000 ₺), 102 (160.000 ₺) ve 103 (90.000 ₺) no'lu siparişler tamamlanmış; 104 no'lu sipariş (70.000 ₺) dönem sonunda devam etmektedir. Dönem sonunda 151 YARI MAMULLER hesabında izlenecek tutar kaç ₺'dir?",
        {
            'A': '70.000',
            'B': '90.000',
            'C': '160.000',
            'D': '350.000',
            'E': '420.000',
        },
        'A',
        "Tamamlanmamış (devam eden) siparişin maliyeti dönem sonunda **151 YARI MAMULLER** hesabında kalır: **70.000 ₺**. Tamamlanan üç siparişin 350.000 ₺'lik maliyeti 152 MAMULLER'e aktarılır; dönemin toplam üretim maliyeti ise 420.000 ₺'dir.",
        'Maliyet muhasebesi - sipariş maliyeti (çok adımlı)',
    ),
    '0051': patch(
        "Sipariş maliyetleme sistemini kullanan bir işletmenin üretim bölümlerinde gerçekleşen genel üretim giderleri AB bölümünde 12.000 ₺, XY bölümünde 30.000 ₺'dir. AB bölümündeki faaliyetin %25'i Sipariş 1, %50'si Sipariş 2 ve kalanı diğer siparişlerle; XY bölümündeki faaliyetin %40'ı Sipariş 1, %30'u Sipariş 2 ve kalanı diğer siparişlerle ilgilidir. Dönemde 150 adet Sipariş 1 ve 300 adet Sipariş 2 üretildiğine göre, iki siparişin genel üretim giderlerinden birim başına aldığı paylar toplamı kaç ₺'dir?",
        {
            'A': '50',
            'B': '75',
            'C': '100',
            'D': '150',
            'E': '225',
        },
        'D',
        'Sipariş 1: 12.000 × %25 + 30.000 × %40 = 3.000 + 12.000 = 15.000 ₺ → birim 100 ₺. Sipariş 2: 12.000 × %50 + 30.000 × %30 = 6.000 + 9.000 = 15.000 ₺ → birim 50 ₺. Toplam **150 ₺**.',
        'Maliyet muhasebesi - sipariş maliyeti (GÜG dağıtımı)',
    ),
    '0052': patch(
        "Sipariş maliyet sistemini uygulayan bir işletmede A, B ve C siparişleri dönem içinde başlanıp tamamlanmıştır:\n\n| Bilgi | Sipariş A | Sipariş B | Sipariş C |\n|---|---|---|---|\n| Üretim (adet) | 400 | 600 | 1.000 |\n| DİMM (₺) | 40.000 | 36.000 | 30.000 |\n| Direkt işçilik (₺) | 16.000 | 24.000 | 20.000 |\n| Makine saati | 150 | 250 | 100 |\n\nDönemin fiili genel üretim giderleri: çeşitli giderler 12.000 ₺, vergi, resim ve harçlar 3.000 ₺, amortisman 20.000 ₺, endirekt işçilik 15.000 ₺. GÜG siparişlere makine saatine göre dağıtıldığına göre C siparişinin birim üretim maliyeti kaç ₺'dir?",
        {
            'A': '50',
            'B': '57',
            'C': '60',
            'D': '70',
            'E': '75',
        },
        'C',
        "Fiili GÜG = 12.000 + 3.000 + 20.000 + 15.000 = 50.000 ₺ (endirekt işçilik GÜG'dür). Oran 50.000 ÷ 500 MS = 100 ₺/MS. C'nin GÜG payı 100 × 100 = 10.000 ₺; toplam maliyet 30.000 + 20.000 + 10.000 = 60.000 ₺; birim **60 ₺**.",
        'Maliyet muhasebesi - sipariş maliyeti (GÜG dağıtımı)',
    ),
    '0053': patch(
        "Sipariş maliyet sistemini uygulayan bir işletmede 31, 32 ve 33 no.lu siparişler dönem içinde tamamlanmıştır. Fiili genel üretim giderleri 144.000 ₺ olup siparişlere direkt işçilik giderleri esas alınarak dağıtılmaktadır:\n\n| Bilgi | 31 no.lu | 32 no.lu | 33 no.lu |\n|---|---|---|---|\n| Üretim (adet) | 400 | 800 | 500 |\n| DİMM (₺) | 20.000 | 50.000 | 20.000 |\n| Direkt işçilik (₺) | 12.000 | 20.000 | 16.000 |\n| Direkt işçilik saati | 100 | 250 | 150 |\n\nBuna göre 33 no.lu siparişe yüklenen birim başına genel üretim gideri kaç ₺'dir?",
        {
            'A': '32',
            'B': '64',
            'C': '86,40',
            'D': '96',
            'E': '120',
        },
        'D',
        'Oran = 144.000 ÷ (12.000 + 20.000 + 16.000) = 3 ₺ GÜG / 1 ₺ DİG. 33 no.lu siparişin payı 16.000 × 3 = 48.000 ₺; birim başına 48.000 ÷ 500 = **96 ₺**. Esas direkt işçilik tutarıdır, saat değil.',
        'Maliyet muhasebesi - sipariş maliyeti (GÜG dağıtımı)',
    ),
    '0054': patch(
        "Bir işletme önceki dönemde üretimine başladığı 301, 302 ve 303 no.lu siparişleri bu dönemde tamamlamıştır. GÜG makine saatine göre 150 ₺/saat oranıyla yüklenmektedir. Dönemde makineler 600 saat çalışmış olup sürenin %40'ı 301, %35'i 302, %25'i 303 no.lu siparişe aittir:\n\n| Bilgi | 301 | 302 | 303 |\n|---|---|---|---|\n| Dönem başı yarı mamul maliyeti (₺) | 12.000 | 15.000 | 9.000 |\n| Dönemin direkt giderleri (₺) | 30.000 | 40.000 | 27.000 |\n| Üretim miktarı (koli) | 200 | 250 | 300 |\n\nÜretim kaybı olmadığına göre 303 no.lu siparişin birim üretim maliyeti kaç ₺'dir?",
        {
            'A': '120',
            'B': '150',
            'C': '165',
            'D': '195',
            'E': '270',
        },
        'D',
        "303'e yüklenen GÜG = 600 × %25 × 150 = 22.500 ₺. Toplam maliyet = dönem başı yarı mamul 9.000 + dönem direkt giderleri 27.000 + GÜG 22.500 = 58.500 ₺; birim **195 ₺**. Önceki dönemden devreden maliyet siparişin maliyetine dahildir.",
        'Maliyet muhasebesi - sipariş maliyeti (dönem başı yarı mamul)',
    ),
    '0055': patch(
        "Sipariş maliyet sistemini kullanan bir işletmenin iki esas üretim gider yerinde üretilen S12 siparişine ait veriler şöyledir:\n\n| Gider | EÜGY I (₺) | EÜGY II (₺) |\n|---|---|---|\n| DİMM | 18.000 | 3.000 |\n| Direkt işçilik | 12.000 | 16.000 |\n| GÜG | 7.200 | ? |\n\nSiparişin satış fiyatı 90.000 ₺, brüt satış kârı 21.800 ₺'dir. Buna göre EÜGY II'de oluşan GÜG'ün aynı yerdeki direkt işçilik giderine oranı yüzde kaçtır?",
        {
            'A': '%25',
            'B': '%40',
            'C': '%60',
            'D': '%75',
            'E': '%133',
        },
        'D',
        'Toplam maliyet = 90.000 − 21.800 = 68.200 ₺. Bilinen giderler 37.200 + 19.000 = 56.200 ₺ → EÜGY II GÜG = 12.000 ₺. Oran 12.000 ÷ 16.000 = **%75**.',
        'Maliyet muhasebesi - sipariş maliyeti (tersine)',
    ),
    '0056': patch(
        "Sipariş maliyet sistemini kullanan bir işletme fiili genel üretim giderlerini makine saatine göre siparişlere yüklemektedir. Dönemin fiili GÜG toplamı 504.000 ₺'dir:\n\n| Sipariş | Makine saati | Üretim (kg) |\n|---|---|---|\n| KAR1 | 1.500 | 45.000 |\n| KAR2 | 700 | 25.000 |\n| KAR3 | 1.800 | 30.000 |\n\nTüm siparişler tamamlandığına göre KAR1 siparişinin kg başına genel üretim gideri kaç ₺'dir?",
        {
            'A': '1,89',
            'B': '4,20',
            'C': '5,04',
            'D': '7,56',
            'E': '126',
        },
        'B',
        "Oran = 504.000 ÷ 4.000 MS = 126 ₺/MS. KAR1'in payı 1.500 × 126 = 189.000 ₺; kg başına 189.000 ÷ 45.000 = **4,20 ₺**.",
        'Maliyet muhasebesi - sipariş maliyeti (GÜG dağıtımı)',
    ),
    '0057': patch(
        "Sipariş maliyet sistemini uygulayan bir işletmede dönem sonunda 18.000 ₺ eksik yüklenmiş GÜG tespit edilmiştir. Fark önemli tutarda olduğundan 151 (60.000 ₺), 152 (90.000 ₺) ve 620 (150.000 ₺) hesaplarının bakiyeleri oranında dağıtılacaktır. Buna göre 152 Mamuller hesabına düşen pay kaç ₺'dir?",
        {
            'A': '3.600',
            'B': '5.400',
            'C': '6.000',
            'D': '9.000',
            'E': '18.000',
        },
        'B',
        "Dağıtım anahtarı 60.000 + 90.000 + 150.000 = 300.000 ₺. 152'nin payı 18.000 × 90.000 ÷ 300.000 = **5.400 ₺**; eksik yükleme olduğundan 152 bu tutarla borçlandırılır.",
        'Maliyet muhasebesi - sipariş maliyeti (yükleme farkı)',
    ),
    '0058': patch(
        "Bir işletmede X bölümünün GÜG'ü 120.000 ₺ olup 4.000 makine saati (MS) esasıyla, Y bölümünün GÜG'ü 80.000 ₺ olup 2.000 direkt işçilik saati (DİS) esasıyla yüklenmektedir. X bölümünde dönemde ayrıca 3.000 DİS çalışılmıştır. 55 no.lu sipariş X bölümünde 100 MS ve 20 DİS, Y bölümünde 10 DİS kullanmıştır. İşletme bölüm oranları yerine fabrika geneli tek bir DİS oranı kullansaydı 55 no.lu siparişe yüklenen GÜG nasıl değişirdi?",
        {
            'A': '2.200 ₺ azalırdı',
            'B': '1.200 ₺ azalırdı',
            'C': '2.200 ₺ artardı',
            'D': 'Değişmezdi',
            'E': '3.400 ₺ azalırdı',
        },
        'A',
        'Bölüm oranları: X 30 ₺/MS, Y 40 ₺/DİS → 100 × 30 + 10 × 40 = 3.400 ₺. Fabrika geneli oran: 200.000 ÷ (3.000 + 2.000) DİS = 40 ₺/DİS → (20 + 10) × 40 = 1.200 ₺. Yüklenen GÜG **2.200 ₺ azalır**; makineyi yoğun kullanan sipariş tek oranla eksik maliyetlenir.',
        'Maliyet muhasebesi - sipariş maliyeti (yükleme oranı)',
    ),
    '0059': patch(
        "Müşterinin teslim tarihini öne çekmesi üzerine 81 no.lu sipariş için 200 saatlik çalışmanın 40 saati fazla mesaiyle yapılmıştır. Normal saat ücreti 200 ₺ olup fazla mesai saatlerine %50 zam ödenmiştir. Siparişin DİMM gideri 60.000 ₺'dir; GÜG, direkt işçilik saati başına 120 ₺ yüklenmektedir. Buna göre siparişin toplam maliyeti kaç ₺'dir?",
        {
            'A': '104.000',
            'B': '124.000',
            'C': '128.000',
            'D': '132.000',
            'E': '136.000',
        },
        'C',
        "Fazla mesai müşterinin isteğinden doğduğu için zammı doğrudan bu siparişe yüklenir: 40 × 200 × %50 = 4.000 ₺. Direkt işçilik 200 × 200 + 4.000 = 44.000 ₺; GÜG 200 × 120 = 24.000 ₺. Toplam **128.000 ₺**. Genel üretim planlamasından doğan fazla mesaide zam GÜG'e yazılırdı.",
        'Maliyet muhasebesi - sipariş maliyeti (direkt işçilik)',
    ),
    '0060': patch(
        'Sipariş maliyet sisteminde işçilik giderlerinin sınıflandırılmasıyla ilgili aşağıdaki ifadelerden hangileri doğrudur?\n\nI. Siparişlere malzeme taşıyan işçinin ücreti, taşıdığı siparişlerin direkt işçilik gideridir.\n\nII. Üretici işçinin olağan sayılan boş süresi için ödenen ücret, siparişlerin direkt işçilik giderine eklenmez.\n\nIII. Üretici işçinin makine bakımına harcadığı süre için ödenen ücret endirekt işçiliktir.',
        {
            'A': 'Yalnız I',
            'B': 'I ve III',
            'C': 'II ve III',
            'D': 'Yalnız II',
            'E': 'I, II ve III',
        },
        'C',
        "**I yanlıştır:** malzeme taşıma belirli bir siparişin üzerinde yapılan işçilik değildir; endirekt işçiliktir ve GÜG'e yazılır. **II doğrudur:** boş sürede herhangi bir siparişin üzerinde çalışılmadığından ücreti direkt işçilik olmaz. **III doğrudur:** bakım süresi üretici işçiye ödense de endirekt işçiliktir. Doğru cevap **II ve III**.",
        'Maliyet muhasebesi - sipariş maliyeti (direkt işçilik)',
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
    print(f"1 paket / {len(PATCHES)} soru ('Siparis Maliyeti' yapisal kalibrasyon) iki repoda dogrulandi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
