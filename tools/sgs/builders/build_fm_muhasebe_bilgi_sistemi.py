#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Muhasebe Bilgi Sistemi ve Muhasebe Kuruluşları (60 soru).

Paketin tek sahibi bu dosyadır; JSON'un tamamını iki depoya yazar.
Kapsam: bilgi sistemi 30 soru (girdi-işleme-çıktı, işlem döngüleri, kontroller,
sistem geliştirme, hata ve hile), kuruluşlar 30 soru (uluslararası, ABD ve
Avrupa, Türkiye). Her 20'lik testte iki bölüm eşit bulunur.

Kullanım: build_fm_muhasebe_bilgi_sistemi.py --write | --check
"""
from __future__ import annotations

import argparse
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
APP_ROOT = ROOT.parent / "smmm_sgs_pratik" / "assets"
RELATIVE_PATH = "content/finansal_muhasebe/muhasebe_bilgi_sistemi.json"
DERS, KONU, ONEK = "finansal_muhasebe", "muhasebe_bilgi_sistemi", "finmuh-mbs-gen-"
STYLE_REF = "SGS Finansal Muhasebe (muhasebe bilgi sistemi ve kuruluşlar; sınav stiline kalibre)"

M: list[dict] = []
K: list[dict] = []


def q(liste, stem, correct, distractors, why, ref, sabit=False):
    """`sabit`: şıklar verilen sırayla kalır (sayısal ve öncüllü sorular)."""
    assert len(distractors) == (5 if sabit else 4), stem[:50]
    assert (correct in distractors) == sabit, stem[:50]
    liste.append(dict(stem=stem, correct=correct, d=distractors, why=why, ref=ref, sabit=sabit))


ONCUL = ["Yalnız I", "Yalnız II", "I ve II", "I ve III", "II ve III"]

# --------------------------------------------------------------- bilgi sistemi
q(M, "Günlük defterdeki kayıtların büyük defterdeki ilgili hesaplara aktarılması, muhasebe bilgi sisteminin hangi aşamasında yer alır?",
  "İşleme", ["Girdi", "Çıktı", "Geri bildirim", "Belgeleme"],
  "Belgelerden alınan veriler girdidir. Bu verilerin kaydedilmesi, sınıflandırılması ve hesaplara aktarılması işleme aşamasıdır. Finansal tablolar ve raporlar ise çıktıdır.",
  "Muhasebe bilgi sistemi öğretisi: girdi, işleme, çıktı akışı")
q(M, "Aşağıdakilerden hangisi muhasebe bilgi sisteminin çıktılarından biri değildir?",
  "Satıcıdan gelen fatura", ["Alacak yaşlandırma raporu", "Gelir tablosu", "Bölüm bütçe sapma raporu", "Stok durum raporu"],
  "Satıcıdan gelen fatura, işlemi sisteme taşıyan kaynak belgedir ve girdi niteliği taşır. Öteki seçenekler, kaydedilen verilerin işlenmesiyle üretilen raporlardır.",
  "Muhasebe bilgi sistemi öğretisi: girdi ve çıktı ayrımı")
q(M, "Bir işletme, ay içinde düzenlediği 1.240 satış faturasını ürün ve bölgeye göre özetlemiş, sonuçları bütçeyle karşılaştıran bir rapor hazırlamıştır.\n\nBuna göre aşağıdakilerden hangisi doğrudur?",
  "Faturalar veri, karşılaştırmalı rapor bilgidir.",
  ["Faturalar bilgi, karşılaştırmalı rapor veridir.", "Faturalar da rapor da işlenmemiş veridir.", "Faturalar çıktı, bütçe tutarları geri bildirimdir.", "Rapor, sistemin kaynak belgesi yerine geçer."],
  "Tek tek faturalardaki tutarlar işlenmemiş veridir. Verilerin özetlenip bütçeyle karşılaştırılması onları karar almaya yarayan bilgiye dönüştürür.",
  "Muhasebe bilgi sistemi öğretisi: veri ve bilgi ayrımı")
q(M, "Bir işletmenin muhasebe birimi, bölümlerin gerçekleşen giderlerini bütçeyle karşılaştıran aylık raporu iç kullanıcıların kararları için hazırlamaktadır.\n\nBu rapor aşağıdakilerden hangisine yöneliktir?",
  "Üretim bölümü müdürü", ["Kredi veren bankanın uzmanı", "Ana hammadde tedarikçisi", "Vergi müfettişi", "Payları almayı düşünen yatırımcı"],
  "Bölüm müdürü işletmenin yönetim kadrosundadır ve bütçe sapmalarını izleyerek karar alır. Banka, tedarikçi, vergi müfettişi ve yatırımcı işletme dışındaki kullanıcılardır.",
  "Muhasebe bilgi sistemi öğretisi: iç ve dış kullanıcılar")
q(M, "Aşağıdaki faaliyetlerden hangisi hasılat döngüsünde yer almaz?",
  "Satın alma siparişinin verilmesi",
  ["Müşterinin kredi durumunun onaylanması", "Malın müşteriye sevk edilmesi", "Satış faturasının düzenlenmesi", "Alacağın tahsil edilmesi"],
  "Hasılat döngüsü müşteri siparişiyle başlar; kredi onayı, sevk, faturalama ve tahsilatla tamamlanır. Satın alma siparişi harcama döngüsünün faaliyetidir.",
  "Muhasebe bilgi sistemi öğretisi: işlem döngüleri, hasılat döngüsü")
q(M, "Harcama döngüsünde, sipariş edilen malın işletmeye fiilen ulaştığını ve gelen miktarı gösteren belge aşağıdakilerden hangisidir?",
  "Teslim alma raporu", ["Satın alma istek formu", "Satın alma sipariş formu", "Satıcı fiyat teklifi", "Ödeme talimatı"],
  "Teslim alma raporu, gelen malın sayılıp kontrol edildiğini belgeler. İstek ve sipariş formları mal gelmeden önce, ödeme talimatı ise borcun ödenmesi aşamasında düzenlenir.",
  "Muhasebe bilgi sistemi öğretisi: harcama döngüsü belgeleri")
q(M, "Hammaddenin ambardan üretime verilmesi, işçiliğin ve genel üretim giderlerinin mamullere yüklenmesi ve tamamlanan mamulün ambara alınması hangi işlem döngüsünde izlenir?",
  "Dönüştürme döngüsü", ["Hasılat döngüsü", "Harcama döngüsü", "Finansman döngüsü", "İnsan kaynakları döngüsü"],
  "Hammadde, işçilik ve genel üretim giderlerinin mamule dönüşmesi dönüştürme (üretim) döngüsünde izlenir. Hammaddenin satın alınması harcama döngüsünün konusudur.",
  "Muhasebe bilgi sistemi öğretisi: işlem döngüleri, dönüştürme döngüsü")
q(M, "Aşağıdaki işlemlerden hangisi finansman döngüsünde yer almaz?",
  "Satıcıya olan ticari borcun ödenmesi",
  ["Bankadan uzun vadeli kredi kullanılması", "Tahvil ihraç edilmesi", "Nakit karşılığı sermaye artırılması", "Ortaklara kâr payı dağıtılması"],
  "Finansman döngüsü, kaynak sağlanmasını ve kaynak sahiplerine yapılan ödemeleri kapsar. Mal alımından doğan ticari borcun ödenmesi harcama döngüsünde izlenir.",
  "Muhasebe bilgi sistemi öğretisi: işlem döngüleri, finansman döngüsü")
q(M, "Bir işletme 500 adet mal sipariş etmiş, ambara 460 adet mal gelmiştir. Satıcı ise 500 adet üzerinden fatura düzenlemiştir.\n\nFazla ödeme yapılmasını önleyecek kontrol aşağıdakilerden hangisidir?",
  "Sipariş, teslim alma raporu ve faturanın karşılaştırılması",
  ["Bankadan gelen hesap özetinin kasa sayımıyla karşılaştırılması", "Satış faturasının sevk irsaliyesiyle karşılaştırılması", "Müşteri kredi limitinin onaylanması", "Ücret bordrosunun puantaj kayıtlarıyla karşılaştırılması"],
  "Ödemeden önce sipariş, teslim alma raporu ve satıcı faturası eşleştirilir. Bu olayda rapordaki 460 adet ile faturadaki 500 adet uyuşmadığı için fark ödeme yapılmadan görülür.",
  "Muhasebe bilgi sistemi öğretisi: harcama döngüsünde üçlü eşleştirme")
q(M, "Bir bordro programı, aylık fazla çalışma alanına önceden tanımlanan en yüksek değerin üzerinde bir saat girildiğinde kaydı reddetmektedir.\n\nBu girdi kontrolü aşağıdakilerden hangisidir?",
  "Sınır kontrolü", ["Kontrol basamağı", "Alan türü kontrolü", "Sıra numarası kontrolü", "Zorunlu alan kontrolü"],
  "Girilen değerin önceden belirlenen alt ya da üst sınırı aşıp aşmadığını sınır kontrolü denetler. Alan türü kontrolü ise yalnız verinin sayı ya da harf olmasına bakar.",
  "Muhasebe bilgi sistemi öğretisi: girdi geçerlilik kontrolleri")
q(M, "Günlük satış fişlerinin tutarı, sisteme girilmeden önce elle 184.500 ₺ olarak toplanmıştır. Girişten sonra sistem aynı fişler için 148.500 ₺ toplam vermiştir.\n\nFarkı ortaya çıkaran kontrol aşağıdakilerden hangisidir?",
  "Kontrol toplamı", ["Parola kontrolü", "Yedekleme kontrolü", "Fiziksel erişim kontrolü", "Program değişikliği kontrolü"],
  "Kontrol toplamı, bir grup belgenin giriş öncesi toplamını sistemin hesapladığı toplamla karşılaştırır. Aradaki 36.000 ₺ fark, girişte bir hata olduğunu gösterir.",
  "Muhasebe bilgi sistemi öğretisi: yığın kontrol toplamları")
q(M, "BDS 315'e göre aşağıdakilerden hangisi genel bilgi teknolojisi kontrollerinden biri değildir?",
  "Fatura tutarının siparişle sistemde eşleştirilmesi",
  ["Veri merkezine girişin yetkili kişilerle sınırlandırılması", "Program değişikliklerinin kullanıma alınmadan önce test edilmesi", "Yönetici hesaplarına erişimin denetlenmesi", "Finansal verilerin planlı olarak yedeklenmesi"],
  "Faturanın siparişle eşleştirilmesi tek tek işlemlerin doğruluğunu ele alan bir bilgi işleme kontrolüdür. Öteki kontroller erişimi, program değişikliklerini ve bilgi teknolojisi faaliyetlerini yöneten genel kontrollerdir.",
  "BDS 315 p.12(a), 12(d); Ek 6 p.2")
q(M, "İşten ayrılan bir muhasebe çalışanının kullanıcı hesabı üç ay boyunca açık kalmış ve bu hesapla kayıtlar silinmiştir.\n\nBDS 315'in genel bilgi teknolojisi kontrollerine ilişkin ekine göre eksik olan kontrol aşağıdaki süreçlerden hangisiyle ilgilidir?",
  "Erişimi yönetme", ["Program değişikliğini yönetme", "İş çizelgeleme", "Veri dönüştürme", "Sistem geliştirme"],
  "İş akdi sona eren kullanıcının erişiminin kaldırılması, erişimi yönetme sürecindeki kontrollerdendir. Hesap zamanında kapatılsaydı eski çalışanın hesabıyla işlem yapılamazdı.",
  "BDS 315 Ek 6 p.2(a)")
q(M, "Zararlı bir yazılım, işletmenin muhasebe kayıtlarını okunamaz hâle getirmiştir. İşletme bir gün önce alınmış kopyayı yükleyerek aynı gün çalışmaya devam etmiştir.\n\nİşletmenin veri kaybını sınırlayan kontrol aşağıdakilerden hangisidir?",
  "Yedekleme ve kurtarma", ["Kimlik doğrulama", "Saldırı tespiti", "İş izleme", "Kullanıcı yetkilendirmesi"],
  "Verilerin düzenli olarak kopyalanması ve kesintiden sonra geri yüklenebilmesi yedekleme ve kurtarma kontrolüdür. Kimlik doğrulama ve saldırı tespiti, kaybolan veriyi geri getirmez.",
  "BDS 315 Ek 6 p.2(c)")
q(M, "Aşağıdaki görevlerden hangilerinin aynı kişide toplanması görevler ayrılığı ilkesine aykırıdır?",
  "Müşteriden tahsilat yapma ile alacak hesaplarını kaydetme",
  ["Günlük defter kaydı yapma ile mizan düzenleme", "Bütçe hazırlama ile bütçe sapmalarını raporlama", "Stok ihtiyacını belirleme ile satın alma isteği düzenleme", "Müşteri siparişini alma ile teslim tarihini müşteriye bildirme"],
  "Parayı teslim alan kişi alacak kayıtlarını da tutarsa tahsilatı zimmetine geçirip bunu kayıtla gizleyebilir. Varlığı koruma ile kaydetme görevleri bu nedenle ayrılır.",
  "BDS 315 Ek 3: kontrol faaliyetleri, görevler ayrılığı")
q(M, "Sistem geliştirme yaşam döngüsünün aşamaları aşağıdakilerin hangisinde doğru sırada verilmiştir?",
  "Analiz - Tasarım - Uygulama - Bakım",
  ["Tasarım - Analiz - Uygulama - Bakım", "Analiz - Uygulama - Tasarım - Bakım", "Uygulama - Analiz - Tasarım - Bakım", "Tasarım - Uygulama - Bakım - Analiz"],
  "Önce ihtiyaçlar ve mevcut sistem incelenir (analiz), sonra yeni sistem tasarlanır. Tasarlanan sistem kurulup kullanıma alınır (uygulama), ardından bakım aşaması gelir.",
  "Muhasebe bilgi sistemi öğretisi: sistem geliştirme yaşam döngüsü")
q(M, "Yeni bir muhasebe bilgi sistemi kurmak isteyen işletmede bir ekip, kullanıcılarla görüşerek mevcut sistemin aksayan yönlerini ve bilgi ihtiyaçlarını belirlemektedir.\n\nEkip, sistem geliştirmenin hangi aşamasındadır?",
  "Sistem analizi", ["Sistemin kodlanması", "Sistem testi", "Sisteme geçiş", "Sistem bakımı"],
  "Mevcut sistemin incelenmesi ve kullanıcı gereksinimlerinin belirlenmesi sistem analizidir. Ekran, rapor ve veri tabanı yapısının kararlaştırılması tasarımda yapılır.",
  "Muhasebe bilgi sistemi öğretisi: sistem analizi")
q(M, "Bir işletme yeni muhasebe yazılımına geçerken üç ay boyunca eski ve yeni sistemi birlikte çalıştırmış, iki sistemin sonuçlarını karşılaştırmıştır.\n\nUygulanan geçiş yöntemi aşağıdakilerden hangisidir?",
  "Paralel geçiş", ["Doğrudan geçiş", "Aşamalı geçiş", "Pilot geçiş", "Modüler geçiş"],
  "Paralel geçişte eski ve yeni sistem bir süre birlikte işletilir. Maliyeti yüksektir, ancak yeni sistemdeki hatalar eski sistemin sonuçlarıyla karşılaştırılarak bulunabilir.",
  "Muhasebe bilgi sistemi öğretisi: sisteme geçiş yöntemleri")
q(M, "Kurumsal kaynak planlaması (ERP) sistemleriyle ilgili aşağıdakilerden hangisi yanlıştır?",
  "Her bölümün verisini ayrı ve bağlantısız dosyalarda tutmasını esas alır.",
  ["Muhasebe, satın alma, üretim ve satış süreçlerini bütünleştirir.", "Aynı verinin farklı bölümlerce yeniden girilmesini azaltır.", "Kurulumu ve işletmeye uyarlanması zaman ve maliyet gerektirir.", "Yetkisi olan bölümler ortak veriden yararlanır."],
  "Kurumsal kaynak planlaması sistemleri bölümleri ortak bir veri tabanında buluşturur. Bağlantısız dosyalar, bu sistemlerin gidermeyi amaçladığı sorundur.",
  "Muhasebe bilgi sistemi öğretisi: kurumsal kaynak planlaması sistemleri")
q(M, "Bir satın alma belgesinin kaç nüsha düzenlendiğini, hangi bölümlerden geçtiğini ve nerede dosyalandığını gösteren çizim aşağıdakilerden hangisidir?",
  "Belge akış şeması", ["Organizasyon şeması", "Varlık-ilişki diyagramı", "Başabaş grafiği", "Gantt şeması"],
  "Belge akış şeması, belgenin düzenlenmesinden dosyalanmasına kadar bölümler arasındaki hareketini gösterir. Organizasyon şeması yalnız yetki ve bağlılık ilişkilerini gösterir.",
  "Muhasebe bilgi sistemi öğretisi: sistem belgelendirme teknikleri")
q(M, "Bir işletme, gün içindeki satış fişlerini biriktirmekte ve gece tek seferde sisteme işlemektedir.\n\nKullanılan veri işleme yöntemi aşağıdakilerden hangisidir?",
  "Yığın işleme", ["Çevrim içi anlık işleme", "Gerçek zamanlı işleme", "Dağıtık işleme", "Eş zamanlı işleme"],
  "Benzer işlemlerin biriktirilip belirli aralıklarla topluca işlenmesi yığın işlemedir. Gerçek zamanlı işlemede kayıtlar işlem gerçekleştiği anda güncellenir.",
  "Muhasebe bilgi sistemi öğretisi: veri işleme yöntemleri")
q(M, "Elektronik Defter Genel Tebliği'nde, elektronik ortamda oluşturulan defterlere ilişkin olarak belirlenen standartlara uygun bilgileri içeren ve Gelir İdaresi Başkanlığınca onaylanan elektronik dosyaya ne ad verilir?",
  "Elektronik defter beratı", ["Elektronik arşiv raporu", "Elektronik mutabakat mektubu", "Nitelikli elektronik sertifika", "Kapanış mizanı"],
  "Tebliğ bu dosyayı elektronik defter beratı olarak tanımlar. Elektronik sertifika ise kişinin imzasını doğrulayan ayrı bir araçtır.",
  "Elektronik Defter Genel Tebliği (Sıra No: 1), Tanımlar")
q(M, "Finansal raporlardaki her kalemi tanımlı etiketlerle işaretleyerek verilerin farklı yazılımlar arasında otomatik okunmasını sağlayan raporlama dili aşağıdakilerden hangisidir?",
  "XBRL", ["ERP", "SQL", "EDI", "CRM"],
  "Genişletilebilir İşletme Raporlama Dili (XBRL), finansal verileri etiketleyerek bilgisayarların tanıyacağı hâle getirir. EDI ticari belge değişimi, SQL ise veri tabanı sorgulaması için kullanılır.",
  "Muhasebe bilgi sistemi öğretisi: Genişletilebilir İşletme Raporlama Dili")
q(M, "Tekdüzen Hesap Planı'nda 1 Dönen Varlıklar, 10 Hazır Değerler ve 100 Kasa biçimindeki numaralama, her basamağın bir alt düzeyi göstermesine dayanır.\n\nBu kodlama yöntemi aşağıdakilerden hangisidir?",
  "Ondalık kodlama", ["Renk kodlaması", "Alfabetik kodlama", "Hatırlatıcı kodlama", "Barkodlama"],
  "Ondalık kodlamada soldan sağa her basamak sınıf, grup ve hesap gibi bir alt düzeyi gösterir. Hatırlatıcı kodlamada ise adı çağrıştıran harf ve kısaltmalar kullanılır.",
  "1 Sıra No.lu MSUGT, Tekdüzen Hesap Planı; kodlama yöntemleri öğretisi")
q(M, "Kasıtlı olarak yapılan aşağıdaki eylemlerden hangisi hileli finansal raporlamaya örnektir?",
  "Gelecek döneme ait satışların cari döneme kaydedilmesi",
  ["Tahsil edilen paranın zimmete geçirilmesi", "Gerçekte var olmayan bir satıcıya ödeme yapılması", "Ambardaki malın çalınması", "İşletme aracının kişisel işlerde kullanılması"],
  "Satışların kasıtlı olarak erken kaydedilmesi, tablo kullanıcılarını yanıltmaya yönelik hileli finansal raporlamadır. Öteki eylemler varlıkların kötüye kullanılmasıdır.",
  "BDS 240 p.3, A2-A5")
q(M, "Bir tahsilat görevlisi, A müşterisinden aldığı parayı zimmetine geçirmiş, açığı kapatmak için B müşterisinin sonraki ödemesini A müşterisinin hesabına kaydetmiştir.\n\nBu hileyi ortaya çıkarmaya en elverişli kontrol aşağıdakilerden hangisidir?",
  "Müşterilere bağımsız bir birimce hesap özeti gönderilmesi",
  ["Satış fiyatlarının üst yönetimce onaylanması", "Stokların sürekli envanter yöntemiyle izlenmesi", "Satıcı seçiminin en az üç teklife bağlanması", "Ücret ödemelerinin banka aracılığıyla yapılması"],
  "Ödemesi hesabına geç yansıyan müşteri, hesap özetindeki farkı bildirir. Özetin tahsilat görevlisinden bağımsız bir birimce gönderilmesi, farkın gizlenmesini zorlaştırır.",
  "Muhasebe bilgi sistemi öğretisi: hasılat döngüsü kontrolleri")
q(M, "Aşağıdaki hatalardan hangisi geçici mizanda borç ve alacak toplamlarının eşit çıkmamasına yol açar?",
  "Bir kaydın yalnız borç tarafının büyük deftere geçirilmesi",
  ["Bir satış işleminin günlük deftere hiç kaydedilmemesi", "Aynı alış faturasının iki kez kaydedilmesi", "Kasa hesabı yerine Bankalar hesabının borçlandırılması", "Bir faturanın iki tarafa da aynı yanlış tutarla kaydedilmesi"],
  "Tek tarafı aktarılan kayıt, büyük defterde borç ve alacak eşitliğini bozar. Öteki hatalarda iki taraf eşit kaldığı için mizan denk görünür ve hata mizandan anlaşılmaz.",
  "Çift taraflı kayıt yöntemi; geçici mizanın kontrol işlevi")
q(M, "Muhasebe bilgi sisteminde ana dosyalar uzun süre değişmeyen tanım bilgilerini, hareket dosyaları ise dönem içindeki işlemleri saklar.\n\nBuna göre aşağıdakilerden hangisi ana dosyada saklanan bilgilerden biri değildir?",
  "Günlük satış faturalarının tutarları",
  ["Müşterilerin vergi numaraları", "Ürünlerin stok kodları", "Personelin sicil bilgileri", "Satıcıların banka hesap numaraları"],
  "Günlük fatura tutarları her işlemde yeniden oluşur ve hareket dosyasına yazılır. Müşteri, ürün, personel ve satıcı tanımları ana dosyalarda tutulur.",
  "Muhasebe bilgi sistemi öğretisi: ana dosya ve hareket dosyası")
q(M, "I. Puantaj kayıtlarının toplanması\n\nII. Ücret bordrosunun hazırlanması\n\nIII. Müşteri siparişinin onaylanması\n\nYukarıdakilerden hangileri insan kaynakları döngüsünde yer alır?",
  "I ve II", ONCUL,
  "Çalışma sürelerinin belirlenmesi ve bordronun hazırlanması insan kaynakları döngüsündedir. Müşteri siparişinin onaylanması hasılat döngüsünde yer alır.",
  "Muhasebe bilgi sistemi öğretisi: insan kaynakları döngüsü", sabit=True)
q(M, "Muhasebe bilgi sistemiyle ilgili aşağıdakilerden hangisi yanlıştır?",
  "Ürettiği finansal tablolar hakkında bağımsız görüş bildirir.",
  ["Yönetim bilgi sisteminin alt sistemlerinden biridir.", "Elle yürütülebileceği gibi bilgisayarla da yürütülebilir.", "Yönetimin planlama ve kontrol kararlarına bilgi sağlar.", "Diğer bilgi sistemleriyle veri alışverişinde bulunur."],
  "Muhasebe bilgi sistemi verileri toplar, işler ve finansal tabloları üretir. Bu tablolar hakkında görüş bildirmek sistemin değil, bağımsız denetçinin işidir.",
  "Muhasebe bilgi sistemi öğretisi: tanım ve özellikler")

# ----------------------------------------------------------------- kuruluşlar
q(K, "Aşağıdakilerden hangisi Uluslararası Muhasebe Standartları Kurulu (IASB) tarafından yayımlanmıştır?",
  "KOBİ'ler İçin Uluslararası Finansal Raporlama Standardı",
  ["Uluslararası Kamu Sektörü Muhasebe Standartları", "Uluslararası Bağımsız Denetim Standartları", "Avrupa Sürdürülebilirlik Raporlama Standartları", "Muhasebe Meslek Mensupları için Uluslararası Etik Kurallar"],
  "IASB, tam set standartların yanında KOBİ'ler için ayrı bir finansal raporlama standardı yayımlar. Kamu sektörü, denetim, etik ve Avrupa sürdürülebilirlik düzenlemeleri başka kuruluşların çalışmasıdır.",
  "IFRS Vakfı, IASB'nin görev tanımı (ifrs.org)")
q(K, "Bağımsız denetim, sınırlı bağımsız denetim ve diğer güvence denetimlerine ilişkin uluslararası standartları hangi kurul belirler?",
  "Uluslararası Denetim ve Güvence Standartları Kurulu (IAASB)",
  ["Uluslararası Muhasebe Standartları Kurulu (IASB)", "Uluslararası Etik Standartları Kurulu (IESBA)", "Uluslararası Sürdürülebilirlik Standartları Kurulu (ISSB)", "Uluslararası Kamu Sektörü Muhasebe Standartları Kurulu (IPSASB)"],
  "Denetim ve güvence standartlarını IAASB belirler. IASB finansal raporlama, IESBA ise etik kurallar alanında çalışır.",
  "Uluslararası Etik ve Denetim Vakfı, IAASB'nin görev tanımı (ethicsandaudit.org)")
q(K, "Bir ülkenin maliye bakanlığı, bakanlıkların ve belediyelerin finansal tabloları için tahakkuk esaslı uluslararası standartları örnek almak istemektedir.\n\nBakanlığın yararlanacağı standartları hangi kurul yayımlar?",
  "IPSASB", ["IASB", "IAASB", "ISSB", "IESBA"],
  "Kamu idarelerinin finansal raporlamasına yönelik standartları Uluslararası Kamu Sektörü Muhasebe Standartları Kurulu (IPSASB) yayımlar. IASB'nin standartları kâr amaçlı işletmeler için hazırlanır.",
  "IPSASB'nin görev tanımı (ipsasb.org)")
q(K, "Bağımsız denetçilerin uyacağı etik ilkeleri ve bağımsızlık hükümlerini içeren uluslararası kurallar hangi kuruluş tarafından yayımlanır?",
  "IESBA", ["PCAOB", "IOSCO", "IASB", "IFIAR"],
  "Muhasebe meslek mensupları için uluslararası etik kuralları, bağımsızlık standartlarıyla birlikte Uluslararası Etik Standartları Kurulu (IESBA) yayımlar.",
  "IESBA'nın görev tanımı (ethicsboard.org)")
q(K, "IFRS Yorumlar Komitesiyle ilgili aşağıdakilerden hangisi yanlıştır?",
  "Geliştirdiği yorumları IASB onayı olmadan yürürlüğe koyar.",
  ["Standartların uygulanmasına ilişkin soruları değerlendirir.", "Standartların tutarlı uygulanması için IASB ile birlikte çalışır.", "Toplantılarını kamuya açık yapar.", "Oy hakkı olan 14 üyeden oluşur."],
  "Komitenin geliştirdiği yorumları IASB onaylar. Komite uygulama sorularını inceler, 14 oy sahibi üyeden oluşur ve toplantılarını kamuya açık yapar.",
  "IFRS Vakfı, IFRS Yorumlar Komitesi ve IASB sayfaları (ifrs.org)")
q(K, "IFRS Vakfının yönetim yapısında, IASB ve ISSB üyelerini atamak aşağıdakilerden hangisinin görevidir?",
  "Mütevelliler", ["İzleme Kurulu", "Avrupa Komisyonu", "IFRS Yorumlar Komitesi", "IOSCO Yönetim Kurulu"],
  "Vakfın stratejisini belirleyen ve kurul üyelerini atayan organ mütevellilerdir. Kamu otoritelerinden oluşan İzleme Kurulu ise mütevellilerin çalışmasını gözetir.",
  "IFRS Vakfı, yönetim yapısı (ifrs.org)")
q(K, "I. Uluslararası Muhasebe Standartları Kurulu (IASB)\n\nII. Uluslararası Denetim ve Güvence Standartları Kurulu (IAASB)\n\nIII. Uluslararası Sürdürülebilirlik Standartları Kurulu (ISSB)\n\nYukarıdakilerden hangileri IFRS Vakfının standart belirleyen kurullarındandır?",
  "I ve III", ONCUL,
  "IFRS Vakfının standart belirleyen iki kurulu IASB ve ISSB'dir. IAASB ise denetim ve güvence alanında, bu vakfın dışında çalışır.",
  "IFRS Vakfı, yönetim yapısı (ifrs.org)", sabit=True)
q(K, "Uluslararası Sürdürülebilirlik Standartları Kurulunun (ISSB) IFRS S2 standardı ve buna karşılık gelen TSRS 2 hangi konuyu düzenler?",
  "İklimle ilgili açıklamaları",
  ["Biyolojik çeşitlilikle ilgili açıklamaları", "Sürdürülebilirlik açıklamalarının genel hükümlerini", "Tedarik zincirindeki çalışanların haklarını", "Yolsuzlukla mücadele açıklamalarını"],
  "IFRS S2 ve TSRS 2 iklimle ilgili risk ve fırsatlara ilişkin açıklamaları düzenler. Genel hükümler ise IFRS S1 ve TSRS 1'de yer alır.",
  "TSRS 2 İklimle İlgili Açıklamalar; IFRS S2")
q(K, "660 sayılı Kanun Hükmünde Kararname'ye göre aşağıdakilerden hangisi Kamu Gözetimi, Muhasebe ve Denetim Standartları Kurulunun görevlerinden biri değildir?",
  "Yeminli mali müşavirlik ruhsatı vermek",
  ["Türkiye Muhasebe Standartlarını oluşturmak ve yayımlamak", "Ulusal denetim standartlarını oluşturmak ve yayımlamak", "Bağımsız denetim yapacak meslek mensuplarını yetkilendirmek", "Türkiye Sürdürülebilirlik Standartlarını belirlemek"],
  "Kurul, muhasebe, denetim ve sürdürülebilirlik standartlarını yayımlar ve bağımsız denetçileri yetkilendirir. Yeminli mali müşavirlik ruhsatı 3568 sayılı Kanun kapsamındaki bir işlemdir.",
  "660 sayılı KHK m. 9/1-a, c, ç, ö; 3568 sayılı Kanun")
q(K, "660 sayılı Kanun Hükmünde Kararname'ye göre Kamu Gözetimi, Muhasebe ve Denetim Standartları Kurulu kaç üyeden oluşur?",
  "9", ["5", "7", "9", "11", "13"],
  "Kurul, biri Başkan ve biri İkinci Başkan olmak üzere Cumhurbaşkanınca atanan dokuz üyeden oluşur.",
  "660 sayılı KHK m. 4/1 (7549 sayılı Kanun m. 28 ile değişik)", sabit=True)
q(K, "Kamu Gözetimi, Muhasebe ve Denetim Standartları Kurumunun (KGK) üyesi olduğu, bağımsız denetimi gözeten kamu otoritelerini bir araya getiren uluslararası kuruluş aşağıdakilerden hangisidir?",
  "IFIAR", ["IFAC", "INTOSAI", "EFRAG", "Accountancy Europe"],
  "Uluslararası Bağımsız Denetim Düzenleyici Kuruluşlar Forumu (IFIAR), denetimi gözeten otoriteleri bir araya getirir ve KGK bu forumun üyesidir. IFAC'ın üyeleri ise meslek kuruluşlarıdır.",
  "IFAC, Türkiye ülke profili: KGK'nın IFIAR üyeliği (ifac.org)")
q(K, "I. Uluslararası Bağımsız Denetim Düzenleyici Kuruluşlar Forumu (IFIAR)\n\nII. Uluslararası Muhasebeciler Federasyonu (IFAC)\n\nIII. Accountancy Europe\n\nTÜRMOB yukarıdaki kuruluşlardan hangilerinin üyesidir?",
  "II ve III", ONCUL,
  "TÜRMOB bir meslek kuruluşu olarak IFAC'ın ve Accountancy Europe'un üyesidir. IFIAR'da ise meslek kuruluşları değil, denetimi gözeten bağımsız otoriteler yer alır.",
  "IFAC ve Accountancy Europe üye listeleri (ifac.org, accountancyeurope.eu)", sabit=True)
q(K, "1942 yılında kurulan, üyeliğin gönüllü olduğu ve IFAC'a üye olan Türk muhasebe meslek örgütü aşağıdakilerden hangisidir?",
  "Türkiye Muhasebe Uzmanları Derneği (TMUD)",
  ["Temel Eğitim ve Staj Merkezi (TESMER)", "Türkiye Muhasebe Standartları Kurulu (TMSK)", "Kamu Gözetimi, Muhasebe ve Denetim Standartları Kurumu (KGK)", "Türkiye Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirler Odaları Birliği (TÜRMOB)"],
  "TMUD 1942'de kurulmuş gönüllü bir dernektir ve IFAC üyesidir. TÜRMOB da IFAC üyesidir; ancak 1989 tarihli 3568 sayılı Kanun'la kurulmuştur.",
  "IFAC, Türkiye Muhasebe Uzmanları Derneği üye sayfası (ifac.org)")
q(K, "Tekdüzen Hesap Planı'nı da içeren 1 Sıra No.lu Muhasebe Sistemi Uygulama Genel Tebliği hangi kurum tarafından yayımlanmıştır?",
  "Maliye ve Gümrük Bakanlığı", ["Sermaye Piyasası Kurulu", "Türkiye Muhasebe Standartları Kurulu", "TÜRMOB", "Türk Standardları Enstitüsü"],
  "Tebliğ, Vergi Usul Kanunu'nun verdiği yetkiyle 1992'de, o tarihteki adıyla Maliye ve Gümrük Bakanlığınca yayımlanmıştır. Tekdüzen Hesap Planı bu tebliğin ekindedir.",
  "1 Sıra No.lu MSUGT (RG 26/12/1992, 21447 mükerrer)")
q(K, "ABD'de işletmelerin ve kâr amacı gütmeyen kuruluşların genel kabul görmüş muhasebe ilkelerini belirleyen kuruluş aşağıdakilerden hangisidir?",
  "Finansal Muhasebe Standartları Kurulu (FASB)",
  ["Sermaye Piyasası Komisyonu (SEC)", "Halka Açık Şirketler Muhasebe Gözetim Kurulu (PCAOB)", "Kamu Muhasebe Standartları Kurulu (GASB)", "Amerikan Yeminli Kamu Muhasebecileri Enstitüsü (AICPA)"],
  "Özel sektörün ve kâr amacı gütmeyen kuruluşların muhasebe standartlarını FASB belirler. GASB eyalet ve yerel yönetimlerin standartlarıyla ilgilenir.",
  "FASB'nin görev tanımı (fasb.org)")
q(K, "Aşağıdakilerden hangisi ABD'deki Halka Açık Şirketler Muhasebe Gözetim Kurulunun (PCAOB) görevlerinden biri değildir?",
  "Finansal raporlama standartlarını belirlemek",
  ["Halka açık şirketleri denetleyen firmaları kaydetmek", "Halka açık şirketlerin denetim standartlarını belirlemek", "Kayıtlı denetim firmalarını incelemek", "Kuralları ihlal eden denetim firmalarına yaptırım uygulamak"],
  "PCAOB denetim firmalarını kaydeder, inceler, gerekirse yaptırım uygular ve denetim standartlarını belirler. Şirketlerin finansal raporlama standartları görev alanında değildir.",
  "PCAOB'nin dört temel görevi (pcaobus.org)")
q(K, "Aşağıdaki kuruluş ve çalışma alanı eşleştirmelerinden hangisi yanlıştır?",
  "GASB - Halka açık şirketlerin denetimi",
  ["COSO - İç kontrol çerçevesi", "IOSCO - Sermaye piyasası düzenlemeleri", "INTOSAI - Sayıştaylar arasında iş birliği", "EFRAG - Avrupa Komisyonuna raporlama önerileri"],
  "GASB, ABD'de eyalet ve yerel yönetimlerin muhasebe standartlarını belirler; denetimle görevli değildir. Öteki eşleştirmeler kuruluşların çalışma alanlarına uygundur.",
  "GASB, COSO, IOSCO, INTOSAI ve EFRAG görev tanımları")
q(K, "IASB ile FASB arasında 2002'de imzalanan Norwalk Anlaşması'nın temel amacı aşağıdakilerden hangisidir?",
  "İki kurulun muhasebe standartlarını uyumlu hâle getirmek",
  ["Denetçilerin farklı ülkelerde çalışma iznini karşılıklı tanımak", "Kamu idareleri için ortak muhasebe standartları hazırlamak", "Muhasebe meslek mensupları için ortak etik kurallar belirlemek", "Halka açık şirketlerin denetçilerini ortak sicile kaydetmek"],
  "Anlaşmayla iki kurul, mevcut standartlarını olabildiğince kısa sürede uyumlu kılmayı ve gelecekteki çalışmalarını eş güdümle yürütmeyi üstlenmiştir.",
  "Norwalk Anlaşması, 18/9/2002 (ifrs.org)")
q(K, "1973'te kurulan, Uluslararası Muhasebe Standartlarını (UMS) yayımlayan ve 2001'de yerini IASB'ye bırakan kuruluş aşağıdakilerden hangisidir?",
  "Uluslararası Muhasebe Standartları Komitesi (IASC)",
  ["Yorumlar Daimî Komitesi (SIC)", "Uluslararası Muhasebeciler Federasyonu (IFAC)", "Finansal Muhasebe Standartları Kurulu (FASB)", "Uluslararası Sermaye Piyasası Komisyonları Örgütü (IOSCO)"],
  "UMS'leri 1973-2001 arasında IASC yayımlamıştır. 2001'de standart belirleme görevini IASB üstlenmiş ve yeni standartlar UFRS adıyla çıkarılmıştır.",
  "IFRS Vakfı, kuruluş tarihçesi (ifrs.org)")
q(K, "Kamu Gözetimi, Muhasebe ve Denetim Standartları Kurumu (KGK) kurulmadan önce Türkiye Muhasebe Standartlarını yayımlayan kuruluş aşağıdakilerden hangisidir?",
  "Türkiye Muhasebe Standartları Kurulu (TMSK)",
  ["Temel Eğitim ve Staj Merkezi (TESMER)", "Türkiye Muhasebe Uzmanları Derneği (TMUD)", "Bankacılık Düzenleme ve Denetleme Kurumu (BDDK)", "Türkiye Denetim Standartları Kurulu (TÜDESK)"],
  "Türkiye Muhasebe Standartlarını KGK'dan önce TMSK yayımlıyordu. 660 sayılı KHK ile bu görev KGK'ya geçmiştir.",
  "660 sayılı KHK m. 9/1-a, geçici m. 1")
q(K, "İklimle Bağlantılı Finansal Açıklamalar Görev Gücü (TCFD) hangi kuruluş tarafından oluşturulmuştur?",
  "Finansal İstikrar Kurulu (FSB)",
  ["Uluslararası Para Fonu (IMF)", "Ekonomik Kalkınma ve İş Birliği Örgütü (OECD)", "Avrupa Finansal Raporlama Danışma Grubu (EFRAG)", "Dünya Bankası (WB)"],
  "TCFD'yi 2015'te Finansal İstikrar Kurulu oluşturmuştur. Görev gücü 2023'te çalışmasını tamamlamış, açıklamaların izlenmesi IFRS Vakfına geçmiştir.",
  "TCFD, kuruluş ve kapanış duyurusu (fsb-tcfd.org)")
q(K, "Değer Raporlama Vakfının IFRS Vakfıyla birleşmesinden sonra, sektör bazlı SASB Standartlarının sorumluluğunu hangi kurul üstlenmiştir?",
  "Uluslararası Sürdürülebilirlik Standartları Kurulu (ISSB)",
  ["Uluslararası Muhasebe Standartları Kurulu (IASB)", "Finansal Muhasebe Standartları Kurulu (FASB)", "Küresel Sürdürülebilirlik Standartları Kurulu (GSSB)", "Uluslararası Denetim ve Güvence Standartları Kurulu (IAASB)"],
  "Ağustos 2022'deki birleşmeden sonra SASB Standartları ISSB'nin sorumluluğuna geçmiştir. GSSB ise GRI Standartlarını hazırlar.",
  "IFRS Vakfı, Değer Raporlama Vakfıyla birleşme duyurusu, 1/8/2022 (ifrs.org)")
q(K, "Küresel Raporlama Girişimi (GRI) Standartları ile ISSB Standartları arasındaki temel fark aşağıdakilerden hangisidir?",
  "GRI geniş paydaş kitlesini, ISSB öncelikle yatırımcıları esas alır.",
  ["GRI yatırımcıları, ISSB çalışan ve toplum gibi paydaşları esas alır.", "GRI kamu idareleri, ISSB kâr amacı gütmeyen kuruluşlar içindir.", "GRI finansal tabloları, ISSB bağımsız denetim raporunu düzenler.", "GRI Avrupa Birliği'nde, ISSB ABD'de uygulanmak üzere hazırlanmıştır."],
  "GRI, işletmenin ekonomi, çevre ve insanlar üzerindeki etkilerini geniş bir paydaş kitlesine açıklatır. ISSB ise yatırımcıların karar almak için ihtiyaç duyduğu sürdürülebilirlik bilgisine odaklanır.",
  "GRI'nın görev tanımı (globalreporting.org); ISSB'nin amaçları (ifrs.org)")
q(K, "Uluslararası Muhasebe ve Raporlama Standartları Hükûmetler Arası Uzmanlar Çalışma Grubuna (ISAR) destek veren Birleşmiş Milletler kuruluşu aşağıdakilerden hangisidir?",
  "UNCTAD", ["UNDP", "UNIDO", "UNESCO", "ILO"],
  "ISAR'ın çalışmalarını Birleşmiş Milletler Ticaret ve Kalkınma Konferansı (UNCTAD) yürütür. Grup, finansal ve finansal olmayan raporlamanın karşılaştırılabilirliğini artırmayı amaçlar.",
  "UNCTAD, ISAR sayfası (unctad.org)")
q(K, "Avrupa ülkelerindeki muhasebe meslek kuruluşlarını bir araya getiren ve önceki adı Avrupa Muhasebeciler Federasyonu (FEE) olan kuruluş aşağıdakilerden hangisidir?",
  "Accountancy Europe",
  ["Avrupa Finansal Raporlama Danışma Grubu", "Avrupa Menkul Kıymetler ve Piyasalar Otoritesi", "Avrupa Muhasebe Akademisyenleri Birliği", "Akdeniz Uzman Muhasebeciler Federasyonu"],
  "FEE, 2016'da Accountancy Europe adını almıştır. Üyeleri Avrupa ülkelerinin muhasebe ve denetim meslek kuruluşlarıdır.",
  "Accountancy Europe, üyeler ve kurumsal bilgi (accountancyeurope.eu)")
q(K, "Uluslararası Muhasebeciler Federasyonu (IFAC) ile ilgili aşağıdakilerden hangisi yanlıştır?",
  "Üyeleri, devletlerin maliye bakanlıklarıdır.",
  ["Merkezi New York'tadır.", "Kamu yararını gözeterek mesleğin gelişimini destekler.", "Türkiye'den birden fazla üyesi vardır.", "Üyelik Yükümlülükleri Bildirileri (SMO) yayımlar."],
  "IFAC'ın üyeleri ulusal muhasebe meslek kuruluşlarıdır; maliye bakanlıkları değildir. Federasyonun merkezi New York'tadır ve Türkiye'den iki meslek kuruluşu üyedir.",
  "IFAC, üyelik ve Türkiye ülke profili (ifac.org)")
q(K, "Payları borsada işlem gören ortaklıkların finansal raporlarını kamuya açıklama usul ve sürelerini düzenleyen kurum aşağıdakilerden hangisidir?",
  "Sermaye Piyasası Kurulu (SPK)",
  ["Kamu Gözetimi, Muhasebe ve Denetim Standartları Kurumu (KGK)", "Bankacılık Düzenleme ve Denetleme Kurumu (BDDK)", "Gelir İdaresi Başkanlığı (GİB)", "Türkiye Odalar ve Borsalar Birliği (TOBB)"],
  "Halka açık ortaklıkların finansal raporlarının ilanına ilişkin esasları SPK düzenler. KGK ise raporların hazırlanmasında uygulanan muhasebe standartlarını yayımlar.",
  "6362 sayılı Kanun m. 14; SPK II-14.1 sayılı Tebliğ")
q(K, "ISACA tarafından geliştirilen, işletmelerde bilgi teknolojilerinin yönetişimi ve kontrolü için kullanılan çerçeve aşağıdakilerden hangisidir?",
  "COBIT", ["XBRL", "UFRS", "GRI", "BOBİ FRS"],
  "COBIT, bilgi teknolojilerinin yönetişimi ve kontrol hedefleri için ISACA'nın geliştirdiği çerçevedir. XBRL bir raporlama dili, öteki seçenekler ise raporlama standartlarıdır.",
  "ISACA, COBIT çerçevesi (isaca.org)")
q(K, "IAASB ile IESBA'nın standart belirleme sürecini kamu yararı açısından gözeten kuruluş aşağıdakilerden hangisidir?",
  "Kamu Yararı Gözetim Kurulu (PIOB)",
  ["Finansal İstikrar Kurulu (FSB)", "Halka Açık Şirketler Muhasebe Gözetim Kurulu (PCAOB)", "Finansal Muhasebe Vakfı (FAF)", "Avrupa Menkul Kıymetler ve Piyasalar Otoritesi (ESMA)"],
  "PIOB, denetim ve etik standartlarının belirlenme sürecini kamu yararı açısından gözetir. PCAOB ise ABD'deki halka açık şirketlerin denetimini gözeten kuruluştur.",
  "Uluslararası Etik ve Denetim Vakfı, yönetim yapısı (ethicsandaudit.org)")
q(K, "Uluslararası Muhasebe Eğitimi Paneli (IPAE), muhasebe mesleğine giriş eğitimi ve sürekli gelişim konularında hangi kuruluş bünyesinde çalışır?",
  "IFAC", ["IASB", "EFRAG", "IFIAR", "UNCTAD"],
  "Uluslararası eğitim standartlarının sorumluluğu, Eğitim Standartları Kurulunun (IAESB) çalışmaları sona erince IFAC'a geçmiştir. Panel, bu alanda IFAC'a danışmanlık yapar.",
  "IFAC, muhasebe eğitimi çalışmaları (ifac.org)")


def paket() -> list[dict]:
    assert len(M) == len(K) == 30
    r = random.Random(20261226)
    m, k = M[:], K[:]
    r.shuffle(m), r.shuffle(k)
    sira = []
    for i in range(3):
        blok = m[i * 10:i * 10 + 10] + k[i * 10:i * 10 + 10]
        r.shuffle(blok)
        sira += blok
    sabit = {i: "ABCDE"[s["d"].index(s["correct"])] for i, s in enumerate(sira) if s["sabit"]}
    while True:  # dengeli karışım: her harf 12 kez, üçlü tekrar yok
        havuz = [h for h in "ABCDE" for _ in range(12)]
        for h in sabit.values():
            havuz.remove(h)
        r.shuffle(havuz)
        harf = [sabit[i] if i in sabit else havuz.pop() for i in range(60)]
        if all(len(set(harf[i:i + 3])) > 1 for i in range(58)):
            break
    out = []
    for i, s in enumerate(sira):
        if s["sabit"]:
            o = dict(zip("ABCDE", s["d"]))
        else:
            d = s["d"][:]
            r.shuffle(d)
            o = {h: s["correct"] if h == harf[i] else d.pop() for h in "ABCDE"}
        assert len(set(o.values())) == 5 and o[harf[i]] == s["correct"], s["stem"][:50]
        out.append({
            "id": f"{ONEK}{i + 1:04d}", "ders": DERS, "konu": KONU, "stem": s["stem"],
            "options": o, "answer": harf[i], "solution": s["why"],
            "source": {"kind": "generated", "styleRef": STYLE_REF, "legislationRef": s["ref"]},
            "validYear": 2026, "mockExamId": None,
        })
    assert len({x["stem"] for x in out}) == 60
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true")
    g.add_argument("--write", action="store_true")
    args = ap.parse_args()
    metin = json.dumps(paket(), ensure_ascii=False, indent=2) + "\n"
    for yol in (ROOT / RELATIVE_PATH, APP_ROOT / RELATIVE_PATH):
        if args.write:
            yol.write_text(metin, encoding="utf-8")
        elif not yol.exists() or yol.read_text(encoding="utf-8") != metin:
            print(f"Eşleşmiyor: {yol}")
            return 1
    print("60 soru (Muhasebe Bilgi Sistemi ve Kuruluşlar) iki depoda doğrulandı.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
