#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gider Dagitimi — YAPISAL kalibrasyon (kalip kok -> kural uygulamasi).

Hukuk ailesi yapisal kalibrasyon turu. Paketin 60 sorusunun TAMAMI yeniden
yazildi. tools/sgs/yapisal_pipeline.py ile uretildi.

Maliyet turu (gerçek sınav 57-64 bloğu ölçüldü: gider dağıtımı ve GÜG yüklemesi maliyet sorularının ~%30'u). Paket baştan yazıldı; eski paketteki tekrar eden veri seti (Bakım 10.000 / Kantin 17.000) kaldırıldı, her hesaplı soru kendi veri setini taşır. Kapsam: tek ve iki anahtarlı birinci dağıtım; doğrudan, kademeli ve matematiksel (karşılıklı denklemli) ikinci dağıtım; denklem kurma ve denklem okuma (olumsuz kök); makine saati ve DİG esaslı yükleme oranıyla birim maliyet; tahmini oranla eksik/fazla yükleme (dönem ve sipariş bazında); normal maliyette kapasite kullanım oranı; kullanılmayan kapasite maliyeti; 7/A akışı (730-731-151) ve farkın kapatılması. Tutarlar Fraction ile hesaplandı; yuvarlanmış tutar yalnız çeldiricide kabul edildi ve kesin alanlarda bulunmadığı denetlendi. Tablolar en çok 4 sütun (360 dp). Sayısal şıklarda doğru cevabın büyüklük sırası dengelendi (ortanca değer tell'i).

