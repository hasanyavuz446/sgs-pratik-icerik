#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Safha Maliyeti — YAPISAL kalibrasyon (kalip kok -> kural uygulamasi).

Hukuk ailesi yapisal kalibrasyon turu. Paketin 60 sorusunun TAMAMI yeniden
yazildi. tools/sgs/yapisal_pipeline.py ile uretildi.

Maliyet muhasebesi tablolu tur. Gercek sinavin 15 safha sorusu hep donem basi yari mamul (DBYM) ve FIFO/ortalama ayrimi iceriyor; eski pakette DBYM hic yoktu. 26 soru korundu (mutlak ifadeli celdiriciler gercek icerikle yenilendi); 34 yeni tablolu soru: FIFO ve ortalama esdeger birim, birim maliyet, tamamlanan ve DSYM maliyeti, yontem farki, uc unsurlu farkli tamamlanma dereceleri, DBYM'yi tamamlama maliyeti, tersine sorular (DBYM/DSYM tamamlanma derecesi, hedef birim maliyet icin DBYM tutari, eksik DSYM miktari), iki safhali miktar saglama, onceki safha maliyeti, normal/anormal fire. Tutarlar Fraction ile hesaplandi, her veri setinde tamamlanan + DSYM (+ anormal fire) = toplam maliyet saglamasi assert edildi.

IKI KAPI: §5 boy (beraberlik + oncul secicileri DAHIL) · §1 bilissel duzey
(60'lik pakette duzey 0 <=6, duzey 0+1 <=24, duzey 2 >=24, duzey 3 >=12).

Dayanak: Maliyet muhasebesi - safha (evre) maliyet sistemi
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
APP_ROOT = ROOT.parent / "smmm_sgs_pratik" / "assets"
RELATIVE_PATH = "content/maliyet_muhasebesi/safha_maliyeti.json"
STYLE_REF = 'SGS Maliyet Muhasebesi (tablolu çok adımlı; gerçek sınav profiline kalibre)'
ONEK = "mmuh-safha-gen-"


def patch(stem, options, answer, solution, ref='Maliyet muhasebesi - safha maliyeti'):
    return {
        "stem": stem, "options": options, "answer": answer, "solution": solution,
        "source": {"kind": "generated", "styleRef": STYLE_REF,
                   "legislationRef": ref},
        "validYear": 2026, "mockExamId": None,
    }


_PATCHES = {
    '0001': patch(
        "İki safhada mercimek çorbası üreten bir işletmenin II. safhasında dönem başı yarı mamul yoktur. Safhanın başında ayrılan normal fire eşdeğer birime katılmamakta, maliyeti kalan sağlam birimlere yayılmaktadır. Bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| I. safhadan devralınan | 10.000 birim |\n| Devralınan birim maliyeti | 57 ₺ |\n| Normal fire | 500 birim |\n| Dönemde tamamlanan | 8.000 birim |\n| Dönem sonu yarı mamul | 1.500 birim |\n| Şekillendirme gideri | 215.000 ₺ |\n\nDönem sonu yarı mamuller şekillendirme açısından %40 tamamlanmıştır; II. safhada malzeme eklenmemektedir.\n\nBuna göre mamul ambarına aktarılan ürünlerin toplam maliyeti kaç ₺'dir?",
        {
            'A': '656.000',
            'B': '671.000',
            'C': '680.000',
            'D': '695.000',
            'E': '722.500',
        },
        'C',
        'Devralınan maliyet 10.000 × 57 = 570.000 ₺, 9.500 sağlam birime yayılır: 60 ₺. Şekillendirme eşdeğeri 8.000 + 600 = 8.600; 215.000 ÷ 8.600 = 25 ₺. Tamamlananlar = 8.000 × 85 = **680.000 ₺**. Sık yapılan hata, önceki safha maliyetini fireden önceki 57 ₺ ile almaktır; böylece firenin maliyeti açıkta kalır.',
        'Maliyet muhasebesi: ikinci safhada normal fire (MSUGT 7/A)',
    ),
    '0002': patch(
        "Dönem başı yarı mamulü bulunmayan bir safhada direkt ilk madde ve malzeme (DİMM) safha başında topluca verilmektedir. Dönemde 9.000 birim tamamlanmış, dönem sonunda 3.000 birim yarı mamul kalmıştır (DİMM bakımından %100, dönüştürme bakımından %60 tamamlanmış). DİMM maliyeti 360.000 ₺, dönüştürme (DİG + GÜG) maliyeti 378.000 ₺ olduğuna göre tamamlanmış bir birimin toplam maliyeti kaç ₺'dir?",
        {
            'A': '55',
            'B': '60',
            'C': '61,50',
            'D': '65',
            'E': '70',
        },
        'D',
        'DİMM eşdeğeri = 9.000 + 3.000 = 12.000 birim → DİMM birim maliyeti = 360.000 ÷ 12.000 = 30 ₺. Dönüştürme eşdeğeri = 9.000 + (3.000 × %60) = 10.800 birim → dönüştürme birim maliyeti = 378.000 ÷ 10.800 = 35 ₺. Tam birim maliyeti = 30 + 35 = **65 ₺**. (İki unsura tek eşdeğer uygulamak yanlıştır; DİMM ile dönüştürmenin tamamlanma dereceleri farklıdır.)',
        'Maliyet muhasebesi - safha maliyeti (çok adımlı)',
    ),
    '0003': patch(
        'Tek safhada cam elyaf levha üreten bir işletme ağırlıklı ortalama maliyet yöntemini kullanmaktadır. Üretim kaybı yoktur. Döneme ait bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Dönem başı yarı mamul (DBYM) | 4.000 birim |\n| Dönemde tamamlanan | 19.000 birim |\n| Dönem sonu yarı mamul (DSYM) | 5.000 birim |\n| DBYM şekillendirme maliyeti | 116.000 ₺ |\n| Dönemin direkt işçilik gideri | 354.000 ₺ |\n| Dönemin genel üretim gideri | 530.000 ₺ |\n\nŞekillendirme açısından DBYM %75, DSYM %20 oranında tamamlanmıştır.\n\nİşletme ortalama yöntem yerine ilk giren ilk çıkar (FIFO) yöntemini kullansaydı şekillendirme eşdeğer birim maliyeti nasıl değişirdi?',
        {
            'A': '5,80 ₺ azalırdı',
            'B': '2 ₺ artardı',
            'C': 'Değişmezdi',
            'D': '7,80 ₺ artardı',
            'E': '2 ₺ azalırdı',
        },
        'B',
        'Ortalama: eşdeğer birim 19.000 + 1.000 = 20.000; (116.000 + 884.000) ÷ 20.000 = 50 ₺. FIFO: eşdeğer birim 20.000 − 3.000 = 17.000; yalnız dönem gideri alınır, 884.000 ÷ 17.000 = 52 ₺. Birim maliyet **2 ₺ artardı**. Sık yapılan hata, ortalama yöntemde dönem başı stokun maliyetini paya eklememektir.',
        'Maliyet muhasebesi: ortalama ve FIFO birim maliyet farkı (MSUGT 7/A)',
    ),
    '0004': patch(
        "Dönem başı yarı mamulü bulunmayan bir safhada dönemde 8.000 birim tamamlanmış, dönem sonunda 4.000 birim yarı mamul kalmıştır (dönüştürme bakımından %50 tamamlanmış). Dönemin dönüştürme (DİG + GÜG) maliyeti 400.000 ₺ olduğuna göre tamamlanan birimlere yüklenen dönüştürme maliyeti kaç ₺'dir?",
        {
            'A': '80.000',
            'B': '200.000',
            'C': '266.667',
            'D': '320.000',
            'E': '400.000',
        },
        'D',
        'Dönüştürme eşdeğeri = 8.000 + (4.000 × %50) = 10.000 birim. Dönüştürme birim maliyeti = 400.000 ÷ 10.000 = 40 ₺. Tamamlananlara yüklenen = 8.000 × 40 = **320.000 ₺**. (Kalan 80.000 ₺ yarı mamulün dönüştürme payıdır.)',
        'Maliyet muhasebesi - safha maliyeti (çok adımlı)',
    ),
    '0005': patch(
        'Tek safhada cam kavanoz üreten bir işletmede dönem başı yarı mamul ve üretim kaybı yoktur. Dönemde 14.000 birim tamamlanmıştır. Safhanın maliyet raporundan alınan bilgiler şöyledir:\n\n| Bilgi | DİMM | Şekil. |\n|---|---|---|\n| Gider (₺) | 450.000 | 528.000 |\n| Birim (₺) | 25 | 33 |\n\nDİMM: direkt ilk madde ve malzeme; şekil.: şekillendirme. "Birim" satırı eşdeğer birim maliyetleri göstermektedir.\n\nBuna göre dönem sonu yarı mamul stokunun maliyeti kaç ₺\'dir?',
        {
            'A': '66.000',
            'B': '100.000',
            'C': '166.000',
            'D': '232.000',
            'E': '812.000',
        },
        'C',
        "Tamamlanan bir birimin maliyeti 25 + 33 = 58 ₺, tamamlananların maliyeti 14.000 × 58 = 812.000 ₺'dir. Toplam gider 978.000 ₺ olduğundan yarı mamule 978.000 − 812.000 = **166.000 ₺** kalır. Sağlama: DİMM eşdeğeri 18.000, şekillendirme eşdeğeri 16.000 birimdir; 4.000 × 25 + 2.000 × 33 = 166.000 ₺. Yarı mamulün 4.000 birimini 58 ₺ ile değerlemek şekillendirmeyi fazla yükler.",
        'Maliyet muhasebesi: safha maliyeti, dönem sonu yarı mamul',
    ),
    '0006': patch(
        "İki safhada karton ambalaj üreten bir işletme ağırlıklı ortalama maliyet yöntemini kullanmaktadır. Üretim kaybı yoktur; direkt ilk madde ve malzeme (DİMM) I. safhanın başında verilmektedir. I. safhada dönem başında 1.500 birim yarı mamul bulunmakta, dönemde 10.500 birimin üretimine başlanmıştır. Tamamlanan 10.000 birim II. safhaya devredilmiştir. I. safhanın maliyetleri şöyledir:\n\n| Unsur | Dönem başı (₺) | Dönem (₺) |\n|---|---|---|\n| DİMM | 45.000 | 339.000 |\n| Şekil. | 12.000 | 258.000 |\n\nŞekil.: şekillendirme. Dönem sonu yarı mamuller şekillendirme açısından %40 tamamlanmıştır.\n\nBuna göre I. safhadan II. safhaya devreden maliyet kaç ₺'dir?",
        {
            'A': '540.000',
            'B': '570.000',
            'C': '597.000',
            'D': '627.000',
            'E': '654.000',
        },
        'B',
        "Dönem sonu yarı mamul = 1.500 + 10.500 − 10.000 = 2.000 birim. DİMM: 384.000 ÷ 12.000 = 32 ₺. Şekillendirme: 270.000 ÷ (10.000 + 800) = 25 ₺. Devreden maliyet = 10.000 × 57 = **570.000 ₺**. Sağlama: 654.000 − (64.000 + 20.000) = 570.000. Sık yapılan hata, yarı mamulde kalan 84.000 ₺'yi de devretmektir.",
        'Maliyet muhasebesi: ikinci safhaya devreden maliyet (MSUGT 7/A)',
    ),
    '0007': patch(
        "Safha maliyeti sisteminde 'normal fire' ile 'anormal fire' arasındaki temel fark aşağıdakilerden hangisidir?",
        {
            'A': 'Normal fire de anormal fire de kalan sağlam mamullerin maliyetine yüklenir; ikisi arasında herhangi bir işlem ya da kayıt farkı bulunmaz ve tümü sağlam mamule biner',
            'B': 'Anormal fire kalan sağlam mamulün maliyetine yüklenir; normal fire ise beklenmedik sayılıp dönem zararı olarak ayrılır',
            'C': 'Normal fire üretimin doğası gereği kaçınılmazdır ve mamul maliyetine yüklenir; anormal fire beklenenin üzerindedir ve genellikle dönem gideri/zararı yazılır',
            'D': 'Normal fire ile anormal fire arasında hiçbir fark yoktur; her ikisi de aynı biçimde doğrudan mamul maliyetine dahil edilir ve stok değerini artırır',
            'E': 'Normal fire de anormal fire de doğrudan dönem gideri/zararı olarak yazılır; hiçbiri kalan sağlam mamulün maliyetine yüklenmez',
        },
        'C',
        '**Normal fire** üretimin doğası gereği kaçınılmazdır; kalan sağlam mamullerin **maliyetine yüklenir**. **Anormal fire** beklenen düzeyin üzerindedir; genellikle **dönem gideri/zararı** olarak ayrılır, mamul maliyetini şişirmez.',
        'Maliyet muhasebesi - fire',
    ),
    '0008': patch(
        "Tek safhada ahşap parke üreten ve ağırlıklı ortalama maliyet yöntemini kullanan bir işletmede üretim kaybı yoktur. Direkt ilk madde ve malzeme (DİMM) başta verilmektedir. Bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Dönemde tamamlanan | 10.500 birim |\n| Dönem sonu yarı mamul | 2.500 birim |\n| Dönem başı DİMM maliyeti | 47.000 ₺ |\n| Dönemin DİMM gideri | 603.000 ₺ |\n| Dönem başı şekillendirme maliyeti | 38.000 ₺ |\n| Tamamlanan mamulün birim maliyeti | 94 ₺ |\n\nDönem sonu yarı mamuller şekillendirme açısından %60 tamamlanmıştır. Dönemin genel üretim gideri, direkt işçilik giderinin %150'sidir.\n\nBuna göre dönemin direkt işçilik gideri kaç ₺'dir?",
        {
            'A': '169.600',
            'B': '196.000',
            'C': '211.200',
            'D': '213.600',
            'E': '294.000',
        },
        'B',
        "DİMM birim maliyeti = 650.000 ÷ 13.000 = 50 ₺; şekillendirme 94 − 50 = 44 ₺. Eşdeğer birim 10.500 + 1.500 = 12.000, toplam 528.000 ₺. Dönemin gideri 528.000 − 38.000 = 490.000 ₺. İşçilik 1, genel üretim 1,5 pay: 490.000 ÷ 2,5 = **196.000 ₺**. Sık yapılan hata, dönem başından devreden 38.000 ₺'yi bu dönemin gideri saymaktır.",
        'Maliyet muhasebesi: birim maliyetten dönem giderine (MSUGT 7/A)',
    ),
    '0009': patch(
        "Tek safhada elektrik izolatörü üreten bir işletmede bozuk birimler, şekillendirmenin %50'si tamamlandığında yapılan kontrolde ayrılmaktadır. Direkt ilk madde ve malzeme (DİMM) başta verilmektedir. Bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Dönem başı yarı mamul | 1.800 birim |\n| Dönemde başlanan | 26.000 birim |\n| Tamamlanan sağlam mamul | 24.000 birim |\n| Dönem sonu yarı mamul | 2.300 birim |\n| DİMM eşdeğer birim maliyeti | 42 ₺ |\n| Şekillendirme eşdeğer birim maliyeti | 38 ₺ |\n\nTamamlanan sağlam mamulün %5'i kadar fire normal kabul edilmektedir. Firelerin satış değeri yoktur.\n\nBuna göre dönemin anormal fire maliyeti kaç ₺'dir?",
        {
            'A': '12.200',
            'B': '18.300',
            'C': '24.000',
            'D': '73.200',
            'E': '91.500',
        },
        'B',
        'Toplam fire = 1.800 + 26.000 − 24.000 − 2.300 = 1.500 birim. Normal fire = 24.000 × 0,05 = 1.200; anormal fire 300 birimdir. Kontrol noktasında bir fire 42 + 38 × 0,50 = 61 ₺ maliyet taşır. Anormal fire maliyeti = 300 × 61 = **18.300 ₺**. Sık yapılan hata, yarı yolda ayrılan birime şekillendirmenin tamamını yüklemektir.',
        'Maliyet muhasebesi: normal ve anormal fire (MSUGT 7/A)',
    ),
    '0010': patch(
        "Tek safhada tek tip mamul üreten ve üretim kaybı bulunmayan bir işletmenin döneme ait bilgileri aşağıdaki gibidir:\n\n| Miktar verileri | Birim |\n|---|---|\n| Dönem başı yarı mamul (DBYM) | 2.000 |\n| Dönemde üretime başlanan | 18.000 |\n| Dönemde tamamlanan | 16.000 |\n| Dönem sonu yarı mamul (DSYM) | 4.000 |\n\n| Maliyet unsuru | DBYM maliyeti (₺) | Dönem maliyeti (₺) |\n|---|---|---|\n| Direkt ilk madde ve malzeme | 29.000 | 288.000 |\n| Direkt işçilik | 10.200 | 168.000 |\n| Genel üretim | 15.300 | 252.000 |\n\nDirekt ilk madde ve malzeme üretimin başında verilmektedir. Şekillendirme (direkt işçilik + genel üretim) açısından DBYM %60, DSYM %50 oranında tamamlanmıştır.\n\nAğırlıklı ortalama maliyet yöntemine göre direkt ilk madde ve malzeme açısından eşdeğer birim maliyeti kaç ₺'dir?",
        {
            'A': '15,85',
            'B': '16',
            'C': '17,20',
            'D': '17,30',
            'E': '18',
        },
        'A',
        "Ortalama yöntemde DBYM maliyeti dönem maliyetine eklenir: 29.000 + 288.000 = 317.000 ₺. Eşdeğer birim = tamamlanan + DSYM eşdeğeri = 16.000 + 4.000 = 20.000. Birim maliyet = 317.000 ÷ 20.000 = **15,85 ₺**. FIFO'da ise yalnız dönem maliyeti 18.000 birime bölünür ve 16 ₺ bulunur.",
        'Maliyet muhasebesi - safha maliyeti (ortalama yöntem)',
    ),
    '0011': patch(
        'Tek safhada tek tip mamul üreten ve üretim kaybı bulunmayan bir işletmenin döneme ait bilgileri aşağıdaki gibidir:\n\n| Miktar verileri | Birim |\n|---|---|\n| Dönem başı yarı mamul (DBYM) | 3.000 |\n| Dönemde üretime başlanan | 15.000 |\n| Dönemde tamamlanan | 14.000 |\n| Dönem sonu yarı mamul (DSYM) | 4.000 |\n\n| Maliyet unsuru | DBYM maliyeti (₺) | Dönem maliyeti (₺) |\n|---|---|---|\n| Direkt ilk madde ve malzeme | 42.000 | 300.000 |\n| Direkt işçilik | 9.600 | 194.400 |\n| Genel üretim | 14.400 | 291.600 |\n\nDirekt ilk madde ve malzeme üretimin başında verilmektedir. Şekillendirme (direkt işçilik + genel üretim) açısından DBYM %50, DSYM %25 oranında tamamlanmıştır.\n\nİşletme FIFO yerine ağırlıklı ortalama maliyet yöntemini kullansaydı dönemde tamamlanan mamullerin toplam maliyeti nasıl değişirdi?',
        {
            'A': '6.000 ₺ azalırdı',
            'B': '24.000 ₺ artardı',
            'C': 'Değişmezdi; toplam maliyet aynı kalır',
            'D': '8.000 ₺ artardı',
            'E': '6.000 ₺ artardı',
        },
        'E',
        'FIFO: DİMM 300.000 ÷ (14.000 − 3.000 + 4.000 = 15.000) = 20 ₺; şekillendirme 486.000 ÷ (14.000 − 1.500 + 1.000 = 13.500) = 36 ₺; DSYM 4.000 × 20 + 1.000 × 36 = 116.000 ₺; tamamlanan 852.000 − 116.000 = 736.000 ₺. Ortalama: DİMM 342.000 ÷ 18.000 = 19 ₺; şekillendirme 510.000 ÷ 15.000 = 34 ₺; tamamlanan 14.000 × 53 = 742.000 ₺, DSYM 110.000 ₺. Toplam maliyet aynıdır; tamamlananlar 6.000 ₺ artar, DSYM aynı tutarda azalır.',
        'Maliyet muhasebesi - safha maliyeti (FIFO/ortalama)',
    ),
    '0012': patch(
        "Tek safhada deterjan üreten ve ilk giren ilk çıkar (FIFO) yöntemini kullanan bir işletmede üretim kaybı yoktur. A maddesi üretimin başında, B maddesi üretimin %50'si tamamlandığında bir defada eklenmektedir. Dönemin miktar bilgileri şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Dönem başı yarı mamul | 2.400 kg |\n| Dönemde başlanan | 19.600 kg |\n| Dönemde tamamlanan | 18.000 kg |\n| Dönem sonu yarı mamul | 4.000 kg |\n\nŞekillendirme açısından dönem başı yarı mamuller %30, dönem sonu yarı mamuller %65 tamamlanmıştır.\n\nBuna göre B maddesi açısından eşdeğer birim sayısı kaç kg'dır?",
        {
            'A': '18.000',
            'B': '19.600',
            'C': '19.880',
            'D': '20.600',
            'E': '22.000',
        },
        'E',
        "Dönem başı yarı mamul %30'da olduğundan B maddesini önceki dönemde almamıştır; tamamlanan 18.000 kg'ın hepsine B bu dönem eklenmiştir. Dönem sonu yarı mamul %50'yi geçtiği için B'nin tamamını almıştır: 4.000 kg. Eşdeğer birim 18.000 + 4.000 = **22.000 kg**. 19.600 kg A maddesinin, 19.880 kg şekillendirmenin eşdeğeridir; bir defada eklenen maddeye şekillendirme derecesi uygulanmaz.",
        'Maliyet muhasebesi: safha maliyeti, sonradan eklenen malzeme',
    ),
    '0013': patch(
        "Safha maliyet sisteminde ilk giren ilk çıkar (FIFO) yöntemini uygulayan bir işletmenin döneme ait bilgileri şöyledir:\n\n| Miktar verileri | Birim |\n|---|---|\n| Dönem başı yarı mamul | 4.000 |\n| Dönemde üretime alınan | 16.000 |\n| Dönemde tamamlanan | 15.000 |\n| Dönem sonu yarı mamul | 5.000 |\n\nDSYM'nin direkt işçilik açısından tamamlanma derecesi %40, dönemin direkt işçilik giderleri 324.000 ₺ ve eşdeğer birim başına direkt işçilik gideri 20 ₺'dir. Buna göre, dönem başı yarı mamullerin direkt işçilik açısından tamamlanma derecesi yüzde kaçtır?",
        {
            'A': '%20',
            'B': '%25',
            'C': '%40',
            'D': '%60',
            'E': '%80',
        },
        'A',
        'FIFO eşdeğer birim = dönem gideri ÷ birim gider = 324.000 ÷ 20 = 16.200. FIFO formülü: 15.000 − (4.000 × x) + (5.000 × %40) = 16.200 → 17.000 − 4.000x = 16.200 → 4.000x = 800 → x = **%20**. DBYM önceki dönemde %20 tamamlanmış, bu dönem kalan %80 eklenmiştir.',
        'Maliyet muhasebesi - safha maliyeti (FIFO)',
    ),
    '0014': patch(
        "Tek safhada tek tip mamul üreten ve ortalama maliyet yöntemini kullanan bir işletmede üretim kaybı yoktur. DSYM direkt ilk madde ve malzeme açısından %100, şekillendirme açısından %30 tamamlanmıştır. Döneme ait bilgiler şöyledir:\n\n| Veri | DBYM | Dönem |\n|---|---|---|\n| Miktar (ton) | 1.500 | 4.000 başlanan, 4.500 tamamlanan |\n| DİMM (₺) | 10.000 | 45.000 |\n| Direkt işçilik (₺) | 1.000 | 11.000 |\n| Genel üretim (₺) | 1.400 | 15.400 |\n\nBuna göre, dönem sonu yarı mamul stokunun maliyeti kaç ₺'dir?",
        {
            'A': '4.800',
            'B': '5.900',
            'C': '7.600',
            'D': '10.000',
            'E': '11.800',
        },
        'E',
        'Önce DSYM miktarı: 1.500 + 4.000 − 4.500 = 1.000 ton. DİMM birim = (10.000 + 45.000) ÷ (4.500 + 1.000) = 10 ₺. Şekillendirme birim = (2.400 + 26.400) ÷ (4.500 + 300) = 6 ₺. DSYM = 1.000 × 10 + 300 × 6 = **11.800 ₺**.',
        'Maliyet muhasebesi - safha maliyeti (ortalama yöntem)',
    ),
    '0015': patch(
        "İki safhada üretim yapan ve ortalama maliyet yöntemini kullanan bir işletmenin II. safhasına ait bilgiler şöyledir:\n\n| Veri | Tutar |\n|---|---|\n| Dönem başı yarı mamul miktarı | 1.000 birim |\n| DBYM'nin önceki safha maliyeti | 38.000 ₺ |\n| DBYM'nin şekillendirme maliyeti | 6.000 ₺ |\n| I. safhadan devralınan miktar | 9.000 birim |\n| Devralınan birimlerin maliyeti | 378.000 ₺ |\n| II. safhanın şekillendirme gideri | 264.000 ₺ |\n\nDönemde 8.000 birim tamamlanarak mamul ambarına aktarılmış, 2.000 birim yarı mamul kalmıştır. II. safhada yarı mamuller şekillendirme açısından DBYM %40, DSYM %50 tamamlanmıştır; II. safhada ayrıca malzeme verilmemektedir.\n\nBuna göre, II. safhanın dönem sonu yarı mamul stokunun maliyeti kaç ₺'dir?",
        {
            'A': '30.000',
            'B': '71.600',
            'C': '83.200',
            'D': '112.400',
            'E': '113.200',
        },
        'E',
        'Önceki safha maliyeti II. safhaya başta girdiğinden yarı mamuller bu unsur için %100 tamamdır. Önceki safha birim maliyeti = (38.000 + 378.000) ÷ (8.000 + 2.000) = 41,60 ₺; şekillendirme = (6.000 + 264.000) ÷ (8.000 + 1.000) = 30 ₺. DSYM = 2.000 × 41,60 + 1.000 × 30 = 83.200 + 30.000 = **113.200 ₺**. Önceki safha maliyetini unutmak en sık yapılan hatadır.',
        'Maliyet muhasebesi - safha maliyeti (önceki safha maliyeti)',
    ),
    '0016': patch(
        "Tek safhada üretim yapan bir işletmede dönem başı yarı mamul yoktur. Dönemde 20.000 birimin üretimine başlanmış; 16.000 birim tamamlanmış, 2.500 birim dönem sonu yarı mamul kalmıştır. Üretim sürecinin sonundaki kontrolde 1.000 birim normal, 500 birim anormal fire tespit edilmiştir. DİMM üretimin başında verilmekte, DSYM şekillendirme açısından %40 tamamlanmış bulunmaktadır. Dönemin DİMM gideri 380.000 ₺, şekillendirme gideri 262.500 ₺'dir. Normal fire eşdeğer birime katılmamakta, anormal fire ise katılmaktadır.\n\nBuna göre, anormal fire nedeniyle dönem zararı olarak kaydedilecek tutar kaç ₺'dir?",
        {
            'A': '17.500',
            'B': '25.000',
            'C': '27.500',
            'D': '35.000',
            'E': '52.500',
        },
        'A',
        'Fire sürecin sonunda tespit edildiğinden fire birimleri her iki unsur açısından %100 tamamdır. DİMM eşdeğeri = 16.000 + 2.500 + 500 = 19.000 → 380.000 ÷ 19.000 = 20 ₺. Şekillendirme eşdeğeri = 16.000 + 1.000 + 500 = 17.500 → 262.500 ÷ 17.500 = 15 ₺. Anormal fire = 500 × 35 = **17.500 ₺** dönem zararıdır; normal fire paydaya katılmadığından maliyeti, eşdeğere giren bütün birimlerin birim maliyetine yayılır.',
        'Maliyet muhasebesi - safha maliyeti (fire)',
    ),
    '0017': patch(
        "Tek safhada üretim yapan ve ilk giren ilk çıkar (FIFO) yöntemini kullanan bir işletmede üretim kaybı yoktur. Dönem başında 800 ton yarı mamul bulunan işletmede dönemde 6.000 tonun üretimine başlanmış, 5.800 ton tamamlanmıştır. DİMM üretimin başında verilmektedir; şekillendirme açısından DBYM %25, DSYM %60 tamamlanmıştır. Maliyet bilgileri:\n\n| Maliyet unsuru | DBYM maliyeti (₺) | Dönem maliyeti (₺) |\n|---|---|---|\n| Direkt ilk madde ve malzeme | 19.200 | 150.000 |\n| Direkt işçilik | 2.400 | 105.400 |\n| Genel üretim | 3.200 | 142.600 |\n\nBuna göre, dönem sonu yarı mamul stokunun maliyeti kaç ₺'dir?",
        {
            'A': '25.000',
            'B': '33.000',
            'C': '35.000',
            'D': '41.000',
            'E': '49.000',
        },
        'E',
        'DSYM miktarı 800 + 6.000 − 5.800 = 1.000 ton. FIFO eşdeğerleri: DİMM 5.800 − 800 + 1.000 = 6.000; şekillendirme 5.800 − 200 + 600 = 6.200. Birim maliyetler 150.000 ÷ 6.000 = 25 ₺ ve 248.000 ÷ 6.200 = 40 ₺. DSYM = 1.000 × 25 + 600 × 40 = **49.000 ₺**.',
        'Maliyet muhasebesi - safha maliyeti (FIFO)',
    ),
    '0018': patch(
        "Tek safhada bisiklet jantı üreten ve ilk giren ilk çıkar (FIFO) yöntemini kullanan bir işletmede üretim kaybı yoktur. Direkt ilk madde ve malzeme (DİMM) üretimin başında verilmektedir. Döneme ait bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Dönem başı yarı mamul | 1.500 adet |\n| Yarı mamul maliyeti | 108.000 ₺ |\n| Dönemde başlanan | 12.500 adet |\n| Dönemde tamamlanan | 12.000 adet |\n| DİMM gideri | 600.000 ₺ |\n| Şekillendirme gideri | 437.500 ₺ |\n\nTabloda verilen maliyet dönem başı yarı mamule aittir. Şekillendirme açısından dönem başı yarı mamul %60, dönem sonu yarı mamul %70 tamamlanmıştır.\n\nBuna göre dönem başından devreden jantların tamamlandıktan sonraki birim maliyeti kaç ₺'dir?",
        {
            'A': '72',
            'B': '83',
            'C': '86',
            'D': '93',
            'E': '107',
        },
        'C',
        "Dönem sonu yarı mamul 1.500 + 12.500 − 12.000 = 2.000 adettir. Şekillendirme eşdeğeri 12.000 − 900 + 1.400 = 12.500; birim maliyet 437.500 ÷ 12.500 = 35 ₺. Devreden jantların kalan %40'lık işi 600 birimdir: 600 × 35 = 21.000 ₺. Toplam 108.000 + 21.000 = 129.000 ₺, birim **86 ₺**. 83 ₺, bu dönem başlanıp biten jantların maliyetidir.",
        'Maliyet muhasebesi: safha maliyeti, FIFO yöntemi',
    ),
    '0019': patch(
        'Tek safhada üretim yapan ve ilk giren ilk çıkar (FIFO) yöntemini kullanan bir işletmede üretim kaybı yoktur. Dönem başında 1.200 ton yarı mamul bulunan işletmede dönemde 9.000 tonun üretimine başlanmış, 8.700 ton tamamlanmıştır. DİMM üretimin başında verilmektedir; şekillendirme açısından DBYM %30, DSYM %40 tamamlanmıştır. Maliyet bilgileri:\n\n| Maliyet unsuru | DBYM maliyeti (₺) | Dönem maliyeti (₺) |\n|---|---|---|\n| Direkt ilk madde ve malzeme | 30.000 | 234.000 |\n| Direkt işçilik | 3.600 | 196.800 |\n| Genel üretim | 5.400 | 295.200 |\n\nBuna göre aşağıdaki ifadelerden hangileri doğrudur?\n\nI. DİMM açısından eşdeğer birim sayısı 9.000 tondur.\n\nII. Dönem başı yarı mamullerin şekillendirme açısından tamamlanması için bu dönemde 360 ton eşdeğer birim gerekmiştir.\n\nIII. Dönemde üretimine başlanıp aynı dönemde tamamlanan miktar 7.500 tondur.',
        {
            'A': 'II ve III',
            'B': 'I, II ve III',
            'C': 'Yalnız III',
            'D': 'Yalnız I',
            'E': 'I ve III',
        },
        'E',
        'I doğrudur: 8.700 − 1.200 + 1.500 = 9.000. II yanlıştır: DBYM şekillendirme yönünden %30 tamamdır; 360 ton önceki dönemde yapılmış kısımdır, bu dönem tamamlanması için kalan %70 gerekir: 1.200 × %70 = 840 ton. III doğrudur: 8.700 tonun 1.200 tonu dönem başı yarı mamuldür; başlanıp tamamlanan 7.500 tondur.',
        'Maliyet muhasebesi - safha maliyeti (FIFO)',
    ),
    '0020': patch(
        "Safha maliyeti yöntemini uygulayan bir işletmede birinci safhaya ilişkin bilgiler şöyledir:\n\n| Bilgi | Tutar |\n|---|---|\n| Üretimine başlanan | 30.000 adet |\n| Üretimi tamamlanan | 27.000 adet |\n| Dönem sonu yarı mamul | 3.000 adet |\n| Direkt ilk madde ve malzeme giderleri | 600.000 ₺ |\n| Direkt işçilik giderleri | 338.400 ₺ |\n| Genel üretim giderleri | 507.600 ₺ |\n\nDönem başında yarı mamul yoktur. Dönem sonu yarı mamuller DİMM açısından %100, şekillendirme açısından %40 tamamlanmıştır. Buna göre, dönem sonu yarı mamullerin şekillendirme giderleri toplamı kaç ₺'dir?",
        {
            'A': '36.000',
            'B': '38.160',
            'C': '54.000',
            'D': '84.600',
            'E': '90.000',
        },
        'A',
        'Şekillendirme = direkt işçilik + genel üretim = 338.400 + 507.600 = 846.000 ₺. Eşdeğer birim = 27.000 + (3.000 × %40) = 28.200; birim maliyet 846.000 ÷ 28.200 = 30 ₺. DSYM şekillendirme payı = 1.200 × 30 = **36.000 ₺**. DİMM tutarı bu soruda kullanılmaz.',
        'Maliyet muhasebesi - safha maliyeti (eşdeğer birim)',
    ),
    '0021': patch(
        "Tek safhada boya üreten bir işletmede dönem başı yarı mamul ve üretim kaybı yoktur. Dönemde 20.000 kutunun üretimine başlanmış, 15.000 kutu tamamlanmıştır. A maddesi üretimin başında, B maddesi üretimin %60'ı tamamlandığında bir defada eklenmektedir. Dönemin giderleri şöyledir:\n\n| Gider | Tutar (₺) |\n|---|---|\n| A maddesi | 500.000 |\n| B maddesi | 216.000 |\n| Şekillendirme | 546.000 |\n\nDönem sonu yarı mamullerin 2.000 kutusu şekillendirme açısından %40, 3.000 kutusu ise %80 tamamlanmıştır.\n\nBuna göre dönem sonu yarı mamul stokunun maliyeti kaç ₺'dir?",
        {
            'A': '215.000',
            'B': '221.000',
            'C': '257.000',
            'D': '275.000',
            'E': '311.000',
        },
        'C',
        "A: 500.000 ÷ 20.000 = 25 ₺. B maddesini yalnız %60'ı aşan 3.000 kutu almıştır: 216.000 ÷ 18.000 = 12 ₺. Şekillendirme eşdeğeri 15.000 + 800 + 2.400 = 18.200; 546.000 ÷ 18.200 = 30 ₺. Stok = 5.000 × 25 + 3.000 × 12 + 3.200 × 30 = **257.000 ₺**. Sık yapılan hata, B maddesini %40'taki kutulara da yüklemektir.",
        'Maliyet muhasebesi: madde ve şekillendirme dereceleri farklı (MSUGT 7/A)',
    ),
    '0022': patch(
        'Tek safhada organik gübre üreten bir işletme ağırlıklı ortalama maliyet yöntemini kullanmaktadır; üretim kaybı yoktur. Dönem başında 1.000 birim yarı mamul vardır. Dönemde 9.000 birimin üretimine başlanmış, 8.000 birim tamamlanmıştır. Direkt ilk madde ve malzeme (DİMM) süreç boyunca verilmektedir. Maliyetler şöyledir:\n\n| Unsur | Dönem başı (₺) | Dönem (₺) |\n|---|---|---|\n| DİMM | 18.000 | 267.000 |\n| Şekil. | 6.000 | 214.000 |\n\nŞekil.: şekillendirme. Dönem sonu yarı mamuller DİMM açısından %75, şekillendirme açısından %40 tamamlanmıştır.\n\nBuna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': "Tamamlanan mamullerin toplam maliyeti 505.000 ₺'dir.",
            'B': "Yarı mamul stokundaki şekillendirme payı 20.000 ₺'dir.",
            'C': "Şekillendirme eşdeğer birim maliyeti 22 ₺'dir.",
            'D': "Dönem sonu yarı mamul stokunun maliyeti 110.000 ₺'dir.",
            'E': "DİMM açısından eşdeğer birim sayısı 10.000'dir.",
        },
        'B',
        "DİMM eşdeğeri 8.000 + 1.500 = 9.500; 285.000 ÷ 9.500 = 30 ₺. Şekillendirme eşdeğeri 8.000 + 800 = 8.800; 220.000 ÷ 8.800 = 25 ₺. Yarı mamulün şekillendirme payı 800 × 25 = **20.000 ₺**, stok toplamı 45.000 + 20.000 = 65.000 ₺, tamamlananların maliyeti 440.000 ₺'dir. Sık yapılan hata, iki unsura aynı dereceyi uygulamaktır.",
        'Maliyet muhasebesi: madde ve şekillendirme dereceleri farklı (MSUGT 7/A)',
    ),
    '0023': patch(
        "Bir işletmede üretim iki safhadan geçmektedir. I. safhada birim maliyeti 40 ₺ olan 5.000 birim tamamlanıp II. safhaya devredilmiştir. II. safhada bu birimler için 150.000 ₺ ek maliyet oluşmuş ve 5.000 birimin tamamı tamamlanmıştır (yarı mamul yoktur). II. safha sonunda mamulün birim maliyeti kaç ₺'dir?",
        {
            'A': '30',
            'B': '40',
            'C': '50',
            'D': '70',
            'E': '110',
        },
        'D',
        'II. safhaya devreden maliyet = 5.000 × 40 = 200.000 ₺. II. safhanın toplam maliyeti = devreden + eklenen = 200.000 + 150.000 = 350.000 ₺. Birim maliyet = 350.000 ÷ 5.000 = **70 ₺**. (Yalnız II. safhada eklenen maliyeti bölmek 30 ₺ verir; önceki safha maliyeti mamulün üzerinde taşınır.)',
        'Maliyet muhasebesi - safha maliyeti (çok adımlı)',
    ),
    '0024': patch(
        'Tek safhada alüminyum profil üreten ve ilk giren ilk çıkar (FIFO) yöntemini uygulayan bir işletmede üretim kaybı yoktur. Dönem bilgileri şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Dönem başı yarı mamul | 3.000 birim |\n| Dönemde başlanan | 21.000 birim |\n| Dönemde tamamlanan | 20.000 birim |\n| Direkt malzeme gideri | 756.000 ₺ |\n| Direkt işçilik gideri | 460.000 ₺ |\n| Genel üretim gideri | 625.000 ₺ |\n\nDönem başı yarı mamuller şekillendirme açısından %30 tamamlanmıştır. Şekillendirme eşdeğer birim maliyeti 50 ₺ olarak hesaplanmıştır.\n\nBuna göre dönem sonu yarı mamullerin şekillendirme açısından tamamlanma derecesi yüzde kaçtır?',
        {
            'A': '%20',
            'B': '%35',
            'C': '%42,50',
            'D': '%65',
            'E': '%95',
        },
        'D',
        "Dönem sonu yarı mamul = 3.000 + 21.000 − 20.000 = 4.000 birim. Eşdeğer birim = (460.000 + 625.000) ÷ 50 = 21.700. FIFO'da tamamlananlar için bu dönem yapılan iş 20.000 − 900 = 19.100'dür. Kalan 2.600 ÷ 4.000 = **%65**. Sık yapılan hata, dönem başı stokta önceki dönem yapılan 900 birimlik işi düşmemektir.",
        'Maliyet muhasebesi: tamamlanma derecesini geriye bulma (MSUGT 7/A)',
    ),
    '0025': patch(
        "Tek safhada kauçuk conta üreten ve ilk giren ilk çıkar (FIFO) yöntemini kullanan bir işletmede üretim kaybı yoktur. Dönemin şekillendirme gideri 693.000 ₺ olup bunun 63.000 ₺'si dönem başı yarı mamullerin tamamlanması için harcanmıştır. Miktar bilgileri şöyledir:\n\n| Bilgi | Miktar |\n|---|---|\n| Dönem başı yarı mamul | 1.800 birim |\n| Dönemde başlanan | 15.000 birim |\n| Dönemde tamamlanan | 13.800 birim |\n| Dönem sonu yarı mamul | 3.000 birim |\n\nDönem sonu yarı mamuller şekillendirme açısından %20 tamamlanmıştır.\n\nBuna göre dönem başı yarı mamullerin şekillendirme açısından tamamlanma derecesi yüzde kaçtır?",
        {
            'A': '%30',
            'B': '%33,33',
            'C': '%42',
            'D': '%58',
            'E': '%70',
        },
        'A',
        "Başlanıp biten 12.000 ve dönem sonu eşdeğeri 600 birim için 693.000 − 63.000 = 630.000 ₺ harcanmıştır; eşdeğer birim maliyeti 630.000 ÷ 12.600 = 50 ₺. Dönem başı stokta bu dönem yapılan iş 63.000 ÷ 50 = 1.260 birimdir: 1.260 ÷ 1.800 = %70. Önceki dönemde tamamlanan kısım **%30** olur. Sık yapılan hata, %70'i dönem başı derecesi sanmaktır.",
        'Maliyet muhasebesi: dönem başı tamamlanma derecesi (MSUGT 7/A)',
    ),
    '0026': patch(
        "Tek safhada seramik vazo üreten bir işletme ağırlıklı ortalama maliyet yöntemini kullanmaktadır. Üretim kaybı yoktur; direkt ilk madde ve malzeme (DİMM) başta verilmektedir. Bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Dönem başı yarı mamul | 2.000 birim |\n| Dönemde başlanan | 14.000 birim |\n| Dönemde tamamlanan | 12.000 birim |\n| Dönem başı şekillendirme maliyeti | 26.000 ₺ |\n| Direkt işçilik gideri | 210.400 ₺ |\n| Genel üretim gideri | 315.600 ₺ |\n| DİMM eşdeğer birim maliyeti | 55 ₺ |\n\nDönem sonu yarı mamuller şekillendirme açısından %45 tamamlanmıştır.\n\nBuna göre dönem sonu yarı mamul stokunun maliyeti içindeki şekillendirme payı kaç ₺'dir?",
        {
            'A': '72.000',
            'B': '88.000',
            'C': '138.000',
            'D': '160.000',
            'E': '292.000',
        },
        'A',
        'Dönem sonu yarı mamul = 2.000 + 14.000 − 12.000 = 4.000; şekillendirme eşdeğeri 4.000 × 0,45 = 1.800. Toplam eşdeğer 13.800 birimdir. Birim maliyet = (26.000 + 210.400 + 315.600) ÷ 13.800 = 40 ₺. Pay = 1.800 × 40 = **72.000 ₺**. Sık yapılan hata, 4.000 birimi derecesiyle çarpmadan 40 ₺ ile değerlemektir.',
        'Maliyet muhasebesi: dönem sonu yarı mamulün şekillendirme payı (MSUGT 7/A)',
    ),
    '0027': patch(
        "Bir safhada üretime başlanan 20.000 birimden 16.000'i tamamlanmış, 4.000 birim dönem sonu yarı mamul kalmıştır (DİMM %100, dönüştürme %25 tamamlanmış). DİMM maliyeti 600.000 ₺, dönüştürme maliyeti 340.000 ₺ olduğuna göre tamamlanan birimlerin toplam maliyeti kaç ₺'dir?",
        {
            'A': '140.000',
            'B': '640.000',
            'C': '752.000',
            'D': '800.000',
            'E': '940.000',
        },
        'D',
        'DİMM eşdeğeri = 16.000 + 4.000 = 20.000 → DİMM birim = 600.000 ÷ 20.000 = 30 ₺. Dönüştürme eşdeğeri = 16.000 + (4.000 × %25) = 17.000 → dönüştürme birim = 340.000 ÷ 17.000 = 20 ₺. Tam birim = 30 + 20 = 50 ₺. Tamamlananların maliyeti = 16.000 × 50 = **800.000 ₺**. (Kalan 140.000 ₺ yarı mamule aittir.)',
        'Maliyet muhasebesi - safha maliyeti (çok adımlı)',
    ),
    '0028': patch(
        'Tek safhada güneş paneli çerçevesi üreten bir işletmede dönem başı yarı mamul ve üretim kaybı yoktur. Dönemde 13.000 birimin üretimine başlanmış, 9.000 birim tamamlanmıştır. Direkt ilk madde ve malzeme (DİMM) üretimin başında verilmektedir. Dönemin giderleri şöyledir:\n\n| Gider | Tutar (₺) |\n|---|---|\n| DİMM | 780.000 |\n| Direkt işçilik | 240.000 |\n| Genel üretim | 360.000 |\n\nDönem sonu yarı mamuller şekillendirme açısından %75 tamamlanmış olduğu hâlde, maliyet raporunda bu oran yanlışlıkla %25 alınmıştır.\n\nBu hata nedeniyle tamamlanan mamullerin toplam maliyeti ne kadar fazla ya da eksik hesaplanmıştır?',
        {
            'A': '90.000 ₺ fazla',
            'B': '130.000 ₺ eksik',
            'C': '90.000 ₺ eksik',
            'D': '40.000 ₺ fazla',
            'E': '130.000 ₺ fazla',
        },
        'A',
        "Şekillendirme gideri 600.000 ₺'dir. Doğru eşdeğer 9.000 + 3.000 = 12.000, birim maliyet 50 ₺; hatalı eşdeğer 9.000 + 1.000 = 10.000, birim maliyet 60 ₺. Tamamlananlara 9.000 × 60 − 9.000 × 50 = **90.000 ₺ fazla** yüklenmiştir. DİMM başta verildiğinden etkilenmez. Sık yapılan hata, birim farkı başlanan 13.000 birimle çarpmaktır.",
        'Maliyet muhasebesi: tamamlanma derecesi hatasının etkisi (MSUGT 7/A)',
    ),
    '0029': patch(
        "Tek safhada emaye tencere üreten bir işletmede dönem başı yarı mamul yoktur. Direkt ilk madde ve malzeme (DİMM) başta verilmekte, kalite kontrolü sonda yapılmaktadır. Bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Dönemde başlanan | 12.000 adet |\n| Tamamlanan sağlam mamul | 10.000 adet |\n| Normal fire | 800 adet |\n| Dönem sonu yarı mamul | 1.200 adet |\n| DİMM gideri | 480.000 ₺ |\n| Şekillendirme gideri | 399.000 ₺ |\n\nDönem sonu yarı mamuller şekillendirme açısından %50 tamamlanmıştır. Satış değeri olmayan normal fire eşdeğer birime katılmakta, maliyeti yalnız sağlam mamullere yüklenmektedir.\n\nBuna göre sağlam bir tencerenin birim maliyeti kaç ₺'dir?",
        {
            'A': '73,25',
            'B': '75',
            'C': '78,20',
            'D': '81',
            'E': '87,90',
        },
        'D',
        "DİMM: 480.000 ÷ 12.000 = 40 ₺. Şekillendirme eşdeğeri 10.000 + 800 + 600 = 11.400; 399.000 ÷ 11.400 = 35 ₺. Eşdeğer birim maliyeti 75 ₺, normal fire maliyeti 800 × 75 = 60.000 ₺'dir. Sağlam birim = (750.000 + 60.000) ÷ 10.000 = **81 ₺**. Sık yapılan hata, 75 ₺'de durup firenin payını eklememektir.",
        'Maliyet muhasebesi: normal firenin mamule yüklenmesi (MSUGT 7/A)',
    ),
    '0030': patch(
        "Tek safhada çelik tencere üreten ve ilk giren ilk çıkar (FIFO) yöntemini kullanan bir işletmede üretim kaybı yoktur. Direkt ilk madde ve malzeme (DİMM) üretimin başında verilmektedir. Döneme ait bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Dönem başı yarı mamul | 3.000 adet |\n| Dönemde başlanan | 14.000 adet |\n| Dönemde tamamlanan | 13.500 adet |\n| DİMM gideri | 616.000 ₺ |\n| Şekillendirme gideri | 402.000 ₺ |\n| Tamamlananların maliyeti | 993.000 ₺ |\n\nŞekillendirme açısından dönem başı yarı mamuller %50, dönem sonu yarı mamuller %40 tamamlanmıştır.\n\nBuna göre dönem başı yarı mamullerin önceki dönemden devreden maliyeti kaç ₺'dir?",
        {
            'A': '126.000',
            'B': '171.000',
            'C': '177.000',
            'D': '216.000',
            'E': '222.000',
        },
        'B',
        'DİMM: 616.000 ÷ 14.000 = 44 ₺. Dönem sonu yarı mamul 3.500 adet; şekillendirme eşdeğeri 13.500 − 1.500 + 1.400 = 13.400, birim 402.000 ÷ 13.400 = 30 ₺. Bu dönem başlanıp biten 10.500 × 74 = 777.000 ₺, devredenleri tamamlama 1.500 × 30 = 45.000 ₺. Devreden maliyet 993.000 − 777.000 − 45.000 = **171.000 ₺**. Tamamlama giderini düşmemek 216.000 ₺ verir.',
        'Maliyet muhasebesi: safha maliyeti, FIFO yöntemi',
    ),
    '0031': patch(
        'Tek safhada tek tip mamul üreten ve üretim kaybı bulunmayan bir işletmenin döneme ait bilgileri aşağıdaki gibidir:\n\n| Miktar verileri | Birim |\n|---|---|\n| Dönem başı yarı mamul (DBYM) | 2.500 |\n| Dönemde üretime başlanan | 12.500 |\n| Dönemde tamamlanan | 12.000 |\n| Dönem sonu yarı mamul (DSYM) | 3.000 |\n\n| Maliyet unsuru | DBYM maliyeti (₺) | Dönem maliyeti (₺) |\n|---|---|---|\n| Direkt ilk madde ve malzeme | 40.000 | 200.000 |\n| Direkt işçilik | 10.000 | 128.000 |\n| Genel üretim | 15.000 | 192.000 |\n\nDirekt ilk madde ve malzeme üretimin başında verilmektedir. Şekillendirme (direkt işçilik + genel üretim) açısından DBYM %40, DSYM %60 oranında tamamlanmıştır. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': "FIFO'ya göre şekillendirme eşdeğer birim sayısı 13.800'dür.",
            'B': "Ortalama yönteme göre tamamlanan mamullerin maliyeti 492.000 ₺'dir.",
            'C': "FIFO yönteminde DİMM açısından eşdeğer birim sayısı 12.500'dür.",
            'D': "Ortalama yönteme göre dönem sonu yarı mamul stoku 93.000 ₺'dir.",
            'E': "Ortalama yönteme göre DİMM eşdeğer birim maliyeti 16 ₺'dir.",
        },
        'A',
        "FIFO'da şekillendirme eşdeğeri 12.000 − (2.500 × %40) + (3.000 × %60) = 12.800'dür; 13.800 ortalama yöntemin sonucudur, ifade yanlıştır. Diğerleri doğrudur: FIFO DİMM eşdeğeri 12.000 − 2.500 + 3.000 = 12.500; ortalama DİMM birim maliyeti 240.000 ÷ 15.000 = 16 ₺, şekillendirme 345.000 ÷ 13.800 = 25 ₺; tamamlanan 12.000 × 41 = 492.000 ₺; DSYM 3.000 × 16 + 1.800 × 25 = 93.000 ₺.",
        'Maliyet muhasebesi - safha maliyeti (FIFO/ortalama)',
    ),
    '0032': patch(
        "Tek safhada üretim yapan ve üretim kaybı bulunmayan bir işletmede dönem başı yarı mamul 3.000 kg, dönemde üretime başlanan 24.000 kg, dönemde tamamlanan 22.000 kg ve dönem sonu yarı mamul 5.000 kg'dır. Yarı mamullerin tamamlanma dereceleri şöyledir:\n\n| Maliyet unsuru | DBYM | DSYM |\n|---|---|---|\n| DİMM | %100 | %100 |\n| Direkt işçilik | %40 | %70 |\n| Genel üretim | %30 | %50 |\n\nDönemde katlanılan giderler: DİMM 432.000 ₺, direkt işçilik 291.600 ₺, genel üretim 354.000 ₺.\n\nİlk giren ilk çıkar (FIFO) yöntemine göre dönem başı yarı mamullerin tamamlanması için bu dönemde katlanılan maliyet kaç ₺'dir?",
        {
            'A': '33.300',
            'B': '53.100',
            'C': '81.900',
            'D': '107.100',
            'E': '135.000',
        },
        'B',
        'DBYM malzeme yönünden %100 tamam olduğundan bu dönemde DİMM eklenmez. Eksik kısımlar: direkt işçilik 3.000 × %60 = 1.800 kg × 12 ₺ = 21.600 ₺; genel üretim 3.000 × %70 = 2.100 kg × 15 ₺ = 31.500 ₺. Toplam **53.100 ₺**. Birim maliyetler dönem maliyetinin FIFO eşdeğerine bölünmesiyle bulunur (DİMM 18, DİG 12, GÜG 15 ₺).',
        'Maliyet muhasebesi - safha maliyeti (FIFO)',
    ),
    '0033': patch(
        "Safha maliyet sistemini ve ortalama maliyet yöntemini kullanan bir işletmede direkt ilk madde ve malzeme üretim süreci boyunca verilmektedir. Döneme ait bilgiler şöyledir:\n\n| Miktar verileri | Birim |\n|---|---|\n| Dönem başı yarı mamul | 1.500 |\n| Üretime başlanan | 8.500 |\n| Tamamlanan | 8.000 |\n| Dönem sonu yarı mamul | 2.000 |\n\nDSYM direkt ilk madde ve malzeme açısından %60 tamamlanmıştır. Dönemde katlanılan DİMM gideri 196.000 ₺'dir. Buna göre, DİMM açısından eşdeğer birim maliyetinin 25 ₺ olması için dönem başı yarı mamullerin DİMM maliyeti kaç ₺ olmalıdır?",
        {
            'A': '4.000',
            'B': '14.000',
            'C': '24.000',
            'D': '30.500',
            'E': '34.000',
        },
        'E',
        'Ortalama eşdeğer birim = 8.000 + (2.000 × %60) = 9.200. Hedef toplam DİMM = 9.200 × 25 = 230.000 ₺. Ortalama yöntemde bu toplam DBYM maliyeti + dönem maliyetidir: DBYM = 230.000 − 196.000 = **34.000 ₺**.',
        'Maliyet muhasebesi - safha maliyeti (ortalama yöntem)',
    ),
    '0034': patch(
        "Safha maliyet sistemini uygulayan bir işletmede dönemde 1.200 adet mamulün üretimine başlanmış, bunların 900 adedi tamamlanarak mamul ambarına alınmıştır. Dönem başında yarı mamul yoktur; dönem sonu yarı mamullerin tamamlanma derecesi bütün maliyet unsurları için %40'tır. Eşdeğer birim maliyeti 850 ₺ ise dönemde katlanılan toplam üretim maliyeti kaç ₺'dir?",
        {
            'A': '102.000',
            'B': '765.000',
            'C': '867.000',
            'D': '918.000',
            'E': '1.020.000',
        },
        'C',
        'DSYM = 1.200 − 900 = 300 adet; eşdeğeri 300 × %40 = 120. Toplam eşdeğer birim 900 + 120 = 1.020. Toplam maliyet = 1.020 × 850 = **867.000 ₺**.',
        'Maliyet muhasebesi - safha maliyeti (eşdeğer birim)',
    ),
    '0035': patch(
        "İki safhada cam şişe üreten ve ağırlıklı ortalama maliyet yöntemini kullanan bir işletmenin II. safhasında üretim kaybı yoktur ve malzeme eklenmemektedir. II. safhaya ait bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Dönem başı yarı mamul | 1.200 birim |\n| Önceki safha maliyeti | 55.200 ₺ |\n| Şekillendirme maliyeti | 9.600 ₺ |\n| Devralınan miktar | 10.800 birim |\n| Dönemde tamamlanan | 10.000 birim |\n| Şekillendirme gideri | 210.400 ₺ |\n\nİkinci ve üçüncü satırlar dönem başı yarı mamulün maliyetidir. Dönem sonu yarı mamuller II. safhanın şekillendirmesi açısından %50 tamamlanmıştır. II. safhada tamamlanan bir birimin toplam maliyeti 75 ₺ olarak hesaplanmıştır.\n\nBuna göre dönemde I. safhadan devralınan birimlerin toplam maliyeti kaç ₺'dir?",
        {
            'A': '550.000',
            'B': '594.000',
            'C': '595.200',
            'D': '604.800',
            'E': '660.000',
        },
        'D',
        "Dönem sonu yarı mamul 1.200 + 10.800 − 10.000 = 2.000 birimdir. Şekillendirme: (9.600 + 210.400) ÷ (10.000 + 1.000) = 20 ₺. Birim maliyetin 75 − 20 = 55 ₺'si önceki safhaya aittir. Bu unsurda 12.000 birimin tamamı eşdeğerdir: 12.000 × 55 = 660.000 ₺. Dönem başından gelen 55.200 ₺ düşülünce devralınan maliyet **604.800 ₺** olur. 660.000 ₺, dönem başı stokun önceki safha maliyetini de içerir.",
        'Maliyet muhasebesi: safha maliyeti, önceki safha maliyeti',
    ),
    '0036': patch(
        "Tek safhada porselen tabak üreten bir işletmede dönem başı yarı mamul yoktur. Direkt ilk madde ve malzeme (DİMM) üretimin başında verilmekte, fireler üretimin sonundaki kontrolde ayrılmaktadır. Döneme ait bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Üretime başlanan | 16.000 adet |\n| Tamamlanan sağlam | 13.000 adet |\n| Normal fire | 1.000 adet |\n| Anormal fire | 500 adet |\n| DİMM gideri | 600.000 ₺ |\n| Şekillendirme gideri | 360.000 ₺ |\n\nKalan birimler dönem sonu yarı mamulüdür ve şekillendirme açısından %60 tamamlanmıştır. Normal fire eşdeğer birime katılmamakta, anormal fire ise katılmaktadır.\n\nBuna göre dönemde tamamlanan sağlam mamullerin toplam maliyeti kaç ₺'dir?",
        {
            'A': '780.000',
            'B': '845.000',
            'C': '877.500',
            'D': '910.000',
            'E': '960.000',
        },
        'B',
        'Yarı mamul 16.000 − 13.000 − 1.000 − 500 = 1.500 adettir. DİMM: 600.000 ÷ (13.000 + 1.500 + 500) = 40 ₺. Şekillendirme: 360.000 ÷ (13.000 + 900 + 500) = 25 ₺. Tamamlananlar 13.000 × 65 = **845.000 ₺**. Sağlama: yarı mamul 82.500 ₺, anormal fire 32.500 ₺; toplam 960.000 ₺. Anormal firenin maliyeti dönem zararıdır, mamule eklenmez.',
        'Maliyet muhasebesi: safha maliyeti, normal ve anormal fire',
    ),
    '0037': patch(
        "Tek safhada üretim yapan ve ilk giren ilk çıkar (FIFO) yöntemini kullanan bir işletmede üretim kaybı yoktur. Dönem başında 600 ton yarı mamul bulunan işletmede dönemde 7.000 tonun üretimine başlanmış, 6.800 ton tamamlanmıştır. DİMM üretimin başında verilmektedir; şekillendirme açısından DBYM %20, DSYM %50 tamamlanmıştır. Maliyet bilgileri:\n\n| Maliyet unsuru | DBYM maliyeti (₺) | Dönem maliyeti (₺) |\n|---|---|---|\n| Direkt ilk madde ve malzeme | 15.000 | 175.000 |\n| Direkt işçilik | 1.800 | 141.600 |\n| Genel üretim | 2.400 | 212.400 |\n\nBuna göre, dönem başındaki 600 ton yarı mamulün tamamlanmasıyla elde edilen mamullerin toplam maliyeti kaç ₺'dir?",
        {
            'A': '19.200',
            'B': '24.000',
            'C': '38.400',
            'D': '43.200',
            'E': '49.200',
        },
        'D',
        "FIFO'da DBYM ayrı bir parti gibi izlenir: devreden maliyeti 15.000 + 1.800 + 2.400 = 19.200 ₺. Şekillendirme eşdeğeri 6.800 − 120 + 400 = 7.080; birim maliyet 354.000 ÷ 7.080 = 50 ₺. Malzeme başta verildiğinden bu dönem yalnız şekillendirme eklenir: 600 × %80 = 480 ton × 50 ₺ = 24.000 ₺. Toplam 43.200 ₺.",
        'Maliyet muhasebesi - safha maliyeti (FIFO)',
    ),
    '0038': patch(
        "Ağırlıklı ortalama maliyet yöntemini kullanan, tek safhada üretim yapan bir işletmede üretim kaybı yoktur. Dönem başında 3.000 birim yarı mamul bulunmakta olup bunların DİMM maliyeti 60.000 ₺, şekillendirme maliyeti 21.000 ₺'dir. Dönemde 9.000 birimin üretimine başlanmış, 10.000 birim tamamlanmıştır. Dönem giderleri DİMM 204.000 ₺, direkt işçilik 78.000 ₺, genel üretim 117.000 ₺'dir. DİMM üretimin başında verilmekte; yarı mamuller şekillendirme açısından DBYM %50, DSYM %40 tamamlanmış bulunmaktadır.\n\nBuna göre, dönem sonu yarı mamul stokunun maliyeti kaç ₺'dir?",
        {
            'A': '44.000',
            'B': '60.000',
            'C': '64.000',
            'D': '68.000',
            'E': '84.000',
        },
        'B',
        "DSYM miktarı 3.000 + 9.000 − 10.000 = 2.000 birim. Birim maliyetler DİMM 22 ₺, şekillendirme 20 ₺. DSYM = 2.000 × 22 + 800 × 20 = 44.000 + 16.000 = **60.000 ₺**. DBYM'nin tamamlanma derecesi (%50) ortalama yöntemde kullanılmaz.",
        'Maliyet muhasebesi - safha maliyeti (ortalama yöntem)',
    ),
    '0039': patch(
        'Safha maliyet sisteminde eşdeğer birim hesaplama yöntemleriyle ilgili aşağıdaki ifadelerden hangileri doğrudur?\n\nI. FIFO yönteminde dönem başı yarı mamullerin önceki dönemden devreden maliyeti, eşdeğer birim maliyetinin hesaplanmasında dönem maliyetine eklenir.\n\nII. Ortalama yöntemde dönem başı yarı mamullerin tamamlanma derecesi, eşdeğer birim sayısını azaltır.\n\nIII. Dönem başında yarı mamul stoku bulunmuyorsa iki yöntem aynı eşdeğer birim sayısını verir.',
        {
            'A': 'Yalnız I',
            'B': 'II ve III',
            'C': 'I ve III',
            'D': 'I ve II',
            'E': 'Yalnız III',
        },
        'E',
        "**I yanlıştır:** DBYM maliyetini dönem maliyetine ekleyip ortalama alan, ortalama yöntemdir; FIFO'da birim maliyet yalnız dönem maliyetinden bulunur, DBYM maliyeti doğrudan tamamlananlara aktarılır. **II yanlıştır:** DBYM'nin tamamlanma derecesini düşen FIFO'dur; ortalama yöntemde eşdeğer birim = tamamlanan + DSYM eşdeğeri. **III doğrudur:** FIFO'da düşülen tek kalem DBYM eşdeğeridir; DBYM yoksa iki formül aynı sonucu verir.",
        'Maliyet muhasebesi - ortalama/FIFO',
    ),
    '0040': patch(
        "Ortalama maliyet yöntemini kullanan bir işletmede dönem başı yarı mamullerin direkt işçilik maliyeti 18.000 ₺, dönemde katlanılan direkt işçilik gideri 262.000 ₺'dir. Dönemde 13.000 birim tamamlanmış, 2.500 birim dönem sonu yarı mamul kalmıştır; üretim kaybı yoktur. Eşdeğer birim başına direkt işçilik gideri 20 ₺ olarak hesaplandığına göre dönem sonu yarı mamullerin direkt işçilik açısından tamamlanma derecesi yüzde kaçtır?",
        {
            'A': '%4',
            'B': '%40',
            'C': '%50',
            'D': '%60',
            'E': '%80',
        },
        'B',
        'Ortalama yöntemde birim maliyet = (DBYM + dönem) ÷ eşdeğer birim. Eşdeğer birim = (18.000 + 262.000) ÷ 20 = 14.000. DSYM eşdeğeri = 14.000 − 13.000 = 1.000; tamamlanma derecesi 1.000 ÷ 2.500 = **%40**. DBYM maliyetini unutup yalnız 262.000 ÷ 20 = 13.100 alan, derecenin %4 olduğunu bulur.',
        'Maliyet muhasebesi - safha maliyeti (ortalama yöntem)',
    ),
    '0041': patch(
        "Tek safhada endüstriyel yapıştırıcı üreten bir işletme, dönemin şekillendirme eşdeğer birim sayısını hem ağırlıklı ortalama hem de ilk giren ilk çıkar (FIFO) yöntemine göre hesaplamıştır. Üretim kaybı yoktur. Bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Dönemde tamamlanan | 24.000 kg |\n| Ortalama yönteme göre eşdeğer birim | 27.000 kg |\n| FIFO yöntemine göre eşdeğer birim | 25.200 kg |\n| Dönem başı yarı mamulün derecesi | %40 |\n| Dönem sonu yarı mamulün derecesi | %60 |\n\nDereceler, yarı mamullerin şekillendirme açısından tamamlanma oranlarını göstermektedir.\n\nBuna göre dönemde üretimine başlanan miktar kaç kg'dır?",
        {
            'A': '22.500',
            'B': '23.500',
            'C': '24.500',
            'D': '25.200',
            'E': '26.000',
        },
        'C',
        'Dönem sonu yarı mamul = (27.000 − 24.000) ÷ 0,60 = 5.000 kg. İki yöntemin farkı, dönem başı yarı mamulün önceki dönemde yapılan kısmıdır: (27.000 − 25.200) ÷ 0,40 = 4.500 kg. Başlanan = 24.000 + 5.000 − 4.500 = **24.500 kg**. Sık yapılan hata, eşdeğer birimleri fiziki miktara çevirmeden dengeye koymaktır.',
        'Maliyet muhasebesi: ortalama ve FIFO eşdeğer birim farkı (MSUGT 7/A)',
    ),
    '0042': patch(
        'Porselen karo üreten bir işletmede üretim iki safhada yürütülmektedir. I. safhada tamamlanan karoların tamamı bekletilmeden II. safhaya, II. safhada tamamlananlar da mamul ambarına aktarılmaktadır. Dönemin miktar bilgileri şöyledir:\n\n| Bilgi | Birim |\n|---|---|\n| I. safha dönem başı yarı mamul | 7.200 |\n| I. safha dönem sonu yarı mamul | 5.400 |\n| I. safhada fire | 800 |\n| II. safha dönem başı yarı mamul | 3.600 |\n| II. safha dönem sonu yarı mamul | 6.100 |\n| Dönem başı mamul | 2.000 |\n| Dönem sonu mamul | 3.500 |\n| Dönemde satılan | 47.200 |\n\nII. safhada fire oluşmamıştır.\n\nBuna göre I. safhada dönem içinde üretimine başlanan miktar kaç birimdir?',
        {
            'A': '45.200',
            'B': '47.200',
            'C': '48.700',
            'D': '49.400',
            'E': '50.200',
        },
        'E',
        'Sondan başa gidilir. II. safhada tamamlanan = 47.200 + 3.500 − 2.000 = 48.700. II. safhaya giren = 48.700 + 6.100 − 3.600 = 51.200; bu, I. safhada tamamlanandır. I. safhada başlanan = 51.200 + 5.400 + 800 − 7.200 = **50.200 birim**. Sık yapılan hata, fireyi çıkan miktara eklemeyi unutmaktır.',
        'Maliyet muhasebesi: miktar dengesi (MSUGT 7/A)',
    ),
    '0043': patch(
        "Tek safhada plastik boru üreten ve ilk giren ilk çıkar (FIFO) yöntemini uygulayan bir işletmede üretim kaybı yoktur. Döneme ait bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Dönem başı yarı mamul | 2.200 birim |\n| Dönemde başlanan | 17.800 birim |\n| Dönemde tamamlanan | 16.000 birim |\n| Dönemin şekillendirme gideri | 495.600 ₺ |\n| Şekillendirme eşdeğer birim maliyeti | 30 ₺ |\n\nDönem başı yarı mamuller şekillendirme açısından %40 tamamlanmıştır. Dönem sonu yarı mamullerin şekillendirme açısından tamamlanma derecesi x ile gösterilmektedir.\n\nBuna göre x'i veren denklem aşağıdakilerden hangisidir?",
        {
            'A': '495.600 = 30 × (13.800 + 4.000x)',
            'B': '495.600 = 30 × (16.880 + 4.000x)',
            'C': '495.600 = 30 × (14.680 + 4.000x)',
            'D': '495.600 = 30 × (15.120 + 4.000x)',
            'E': '495.600 = 30 × (16.000 + 4.000x)',
        },
        'D',
        "Dönem sonu yarı mamul = 2.200 + 17.800 − 16.000 = 4.000 birim. FIFO'da tamamlananlar için bu dönem yapılan iş 16.000 − 2.200 × 0,40 = 15.120 birimdir. Denklem: **495.600 = 30 × (15.120 + 4.000x)**; buradan x = %35 bulunur. Sık yapılan hata, dönem başı stokta önceki dönem yapılan 880 birimlik işi düşmemektir.",
        'Maliyet muhasebesi: denklem kurma, FIFO (MSUGT 7/A)',
    ),
    '0044': patch(
        "Tek safhada yalıtım levhası üreten ve ilk giren ilk çıkar (FIFO) yöntemini kullanan bir işletmede üretim kaybı yoktur. Direkt ilk madde ve malzeme (DİMM) başta verilmektedir. Bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Dönem başı yarı mamul | 2.000 birim |\n| Dönem başı yarı mamul maliyeti | 118.000 ₺ |\n| Dönemde başlanan | 16.000 birim |\n| Dönemde tamamlanan | 15.000 birim |\n| DİMM gideri | 608.000 ₺ |\n| Şekillendirme gideri | 648.000 ₺ |\n\nŞekillendirme açısından dönem başı yarı mamuller %60, dönem sonu yarı mamuller %20 tamamlanmıştır.\n\nBuna göre dönemde üretimine başlanıp aynı dönemde tamamlanan birimlerin toplam maliyeti kaç ₺'dir?",
        {
            'A': '1.079.000',
            'B': '1.115.000',
            'C': '1.233.000',
            'D': '1.245.000',
            'E': '1.328.000',
        },
        'A',
        'Başlanıp biten = 15.000 − 2.000 = 13.000 birim. DİMM: 608.000 ÷ 16.000 = 38 ₺. Şekillendirme eşdeğeri 15.000 − 1.200 + 600 = 14.400; 648.000 ÷ 14.400 = 45 ₺. Maliyet = 13.000 × 83 = **1.079.000 ₺**. Sık yapılan hata, dönem başından gelen 2.000 birimi de bu grupta saymaktır; onlar devreden maliyeti de taşır.',
        "Maliyet muhasebesi: FIFO'da başlanıp biten birimler (MSUGT 7/A)",
    ),
    '0045': patch(
        'Ağırlıklı ortalama maliyet yönteminin uygulandığı ve üretim kaybı bulunmayan bir safhada eşdeğer ürün ve birim maliyetle ilgili aşağıdaki ifadelerden hangileri doğrudur?\n\nI. Eşdeğer ürün, tamamlanan birimler ile dönem sonu yarı mamulün eşdeğerinin toplamıdır.\n\nII. DİMM safha başında veriliyorsa dönem sonu yarı mamul malzeme yönünden %100 tamamlanmış sayılır.\n\nIII. Eşdeğer birim maliyet, dönem başı yarı mamul maliyeti ile dönem giderinin toplamının eşdeğer ürüne bölünmesiyle bulunur.',
        {
            'A': 'Yalnız I',
            'B': 'I ve III',
            'C': 'I ve II',
            'D': 'II ve III',
            'E': 'I, II ve III',
        },
        'E',
        'Üçü de doğrudur. Ortalama yöntemde dönem başı yarı mamulün önceki dönemde yapılan işi eşdeğer üründen düşülmez, maliyeti de paya eklenir; **I** ve **III** bu yüzden doğrudur. **II**: malzeme başta verildiği için yarı mamul malzemenin tamamını almıştır. İlk giren ilk çıkar yönteminde ise önceki dönemde yapılan iş düşülür ve yalnız dönem gideri bölünür. Doğru cevap **I, II ve III**.',
        'Maliyet muhasebesi: eşdeğer ürün, ağırlıklı ortalama yöntem',
    ),
    '0046': patch(
        "Tek safhada zeytinyağlı sabun üreten ve ilk giren ilk çıkar (FIFO) yöntemini kullanan bir işletmede üretim kaybı yoktur. Direkt ilk madde ve malzeme (DİMM) üretimin başında verilmektedir. Döneme ait bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Dönem başı yarı mamul | 2.500 birim |\n| Dönemde tamamlanan | 14.500 birim |\n| Dönem sonu yarı mamul | 3.000 birim |\n| DİMM eşdeğer birim maliyeti | 36 ₺ |\n| Şekillendirme eşdeğer birim maliyeti | 28 ₺ |\n| Pazarlama gideri | 87.000 ₺ |\n\nŞekillendirme açısından dönem başı yarı mamuller %40, dönem sonu yarı mamuller %30 tamamlanmıştır.\n\nBuna göre dönemde katlanılan toplam üretim maliyeti kaç ₺'dir?",
        {
            'A': '918.000',
            'B': '928.000',
            'C': '943.200',
            'D': '1.030.200',
            'E': '1.061.200',
        },
        'C',
        'DİMM eşdeğeri = 14.500 + 3.000 − 2.500 = 15.000; 15.000 × 36 = 540.000 ₺. Şekillendirme eşdeğeri = 14.500 − 1.000 + 900 = 14.400; 14.400 × 28 = 403.200 ₺. Dönemin üretim maliyeti = **943.200 ₺**. Pazarlama gideri dönem gideridir, eklenmez. Sık yapılan hata, FIFO yerine ortalama yöntemin eşdeğer birimini kullanmaktır.',
        'Maliyet muhasebesi: eşdeğer birim maliyetten toplam maliyete (MSUGT 7/A)',
    ),
    '0047': patch(
        'Tek safhada fayans yapıştırıcısı üreten ve ağırlıklı ortalama maliyet yöntemini kullanan bir işletmede üretim kaybı yoktur. Direkt ilk madde ve malzeme (DİMM) üretimin başında verilmektedir. Dönemin maliyet raporundan alınan bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| Dönem başı yarı mamul | 2.500 torba |\n| Dönemde tamamlanan | 11.000 torba |\n| DİMM birim maliyeti | 36 ₺ |\n| Şekillendirme birimi | 24 ₺ |\n| Yarı mamul stoku | 144.000 ₺ |\n\nBirim maliyetler eşdeğer birim başınadır; son satır dönem sonu yarı mamul stokunun maliyetidir. Bu stok şekillendirme açısından %50 tamamlanmıştır.\n\nBuna göre dönemde üretimine başlanan miktar kaç torbadır?',
        {
            'A': '10.900',
            'B': '11.500',
            'C': '12.500',
            'D': '14.000',
            'E': '16.500',
        },
        'B',
        "Dönem sonundaki bir torba DİMM'in tamamını, şekillendirmenin yarısını almıştır: 36 + 24 × 0,50 = 48 ₺. Miktar 144.000 ÷ 48 = 3.000 torbadır. Başlanan = 11.000 + 3.000 − 2.500 = **11.500 torba**. Yarı mamulü tamamlanmış gibi 60 ₺'ye bölmek 2.400 torba verir ve miktar dengesini bozar.",
        'Maliyet muhasebesi: safha maliyeti, miktar dengesi',
    ),
    '0048': patch(
        "Bitkisel çay üreten bir işletmenin II. safhası paketleme bölümüdür. Bu safhada dönem başı yarı mamul ve üretim kaybı yoktur. Ambalaj malzemesi II. safhanın sonunda, işlemi biten birimlere eklenmektedir. II. safhaya ait bilgiler şöyledir:\n\n| Bilgi | Değer |\n|---|---|\n| I. safhadan devralınan | 8.000 birim |\n| Devralınan birimlerin maliyeti | 496.000 ₺ |\n| Dönemde tamamlanan | 6.500 birim |\n| Ambalaj malzemesi gideri | 104.000 ₺ |\n| Şekillendirme gideri | 148.000 ₺ |\n\nDönem sonu yarı mamuller II. safhanın şekillendirme işlemleri açısından %60 tamamlanmıştır.\n\nBuna göre II. safhada tamamlanan bir birim mamulün maliyeti kaç ₺'dir?",
        {
            'A': '82',
            'B': '93,50',
            'C': '95',
            'D': '96,50',
            'E': '98',
        },
        'E',
        'Önceki safha: 496.000 ÷ 8.000 = 62 ₺. Ambalaj yalnız biten birimlere eklenir: 104.000 ÷ 6.500 = 16 ₺. Şekillendirme eşdeğeri 6.500 + 1.500 × 0,60 = 7.400; 148.000 ÷ 7.400 = 20 ₺. Birim maliyet = 62 + 16 + 20 = **98 ₺**. Sık yapılan hata, sonda eklenen ambalajı yarı mamullere de bölmektir.',
        'Maliyet muhasebesi: önceki safha maliyeti ve sonda eklenen malzeme (MSUGT 7/A)',
    ),
    '0049': patch(
        'Tek safhada tek tip mamul üreten ve üretim kaybı bulunmayan bir işletmenin döneme ait bilgileri aşağıdaki gibidir:\n\n| Miktar verileri | Birim |\n|---|---|\n| Dönem başı yarı mamul (DBYM) | 3.000 |\n| Dönemde üretime başlanan | 25.000 |\n| Dönemde tamamlanan | 24.000 |\n| Dönem sonu yarı mamul (DSYM) | 4.000 |\n\n| Maliyet unsuru | DBYM maliyeti (₺) | Dönem maliyeti (₺) |\n|---|---|---|\n| Direkt ilk madde ve malzeme | 66.000 | 575.000 |\n| Direkt işçilik | 9.000 | 258.000 |\n| Genel üretim | 13.500 | 387.000 |\n\nDirekt ilk madde ve malzeme üretimin başında verilmektedir. Şekillendirme (direkt işçilik + genel üretim) açısından DBYM %40, DSYM %75 oranında tamamlanmıştır.\n\nİlk giren ilk çıkar (FIFO) yöntemine göre şekillendirme açısından eşdeğer birim sayısı kaçtır?',
        {
            'A': '24.000',
            'B': '25.800',
            'C': '26.200',
            'D': '27.000',
            'E': '28.000',
        },
        'B',
        "FIFO'da DBYM'nin önceki dönemde yapılmış kısmı düşülür: 24.000 − (3.000 × %40) + (4.000 × %75) = 24.000 − 1.200 + 3.000 = 25.800. Aynı sonuç: DBYM'yi tamamlama 1.800 + başlanıp tamamlanan 21.000 + DSYM 3.000. Ortalama yöntemde düşme yapılmaz ve sonuç 27.000 olur.",
        'Maliyet muhasebesi - safha maliyeti (FIFO eşdeğer birim)',
    ),
    '0050': patch(
        "Tek safhada tek tip mamul üreten ve üretim kaybı bulunmayan bir işletmenin döneme ait bilgileri aşağıdaki gibidir:\n\n| Miktar verileri | Birim |\n|---|---|\n| Dönem başı yarı mamul (DBYM) | 1.500 |\n| Dönemde üretime başlanan | 13.500 |\n| Dönemde tamamlanan | 12.000 |\n| Dönem sonu yarı mamul (DSYM) | 3.000 |\n\n| Maliyet unsuru | DBYM maliyeti (₺) | Dönem maliyeti (₺) |\n|---|---|---|\n| Direkt ilk madde ve malzeme | 21.000 | 204.000 |\n| Direkt işçilik | 6.000 | 99.600 |\n| Genel üretim | 9.000 | 149.400 |\n\nDirekt ilk madde ve malzeme üretimin başında verilmektedir. Şekillendirme (direkt işçilik + genel üretim) açısından DBYM %50, DSYM %40 oranında tamamlanmıştır.\n\nAğırlıklı ortalama maliyet yöntemine göre dönem sonu yarı mamul stokunun maliyeti kaç ₺'dir?",
        {
            'A': '45.000',
            'B': '60.000',
            'C': '69.000',
            'D': '72.000',
            'E': '105.000',
        },
        'C',
        'Ortalama birim maliyetler: DİMM (21.000 + 204.000) ÷ 15.000 = 15 ₺; şekillendirme (15.000 + 249.000) ÷ (12.000 + 1.200) = 20 ₺. DSYM: DİMM 3.000 × 15 = 45.000 ₺ + şekillendirme 1.200 × 20 = 24.000 ₺ = 69.000 ₺. Sağlama: tamamlanan 12.000 × 35 = 420.000 ₺; 420.000 + 69.000 = 489.000 ₺.',
        'Maliyet muhasebesi - safha maliyeti (ortalama yöntem)',
    ),
    '0051': patch(
        'Tek safhada bitkisel yağ üreten ve ilk giren ilk çıkar (FIFO) yöntemini kullanan bir işletmede üretim kaybı yoktur. Dönem başında 4.500 kg yarı mamul bulunmaktadır. Dönemde 31.500 kg üretime alınmış, 30.000 kg tamamlanmıştır. Yarı mamullerin tamamlanma dereceleri şöyledir:\n\n| Maliyet unsuru | Dönem başı | Dönem sonu |\n|---|---|---|\n| İşçilik | %40 | %60 |\n| GÜG | %20 | %50 |\n\nGÜG: genel üretim giderleri. Direkt ilk madde ve malzeme üretimin başında verilmektedir.\n\nBuna göre genel üretim giderleri açısından eşdeğer birim sayısı, işçilik açısından eşdeğer birim sayısından kaç kg fazladır?',
        {
            'A': '300',
            'B': '600',
            'C': '900',
            'D': '1.500',
            'E': '1.800',
        },
        'A',
        "Dönem sonu yarı mamul 4.500 + 31.500 − 30.000 = 6.000 kg'dır. İşçilik eşdeğeri 30.000 − 1.800 + 3.600 = 31.800 kg; genel üretim eşdeğeri 30.000 − 900 + 3.000 = 32.100 kg. Fark **300 kg**'dır. Dönem başı yarı mamulün önceki dönemde yapılan işi düşülmezse sonuç ortalama yönteme göre çıkar ve farkın yönü bile değişir.",
        'Maliyet muhasebesi: safha maliyeti, FIFO eşdeğer birim',
    ),
    '0052': patch(
        "Tek safhada kâğıt havlu üreten ve ilk giren ilk çıkar (FIFO) yöntemini kullanan bir işletmede üretim kaybı yoktur. Dönem başında maliyeti 94.000 ₺ olan 2.000 koli yarı mamul vardır. Dönemde 18.000 kolinin üretimine başlanmış, 17.000 koli tamamlanmıştır. Direkt ilk madde ve malzeme (DİMM) üretimin başında verilmektedir:\n\n| Unsur | Gider (₺) | Eşdeğer |\n|---|---|---|\n| DİMM | 540.000 | 18.000 |\n| İşçilik | 258.000 | 17.200 |\n| GÜG | 342.000 | 17.100 |\n\nGÜG: genel üretim giderleri. Dönem sonu yarı mamuller işçilik açısından %40, GÜG açısından %20 tamamlanmıştır.\n\nBuna göre dönemde tamamlanan 17.000 kolinin toplam maliyeti kaç ₺'dir?",
        {
            'A': '975.000',
            'B': '1.020.000',
            'C': '1.069.000',
            'D': '1.105.000',
            'E': '1.114.000',
        },
        'E',
        'Birim maliyetler: DİMM 30 ₺, işçilik 15 ₺, GÜG 20 ₺. Dönem sonu yarı mamul 2.000 + 18.000 − 17.000 = 3.000 kolidir; maliyeti 3.000 × 30 + 1.200 × 15 + 600 × 20 = 120.000 ₺. Toplam maliyet 94.000 + 540.000 + 258.000 + 342.000 = 1.234.000 ₺ olduğundan tamamlananlara 1.234.000 − 120.000 = **1.114.000 ₺** düşer. 17.000 × 65 = 1.105.000 ₺, devreden maliyeti dikkate almaz.',
        'Maliyet muhasebesi: safha maliyeti, FIFO yöntemi',
    ),
    '0053': patch(
        'Tek tip mamulü tek safhada üreten ve ortalama maliyet yöntemini kullanan bir işletmede dönem başında yarı mamul stoku yoktur. Dönemde 6.000 birimin üretimine başlanmış, 4.800 birim tamamlanmıştır; üretim kaybı yoktur. Dönemin giderleri şöyledir:\n\n| Gider | Tutar (₺) |\n|---|---|\n| Direkt ilk madde ve malzeme | 600.000 |\n| Direkt işçilik | 108.000 |\n| Genel üretim | 135.000 |\n\nEşdeğer birim maliyetleri DİMM açısından 100 ₺, şekillendirme açısından 45 ₺ olarak hesaplanmıştır. Buna göre, dönem sonu yarı mamullerin şekillendirme açısından tamamlanma derecesi yüzde kaçtır?',
        {
            'A': '%25',
            'B': '%40',
            'C': '%50',
            'D': '%60',
            'E': '%75',
        },
        'C',
        "DİMM eşdeğeri 600.000 ÷ 100 = 6.000 birimdir; yani DSYM malzeme yönünden %100'dür. Şekillendirme eşdeğeri = (108.000 + 135.000) ÷ 45 = 5.400 birim. DSYM = 6.000 − 4.800 = 1.200 birim; şekillendirme eşdeğeri 5.400 − 4.800 = 600 birim. Tamamlanma derecesi 600 ÷ 1.200 = **%50**.",
        'Maliyet muhasebesi - safha maliyeti (ortalama yöntem)',
    ),
    '0054': patch(
        'İki safhada üretim yapan ve üretim kaybı bulunmayan bir işletmenin adet cinsinden miktar bilgileri şöyledir:\n\n| Miktar | I. Safha | II. Safha |\n|---|---|---|\n| Dönem başı yarı mamul | 6.000 | 9.000 |\n| Dönem sonu yarı mamul | 4.000 | 7.000 |\n| Dönemde üretime alınan | 50.000 | ? |\n| Dönemde tamamlanan | ? | ? |\n\nBuna göre, II. safhada üretime alınan ve tamamlanan miktarlar sırasıyla aşağıdakilerin hangisinde doğru verilmiştir?',
        {
            'A': '48.000 ve 50.000',
            'B': '50.000 ve 52.000',
            'C': '52.000 ve 54.000',
            'D': '52.000 ve 50.000',
            'E': '54.000 ve 52.000',
        },
        'C',
        'I. safha: tamamlanan = DBYM + alınan − DSYM = 6.000 + 50.000 − 4.000 = 52.000. I. safhada tamamlananlar II. safhanın üretime aldığı miktardır: 52.000. II. safha tamamlanan = 9.000 + 52.000 − 7.000 = 54.000. Cevap **52.000 ve 54.000**.',
        'Maliyet muhasebesi - safha maliyeti (miktar sağlama)',
    ),
    '0055': patch(
        'İki safhada üretim yapan bir işletmenin yarı mamul bilgileri şöyledir:\n\n| Miktar (birim) | I. Safha | II. Safha |\n|---|---|---|\n| Dönem başı yarı mamul | 8.000 | 10.000 |\n| Dönem sonu yarı mamul | 12.000 | 15.000 |\n\nMiktar sağlama tablosunda üretime giren ve üretimden çıkan toplam miktar I. safhada 90.000, II. safhada 88.000 birimdir. Üretim kaybı bulunmadığına göre II. safhada dönemde tamamlanan miktar kaç birimdir?',
        {
            'A': '63.000',
            'B': '68.000',
            'C': '73.000',
            'D': '78.000',
            'E': '83.000',
        },
        'C',
        'Sağlama toplamı = DBYM + üretime alınan = tamamlanan + DSYM. I. safha: alınan 90.000 − 8.000 = 82.000, tamamlanan 90.000 − 12.000 = 78.000. II. safha: alınan 88.000 − 10.000 = 78.000 (I. safhanın tamamladığıyla tutarlı), tamamlanan 88.000 − 15.000 = **73.000** birim.',
        'Maliyet muhasebesi - safha maliyeti (miktar sağlama)',
    ),
    '0056': patch(
        "İki safhada üretim yapan ve ilk giren ilk çıkar (FIFO) yöntemini kullanan bir işletmenin II. safhasına ait bilgiler şöyledir:\n\n| Veri | Tutar |\n|---|---|\n| Dönem başı yarı mamul miktarı | 1.500 birim |\n| DBYM'nin önceki safha maliyeti | 63.000 ₺ |\n| DBYM'nin şekillendirme maliyeti | 9.000 ₺ |\n| I. safhadan devralınan miktar | 12.000 birim |\n| Devralınan birimlerin maliyeti | 504.000 ₺ |\n| II. safhanın şekillendirme gideri | 325.500 ₺ |\n\nDönemde 11.000 birim tamamlanarak mamul ambarına aktarılmış, 2.500 birim yarı mamul kalmıştır. II. safhada yarı mamuller şekillendirme açısından DBYM %60, DSYM %30 tamamlanmıştır; II. safhada ayrıca malzeme verilmemektedir.\n\nBuna göre, II. safhada önceki safha maliyeti ve şekillendirme açısından eşdeğer birim sayıları sırasıyla aşağıdakilerin hangisinde doğru verilmiştir?",
        {
            'A': '12.000 ve 10.850',
            'B': '12.000 ve 12.000',
            'C': '13.500 ve 10.850',
            'D': '11.000 ve 10.850',
            'E': '13.500 ve 11.750',
        },
        'A',
        'Önceki safha maliyeti açısından DBYM ve DSYM %100 tamamdır: 11.000 − 1.500 + 2.500 = 12.000 (devralınan miktara eşittir). Şekillendirme: 11.000 − (1.500 × %60) + (2.500 × %30) = 11.000 − 900 + 750 = 10.850. Cevap 12.000 ve 10.850.',
        'Maliyet muhasebesi - safha maliyeti (önceki safha maliyeti)',
    ),
    '0057': patch(
        "Tek safhada üretim yapan bir işletmenin döneme ait miktar bilgileri şöyledir:\n\n| Miktar verileri | Birim |\n|---|---|\n| Dönem başı yarı mamul | 3.000 |\n| Dönemde üretime başlanan | 25.000 |\n| Dönemde tamamlanan | 24.000 |\n| Dönem sonu yarı mamul | 2.500 |\n\nİşletmede dönemde üretime başlanan miktarın %4'ü normal fire kabul edilmekte, bunu aşan kayıp anormal fire sayılmaktadır. Buna göre, dönemin anormal fire miktarı kaç birimdir?",
        {
            'A': '380',
            'B': '500',
            'C': '540',
            'D': '1.000',
            'E': '1.500',
        },
        'B',
        'Toplam fire = girişler − çıkışlar = (3.000 + 25.000) − (24.000 + 2.500) = 1.500 birim. Normal fire = 25.000 × %4 = 1.000 birim. Anormal fire = 1.500 − 1.000 = **500** birim. Normal fire oranı başlanan miktara uygulanır, DBYM eklenmez.',
        'Maliyet muhasebesi - safha maliyeti (fire)',
    ),
    '0058': patch(
        "Tek safhada plastik sandalye üreten ve ağırlıklı ortalama maliyet yöntemini kullanan bir işletmede üretim kaybı yoktur. Dönem başında 2.400 adet yarı mamul bulunmakta, dönem başında mamul stoku bulunmamaktadır. Dönemde 15.600 adedin üretimine başlanmış, 15.000 adet tamamlanmıştır. Direkt ilk madde ve malzeme (DİMM) başta verilmektedir:\n\n| Unsur | Dönem başı (₺) | Dönem (₺) |\n|---|---|---|\n| DİMM | 84.000 | 600.000 |\n| İşçilik | 11.600 | 165.800 |\n| GÜG | 16.000 | 220.000 |\n\nGÜG: genel üretim giderleri. Dönem sonu yarı mamuller şekillendirme açısından %30 tamamlanmıştır. Tamamlanan sandalyelerin %80'i satılmıştır.\n\nBuna göre dönem sonu mamul stokunun maliyeti kaç ₺'dir?",
        {
            'A': '114.000',
            'B': '137.400',
            'C': '192.000',
            'D': '768.000',
            'E': '960.000',
        },
        'C',
        "Dönem sonu yarı mamul 3.000 adettir. DİMM: 684.000 ÷ 18.000 = 38 ₺. Şekillendirme: (27.600 + 385.800) ÷ (15.000 + 900) = 26 ₺. Bir sandalyenin maliyeti 64 ₺'dir. Satılmayan 15.000 × %20 = 3.000 adet için 3.000 × 64 = **192.000 ₺**. 137.400 ₺ ise yarı mamul stokunun maliyetidir; o birimler şekillendirmenin yalnız %30'unu almıştır.",
        'Maliyet muhasebesi: safha maliyeti, ağırlıklı ortalama yöntem',
    ),
    '0059': patch(
        "Ağırlıklı ortalama maliyet yöntemini kullanan, tek safhada üretim yapan bir işletmede üretim kaybı yoktur. Dönem başında 2.000 birim yarı mamul bulunmakta olup bunların DİMM maliyeti 50.000 ₺, şekillendirme maliyeti 18.000 ₺'dir. Dönemde 10.000 birimin üretimine başlanmış, 9.000 birim tamamlanmıştır. Dönem giderleri DİMM 262.000 ₺, direkt işçilik 100.800 ₺, genel üretim 151.200 ₺'dir. DİMM üretimin başında verilmekte; yarı mamuller şekillendirme açısından DBYM %40, DSYM %60 tamamlanmış bulunmaktadır. Buna göre aşağıdakilerden hangisi yanlıştır?",
        {
            'A': "Dönem sonu yarı mamul stokunun maliyeti 123.000 ₺'dir.",
            'B': "DİMM açısından eşdeğer birim sayısı 12.000'dir.",
            'C': "Tamamlanan mamullerin toplam maliyeti 477.000 ₺'dir.",
            'D': "Şekillendirme açısından eşdeğer birim sayısı 10.800'dür.",
            'E': "Şekillendirme açısından eşdeğer birim maliyeti 25 ₺'dir.",
        },
        'C',
        "Tamamlanan mamuller 9.000 × (26 + 25) = 459.000 ₺'dir; 477.000 ₺ DBYM şekillendirme maliyetinin iki kez sayılmasıyla bulunur, ifade yanlıştır. Diğerleri doğrudur: DİMM eşdeğeri 9.000 + 3.000 = 12.000, birim 312.000 ÷ 12.000 = 26 ₺; şekillendirme eşdeğeri 9.000 + 1.800 = 10.800, birim 270.000 ÷ 10.800 = 25 ₺; DSYM 3.000 × 26 + 1.800 × 25 = 123.000 ₺. Sağlama: 459.000 + 123.000 = 582.000 ₺.",
        'Maliyet muhasebesi - safha maliyeti (ortalama yöntem)',
    ),
    '0060': patch(
        "Tek safhada üretim yapan ve ilk giren ilk çıkar (FIFO) yöntemini kullanan bir işletmede üretim kaybı yoktur. Yarı mamuller DİMM açısından %100 tamamdır. Haziran ayı bilgileri şöyledir:\n\n| Bilgi | Adet |\n|---|---|\n| Dönem başı yarı mamul | 4.000 |\n| Dönemde üretime başlanan | 12.500 |\n| Dönemde tamamlanan | 14.000 |\n| DSYM'nin şekillendirme açısından eşdeğer birimi | 1.500 |\n| Şekillendirme açısından toplam eşdeğer birim (FIFO) | 14.300 |\n\nBuna göre, dönem başı yarı mamullerin şekillendirme açısından tamamlanma derecesi yüzde kaçtır?",
        {
            'A': '%25',
            'B': '%30',
            'C': '%40',
            'D': '%60',
            'E': '%70',
        },
        'B',
        "DSYM miktarı = 4.000 + 12.500 − 14.000 = 2.500 adet (DSYM tamamlanma derecesi 1.500 ÷ 2.500 = %60). FIFO: 14.000 − (4.000 × x) + 1.500 = 14.300 → 4.000x = 1.200 → x = **%30**. Yani DBYM'nin %70'i bu dönemde tamamlanmıştır.",
        'Maliyet muhasebesi - safha maliyeti (FIFO)',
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
    print(f"1 paket / {len(PATCHES)} soru ('Safha Maliyeti' yapisal kalibrasyon) iki repoda dogrulandi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