IKI KAPI: §5 boy (beraberlik + oncul secicileri DAHIL) · §1 bilissel duzey
(60'lik pakette duzey 0 <=6, duzey 0+1 <=24, duzey 2 >=24, duzey 3 >=12).

Dayanak: Maliyet muhasebesi - gider yerleri ve gider dagitimi · Tekduzen Hesap Plani 7/A
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
APP_ROOT = ROOT.parent / "smmm_sgs_pratik" / "assets"
RELATIVE_PATH = "content/maliyet_muhasebesi/gider_dagitimi.json"
STYLE_REF = 'SGS Maliyet Muhasebesi (tablolu çok adımlı; gerçek sınav profiline kalibre)'
ONEK = "mmuh-dagitim-gen-"


def patch(stem, options, answer, solution, ref='Maliyet muhasebesi - gider yerleri'):
    return {
        "stem": stem, "options": options, "answer": answer, "solution": solution,
        "source": {"kind": "generated", "styleRef": STYLE_REF,
                   "legislationRef": ref},
        "validYear": 2026, "mockExamId": None,
    }


_PATCHES = {
    '0001': patch(
        "Kâğıt bardak üreten bir işletmede Bakım'ın birinci dağıtım toplamı 38.000 ₺, Kazan'ınki 35.000 ₺'dir. Bu iki yardımcı gider yerinin verdiği hizmetler şöyledir:\n\n| Hizmet alan | Bakım (saat) | Kazan (ton) |\n|---|---|---|\n| Bakım | — | 30 |\n| Kazan | 100 | — |\n| Baskı | 540 | 21 |\n| Kalıp | 360 | 49 |\n\nİşletme ikinci dağıtımı doğrudan yöntem yerine matematiksel (karşılıklı) yöntemle yapmaya karar vermiştir.\n\nBuna göre matematiksel yöntemde Baskı'nın yardımcı gider yerlerinden alacağı toplam pay, doğrudan yönteme göre nasıl olur?",
        {
            'A': '2.100 ₺ fazla olur',
            'B': '4.200 ₺ fazla olur',
            'C': '2.100 ₺ az olur',
            'D': '1.038 ₺ fazla olur',
            'E': '5.430 ₺ az olur',
        },
        'A',
        "Denklemler: M = 38.000 + 0,30K ve K = 35.000 + 0,10M (M: Bakım, K: Kazan). M = 50.000 ₺, K = 40.000 ₺.\n\nMatematiksel yöntem: 50.000 × %54 + 40.000 × %21 = 35.400 ₺.\n\nDoğrudan yöntem: 38.000 × 540 ÷ 900 + 35.000 × 21 ÷ 70 = 33.300 ₺.\n\nBaskı'nın payı **2.100 ₺ fazla olur**.\n\nYaygın hata, yalnız Bakım payını karşılaştırmaktır; Kazan payı bu yöntemde azalır.",
        'Maliyet muhasebesi: matematiksel ve doğrudan yöntemin farkı; MSUGT 7/A, 730',
    ),
    '0002': patch(
        "Elektrikli ısıtıcı üreten bir işletmenin normal kapasitesi dönemde 10.000 adettir. Yoğun talep nedeniyle bu dönem 12.000 adet üretilmiş, bunun 10.000 adedi satılmıştır. Dönem başı stok ve yarı mamul yoktur.\n\nFiilen gerçekleşen sabit genel üretim gideri 600.000 ₺, değişken genel üretim gideri birim başına 20 ₺'dir. İşletme sabit genel üretim giderlerini TMS 2 Stoklar standardına göre mamullere dağıtmakta, normal kapasitenin aşıldığı dönemlerde stokları maliyetin üzerinde ölçmemektedir.\n\nBuna göre aşağıdakilerden hangisi doğrudur?",
        {
            'A': 'Dönemin üretimine 720.000 ₺ sabit genel üretim gideri yüklenir.',
            'B': 'Bir ısıtıcının maliyetine 50 ₺ sabit genel üretim gideri verilir.',
            'C': 'Dönem sonu stokunda 120.000 ₺ sabit genel üretim gideri kalır.',
            'D': 'Çalışılmayan kısım gideri olarak 100.000 ₺ dönem giderine yazılır.',
            'E': 'Bir ısıtıcının maliyetine toplam 80 ₺ genel üretim gideri verilir.',
        },
        'B',
        "Üretim normal kapasiteyi aştığında birime düşen sabit pay azaltılır; aksi halde gerçekleşenden fazla gider yüklenir.\n\nBirim sabit pay: 600.000 ÷ 12.000 = **50 ₺**. Birim genel üretim gideri 50 + 20 = 70 ₺'dir.\n\nDönem sonu stokundaki sabit gider: 2.000 × 50 = 100.000 ₺. Boş kapasite olmadığından çalışılmayan kısım gideri doğmaz.\n\nYaygın hata, sabit gideri 10.000 adede bölüp 60 ₺ bulmaktır.",
        'Maliyet muhasebesi: normal kapasitenin aşılması; TMS 2 p.13',
    ),
    '0003': patch(
        "Seramik karo üreten bir işletmede Bakım ve Enerji yardımcı gider yerleri birbirine de hizmet vermekte, ikinci dağıtım matematiksel (karşılıklı) yöntemle yapılmaktadır. Verilen hizmetler şöyledir:\n\n| Hizmet alan | Bakım (saat) | Enerji (kWh) |\n|---|---|---|\n| Bakım | — | 6.000 |\n| Enerji | 50 | — |\n| Pres | 250 | 14.000 |\n| Fırın | 200 | 20.000 |\n\nDenklemler çözüldüğünde karşılıklı hizmet payları dahil dağıtılacak tutar Bakım için 60.000 ₺, Enerji için 80.000 ₺ bulunmuştur.\n\nBuna göre Enerji gider yerinin birinci dağıtım toplamı kaç ₺'dir?",
        {
            'A': '62.000',
            'B': '68.000',
            'C': '71.000',
            'D': '72.000',
            'E': '74.000',
        },
        'E',
        "Bakım'ın Enerji'ye verdiği hizmet oranı: 50 ÷ 500 = %10.\n\nDenklem: Enerji = birinci dağıtım toplamı + 0,10 × Bakım.\n\n80.000 = birinci dağıtım toplamı + 0,10 × 60.000\n\nBirinci dağıtım toplamı: 80.000 − 6.000 = **74.000 ₺**.\n\nYaygın hata, Enerji'nin Bakım'a verdiği %15'lik payı düşmektir; denklemde gider yerinin aldığı hizmet yer alır.",
        'Maliyet muhasebesi: matematiksel yöntemde birinci dağıtım toplamının bulunması; MSUGT 7/A, 730',
    ),
    '0004': patch(
        "Bisküvi üreten bir işletme ikinci dağıtımda kademeli yöntemi kullanmakta; önce Enerji'yi tüketime (Bakım dahil), sonra Bakım'ı bakım saatine göre dağıtmaktadır. Bakım'ın birinci dağıtım toplamı 62.000 ₺, Pişirme'ninki 140.000 ₺'dir. Dağıtım ölçüleri şöyledir:\n\n| Gider yeri | Enerji (kWh) | Bakım (saat) |\n|---|---|---|\n| Bakım | 4.000 | — |\n| Pişirme | 10.000 | 180 |\n| Ambalaj | 6.000 | 120 |\n\nİkinci dağıtım tamamlandığında Pişirme gider yerinde 226.800 ₺ toplanmıştır.\n\nBuna göre Enerji gider yerinin birinci dağıtım toplamı kaç ₺'dir?",
        {
            'A': '40.000',
            'B': '79.360',
            'C': '80.000',
            'D': '99.200',
            'E': '140.000',
        },
        'C',
        "Enerji'nin tutarı E olsun. Bakım'a 0,20E, Pişirme'ye 0,50E gider. Bakım'ın %60'ı Pişirme'ye aittir.\n\nPişirme'nin aldığı pay: 226.800 − 140.000 = 86.800 ₺.\n\n0,50E + 0,60 × (62.000 + 0,20E) = 86.800\n\n0,62E = 49.600 ve E = **80.000 ₺**.\n\nYaygın hata, Enerji giderinin Bakım üzerinden Pişirme'ye ulaşan %12'lik bölümünü unutmaktır.",
        'Maliyet muhasebesi: kademeli yöntemde geriye çözüm; MSUGT 7/A, 730',
    ),
    '0005': patch(
        "Bahçe mobilyası üreten bir işletmede Bakım'ın birinci dağıtım toplamı 90.000 ₺'dir ve doğrudan yöntemle, bakım saatine göre dağıtılmaktadır. Bakım; Kesim'e 300, Montaj'a 200, Yemekhane'ye 50 saat hizmet vermiştir. Yükleme ölçüsü Kesim'de makine saati (MS), Montaj'da direkt işçilik saatidir (DİS).\n\n| Gider yeri | I. dağıtım (₺) | Süre |\n|---|---|---|\n| Kesim | 146.000 | 4.000 MS |\n| Montaj | 144.000 | 6.000 DİS |\n\n400 adet üretilen R-5 mamulü 800 MS ve 1.000 DİS kullanmış; 90.000 ₺ direkt ilk madde ve malzeme, 60.000 ₺ direkt işçilik gideri almıştır. Yemekhane'nin payları tabloya dahildir.\n\nBuna göre R-5'in birim üretim maliyeti kaç ₺'dir?",
        {
            'A': '375',
            'B': '450',
            'C': '475',
            'D': '508',
            'E': '550',
        },
        'E',
        "Bakım'dan Kesim'e 90.000 × 300 ÷ 500 = 54.000 ₺, Montaj'a 36.000 ₺ gider.\n\nOranlar: Kesim 200.000 ÷ 4.000 = 50 ₺, Montaj 180.000 ÷ 6.000 = 30 ₺.\n\nR-5'e yüklenen: 800 × 50 + 1.000 × 30 = 70.000 ₺.\n\nBirim maliyet: (90.000 + 60.000 + 70.000) ÷ 400 = **550 ₺**.\n\nYaygın hata, yükleme oranını ikinci dağıtımdan önceki tutarlarla bulmaktır.",
        'Maliyet muhasebesi: ikinci dağıtım, yükleme oranı ve birim maliyet; MSUGT 7/A, 730-731',
    ),
    '0006': patch(
        "Sipariş maliyet sistemini uygulayan Atlas Makine işletmesinde dönemde iki sipariş üretilmiştir:\n\n|  | S-21 | S-22 |\n|---|---|---|\n| DİMM (₺) | 12.000 | 18.000 |\n| DİG (₺) | 15.000 | 20.000 |\n| Makine saati | 500 | 700 |\n\nDönem içinde genel üretim giderleri her siparişe direkt işçilik giderinin %60'ı oranında tahmini olarak yüklenmiştir. Dönem sonunda fiili genel üretim gideri 24.000 ₺ olarak gerçekleşmiş ve bu tutar siparişlere makine saatine göre dağıtılmıştır.\n\nBuna göre S-21 için genel üretim gideri yükleme farkı aşağıdakilerden hangisidir?",
        {
            'A': '3.000 ₺ eksik yükleme',
            'B': '2.000 ₺ eksik yükleme',
            'C': '1.000 ₺ eksik yükleme',
            'D': '1.000 ₺ fazla yükleme',
            'E': '3.000 ₺ fazla yükleme',
        },
        'C',
        "S-21'e tahmini olarak 9.000 ₺ yüklenmiştir. Fiili payı 24.000 ₺ × 500 / 1.200 = 10.000 ₺'dir. Fark 1.000 ₺; yüklenen tutar fiiliden az olduğundan eksik yükleme vardır.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0007': patch(
        "Plastik bidon üreten bir işletmede fabrika kirası 240.000 ₺, ısıtma gideri 60.000 ₺ ve yemek gideri 150.000 ₺'dir. Kira ve ısıtma kullanılan alana, yemek gideri çalışan sayısına göre bütün gider yerlerine dağıtılmaktadır. Satış mağazasının 36.000 ₺ kirası ayrıca ödenmiştir.\n\n| Gider yeri | Alan (m²) | Çalışan |\n|---|---|---|\n| Şişirme | 600 | 24 |\n| Etiket | 300 | 16 |\n| Bakım | 200 | 6 |\n| Yemekhane | 100 | 4 |\n\nŞişirme ve Etiket esas üretim, Bakım ve Yemekhane yardımcı gider yeridir.\n\nBuna göre birinci dağıtımda bu ortak giderlerden Şişirme gider yerine verilecek toplam pay kaç ₺'dir?",
        {
            'A': '192.000',
            'B': '219.000',
            'C': '222.000',
            'D': '240.000',
            'E': '290.000',
        },
        'C',
        "Kira ve ısıtma: 300.000 × 600 ÷ 1.200 = 150.000 ₺.\n\nYemek: 150.000 × 24 ÷ 50 = 72.000 ₺.\n\nŞişirme'nin payı: 150.000 + 72.000 = **222.000 ₺**.\n\nBirinci dağıtımda yardımcı gider yerleri de pay alır; ölçü toplamına yalnız esas üretim yerlerini katmak yaygın hatadır. Mağaza kirası ise pazarlama, satış ve dağıtım gideridir.",
        'Maliyet muhasebesi: ortak giderlerin birinci dağıtımı; MSUGT 7/A, 730',
    ),
    '0008': patch(
        "Doğan Otomotiv işletmesi ikinci dağıtımda kademeli yöntemi kullanmaktadır. Önce Kantin çalışan sayısına göre (Bakım dahil), ardından Bakım bakım saatine göre dağıtılmaktadır. Birinci dağıtım toplamları (₺) ve ölçüler şöyledir:\n\n| Gider yeri | I. dağıtım | Çalışan | Bakım saati |\n|---|---|---|---|\n| Kantin | 30.000 | — | — |\n| Bakım | 45.000 | 10 | — |\n| Pres | 160.000 | 50 | 300 |\n| Kaynak | 110.000 | 40 | 200 |\n\nBuna göre ikinci dağıtımdan sonra Pres gider yerinde toplanan genel üretim gideri kaç ₺'dir?",
        {
            'A': '203.800 ₺',
            'B': '206.800 ₺',
            'C': '208.800 ₺',
            'D': '225.000 ₺',
            'E': '245.000 ₺',
        },
        'A',
        "Kantin'den Bakım'a 30.000 ₺ × 10 / 100 = 3.000 ₺ pay düşer; Bakım'ın dağıtılacak toplamı 48.000 ₺ olur. Pres gider yerinin toplamı: birinci dağıtım + Kantin payı + Bakım payı = 203.800 ₺.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0009': patch(
        "I. Normal kapasite, olağan koşullarda birkaç dönem ortalamasında gerçekleşmesi beklenen üretim düzeyidir.\n\nII. Toplam sabit genel üretim gideri fiili üretim miktarına bölünürse birim başına düşen pay, üretim arttıkça azalır.\n\nIII. Kullanılmayan kapasiteye düşen sabit genel üretim gideri, TMS 2'ye göre stokların maliyetine eklenir.\n\nYukarıdaki ifadelerden hangileri doğrudur?",
        {
            'A': 'I ve III',
            'B': 'Yalnız I',
            'C': 'I ve II',
            'D': 'II ve III',
            'E': 'I, II ve III',
        },
        'C',
        "**I** normal kapasitenin TMS 2'deki tanımıdır. **II** doğrudur: toplam sabit gider değişmediği için daha çok birime bölündükçe birim pay küçülür. **III yanlıştır:** normal kapasiteye göre dağıtılmayan sabit gider stoka eklenmez, oluştuğu dönemin gideri yazılır. Doğru cevap **I ve II**.",
        'TMS 2 p.13',
    ),
    '0010': patch(
        "Yangın kapısı üreten ve 7/A seçeneğini kullanan bir işletme, normal maliyet yöntemini uygulamaktadır. Dönemde normal kapasitenin %70'i kullanılmıştır. 730 Genel Üretim Giderleri hesabında toplanan giderler şöyledir:\n\n| Gider | Tutar (₺) |\n|---|---|\n| Amortisman | 180.000 |\n| Fabrika kirası | 120.000 |\n| Enerji | 100.000 |\n| Endirekt madde | 60.000 |\n\nAmortisman ve kira sabit, diğerleri değişkendir. Dönem sonunda 731 Genel Üretim Giderleri Yansıtma hesabı alacaklandırılmıştır.\n\nBuna göre bu kayıtta borçlandırılacak hesaplar ve tutarları aşağıdakilerden hangisidir?",
        {
            'A': '151 hesabı 370.000 ₺ ve 680 hesabı 90.000 ₺',
            'B': '151 hesabı 370.000 ₺ ve 632 hesabı 90.000 ₺',
            'C': '151 hesabı 412.000 ₺ ve 680 hesabı 48.000 ₺',
            'D': '151 hesabı 250.000 ₺ ve 680 hesabı 210.000 ₺',
            'E': '151 hesabı 322.000 ₺ ve 680 hesabı 138.000 ₺',
        },
        'A',
        "Sabit giderler: 180.000 + 120.000 = 300.000 ₺. Değişken giderler: 100.000 + 60.000 = 160.000 ₺.\n\nÇalışılmayan kısım: 300.000 × %30 = 90.000 ₺; 680 Çalışmayan Kısım Gider ve Zararları hesabına yazılır.\n\nÜretime verilen: 160.000 + 210.000 = 370.000 ₺; 151 Yarı Mamuller-Üretim hesabına yazılır.\n\nKayıt: **151 hesabı 370.000 ₺ ve 680 hesabı 90.000 ₺** borç. Yaygın hata, 460.000 ₺'nin tamamına %30 uygulamaktır.",
        'Maliyet muhasebesi: çalışılmayan kısmın kaydı; MSUGT 7/A, 731, 151, 680',
    ),
    '0011': patch(
        "Alüminyum profil üreten bir işletme ikinci dağıtımda doğrudan (basit) yöntemi kullanmaktadır. Birinci dağıtım toplamı Bakım'da 80.000 ₺, Enerji'de 40.000 ₺'dir. Esas üretim gider yerlerinin toplamları şöyledir:\n\n| Gider yeri | I. dağıtım (₺) | II. dağıtım sonrası (₺) |\n|---|---|---|\n| Pres | 210.000 | 282.000 |\n| Kesim | 140.000 | 188.000 |\n\nEnerji, Pres'e 14.000 kWh, Kesim'e 6.000 kWh hizmet vermiştir. Bakım toplam 500 saat çalışmış, bunun 100 saatini Enerji için harcamıştır; kalanı esas üretim gider yerlerine aittir.\n\nBuna göre Bakım'ın Pres gider yerine verdiği hizmet kaç saattir?",
        {
            'A': '220',
            'B': '240',
            'C': '275',
            'D': '300',
            'E': '360',
        },
        'A',
        "Pres'e gelen toplam pay: 282.000 − 210.000 = 72.000 ₺.\n\nEnerji payı: 40.000 × 14.000 ÷ 20.000 = 28.000 ₺. Bakım payı: 72.000 − 28.000 = 44.000 ₺.\n\nBakım payının oranı: 44.000 ÷ 80.000 = %55.\n\nDoğrudan yöntemde ölçü 500 − 100 = 400 saattir: 400 × %55 = **220 saat**.\n\nYaygın hata, Enerji'ye verilen 100 saati ölçü toplamında bırakmaktır.",
        'Maliyet muhasebesi: doğrudan yöntemde geriye çözüm; MSUGT 7/A, 730',
    ),
    '0012': patch(
        'Ulus Döküm işletmesi genel üretim giderlerini dönem içinde tahmini yükleme oranıyla mamullere yüklemektedir. Yıl başında tahmini genel üretim gideri 480.000 ₺, tahmini faaliyet hacmi 24.000 makine saati olarak belirlenmiştir. Dönemde fiilen 22.000 makine saati çalışılmış ve 455.000 ₺ genel üretim gideri gerçekleşmiştir.\n\nBuna göre dönem sonunda ortaya çıkan yükleme farkı aşağıdakilerden hangisidir?',
        {
            'A': '40.000 ₺ fazla yükleme',
            'B': '25.000 ₺ eksik yükleme',
            'C': '15.000 ₺ fazla yükleme',
            'D': '15.000 ₺ eksik yükleme',
            'E': '30.000 ₺ eksik yükleme',
        },
        'D',
        "Tahmini yükleme oranı 480.000 ₺ / 24.000 = 20 ₺. Yüklenen GÜG 20 ₺ × 22.000 = 440.000 ₺. Fiili GÜG 455.000 ₺ olduğundan fark 15.000 ₺'dir; yüklenen tutar fiiliden az olduğu için eksik yükleme söz konusudur.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0013': patch(
        'Kartal Makine işletmesi genel üretim giderlerinin ikinci dağıtımında matematiksel yöntemi kullanmaktadır. Y ve Z yardımcı gider yerleri için şu denklemler kurulmuştur:\n\nY = 25.000 + 0,10Z\nZ = 30.000 + 0,15Y\n\nBu denklemlere göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': "Y'nin birinci dağıtım toplamı 25.000 ₺'dir",
            'B': "Z, Y'nin hizmetinin %10'unu alır",
            'C': "Z, Y'nin hizmetinin %15'ini alır",
            'D': "Z'nin birinci dağıtım toplamı 30.000 ₺'dir",
            'E': "Y, Z'nin hizmetinin %10'unu alır",
        },
        'B',
        "Y denklemindeki 0,10 katsayısı Y'nin Z'den aldığı payı, Z denklemindeki 0,15 katsayısı Z'nin Y'den aldığı payı gösterir. Bu nedenle Z, Y'nin hizmetinin %15'ini alır.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0014': patch(
        "Arı Elektronik işletmesinde Kantin yardımcı gider yerinin birinci dağıtım toplamı 24.000 ₺, Bakım yardımcı gider yerininki 30.000 ₺'dir. Kantin giderleri çalışan sayısına göre dağıtılmaktadır; işletmede toplam 116 çalışan bulunmakta olup bunların 12'si Bakım'da, 20'si Kantin'de çalışmaktadır.\n\nKademeli yöntemde Kantin önce dağıtıldığına göre Bakım'ın dağıtacağı toplam tutar kaç ₺'dir?",
        {
            'A': '3.000 ₺',
            'B': '29.000 ₺',
            'C': '30.000 ₺',
            'D': '32.480 ₺',
            'E': '33.000 ₺',
        },
        'E',
        "Kantin kendi çalışanlarına pay vermez; dağıtımda 116 − 20 = 96 çalışan esas alınır. Bakım'a 24.000 ₺ × 12 / 96 = 3.000 ₺ pay düşer; toplam 33.000 ₺ olur.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0015': patch(
        "Termos üreten bir işletme normal maliyet yöntemini uygulamaktadır. Dönemde normal kapasitenin altında kalınarak 24.000 adet üretilmiş ve birim üretim maliyeti 62 ₺ hesaplanmıştır. Yarı mamul stoku yoktur. Bir termosa düşen değişken tutarlar şöyledir:\n\n| Gider | Birim (₺) |\n|---|---|\n| Direkt ilk madde | 20 |\n| Direkt işçilik | 15 |\n| Değişken GÜG | 9 |\n| Satış komisyonu | 3 |\n\nGÜG: genel üretim giderleri. Dönemin sabit genel üretim gideri 540.000 ₺, sabit reklam gideri 72.000 ₺'dir.\n\nBuna göre işletmenin normal kapasitesi kaç adettir?",
        {
            'A': '30.000',
            'B': '34.000',
            'C': '36.000',
            'D': '42.000',
            'E': '50.400',
        },
        'A',
        'Birim maliyetteki sabit gider payı: 62 − 20 − 15 − 9 = 18 ₺.\n\nNormal maliyette bu pay, sabit genel üretim giderinin normal kapasiteye bölünmesiyle bulunur: 540.000 ÷ 18 = **30.000 adet**.\n\nSağlama: kapasite kullanım oranı 24.000 ÷ 30.000 = %80.\n\nYaygın hata, satış komisyonunu da birim maliyetten düşmektir; komisyon ve reklam üretim maliyetinde yer almaz.',
        'Maliyet muhasebesi: birim maliyetten normal kapasiteye geriye çözüm; TMS 2 p.13',
    ),
    '0016': patch(
        "Havlu üreten bir işletmede fabrika kirası gider yerlerine kullanılan alana göre dağıtılmaktadır. Geçen dönemin dağıtım tablosunda bazı bilgiler silinmiştir:\n\n| Gider yeri | Alan (m²) | Pay (₺) |\n|---|---|---|\n| Dokuma | 800 | 96.000 |\n| Boya | ? | 60.000 |\n| Bakım | 150 | ? |\n| Kantin | 50 | ? |\n\nBu dönem fabrika kirası %15 artmıştır. Kantin kapatılmış, boşalan alanın tamamı Boya gider yerine verilmiştir. Diğer gider yerlerinin alanı değişmemiştir.\n\nBuna göre bu dönem kira giderinden Boya gider yerine düşen pay kaç ₺'dir?",
        {
            'A': '66.000',
            'B': '66.900',
            'C': '69.000',
            'D': '75.000',
            'E': '75.900',
        },
        'E',
        "Geçen dönemin oranı: 96.000 ÷ 800 = 120 ₺/m². Boya'nın alanı: 60.000 ÷ 120 = 500 m².\n\nToplam alan 1.500 m² olarak kalır; kira %15 arttığından yeni oran 120 × 1,15 = 138 ₺/m² olur.\n\nBoya'nın yeni alanı 550 m², payı 550 × 138 = **75.900 ₺**.\n\nYaygın hata, yeni oranı yalnız eski alana ya da yalnız eklenen 50 m²'ye uygulamaktır.",
        'Maliyet muhasebesi: birinci dağıtımda eksik ölçünün bulunması; MSUGT 7/A, 730',
    ),
    '0017': patch(
        "Hidrolik piston üreten bir işletmenin Torna gider yerinde 8 direkt işçi çalışmaktadır. Her işçi ayda 180 saat normal, 25 saat fazla çalışma yapmıştır. Normal saat ücreti 160 ₺, fazla çalışma zammı %50'dir.\n\nNormal sürenin işçi başına 10 saati makine arızası nedeniyle boş geçmiştir. Fazla çalışma belirli bir siparişten değil, genel iş yoğunluğundan kaynaklanmıştır. İşletme boş geçen süre ücretini ve fazla çalışma zammını genel üretim giderlerine almakta, üretimde geçen bütün saatlerin normal ücretini direkt işçilik saymaktadır.\n\nBuna göre Torna gider yerinin aylık direkt işçilik gideri kaç ₺'dir?",
        {
            'A': '217.600',
            'B': '249.600',
            'C': '262.400',
            'D': '265.600',
            'E': '278.400',
        },
        'B',
        'İşçi başına üretimde geçen süre: 180 − 10 + 25 = 195 saat.\n\nDirekt işçilik: 8 × 195 × 160 = **249.600 ₺**.\n\nGenel üretim giderlerine alınan: boş süre 8 × 10 × 160 = 12.800 ₺, zam 8 × 25 × 80 = 16.000 ₺.\n\nYaygın hata, fazla çalışma ücretinin tamamını endirekt saymaktır; fazla çalışılan saatlerin normal ücreti mamulle doğrudan ilişkilidir, endirekt olan zam kısmıdır.',
        'Maliyet muhasebesi: fazla çalışma ücreti ve zammı; MSUGT 7/A, 720, 730',
    ),
    '0018': patch(
        "Okul çantası üreten bir işletmenin Dikim gider yerindeki 12 direkt işçi, genel iş yoğunluğu nedeniyle dönemde kişi başına 15 saat fazla çalışma yapmıştır. Normal saat ücreti 200 ₺, fazla çalışma zammı %50'dir. Yalnız Dikim'de görevli ustabaşının dönem ücreti 24.000 ₺'dir.\n\nİşletme fazla çalışılan saatlerin normal ücretini mamullere doğrudan, zammı ise genel üretim giderleri üzerinden yüklemektedir. Bütün bu ücretler bordroda gider yeri bazında izlenmektedir.\n\nBuna göre fazla çalışma ücreti, zammı ve ustabaşı ücretinden oluşan toplamın mamul açısından direkt olan kısmı ile Dikim gider yeri açısından direkt olan kısmı sırasıyla aşağıdakilerden hangisidir?",
        {
            'A': '60.000 ₺ ve 78.000 ₺',
            'B': '54.000 ₺ ve 78.000 ₺',
            'C': '36.000 ₺ ve 36.000 ₺',
            'D': '36.000 ₺ ve 54.000 ₺',
            'E': '36.000 ₺ ve 78.000 ₺',
        },
        'E',
        "Fazla çalışmanın normal ücreti: 12 × 15 × 200 = 36.000 ₺. Zam: 12 × 15 × 100 = 18.000 ₺.\n\nMamul açısından direkt olan yalnız normal ücrettir; zam ve ustabaşı ücreti endirekttir.\n\nDikim'de doğrudan izlendikleri için üç kalem de gider yeri açısından direkttir: 36.000 + 18.000 + 24.000 = 78.000 ₺.\n\nSonuç **36.000 ₺ ve 78.000 ₺** olur. Mamule göre endirekt olanı gider yerine göre de endirekt sanmak yaygın hatadır.",
        'Maliyet muhasebesi: giderlerin mamul ve gider yeri açısından ayrımı; MSUGT 7/A, 720, 730',
    ),
    '0019': patch(
        "Demir korkuluk üreten bir işletmede ikinci dağıtım matematiksel (karşılıklı) yöntemle yapılmıştır. Denklemlerin çözümünde dağıtılacak tutar Bakım için 80.000 ₺, Enerji için 50.000 ₺ bulunmuştur. Bu iki yerden verilen payları gösteren tabloda Kalıp'ın payları okunamamaktadır (tutarlar ₺):\n\n| Pay alan | Bakım | Enerji |\n|---|---|---|\n| Bakım | — | 10.000 |\n| Enerji | 16.000 | — |\n| Eritme | 40.000 | 25.000 |\n| Kalıp | ? | ? |\n\nİkinci dağıtım tamamlandığında Kalıp gider yerinde 160.000 ₺ toplanmıştır.\n\nBuna göre Kalıp gider yerinin birinci dağıtım toplamı kaç ₺'dir?",
        {
            'A': '95.000',
            'B': '121.000',
            'C': '136.000',
            'D': '145.000',
            'E': '199.000',
        },
        'B',
        "Kalıp'ın Bakım'dan aldığı pay: 80.000 − 16.000 − 40.000 = 24.000 ₺.\n\nEnerji'den aldığı pay: 50.000 − 10.000 − 25.000 = 15.000 ₺.\n\nBirinci dağıtım toplamı: 160.000 − 24.000 − 15.000 = **121.000 ₺**.\n\nYaygın hata, yardımcı gider yerlerinin birbirine verdiği payları göz ardı edip kalan tutarın tamamını Kalıp'a yazmaktır.",
        'Maliyet muhasebesi: matematiksel dağıtım tablosunda eksik tutar; MSUGT 7/A, 730',
    ),
    '0020': patch(
        "Bora Kauçuk işletmesinde Kantin giderleri kademeli yöntemle ilk sırada, çalışan sayısına göre dağıtılmaktadır. Kantin'in birinci dağıtım toplamı 36.000 ₺'dir.\n\n| Gider yeri | Çalışan |\n|---|---|\n| Kantin | 10 |\n| Bakım | 9 |\n| Kesim | 45 |\n| Pres | 36 |\n\nBuna göre Kantin'den Kesim gider yerine aktarılan tutar kaç ₺'dir?",
        {
            'A': '12.000 ₺',
            'B': '14.400 ₺',
            'C': '16.200 ₺',
            'D': '18.000 ₺',
            'E': '20.000 ₺',
        },
        'D',
        "Kantin kendi çalışanlarına pay vermez; dağıtım 9 + 45 + 36 = 90 çalışana yapılır ve Bakım da pay alır. Kesim'in payı 36.000 × 45 / 90 = 18.000 ₺'dir.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0021': patch(
        "Traktör römorku üreten bir işletmede fabrika kirası 300.000 ₺, makine sigortası 120.000 ₺'dir. Kira kullanılan alana, sigorta makine değerine göre dağıtılmaktadır. Başka genel üretim gideri yoktur.\n\n| Gider yeri | Alan (m²) | Makine (milyon ₺) |\n|---|---|---|\n| Döküm | 500 | 6 |\n| Montaj | 300 | 3 |\n| Bakım | 200 | 1 |\n\nBakım yardımcı gider yeri, ikinci dağıtımda doğrudan yöntemle dağıtılmaktadır. Bakım, Döküm'e 160 saat, Montaj'a 80 saat hizmet vermiştir.\n\nBuna göre ikinci dağıtımdan sonra Montaj gider yerinde toplanan genel üretim gideri kaç ₺'dir?",
        {
            'A': '126.000',
            'B': '146.000',
            'C': '150.000',
            'D': '152.500',
            'E': '270.000',
        },
        'C',
        "Birinci dağıtım: Montaj 300.000 × %30 + 120.000 × %30 = 126.000 ₺; Bakım 300.000 × %20 + 120.000 × %10 = 72.000 ₺.\n\nİkinci dağıtım: Bakım'dan Montaj'a 72.000 × 80 ÷ 240 = 24.000 ₺.\n\nMontaj'ın toplamı: 126.000 + 24.000 = **150.000 ₺**.\n\nYaygın hata, ortak giderleri baştan iki esas üretim gider yerine bölmektir; Bakım'ın payı kendi hizmet ölçüsüyle dağıtılır.",
        'Maliyet muhasebesi: birinci ve ikinci dağıtımın birlikte yapılması; MSUGT 7/A, 730',
    ),
    '0022': patch(
        "Lale Gıda işletmesinde Y ve Z yardımcı gider yerleri birbirine hizmet vermektedir. Birinci dağıtım toplamları (₺) ve birbirlerine verdikleri hizmet payları şöyledir:\n\n| Gider yeri | I. dağıtım | Hizmet payı |\n|---|---|---|\n| Y | 64.000 | Z'ye %15 |\n| Z | 52.000 | Y'ye %20 |\n\nMatematiksel dağıtım yöntemi için Y yardımcı gider yerine ilişkin yazılacak denklem aşağıdakilerden hangisidir?",
        {
            'A': 'Y = 52.000 + 0,20Z',
            'B': 'Y = 64.000 + 0,20Z',
            'C': 'Y = 64.000 + 0,15Z',
            'D': 'Z = 64.000 + 0,15Y',
            'E': 'Z = 52.000 + 0,20Y',
        },
        'B',
        "Her yardımcı gider yerinin toplamı, kendi birinci dağıtım tutarı ile diğerinden aldığı payın toplamıdır. Y, Z'nin hizmetinin %20'sini aldığından Y = 64.000 + 0,20Z yazılır.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0023': patch(
        "Cam şişe üreten bir işletme ikinci dağıtımda matematiksel (karşılıklı) yöntemi kullanmaktadır. Birinci dağıtım toplamı Bakım'da 50.000 ₺, Buhar'da 28.000 ₺, Şekil esas üretim gider yerinde 158.000 ₺'dir. Hizmetlerin gider yerlerine dağılımı yüzde olarak şöyledir:\n\n| Hizmet alan | Bakım (%) | Buhar (%) |\n|---|---|---|\n| Bakım | — | 25 |\n| Buhar | 20 | — |\n| Şekil | 50 | 30 |\n| Tavlama | 30 | 45 |\n\nŞekil gider yerinde toplanan genel üretim giderleri direkt işçilik saatine göre yüklenmektedir ve dönemde 5.000 saat çalışılmıştır.\n\nBuna göre Şekil'de 1.000 direkt işçilik saati kullanan bir mamule bu gider yerinden kaç ₺ genel üretim gideri yüklenir?",
        {
            'A': '31.600',
            'B': '38.280',
            'C': '38.800',
            'D': '40.000',
            'E': '40.090',
        },
        'D',
        "Denklemler: K = 50.000 + 0,25H ve H = 28.000 + 0,20K (K: Bakım, H: Buhar).\n\nK = 57.000 + 0,05K olduğundan K = 60.000 ₺, H = 40.000 ₺.\n\nŞekil'in payı: 60.000 × %50 + 40.000 × %30 = 42.000 ₺.\n\nToplam 158.000 + 42.000 = 200.000 ₺; oran 200.000 ÷ 5.000 = 40 ₺. Mamule 1.000 × 40 = **40.000 ₺** yüklenir.\n\nYaygın hata, oranları karşılıklı paylar eklenmemiş 50.000 ₺ ve 28.000 ₺'ye uygulamaktır.",
        'Maliyet muhasebesi: matematiksel yöntem ve yükleme oranı; MSUGT 7/A, 730-731',
    ),
    '0024': patch(
        'Bir işletmede aşağıdaki ortak giderlerin gider yerlerine dağıtımı için dağıtım anahtarları belirlenmiştir.\n\nAşağıdaki gider–dağıtım anahtarı eşleştirmelerinden hangisi en az uygundur?',
        {
            'A': 'Bina kirası – Kapladığı alan',
            'B': 'Elektrik gideri – Tüketilen kWh',
            'C': 'Yemekhane gideri – Çalışan sayısı',
            'D': 'Makine sigortası – Makine değeri',
            'E': 'Bina kirası – Çalışan sayısı',
        },
        'E',
        'Bina kirası binanın kullanımına bağlıdır; uygun anahtar kapladığı alandır. Çalışan sayısı yemekhane, sosyal sigorta gibi personele bağlı giderler için uygundur.',
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0025': patch(
        "Sipariş maliyet sistemini uygulayan Nehir Mobilya işletmesinde dönemde iki sipariş üretilmiştir:\n\n|  | S-07 | S-08 |\n|---|---|---|\n| DİMM (₺) | 9.000 | 14.000 |\n| DİG (₺) | 10.000 | 25.000 |\n| Makine saati | 300 | 500 |\n\nDönem içinde genel üretim giderleri her siparişe direkt işçilik giderinin %80'i oranında tahmini olarak yüklenmiştir. Dönem sonunda fiili genel üretim gideri 28.800 ₺ olarak gerçekleşmiş ve bu tutar siparişlere makine saatine göre dağıtılmıştır.\n\nBuna göre S-08 için genel üretim gideri yükleme farkı aşağıdakilerden hangisidir?",
        {
            'A': '800 ₺ fazla yükleme',
            'B': '2.000 ₺ fazla yükleme',
            'C': '2.000 ₺ eksik yükleme',
            'D': '2.800 ₺ fazla yükleme',
            'E': '3.000 ₺ fazla yükleme',
        },
        'B',
        "S-08'e tahmini olarak 20.000 ₺ yüklenmiştir. Fiili payı 28.800 ₺ × 500 / 800 = 18.000 ₺'dir. Fark 2.000 ₺; yüklenen tutar fiiliden fazla olduğundan fazla yükleme vardır.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0026': patch(
        "Kaya Mobilya işletmesinde Kesim gider yerinde genel üretim gideri makine saati başına 20 ₺, Montaj gider yerinde ise direkt işçilik giderinin %60'ı oranında yüklenmektedir. D mamulünden 500 adet üretilmiş; mamul Kesim'de 1.500 makine saati çalışmış, Montaj'da 40.000 ₺ direkt işçilik gideri almıştır. Mamulün toplam direkt ilk madde ve malzeme gideri 70.000 ₺, toplam direkt işçilik gideri 65.000 ₺'dir.\n\nD mamulünün birim üretim maliyeti kaç ₺'dir?",
        {
            'A': '270 ₺',
            'B': '330 ₺',
            'C': '341 ₺',
            'D': '378 ₺',
            'E': '398 ₺',
        },
        'D',
        "Kesim'den 20 ₺ × 1.500 = 30.000 ₺, Montaj'dan 40.000 ₺ × %60 = 24.000 ₺ GÜG yüklenir; toplam 54.000 ₺. Birim maliyet (70.000 ₺ + 65.000 ₺ + 54.000 ₺) / 500 = 378 ₺.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0027': patch(
        "Pınar Seramik işletmesinde Bakım yardımcı gider yerinin birinci dağıtım toplamı 72.000 ₺'dir. Dönemde Bakım; Şekillendirme gider yerine 120, Fırın gider yerine 60, Kantin yardımcı gider yerine 40 ve Depo yardımcı gider yerine 20 saat hizmet vermiştir.\n\nİşletme doğrudan dağıtım yöntemini kullandığına göre Bakım'dan Şekillendirme gider yerine aktarılan tutar kaç ₺'dir?",
        {
            'A': '39.270 ₺',
            'B': '48.000 ₺',
            'C': '53.000 ₺',
            'D': '55.200 ₺',
            'E': '58.000 ₺',
        },
        'B',
        'Doğrudan yöntemde diğer yardımcı gider yerlerine verilen saatler dikkate alınmaz; yalnız esas üretim gider yerlerinin saatleri (120 + 60) kullanılır: 72.000 ₺ × 120 / 180 = 48.000 ₺.',
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0028': patch(
        "Rulman üreten bir işletme Bakım gider yerini doğrudan yöntemle dağıtmaktadır. Bakım'ın verdiği hizmetler ile esas üretim gider yerlerinin birinci dağıtım toplamları şöyledir:\n\n| Hizmet alan | Bakım (saat) | I. dağıtım (₺) |\n|---|---|---|\n| Kantin | 40 | — |\n| Pres | 96 | 150.000 |\n| Taşlama | 64 | 130.000 |\n\nMuhasebe görevlisi, dağıtım oranını Kantin'in saatlerini de katarak 200 saat üzerinden hesaplamış ve yalnız Pres ile Taşlama'ya pay vermiştir. Bu yüzden Bakım giderinin 12.000 ₺'si dağıtılmadan kalmıştır. Kantin'in payları tabloya dahildir.\n\nBuna göre hata düzeltildiğinde Pres gider yerinde toplanan genel üretim gideri kaç ₺ olur?",
        {
            'A': '174.000',
            'B': '178.800',
            'C': '184.800',
            'D': '186.000',
            'E': '190.800',
        },
        'D',
        "Dağıtılmayan 12.000 ₺, 200 saatin 40 saatine aittir: saat başına 300 ₺. Bakım'ın toplam gideri 200 × 300 = 60.000 ₺'dir.\n\nDoğrudan yöntemde ölçü 96 + 64 = 160 saattir; oran 60.000 ÷ 160 = 375 ₺.\n\nPres'in payı: 96 × 375 = 36.000 ₺. Toplam: 150.000 + 36.000 = **186.000 ₺**.\n\nYaygın hata, kalan 12.000 ₺'yi iki yere eşit bölmektir; pay hizmet saatiyle orantılıdır.",
        'Maliyet muhasebesi: doğrudan yöntemde ölçü hatasının düzeltilmesi; MSUGT 7/A, 730',
    ),
    '0029': patch(
        "Mavi Tekstil'de yardımcı gider yerlerinin ikinci dağıtımı için şu denklemler kurulmuştur:\n\nY = 21.000 + 0,25Z\nZ = 72.000 + 0,10Y\n\nY'nin hizmetlerinin %60'ı A, %30'u B esas üretim gider yerine; Z'nin hizmetlerinin %40'ı A, %35'i B gider yerine verilmektedir.\n\nBuna göre ikinci dağıtımda B gider yerine aktarılan toplam tutar kaç ₺'dir?",
        {
            'A': '26.600 ₺',
            'B': '31.500 ₺',
            'C': '38.600 ₺',
            'D': '40.600 ₺',
            'E': '54.400 ₺',
        },
        'C',
        "İkinci denklem birinciye yerleştirilir: Y = 21.000 + 0,25 × (72.000 + 0,10Y) → 0,975Y = 39.000 → Y = 40.000 ₺, Z = 76.000 ₺. B'ye aktarılan: 0,30 × 40.000 + 0,35 × 76.000 = 12.000 + 26.600 = 38.600 ₺.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0030': patch(
        "Masa lambası üreten bir işletme dönemde 15.000 adet üretim yapmış ve normal kapasitesinin %75'ini kullanmıştır. Dönem başı ve sonu yarı mamul stoku yoktur. Dönemin giderleri şöyledir:\n\n| Gider | Tutar (₺) |\n|---|---|\n| Direkt ilk madde | 420.000 |\n| Direkt işçilik | 195.000 |\n| Genel üretim | 360.000 |\n| Genel yönetim | 85.000 |\n\nGenel üretim giderlerinin %60'ı sabit, kalanı değişkendir. İşletme birim üretim maliyetini hem tam hem normal maliyet yöntemine göre hesaplamaktadır.\n\nBuna göre tam maliyet yöntemindeki birim maliyet, normal maliyet yöntemindekinden kaç ₺ fazladır?",
        {
            'A': '2,70',
            'B': '3,60',
            'C': '6,00',
            'D': '10,80',
            'E': '14,40',
        },
        'B',
        "Sabit genel üretim gideri: 360.000 × %60 = 216.000 ₺.\n\nNormal maliyette sabit giderin %25'i maliyete girmez: 216.000 × %25 = 54.000 ₺.\n\nBirim fark: 54.000 ÷ 15.000 = **3,60 ₺**. (Tam maliyet 65,00 ₺, normal maliyet 61,40 ₺.)\n\nYaygın hata, genel üretim giderinin tamamına %25 uygulamaktır; değişken kısım iki yöntemde de aynen maliyete girer.",
        'Maliyet muhasebesi: tam ve normal maliyet farkı; TMS 2 p.13; MSUGT 7/A, 730',
    ),
    '0031': patch(
        "Ova Konserve işletmesi ikinci dağıtımda kademeli yöntemi kullanmaktadır. Önce Kantin çalışan sayısına göre (Bakım dahil), ardından Bakım bakım saatine göre dağıtılmaktadır. Birinci dağıtım toplamları (₺) ve ölçüler şöyledir:\n\n| Gider yeri | I. dağıtım | Çalışan | Bakım saati |\n|---|---|---|---|\n| Kantin | 44.000 | — | — |\n| Bakım | 36.000 | 10 | — |\n| Haşlama | 130.000 | 50 | 150 |\n| Dolum | 90.000 | 40 | 250 |\n\nBuna göre ikinci dağıtımdan sonra Dolum gider yerinde toplanan genel üretim gideri kaç ₺'dir?",
        {
            'A': '130.100 ₺',
            'B': '132.850 ₺',
            'C': '137.250 ₺',
            'D': '137.850 ₺',
            'E': '147.000 ₺',
        },
        'B',
        "Kantin'den Bakım'a 44.000 ₺ × 10 / 100 = 4.400 ₺ pay düşer; Bakım'ın dağıtılacak toplamı 40.400 ₺ olur. Dolum gider yerinin toplamı: birinci dağıtım + Kantin payı + Bakım payı = 132.850 ₺.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0032': patch(
        'Güneş Ambalaj işletmesi genel üretim giderlerini dönem içinde tahmini yükleme oranıyla mamullere yüklemektedir. Yıl başında tahmini genel üretim gideri 540.000 ₺, tahmini faaliyet hacmi 18.000 makine saati olarak belirlenmiştir. Dönemde fiilen 17.000 makine saati çalışılmış ve 498.000 ₺ genel üretim gideri gerçekleşmiştir.\n\nBuna göre dönem sonunda ortaya çıkan yükleme farkı aşağıdakilerden hangisidir?',
        {
            'A': '12.000 ₺ eksik yükleme',
            'B': '30.000 ₺ eksik yükleme',
            'C': '42.000 ₺ fazla yükleme',
            'D': '12.000 ₺ fazla yükleme',
            'E': '24.000 ₺ fazla yükleme',
        },
        'D',
        "Tahmini yükleme oranı 540.000 ₺ / 18.000 = 30 ₺. Yüklenen GÜG 30 ₺ × 17.000 = 510.000 ₺. Fiili GÜG 498.000 ₺ olduğundan fark 12.000 ₺'dir; yüklenen tutar fiiliden fazla olduğu için fazla yükleme söz konusudur.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0033': patch(
        "İş önlüğü diken bir işletme ikinci dağıtımda kademeli yöntemi kullanmakta; önce Yemekhane'yi çalışan sayısına, sonra Bakım'ı bakım saatine göre dağıtmaktadır. Birinci dağıtım toplamı Kesim'de 120.000 ₺, Dikiş'te 90.000 ₺'dir. Dağıtılan paylar (₺) şöyledir:\n\n| Pay alan | Yemekhane | Bakım |\n|---|---|---|\n| Bakım | 6.000 | — |\n| Kesim | 24.000 | 33.000 |\n| Dikiş | 30.000 | 22.000 |\n\nYemekhane çalışanları ölçüye katılmamış, iki yardımcı gider yerinin tutarları tamamen dağıtılmıştır.\n\nBuna göre aşağıdakilerden hangisi yanlıştır?",
        {
            'A': 'İkinci dağıtımdan sonra Dikiş gider yerinde 136.000 ₺ toplanır.',
            'B': 'İkinci dağıtımdan sonra Kesim gider yerinde 177.000 ₺ toplanır.',
            'C': 'Bakım gider yerinin birinci dağıtım toplamı 49.000 ₺ tutarındadır.',
            'D': "Bakım hizmetinin %60'ı Kesim gider yerine verilmiştir.",
            'E': "Ölçüye katılan çalışanların %50'si Dikiş gider yerindedir.",
        },
        'A',
        "Dikiş'te toplanan tutar: 90.000 + 30.000 + 22.000 = **142.000 ₺**; 136.000 ₺ ifadesi yanlıştır.\n\nKesim: 120.000 + 24.000 + 33.000 = 177.000 ₺.\n\nBakım 55.000 ₺ dağıtmıştır; 6.000 ₺'si Yemekhane'den geldiğinden kendi gideri 49.000 ₺'dir.\n\nOranlar: 30.000 ÷ 60.000 = %50 ve 33.000 ÷ 55.000 = %60.\n\nBakım'ın kendi giderini 55.000 ₺ sanmak yaygın hatadır.",
        'Maliyet muhasebesi: kademeli dağıtım tablosunun yorumu; MSUGT 7/A, 730',
    ),
    '0034': patch(
        "Toros Çimento işletmesi yardımcı gider yerlerini doğrudan dağıtım yöntemiyle dağıtmaktadır. Bakım saatleri ve enerji tüketimi (kWh) aşağıda verilmiştir (tutarlar ₺).\n\n| Gider yeri | I. dağıtım | Bakım ölçüsü | Enerji ölçüsü |\n|---|---|---|---|\n| Kırma | 90.000 | 300 | 6.000 |\n| Pişirme | 150.000 | 200 | 4.000 |\n| Bakım | 40.000 | — | — |\n| Enerji | 60.000 | — | — |\n\nBuna göre ikinci dağıtımdan sonra Kırma gider yerinde toplanan genel üretim gideri kaç ₺'dir?",
        {
            'A': '150.000 ₺',
            'B': '152.000 ₺',
            'C': '165.000 ₺',
            'D': '180.000 ₺',
            'E': '190.000 ₺',
        },
        'A',
        "Doğrudan yöntemde yardımcı gider yerleri birbirine pay vermez; giderleri yalnız esas üretim gider yerlerine ölçülere göre dağıtılır. Kırma gider yerinde toplanan tutar 150.000 ₺'dir.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0035': patch(
        "Döküm vana üreten bir işletme ikinci dağıtımda doğrudan yöntemi kullanmaktadır. Birinci dağıtım toplamı Yemekhane'de 72.000 ₺, Bakım'da 60.000 ₺'dir. Yemekhane çalışan sayısına, Bakım bakım saatine göre dağıtılmaktadır.\n\n| Gider yeri | Çalışan | Bakım (saat) |\n|---|---|---|\n| Bakım | 10 | — |\n| Döküm | 48 | 100 |\n| Talaş | 32 | 150 |\n\nİşletme, önce Yemekhane'nin (Bakım dahil) sonra Bakım'ın dağıtıldığı kademeli yönteme geçmeyi düşünmektedir.\n\nBuna göre kademeli yöntem kullanılsaydı Döküm gider yerinin yardımcı gider yerlerinden aldığı toplam pay nasıl değişirdi?",
        {
            'A': '3.200 ₺ artardı',
            'B': '1.600 ₺ artardı',
            'C': '1.600 ₺ azalırdı',
            'D': '8.000 ₺ artardı',
            'E': '4.800 ₺ azalırdı',
        },
        'C',
        "Doğrudan yöntem: 72.000 × 48 ÷ 80 = 43.200 ₺ ve 60.000 × 100 ÷ 250 = 24.000 ₺; toplam 67.200 ₺.\n\nKademeli yöntem: Yemekhane'den 72.000 × 48 ÷ 90 = 38.400 ₺. Bakım 60.000 + 8.000 = 68.000 ₺ dağıtır; Döküm payı 27.200 ₺. Toplam 65.600 ₺.\n\nDöküm'ün payı **1.600 ₺ azalır**.\n\nYalnız ilk dağıtılan yerin farkına bakmak yanıltır; Bakım'dan gelen pay artmıştır.",
        'Maliyet muhasebesi: doğrudan ve kademeli yöntemin farkı; MSUGT 7/A, 730',
    ),
    '0036': patch(
        "Selin Ambalaj işletmesi ikinci dağıtımda kademeli yöntemi kullanmaktadır. Önce Kantin çalışan sayısına göre (Bakım dahil), ardından Bakım bakım saatine göre dağıtılmaktadır. Birinci dağıtım toplamları (₺) ve ölçüler şöyledir:\n\n| Gider yeri | I. dağıtım | Çalışan | Bakım saati |\n|---|---|---|---|\n| Kantin | 18.000 | — | — |\n| Bakım | 27.000 | 10 | — |\n| Baskı | 95.000 | 35 | 120 |\n| Kesim | 70.000 | 15 | 80 |\n\nBuna göre Bakım yardımcı gider yerinin ikinci aşamada dağıtacağı toplam tutar kaç ₺'dir?",
        {
            'A': '3.000 ₺',
            'B': '24.000 ₺',
            'C': '27.000 ₺',
            'D': '30.000 ₺',
            'E': '30.600 ₺',
        },
        'D',
        "Kademeli yöntemde önce dağıtılan Kantin, Bakım'a da pay verir: 18.000 ₺ × 10 / 60 = 3.000 ₺. Bakım'ın dağıtacağı toplam 27.000 ₺ + 3.000 ₺ = 30.000 ₺.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0037': patch(
        "Toprak Seramik işletmesi genel üretim giderlerini direkt işçilik gideri esasına göre yüklemektedir. Dönemde gider yerinde toplanan genel üretim gideri 225.000 ₺, bu gider yerindeki toplam direkt işçilik gideri 450.000 ₺'dir. S mamulünden üretilen 1.250 adet için 95.000 ₺ direkt ilk madde ve malzeme ile 60.000 ₺ direkt işçilik gideri yapılmıştır.\n\nS mamulünün birim üretim maliyeti kaç ₺'dir?",
        {
            'A': '148 ₺',
            'B': '153 ₺',
            'C': '162 ₺',
            'D': '176 ₺',
            'E': '304 ₺',
        },
        'A',
        "Yükleme oranı 225.000 ₺ / 450.000 ₺ = %50. S'ye yüklenen GÜG 60.000 ₺ × %50 = 30.000 ₺. Birim maliyet (95.000 ₺ + 60.000 ₺ + 30.000 ₺) / 1.250 = 148 ₺.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0038': patch(
        "Asya Döküm işletmesinin Montaj esas üretim gider yerinde ikinci dağıtım sonrası 360.000 ₺ genel üretim gideri toplanmış ve dönemde 12.000 makine saati çalışılmıştır. Bu gider yerinde üretilen K mamulünden 1.000 adet için 3.000 makine saati kullanılmış, 210.000 ₺ direkt ilk madde ve malzeme ile 120.000 ₺ direkt işçilik gideri yapılmıştır.\n\nBuna göre K mamulünün birim üretim maliyeti kaç ₺'dir?",
        {
            'A': '90 ₺',
            'B': '330 ₺',
            'C': '336 ₺',
            'D': '378 ₺',
            'E': '420 ₺',
        },
        'E',
        "Yükleme oranı 360.000 ₺ / 12.000 = 30 ₺/makine; K'ye yüklenen GÜG 30 ₺ × 3.000 = 90.000 ₺. Birim maliyet (210.000 ₺ + 120.000 ₺ + 90.000 ₺) / 1.000 = 420 ₺.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0039': patch(
        "Gökçe Cam normal maliyet sistemini uygulamakta ve dönemde normal kapasitesinin %60'ını kullanmaktadır. 10.000 adet üretim yapılan dönemde 180.000 ₺ direkt ilk madde ve malzeme, 70.000 ₺ direkt işçilik, 250.000 ₺ genel üretim gideri, 40.000 ₺ pazarlama-satış ve 55.000 ₺ genel yönetim gideri oluşmuştur. Genel üretim giderlerinin %40'ı değişken, kalanı sabit niteliktedir.\n\nBuna göre birim üretim maliyeti kaç ₺'dir?",
        {
            'A': '35 ₺',
            'B': '40 ₺',
            'C': '44 ₺',
            'D': '46 ₺',
            'E': '50 ₺',
        },
        'C',
        "Pazarlama ve yönetim giderleri üretim maliyetine girmez. Değişken GÜG 100.000 ₺, sabit GÜG 150.000 ₺'dir; sabit giderin normal kapasitenin yalnız kullanılan bölümüne düşen %60'ı (90.000 ₺) maliyete yüklenir. Birim maliyet (180.000 + 70.000 + 100.000 + 90.000) / 10.000 = 44 ₺.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0040': patch(
        "Kamp çadırı üreten bir işletme dönemde 8.000 adet üretim yapmıştır. Birim üretim maliyeti tam maliyet yöntemine göre 96 ₺, normal maliyet yöntemine göre 90 ₺ bulunmuştur. Dönem başı ve sonunda yarı mamul yoktur.\n\nDönemin genel üretim giderleri toplamı 240.000 ₺, genel yönetim giderleri 70.000 ₺'dir. Genel üretim giderlerinin üçte biri değişken, üçte ikisi sabittir. Normal maliyet yönteminde sabit genel üretim giderleri mamullere kapasite kullanım oranında yüklenmiştir.\n\nBuna göre işletmenin dönemdeki kapasite kullanım oranı yüzde kaçtır?",
        {
            'A': '%20',
            'B': '%30',
            'C': '%40',
            'D': '%70',
            'E': '%80',
        },
        'D',
        "Çalışılmayan kısım gideri: (96 − 90) × 8.000 = 48.000 ₺.\n\nSabit genel üretim gideri: 240.000 × 2 ÷ 3 = 160.000 ₺.\n\nKullanılmayan kapasite oranı: 48.000 ÷ 160.000 = %30. Kapasite kullanım oranı **%70** olur.\n\nYaygın hata, 48.000 ₺'yi genel üretim giderinin tamamına oranlamaktır; iki yöntemin farkı yalnız sabit kısımdan doğar.",
        'Maliyet muhasebesi: birim maliyet farkından kapasite oranı; TMS 2 p.13',
    ),
    '0041': patch(
        "Sedef Cam işletmesinde Y ve Z yardımcı gider yerlerinin birinci dağıtım toplamları sırasıyla 22.000 ₺ ve 74.000 ₺'dir. Yardımcı gider yerlerinin birbirine ve A, B esas üretim gider yerlerine verdikleri hizmet oranları şöyledir:\n\n| Hizmet veren | Y'ye (%) | Z'ye (%) | A'ya / B'ye (%) |\n|---|---|---|---|\n| Y | — | 20 | 50 / 30 |\n| Z | 10 | — | 60 / 30 |\n\nİşletme matematiksel dağıtım yöntemini kullandığına göre ikinci dağıtımda A esas üretim gider yerine yardımcı gider yerlerinden aktarılan toplam tutar kaç ₺'dir?",
        {
            'A': '63.000 ₺',
            'B': '65.000 ₺',
            'C': '70.000 ₺',
            'D': '76.000 ₺',
            'E': '82.000 ₺',
        },
        'A',
        "Y = 22.000 + 0,10Z ve Z = 74.000 + 0,20Y denklemleri çözülünce Y = 30.000 ₺, Z = 80.000 ₺ bulunur. A'ya aktarılan: %50 × 30.000 ₺ + %60 × 80.000 ₺ = 63.000 ₺.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0042': patch(
        "Normal maliyet sistemini uygulayan ve sabit genel üretim giderlerini normal kapasitesine göre yükleyen Demir Profil işletmesinin 20.000 adet üretim yaptığı döneme ilişkin giderleri şöyledir:\n\n| Gider | Tutar (₺) |\n|---|---|\n| Direkt ilk madde | 300.000 |\n| Pazarlama-satış | 60.000 |\n| Genel üretim | 400.000 |\n| Genel yönetim | 90.000 |\n| Direkt işçilik | 120.000 |\n\nGenel üretim giderlerinin 1/4'ü değişken niteliktedir. Dönemin birim üretim maliyeti 38 ₺ olarak hesaplandığına göre işletme normal kapasitesinin yüzde kaçını kullanmıştır?",
        {
            'A': '%56',
            'B': '%64',
            'C': '%70',
            'D': '%72',
            'E': '%80',
        },
        'E',
        "Pazarlama ve yönetim giderleri üretim maliyetine girmez. Değişken GÜG 100.000 ₺, sabit GÜG 300.000 ₺'dir. Toplam üretim maliyeti 20.000 × 38 ₺ = 760.000 ₺; 300.000 ₺ + 120.000 ₺ + 100.000 ₺ + 300.000 ₺ × r = 760.000 ₺ eşitliğinden r = %80 bulunur.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0043': patch(
        "Bebek arabası üreten bir işletme sabit genel üretim giderlerini normal kapasiteye göre yüklemektedir. Normal kapasite, olağan koşullardaki son üç yılın ortalama üretimidir:\n\n| Yıl | Üretim (adet) |\n|---|---|\n| 1. yıl | 38.000 |\n| 2. yıl | 41.000 |\n| 3. yıl | 41.000 |\n\nFabrikanın teorik kapasitesi 50.000 adettir. Bu yıl 32.000 adet üretilmiş, 28.000 adet satılmıştır. Yılın sabit genel üretim gideri 800.000 ₺, birim başına değişken üretim giderleri toplamı 45 ₺'dir. Dönem başı stok ve yarı mamul yoktur.\n\nBuna göre dönem sonu mamul stokunun maliyeti kaç ₺'dir?",
        {
            'A': '180.000',
            'B': '244.000',
            'C': '260.000',
            'D': '280.000',
            'E': '780.000',
        },
        'C',
        'Normal kapasite: (38.000 + 41.000 + 41.000) ÷ 3 = 40.000 adet.\n\nBirim sabit pay: 800.000 ÷ 40.000 = 20 ₺; birim maliyet 45 + 20 = 65 ₺.\n\nDönem sonu stoku: 32.000 − 28.000 = 4.000 adet; maliyeti 4.000 × 65 = **260.000 ₺**.\n\nYaygın hata, sabit gideri fiili üretime bölüp boş kapasitenin maliyetini stoka taşımaktır. Teorik kapasite de ölçü değildir.',
        'Maliyet muhasebesi: normal kapasitenin belirlenmesi ve stok maliyeti; TMS 2 p.13',
    ),
    '0044': patch(
        "Sahil Boya işletmesinde Depo giderleri depolanan alan (m²) esasına, Analiz biriminin giderleri yapılan analiz sayısına göre esas üretim gider yerlerine doğrudan yöntemle dağıtılmaktadır (tutarlar ₺).\n\n| Gider yeri | I. dağıtım | Depo ölçüsü | Analiz ölçüsü |\n|---|---|---|---|\n| Kazan | 175.000 | 400 | 50 |\n| Dolum | 95.000 | 600 | 30 |\n| Depo | 35.000 | — | — |\n| Analiz | 24.000 | — | — |\n\nBuna göre Dolum gider yerinde ikinci dağıtımdan sonra toplanan genel üretim gideri kaç ₺'dir?",
        {
            'A': '95.000 ₺',
            'B': '107.500 ₺',
            'C': '112.000 ₺',
            'D': '124.500 ₺',
            'E': '125.000 ₺',
        },
        'E',
        "Doğrudan yöntemde yardımcı gider yerleri birbirine pay vermez; giderleri yalnız esas üretim gider yerlerine ölçülere göre dağıtılır. Dolum gider yerinde toplanan tutar 125.000 ₺'dir.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0045': patch(
        "Ilgaz Tekstil işletmesi genel üretim giderlerini direkt işçilik gideri esasına göre yüklemektedir. Dönemde gider yerinde toplanan genel üretim gideri 180.000 ₺, bu gider yerindeki toplam direkt işçilik gideri 300.000 ₺'dir. M mamulünden üretilen 2.000 adet için 160.000 ₺ direkt ilk madde ve malzeme ile 90.000 ₺ direkt işçilik gideri yapılmıştır.\n\nM mamulünün birim üretim maliyeti kaç ₺'dir?",
        {
            'A': '27 ₺',
            'B': '125 ₺',
            'C': '147 ₺',
            'D': '152 ₺',
            'E': '158 ₺',
        },
        'D',
        "Yükleme oranı 180.000 ₺ / 300.000 ₺ = %60. M'ye yüklenen GÜG 90.000 ₺ × %60 = 54.000 ₺. Birim maliyet (160.000 ₺ + 90.000 ₺ + 54.000 ₺) / 2.000 = 152 ₺.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0046': patch(
        "Marmara Kâğıt işletmesinin birinci dağıtım toplamları ve yardımcı gider yerlerinin dağıtım ölçüleri (çalışan sayısı ve bakım saati) şöyledir (tutarlar ₺):\n\n| Gider yeri | I. dağıtım | Kantin ölçüsü | Bakım ölçüsü |\n|---|---|---|---|\n| Hamur | 210.000 | 30 | 120 |\n| Kurutma | 130.000 | 20 | 80 |\n| Kantin | 25.000 | — | — |\n| Bakım | 50.000 | — | — |\n\nYardımcı gider yerleri doğrudan yöntemle dağıtıldığına göre Kurutma gider yerinin ikinci dağıtım sonrası toplamı kaç ₺'dir?",
        {
            'A': '128.000 ₺',
            'B': '130.000 ₺',
            'C': '144.000 ₺',
            'D': '147.500 ₺',
            'E': '160.000 ₺',
        },
        'E',
        "Doğrudan yöntemde yardımcı gider yerleri birbirine pay vermez; giderleri yalnız esas üretim gider yerlerine ölçülere göre dağıtılır. Kurutma gider yerinde toplanan tutar 160.000 ₺'dir.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0047': patch(
        "Salça üreten bir işletmede Su (S) ve Buhar (B) yardımcı gider yerlerinin birinci dağıtım toplamları sırasıyla 54.000 ₺ ve 96.000 ₺'dir. Bu yerlerin verdiği hizmetler şöyledir:\n\n| Hizmet alan | Su (m³) | Buhar (ton) |\n|---|---|---|\n| Su | — | 60 |\n| Buhar | 400 | — |\n| Haşlama | 2.000 | 150 |\n| Dolum | 1.600 | 90 |\n\nİkinci dağıtımda matematiksel (karşılıklı) yöntem uygulanmaktadır. S ve B, karşılıklı paylar dahil dağıtılacak tutarları göstermektedir.\n\nBuna göre kurulması gereken denklemler aşağıdakilerden hangisidir?",
        {
            'A': 'S = 54.000 + 0,20B ve B = 96.000 + 0,10S',
            'B': 'S = 54.000 + 0,10B ve B = 96.000 + 0,20S',
            'C': 'S = 54.000 + 0,80B ve B = 96.000 + 0,90S',
            'D': 'S = 96.000 + 0,20B ve B = 54.000 + 0,10S',
            'E': 'S = 54.000 + 0,25B ve B = 96.000 + 0,40S',
        },
        'A',
        "Su, Buhar'ın 300 ton hizmetinin 60 tonunu alır: 60 ÷ 300 = 0,20.\n\nBuhar, Su'nun 4.000 m³ hizmetinin 400 m³'ünü alır: 400 ÷ 4.000 = 0,10.\n\nHer yer kendi birinci dağıtım toplamına aldığı payı ekler: **S = 54.000 + 0,20B ve B = 96.000 + 0,10S**.\n\nYaygın hata, katsayıya alınan hizmet yerine verilen hizmetin oranını yazmaktır.",
        'Maliyet muhasebesi: matematiksel yöntemde denklem kurma; MSUGT 7/A, 730',
    ),
    '0048': patch(
        "Delta Kimya işletmesinde Y ve Z yardımcı gider yerlerinin birinci dağıtım toplamları sırasıyla 21.000 ₺ ve 47.000 ₺'dir. Yardımcı gider yerlerinin birbirine ve A, B esas üretim gider yerlerine verdikleri hizmet oranları şöyledir:\n\n| Hizmet veren | Y'ye (%) | Z'ye (%) | A'ya / B'ye (%) |\n|---|---|---|---|\n| Y | — | 25 | 45 / 30 |\n| Z | 20 | — | 50 / 30 |\n\nİşletme matematiksel dağıtım yöntemini kullandığına göre Y yardımcı gider yerinin dağıtılacak toplam tutarı kaç ₺'dir?",
        {
            'A': '21.000 ₺',
            'B': '30.400 ₺',
            'C': '32.000 ₺',
            'D': '55.000 ₺',
            'E': '68.000 ₺',
        },
        'C',
        'Denklemler Y = 21.000 + 0,20Z ve Z = 47.000 + 0,25Y biçimindedir. İkinci denklem birinciye yerleştirilince Y = 32.000 ₺, Z = 55.000 ₺ bulunur.',
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0049': patch(
        'Batı Konfeksiyon işletmesi genel üretim giderlerini dönem içinde tahmini yükleme oranıyla mamullere yüklemektedir. Yıl başında tahmini genel üretim gideri 300.000 ₺, tahmini faaliyet hacmi 15.000 direkt işçilik saati olarak belirlenmiştir. Dönemde fiilen 16.500 direkt işçilik saati çalışılmış ve 318.000 ₺ genel üretim gideri gerçekleşmiştir.\n\nBuna göre dönem sonunda ortaya çıkan yükleme farkı aşağıdakilerden hangisidir?',
        {
            'A': '12.000 ₺ fazla yükleme',
            'B': '24.000 ₺ fazla yükleme',
            'C': '12.000 ₺ eksik yükleme',
            'D': '30.000 ₺ eksik yükleme',
            'E': '18.000 ₺ fazla yükleme',
        },
        'A',
        "Tahmini yükleme oranı 300.000 ₺ / 15.000 = 20 ₺. Yüklenen GÜG 20 ₺ × 16.500 = 330.000 ₺. Fiili GÜG 318.000 ₺ olduğundan fark 12.000 ₺'dir; yüklenen tutar fiiliden fazla olduğu için fazla yükleme söz konusudur.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0050': patch(
        "Gündoğdu Mobilya işletmesinde Y ve Z yardımcı gider yerleri birbirine hizmet vermektedir. Birinci dağıtım toplamları (₺) ve birbirlerine verdikleri hizmet payları şöyledir:\n\n| Gider yeri | I. dağıtım | Hizmet payı |\n|---|---|---|\n| Y | 120.000 | Z'ye %5 |\n| Z | 100.000 | Y'ye %10 |\n\nMatematiksel dağıtım yöntemi için Y yardımcı gider yerine ilişkin yazılacak denklem aşağıdakilerden hangisidir?",
        {
            'A': 'Z = 120.000 + 0,05Y',
            'B': 'Z = 100.000 + 0,10Y',
            'C': 'Y = 120.000 + 0,05Z',
            'D': 'Y = 120.000 + 0,10Z',
            'E': 'Y = 100.000 + 0,10Z',
        },
        'D',
        "Her yardımcı gider yerinin toplamı, kendi birinci dağıtım tutarı ile diğerinden aldığı payın toplamıdır. Y, Z'nin hizmetinin %10'unu aldığından Y = 120.000 + 0,10Z yazılır.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0051': patch(
        "Ekin Makine işletmesi kademeli yöntemle önce Kantin'i çalışan sayısına, sonra Bakım'ı bakım saatine göre dağıtmaktadır. Birinci dağıtım toplamları (₺) ve ölçüler şöyledir:\n\n| Gider yeri | I. dağıtım | Çalışan | Bakım saati |\n|---|---|---|---|\n| Kantin | 20.000 | — | — |\n| Bakım | 33.000 | 10 | — |\n| Torna | 150.000 | 60 | 180 |\n| Freze | 100.000 | 30 | 120 |\n\nBuna göre aşağıdakilerden hangisi yanlıştır?",
        {
            'A': 'Esas gider yerlerinin toplamı 303.000 ₺ olur',
            'B': "Bakım, Kantin'e pay vermez",
            'C': "Torna'nın toplamı 186.000 ₺ olur",
            'D': "Bakım'ın dağıtacağı toplam 35.000 ₺'dir",
            'E': "Kantin'den Bakım'a 2.000 ₺ pay düşer",
        },
        'C',
        "Kantin'den Bakım'a 2.000 ₺, Torna'ya 12.000 ₺ pay düşer; Bakım toplamı 35.000 ₺'dir ve Torna'ya 21.000 ₺ aktarılır. Torna'nın toplamı 183.000 ₺'dir. Kademeli yöntemde sonra dağıtılan gider yeri öncekine pay vermez; toplam gider 303.000 ₺ olarak korunur.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0052': patch(
        "Fındık kavuran bir işletmede dönemin ortak giderleri; 144.000 ₺ makine amortismanı, 36.000 ₺ makine sigortası ve 75.000 ₺ elektrik gideridir. Amortisman ve sigorta makine değerine, elektrik ise sayaçla ölçülen tüketime göre dağıtılmaktadır.\n\n| Gider yeri | Makine (bin ₺) | Tüketim (kWh) |\n|---|---|---|\n| Kavurma | 900 | 18.000 |\n| Paket | 600 | 9.000 |\n| Bakım | 300 | 3.000 |\n\nPaket gider yerinin ortak giderler dışında, doğrudan kendisinde izlenen 42.000 ₺ endirekt işçilik gideri vardır.\n\nBuna göre Paket gider yerinin birinci dağıtım toplamı kaç ₺'dir?",
        {
            'A': '82.500',
            'B': '102.000',
            'C': '112.500',
            'D': '121.000',
            'E': '124.500',
        },
        'E',
        'Amortisman ve sigorta: 180.000 × 600 ÷ 1.800 = 60.000 ₺.\n\nElektrik: 75.000 × 9.000 ÷ 30.000 = 22.500 ₺.\n\nBirinci dağıtım toplamı: 60.000 + 22.500 + 42.000 = **124.500 ₺**.\n\nYaygın hata, yalnız ortak giderlerden gelen payı almaktır; gider yerinde doğrudan izlenen endirekt işçilik de birinci dağıtım toplamına girer.',
        'Maliyet muhasebesi: birinci dağıtım, makine değeri ve kWh ölçüsü; MSUGT 7/A, 730',
    ),
    '0053': patch(
        'Kademeli dağıtım yöntemiyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Yardımcı gider yerleri belirli bir sırayla dağıtılır',
            'B': 'Sonra dağıtılan gider yeri öncekine de pay verir',
            'C': 'Önce dağıtılan gider yeri sonrakilere de pay verir',
            'D': 'Dağıtımdan sonra yardımcı gider yerlerinde bakiye kalmaz',
            'E': 'Hizmet ilişkisi tek yönlü dikkate alınır',
        },
        'B',
        'Kademeli yöntemde hizmet tek yönlü dikkate alınır; önce dağıtılan yardımcı gider yeri sonrakilere pay verir, sonra dağıtılan ise önceki gider yerlerine pay vermez.',
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0054': patch(
        "Rüzgâr Plastik işletmesinin Montaj esas üretim gider yerinde ikinci dağıtım sonrası 240.000 ₺ genel üretim gideri toplanmış ve dönemde 8.000 makine saati çalışılmıştır. Bu gider yerinde üretilen P mamulünden 2.500 adet için 2.500 makine saati kullanılmış, 145.000 ₺ direkt ilk madde ve malzeme ile 80.000 ₺ direkt işçilik gideri yapılmıştır.\n\nBuna göre P mamulünün birim üretim maliyeti kaç ₺'dir?",
        {
            'A': '90 ₺',
            'B': '120 ₺',
            'C': '150 ₺',
            'D': '186 ₺',
            'E': '240 ₺',
        },
        'B',
        "Yükleme oranı 240.000 ₺ / 8.000 = 30 ₺/makine; P'ye yüklenen GÜG 30 ₺ × 2.500 = 75.000 ₺. Birim maliyet (145.000 ₺ + 80.000 ₺ + 75.000 ₺) / 2.500 = 120 ₺.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0055': patch(
        "Altın Döküm işletmesinde Bakım yardımcı gider yerinin birinci dağıtım toplamı 56.000 ₺'dir. Dönemde Bakım; Kalıp gider yerine 90, Temizleme gider yerine 50, Kantin yardımcı gider yerine 30 ve Depo yardımcı gider yerine 30 saat hizmet vermiştir.\n\nİşletme doğrudan dağıtım yöntemini kullandığına göre Bakım'dan Kalıp gider yerine aktarılan tutar kaç ₺'dir?",
        {
            'A': '20.000 ₺',
            'B': '28.000 ₺',
            'C': '29.650 ₺',
            'D': '36.000 ₺',
            'E': '41.600 ₺',
        },
        'D',
        'Doğrudan yöntemde diğer yardımcı gider yerlerine verilen saatler dikkate alınmaz; yalnız esas üretim gider yerlerinin saatleri (90 + 50) kullanılır: 56.000 ₺ × 90 / 140 = 36.000 ₺.',
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0056': patch(
        "Yıldız Metal işletmesinde 180.000 ₺ tutarındaki sosyal sigorta işveren payı ortak gider niteliğinde olup gider yerlerine çalışan sayısına göre dağıtılmaktadır.\n\n| Gider yeri | Çalışan |\n|---|---|\n| Döküm | 45 |\n| İşleme | 30 |\n| Bakım | 10 |\n| Kantin | 5 |\n\nBu gidere ilişkin olarak İşleme gider yerine düşen pay kaç ₺'dir?",
        {
            'A': '10.000 ₺',
            'B': '20.000 ₺',
            'C': '45.000 ₺',
            'D': '60.000 ₺',
            'E': '90.000 ₺',
        },
        'D',
        "Dağıtım anahtarı çalışan toplamı 90'dir. İşleme gider yerinin payı 180.000 ₺ × 30 / 90 = 60.000 ₺.",
        'Maliyet muhasebesi - gider yerleri',
    ),
    '0057': patch(
        "Oyuncak araba üreten bir işletme normal maliyet yöntemini uygulamaktadır. Normal kapasite dönemde 15.000 makine saatidir ve bir oyuncak 0,5 makine saatinde üretilmektedir. Dönemde 24.000 adet oyuncak üretilmiş, dönem başı ve sonunda yarı mamul kalmamıştır. Dönem giderleri şöyledir:\n\n| Gider | Tutar (₺) |\n|---|---|\n| Makine amortismanı | 260.000 |\n| Fabrika sigortası | 40.000 |\n| Fabrika kirası | 150.000 |\n| Makine enerjisi | 96.000 |\n| Büro amortismanı | 60.000 |\n\nMakine enerjisi tamamen değişken, diğer giderler sabittir.\n\nBuna göre mamul maliyetine verilmeyecek çalışılmayan kısım gideri kaç ₺'dir?",
        {
            'A': '90.000',
            'B': '102.000',
            'C': '109.200',
            'D': '112.500',
            'E': '360.000',
        },
        'A',
        'Sabit genel üretim gideri: 260.000 + 40.000 + 150.000 = 450.000 ₺.\n\nKullanılan süre: 24.000 × 0,5 = 12.000 saat; kapasite kullanım oranı 12.000 ÷ 15.000 = %80.\n\nÇalışılmayan kısım gideri: 450.000 × %20 = **90.000 ₺**.\n\nYaygın hata, büro amortismanını da hesaba katmaktır; o genel yönetim gideridir. Makine enerjisi ise değişken olduğundan tamamen maliyete girer.',
        'Maliyet muhasebesi: normal kapasite ve çalışılmayan kısım; TMS 2 p.13; MSUGT 7/A, 730, 680',
    ),
    '0058': patch(
        "Boya üreten bir işletme ikinci dağıtımı matematiksel (karşılıklı) yöntemle yapmaktadır. Bakım ve Laboratuvar yardımcı gider yerleri birbirine de hizmet vermektedir. Tablodaki brüt tutar, denklemlerin çözümünden bulunan ve karşılıklı payları içeren tutardır.\n\n| Bilgi | Bakım | Lab. |\n|---|---|---|\n| I. dağıtım (₺) | 72.000 | 51.000 |\n| Brüt (₺) | 90.000 | 60.000 |\n\nLab.: Laboratuvar. Karşılıklı paylardan sonra kalan tutar, Karışım ve Dolum esas üretim gider yerlerine Bakım'da sırasıyla 5'e 4, Laboratuvar'da 3'e 2 oranında verilmektedir.\n\nBuna göre ikinci dağıtımda Karışım gider yerine aktarılan toplam tutar kaç ₺'dir?",
        {
            'A': '52.800',
            'B': '57.420',
            'C': '70.200',
            'D': '70.600',
            'E': '86.000',
        },
        'C',
        "Bakım'ın Laboratuvar'dan aldığı pay: 90.000 − 72.000 = 18.000 ₺. Laboratuvar'ın Bakım'dan aldığı pay: 60.000 − 51.000 = 9.000 ₺.\n\nEsas yerlere kalan: Bakım 90.000 − 9.000 = 81.000 ₺, Laboratuvar 60.000 − 18.000 = 42.000 ₺.\n\nKarışım: 81.000 × 5 ÷ 9 + 42.000 × 3 ÷ 5 = 45.000 + 25.200 = **70.200 ₺**.\n\nYaygın hata, karşılıklı payları düşmeden 90.000 ₺ ve 60.000 ₺'yi bölüştürmektir.",
        'Maliyet muhasebesi: matematiksel yöntemde karşılıklı payların bulunması; MSUGT 7/A, 730',
    ),
    '0059': patch(
        "Bisiklet iskeleti üreten bir işletmede birinci dağıtım toplamı Enerji'de 50.000 ₺, Bakım'da 32.000 ₺'dir. Hizmetlerin gider yerlerine dağılımı yüzde olarak şöyledir:\n\n| Hizmet alan | Enerji (%) | Bakım (%) |\n|---|---|---|\n| Enerji | — | 10 |\n| Bakım | 20 | — |\n| Kaynak | 50 | 60 |\n| Boya | 30 | 30 |\n\nKademeli yöntemde ilk sırada Enerji dağıtılmaktadır. İkinci sırada dağıtılan gider yeri, dağıtımı kapanan yere pay vermemektedir.\n\nBuna göre sıra değiştirilip önce Bakım, sonra Enerji dağıtılsaydı Boya gider yerine aktarılan toplam tutar nasıl değişirdi?",
        {
            'A': '550 ₺ azalırdı',
            'B': '4.950 ₺ artardı',
            'C': '650 ₺ azalırdı',
            'D': '4.400 ₺ azalırdı',
            'E': '550 ₺ artardı',
        },
        'E',
        'Önce Enerji: Boya 50.000 × %30 = 15.000 ₺ alır. Bakım 32.000 + 10.000 = 42.000 ₺ dağıtır; Boya payı 42.000 × 30 ÷ 90 = 14.000 ₺. Toplam 29.000 ₺.\n\nÖnce Bakım: Boya 32.000 × %30 = 9.600 ₺ alır. Enerji 50.000 + 3.200 = 53.200 ₺ dağıtır; Boya payı 53.200 × 30 ÷ 80 = 19.950 ₺. Toplam 29.550 ₺.\n\nTutar **550 ₺ artar**. Yaygın hata, ikinci sıradaki yere gelen payı eklememektir.',
        'Maliyet muhasebesi: kademeli yöntemde sıranın etkisi; MSUGT 7/A, 730',
    ),
    '0060': patch(
        "Kuzey Plastik işletmesinin dönem elektrik faturası 96.000 ₺'dir ve sayaç ölçümlerine göre dağıtılmaktadır.\n\n| Gider yeri | Tüketim (kWh) |\n|---|---|\n| Kalıp | 6.000 |\n| Montaj | 3.000 |\n| Enerji | 2.000 |\n| Depo | 1.000 |\n\nElektrik giderinin birinci dağıtımında Montaj gider yerinin payı kaç ₺'dir?",
        {
            'A': '16.000 ₺',
            'B': '24.000 ₺',
            'C': '32.000 ₺',
            'D': '48.000 ₺',
            'E': '72.000 ₺',
        },
        'B',
        "Dağıtım anahtarı tüketim (kWh) toplamı 12.000'dir. Montaj gider yerinin payı 96.000 ₺ × 3.000 / 12.000 = 24.000 ₺.",
        'Maliyet muhasebesi - gider yerleri',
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
    print(f"1 paket / {len(PATCHES)} soru ('Gider Dagitimi' yapisal kalibrasyon) iki repoda dogrulandi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
