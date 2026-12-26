#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Meslek Orgutu ve Disiplin — YAPISAL kalibrasyon (kalip kok -> kural uygulamasi).

Hukuk ailesi yapisal kalibrasyon turu. Paketin 60 sorusunun TAMAMI yeniden
yazildi. tools/sgs/yapisal_pipeline.py ile uretildi.

Agustos yapisal kalibrasyonundaki olay tabanli 60 soru korunarak onarildi: genisletilmis ELEME_ISARETI olcutune gore 57 mutlak ifadeli sik ayni dogruluk degerini koruyacak bicimde yeniden yazildi; gerekce tasiyan 12 dogru sik kisaltildi. Kor ogrenci %33 -> %25.

IKI KAPI: §5 boy (beraberlik + oncul secicileri DAHIL) · §1 bilissel duzey
(60'lik pakette duzey 0 <=6, duzey 0+1 <=24, duzey 2 >=24, duzey 3 >=12).

Dayanak: 3568 sayili Kanun · Disiplin Yonetmeligi · Anayasa md. 125, 129, 135 · 2577 sayili IYUK
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
APP_ROOT = ROOT.parent / "smmm_sgs_pratik" / "assets"
RELATIVE_PATH = "content/meslek_hukuku/meslek_orgutu_disiplin.json"
STYLE_REF = 'SGS Meslek Hukuku (gercek sinav yapisina kalibre: olay + kural uygulamasi)'
ONEK = "mh-orgut-gen-"


def patch(stem, options, answer, solution, ref='3568 sayili SMMM ve YMM Kanunu'):
    return {
        "stem": stem, "options": options, "answer": answer, "solution": solution,
        "source": {"kind": "generated", "styleRef": STYLE_REF,
                   "legislationRef": ref},
        "validYear": 2026, "mockExamId": None,
    }


_PATCHES = {
    # düzey 2
    '0001': patch(
        'Bir yeminli mali müşavir, kardeşinin ortak olduğu bir firmanın işlerine bakmıştır. Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, bu eylem kural olarak aşağıdaki cezalardan hangisini gerektirir?',
        {
            'A': 'Uyarma',
            'B': 'Kınama',
            'C': 'Geçici olarak mesleki faaliyetten alıkoyma',
            'D': 'Yeminli sıfatını kaldırma',
            'E': 'Meslekten çıkarma',
        },
        'B',
        'Disiplin Yönetmeliği md. 6/c: Yeminli mali müşavirin; kendisinin, eşinin, usul ve füruunun ve üçüncü dereceye kadar (bu derece dâhil) hısımlarının ortak veya yönetiminde olduğu firmaların işlerine bakması KINAMA cezasını gerektirir. Kardeş ikinci derece kan hısmıdır.',
        ref='Disiplin Yönetmeliği md. 6',
    ),
    # düzey 2
    '0002': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, Birlik Yönetim Kuruluyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Başkanı, serbest muhasebeci mali müşavir üyeler arasından seçilir',
            'B': 'Başkanı, Birliğin hukuki temsilcisidir',
            'C': 'Üyelerinden beşinin yeminli mali müşavir olması zorunludur',
            'D': 'Üyeleri, Birlik Genel Kurulu üyeleri arasından üç yıl için seçilir',
            'E': 'Dokuz asıl ve dokuz yedek üyeden oluşur',
        },
        'A',
        '3568 md. 35: Birlik Yönetim Kurulu Başkanı, en az beş yıl süreyle YEMİNLİ MALİ MÜŞAVİRLİK yapmış olanlar arasından seçilir ve Birliğin hukuki temsilcisidir. Kurul, Genel Kurul üyeleri arasından üç yıl için seçilen dokuz asıl ve dokuz yedek üyeden oluşur; beş üyenin yeminli mali müşavir olması zorunludur.',
        ref='3568 sayılı Kanun md. 35',
    ),
    # düzey 1
    '0003': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, aşağıdakilerden hangisi Birlik Yönetim Kurulunun görevlerinden biri değildir?',
        {
            'A': 'Kanun gereği yapılması gereken sınavları yapmak',
            'B': 'Asgari ücret tarifelerini Bakanlığın tasdikine sunmak',
            'C': 'Uyulması mecburi mesleki kararları almak',
            'D': 'Mesleki ruhsatları vermek',
            'E': 'Birlik bütçesini yapmak ve uygulamak',
        },
        'C',
        '3568 md. 33/f: Uyulması mecburi mesleki kararları almak BİRLİK GENEL KURULUNUN görevidir. Bütçeyi yapmak ve uygulamak (d), asgari ücret tarifelerini tasdike sunmak (f), sınavları yapmak (g) ve mesleki ruhsatları vermek (h) Birlik Yönetim Kurulunun görevleridir (md. 36).',
        ref='3568 sayılı Kanun md. 33, 36',
    ),
    # düzey 1
    '0004': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, oda disiplin kurulu kararlarına itirazla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Bildirimden itibaren 15 gün içinde Birlik Yönetim Kuruluna itiraz edilebilir',
            'B': 'Bildirimden itibaren 30 gün içinde oda yönetim kuruluna itiraz edilebilir',
            'C': 'Bildirimden itibaren 15 gün içinde Birlik Disiplin Kuruluna itiraz edilebilir',
            'D': 'Bildirimden itibaren 30 gün içinde Birlik Disiplin Kuruluna itiraz edilebilir',
            'E': 'Bildirimden itibaren 30 gün içinde Birlik Yönetim Kuruluna itiraz edilebilir',
        },
        'D',
        'Disiplin Yönetmeliği md. 28: Oda disiplin kurulunun kararlarına karşı ilgililer, bildirim tarihinden itibaren 30 GÜN içinde, oda aracılığıyla veya doğrudan BİRLİK DİSİPLİN KURULUNA itiraz edebilir. Aynı süre ve merci 3568 sayılı Kanun md. 25’te de yer alır.',
        ref='Disiplin Yönetmeliği md. 28; 3568 sayılı Kanun md. 25',
    ),
    # düzey 2
    '0005': patch(
        'Bir yeminli mali müşavir hakkında yeminli sıfatının kaldırılması cezası uygulanmıştır. Buna göre bu ceza bakımından aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Ceza, yeminli mali müşavirlere uygulanabilen bir disiplin cezasıdır',
            'B': 'Ceza sonucunda YMM unvanı kaybedilir',
            'C': 'Cezayla birlikte tasdik yetkisi de sona erer',
            'D': "Ceza, 3568 sayılı Kanun'da sayılan disiplin cezalarındandır",
            'E': 'Ceza tasdik yetkisini belirli bir süre için durdurur',
        },
        'E',
        '3568 md. 48: yeminli sıfatının kaldırılması cezası, niteliği gereği yeminli mali müşavirlere uygulanabilir; meslek mensubu YMM unvanını ve buna bağlı tasdik yetkisini kalıcı olarak kaybeder. Belirli bir süre için faaliyeti durduran ceza ise geçici olarak meslekî faaliyetten alıkoymadır.',
    ),
    # düzey 3
    '0006': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, oda disiplin kurulunun toplanması ve karar almasıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'En az üç üyenin hazır bulunmasıyla toplanır',
            'B': 'Oylarda eşitlik olursa meslek mensubu lehine karar verilmiş sayılır',
            'C': 'Süresi dolan üyesi yeniden seçilemez',
            'D': 'Başkanını oda genel kurulu seçer',
            'E': 'Kararlarını, toplantıya katılanların salt çoğunluğuyla verir',
        },
        'A',
        '3568 md. 25: Oda disiplin kurulu EN AZ ÜÇ KİŞİNİN hazır bulunmasıyla toplanır ve üye tam sayısının salt çoğunluğuyla karar verir; eşitlikte başkanın bulunduğu taraf üstün tutulur. Başkanı üyeler kendi aralarından seçer ve süresi dolan üye yeniden seçilebilir.',
        ref='3568 sayılı Kanun md. 25',
    ),
    # düzey 2
    '0007': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, oda disiplin kurulu kararlarının kesinleşmesiyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Birlik Disiplin Kurulunun itiraz üzerine verdiği karara karşı idari yargıya başvurulabilir',
            'B': 'Oda disiplin kurulu kararlarına yapılan itirazlar, Birlik Disiplin Kurulunca incelenir',
            'C': 'Birlik Disiplin Kurulu, yeniden inceleme gerekmeyen hâllerde esas hakkında karar verebilir',
            'D': 'Oda disiplin kurulu kararına itirazın reddi, Bakanlık onayı aranmaksızın kesinleşir',
            'E': 'Süresinde itiraz edilmeyen oda disiplin kurulu kararı, sürenin geçmesiyle kendiliğinden kesinleşir',
        },
        'D',
        'Disiplin Yönetmeliği md. 29 ve 3568 sayılı Kanun md. 38: Birlik Disiplin Kurulunun, oda disiplin kurulu kararlarına yapılan itirazların REDDİNE ait kararları Hazine ve Maliye Bakanlığının ONAYI ile kesinleşir. Süresinde itiraz edilmeyen kararlar kendiliğinden kesinleşir; itiraz üzerine verilen karara karşı ilgililer idari yargıya başvurabilir. Birlik Disiplin Kurulu, yeniden inceleme gerektirmeyen hâllerde uygun görmediği kararı kaldırıp esas hakkında karar verebilir (md. 28).',
        ref='Disiplin Yönetmeliği md. 28, 29; 3568 sayılı Kanun md. 38',
    ),
    # düzey 2
    '0008': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, aşağıdakilerden hangisi disiplin cezasını gerektiren hâllerden biri değildir?',
        {
            'A': 'Sosyal sorumluluk hükümlerine uymaması',
            'B': 'Meslek mensubunun bir anonim şirketin payını satın alması',
            'C': 'Sahip olmadığı bir unvanı kullanması',
            'D': 'Başka bir meslek mensubu hakkında asılsız şikâyette bulunması',
            'E': 'Zorunlu olduğu hâlde yazılı hizmet sözleşmesi yapmadan iş kabul etmesi',
        },
        'B',
        'Zorunlu olduğu hâlde yazılı sözleşme yapmadan iş kabulü (md. 6/d), asılsız şikâyet (md. 6/v) ve sahip olunmayan unvanın kullanılması (md. 6/b) kınama; sosyal sorumluluk hükümlerine uyulmaması (md. 5/g) uyarma cezasını gerektirir. ANONİM ŞİRKETE ORTAK OLMAK ise meslekle bağdaşan işlerdendir (Çalışma Usul Yönetmeliği md. 47/b).',
        ref='Disiplin Yönetmeliği md. 5, 6; Çalışma Usul ve Esasları Hakkında Yönetmelik md. 47',
    ),
    # düzey 2
    '0009': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, aşağıdakilerden hangisi meslekten çıkarma cezasını gerektirir?',
        {
            'A': 'Reklam yasağına uyulmaması',
            'B': 'Mesleği yapması yasaklanmış kişilerle mevzuata aykırı iş birliği yapılması',
            'C': 'Ticari faaliyet yasağına uyulmaması',
            'D': 'Çalışanlar listesine kaydolmadan unvan kullanılarak faaliyette bulunulması',
            'E': 'Meslek ruhsatnamesinin bir başkasına kullandırılması',
        },
        'E',
        'Disiplin Yönetmeliği md. 9/d ve 3568 sayılı Kanun md. 48: Meslek ruhsatnamesinin bir başkasına KULLANDIRILMASI meslekten çıkarma cezasını gerektirir. Yasaklılarla iş birliği (md. 7/c) ve ticari faaliyet (md. 7/e) geçici alıkoyma; listeye kaydolmadan faaliyet (md. 6/i) ve reklam yasağına uymama (md. 6/f) kınama cezasını gerektirir.',
        ref='Disiplin Yönetmeliği md. 6, 7, 9; 3568 sayılı Kanun md. 48',
    ),
    # düzey 2
    '0010': patch(
        'Bir serbest muhasebeci mali müşavirler odasının 3.200 üyesi vardır. 3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, bu odanın yönetim kurulu kaç asıl üyeden oluşur?',
        {
            'A': 'Üç',
            'B': 'Beş',
            'C': 'Yedi',
            'D': 'Dokuz',
            'E': 'On bir',
        },
        'C',
        '3568 md. 21: Oda yönetim kurulu, üye sayısı binin altında olan odalarda beş, bin ile beş bin arasında olan odalarda YEDİ, beş bini aşan odalarda dokuz asıl üyeden oluşur. 3.200 üyeli odada asıl üye sayısı yedidir.',
        ref='3568 sayılı Kanun md. 21',
    ),
    # düzey 3
    '0011': patch(
        'Bir meslek mensubu, üst üste iki seçim döneminde oda yönetim kurulu başkanlığına seçilmiştir. 3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, izleyen dönemlerdeki seçimlerle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Üçüncü seçim döneminde de başkanlığa seçilebilir',
            'B': 'Sonraki dönemlerde yönetim kurulu üyeliğine bir daha seçilemez',
            'C': 'Aradan bir seçim dönemi geçmedikçe yönetim kurulu üyeliğine seçilemez',
            'D': 'Yönetim kurulu üyeliğine seçilebilir, ancak başkanlığa seçilemez',
            'E': 'Aradan iki seçim dönemi geçmedikçe yönetim kurulu üyeliğine seçilemez',
        },
        'E',
        '3568 md. 22: Odalarda üst üste iki seçim döneminde iki defa yönetim kurulu başkanlığına seçilmiş olanlar, aradan İKİ SEÇİM DÖNEMİ geçmedikçe yönetim kurulu ÜYELİĞİNE seçilemez. Yasak yalnız başkanlığı değil üyeliği de kapsar; iki seçim dönemi geçince sona erer.',
        ref='3568 sayılı Kanun md. 22',
    ),
    # düzey 2
    '0012': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, disiplin kurulunun tedbir niteliğinde geçici olarak mesleki faaliyetten alıkoyma kararına karşı başvuru yoluyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Karar kesindir ve karara karşı yargı yolu kapalıdır',
            'B': 'Karar kesindir, ancak karara karşı idari yargıya başvurulabilir',
            'C': 'Karara karşı Birlik Disiplin Kuruluna itiraz edilebilir',
            'D': 'Karara karşı asliye hukuk mahkemesinde dava açılabilir',
            'E': 'Karara karşı oda yönetim kuruluna itiraz edilebilir',
        },
        'B',
        'Disiplin Yönetmeliği md. 30: Disiplin kurullarının tedbir niteliğinde geçici olarak mesleki faaliyetten alıkoymaya ilişkin kararları KESİNDİR; ilgililer bu kararlara karşı İDARİ YARGI mercilerine başvurabilir.',
        ref='Disiplin Yönetmeliği md. 30',
    ),
    # düzey 3
    '0013': patch(
        'Bir meslek mensubu, beş yıllık dönem içinde iki defa geçici olarak mesleki faaliyetten alıkoyma cezası almış ve ardından aynı cezayı gerektiren eylemi yeniden işlemiştir. 3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, bu meslek mensubuna aşağıdaki cezalardan hangisi uygulanır?',
        {
            'A': 'Meslekten çıkarma',
            'B': 'Yeminli sıfatını kaldırma',
            'C': 'Geçici olarak mesleki faaliyetten alıkoyma',
            'D': 'Kınama',
            'E': 'Uyarma',
        },
        'A',
        '3568 md. 48: Beş yıllık dönem içinde iki defa mesleki faaliyetten alıkoyma cezası aldıktan sonra bu cezayı gerektiren fiili yeniden işleyenler hakkında MESLEKTEN ÇIKARMA cezası uygulanır. Aynı kural Disiplin Yönetmeliği md. 9/a’da da yer alır.',
        ref='3568 sayılı Kanun md. 48; Disiplin Yönetmeliği md. 9',
    ),
    # düzey 1
    '0014': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, odaların kuruluşuyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Serbest muhasebeci mali müşavirler ile yeminli mali müşavirler aynı odada örgütlenir',
            'B': 'Odalar, kuruluşlarının Resmî Gazete’de ilan edilmesiyle tüzel kişilik kazanır',
            'C': 'İl merkezinde oda kurulması için bölgede kendi mesleğinden en az 100 meslek mensubu bulunmalıdır',
            'D': 'İl merkezinde oda kurulması için bölgede kendi mesleğinden en az 250 meslek mensubu bulunmalıdır',
            'E': 'Oda kurulamayan yerin en yakın odaya bağlanmasına Hazine ve Maliye Bakanlığı karar verir',
        },
        'D',
        '3568 md. 14 ve 15: İki mesleğin odaları ayrı ayrı kurulur. İl merkezinde oda için bölgede en az 250 MESLEK MENSUBU bulunması gerekir; büyükşehir sınırları dışındaki ilçelerde de 250 meslek mensubu aranır ve buna ek olarak en az 100 meslek mensubunun yazılı başvurusu gerekir. Oda kurulamayan yerlerin en yakın odaya bağlanmasına Birlik karar verir. Odalar, kuruluşlarını Birlik aracılığıyla Bakanlığa bildirmekle tüzel kişilik kazanır.',
        ref='3568 sayılı Kanun md. 14, 15',
    ),
    # düzey 2
    '0015': patch(
        'Oda disiplin kurulunun kararı, meslek mensubuna 6 Nisan 2026’da bildirilmiştir. Meslek mensubu itiraz dilekçesini 5 Mayıs 2026’da postaya vermiş, dilekçe 8 Mayıs 2026’da kurum evrakına girmiştir. Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, itirazın tarihi ve süresiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': '8 Mayıs 2026’da yapılmış sayılır ve süresi geçmiştir',
            'B': '6 Mayıs 2026’da yapılmış sayılır ve süresindedir',
            'C': '5 Mayıs 2026’da yapılmış sayılır ve süresindedir',
            'D': '8 Mayıs 2026’da yapılmış sayılır ve süresindedir',
            'E': '5 Mayıs 2026’da yapılmış sayılır ve süresi geçmiştir',
        },
        'A',
        'Disiplin Yönetmeliği md. 28: İtiraz süresi bildirimden itibaren 30 gündür; 6 Nisan 2026’da bildirilen karar için süre 6 Mayıs 2026’da dolar. 14.01.2026 değişikliğine göre postayla yapılan itirazda dilekçenin KURUM EVRAKINA GİRDİĞİ TARİH itiraz tarihidir. 8 Mayıs’ta evraka giren itiraz süresinde değildir.',
        ref='Disiplin Yönetmeliği md. 28',
    ),
    # düzey 2
    '0016': patch(
        'Bir meslek mensubu hakkında, disiplin kovuşturmasına konu eylemi nedeniyle ceza davası da açılmıştır. Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, bu durumda aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Disiplin kovuşturması, ceza davasının sonuna kadar bekletilebilir',
            'B': 'Disiplin kovuşturması, ceza davasının açılmasıyla kendiliğinden düşer',
            'C': 'Disiplin kovuşturmasının, ceza davasının sonuna kadar bekletilmesi zorunludur',
            'D': 'Disiplin kurulu, ceza davası sürerken tedbiren mesleki faaliyetten alıkoyma kararı veremez',
            'E': 'Disiplin kovuşturması bekletilirse, kurulun karar verme süresi işlemeye devam eder',
        },
        'A',
        'Disiplin Yönetmeliği md. 30: 14.01.2026 değişikliğiyle “bekletilir” ibaresi “BEKLETİLEBİLİR” olmuştur; bekletme zorunlu değildir. Ceza kovuşturması disiplin işlemlerine engel oluşturmaz, bekletme hâlinde kurulun karar verme süresi durur ve koşulları varsa tedbir niteliğinde geçici alıkoyma kararı verilebilir.',
        ref='Disiplin Yönetmeliği md. 30',
    ),
    # düzey 3
    '0017': patch(
        'Meslek örgütü ve disiplin ile ilgili aşağıdaki ifadelerden hangileri doğrudur? I. Disiplin cezaları uyarma, kınama, geçici olarak faaliyetten alıkoyma, yeminli sıfatını kaldırma ve meslekten çıkarmadır. II. Mecburi meslek kararları meslek mensuplarını bağlar. III. Meslek kuruluşları kuruluş amaçları dışında faaliyet gösteremez.',
        {
            'A': 'II ve III',
            'B': 'Yalnız I',
            'C': 'I, II ve III',
            'D': 'I ve III',
            'E': 'I ve II',
        },
        'C',
        'Üç ifade de doğrudur. 3568 md. 48 disiplin cezalarını sayar, md. 33 mecburi meslek kararlarının bağlayıcılığını düzenler, Anayasa md. 135 ise meslek kuruluşlarının kuruluş amaçları dışında faaliyet gösteremeyeceğini öngörür.',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 2
    '0018': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, odalar yıl sonu itibarıyla üyelerine ilişkin olarak Bakanlıkça talep edilen bilgileri en geç ne zamana kadar bildirir?',
        {
            'A': 'Aralık ayı sonuna kadar',
            'B': 'Ocak ayı sonuna kadar',
            'C': 'Şubat ayı sonuna kadar',
            'D': 'Mart ayı sonuna kadar',
            'E': 'Nisan ayı sonuna kadar',
        },
        'B',
        '3568 md. 41: Odalar, her yıl sonu itibarıyla mevcut üyelerine ilişkin Maliye Bakanlığınca talep edilecek bilgileri OCAK AYI SONUNA kadar bildirmekle yükümlüdür.',
        ref='3568 sayılı Kanun md. 41',
    ),
    # düzey 2
    '0019': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, aşağıdakilerden hangisi oda yönetim kurulunun görevlerinden biridir?',
        {
            'A': 'Birlik temsilcilerini seçmek',
            'B': 'Disiplin kurulu üyelerini seçmek',
            'C': 'Bütçeyi ve kesin hesapları tasdik etmek',
            'D': 'Odanın işlem ve hesaplarını denetlemek',
            'E': 'Odanın bütçe teklifini düzenlemek',
        },
        'E',
        '3568 md. 23: Bütçe teklifini düzenleyip genel kurulun onayına sunmak ODA YÖNETİM KURULUNUN görevidir. Bütçe ve kesin hesapları tasdik etmek ile Birlik temsilcilerini ve disiplin kurulu üyelerini seçmek genel kurulun (md. 19), işlem ve hesapları denetlemek denetleme kurulunun (md. 27) görevidir.',
        ref='3568 sayılı Kanun md. 19, 23, 27',
    ),
    # düzey 1
    '0020': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, disiplin kurullarının takdir hakkı ve tekerrürle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Gerekçesi kararda belirtilerek kınama yerine uyarma cezası verilebilir',
            'B': 'Gerekçesi kararda belirtilerek bir derece ağır ceza verilebilir',
            'C': 'Gerekçesi kararda belirtilerek geçici alıkoyma yerine kınama cezası verilebilir',
            'D': 'Uyarma cezası, bir derece hafif ceza takdir edilerek ortadan kaldırılabilir',
            'E': 'Üç yıl içinde aynı cezayı gerektiren yeni eylem için daha ağır ceza uygulanabilir',
        },
        'D',
        'Disiplin Yönetmeliği md. 11: Disiplin kurulları gerekçesini belirterek bir derece ağır veya hafif ceza verebilir; ancak UYARMA CEZASI bu yolla ORTADAN KALDIRILAMAZ. Üç yıl içinde aynı cezayı gerektiren yeni eylemde daha ağır ceza uygulanabilir. Kınama yerine uyarma, geçici alıkoyma yerine kınama verilmesi bir derece hafif cezadır.',
        ref='Disiplin Yönetmeliği md. 11',
    ),
    # düzey 2
    '0021': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, meslek mensuplarının odaya üyeliğiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Üyelik zorunluluğu, şirket kurarak çalışanlar için öngörülmüştür',
            'B': 'Mesleki ruhsatın alınması, odaya üyelik yerine geçer',
            'C': 'Mesleki faaliyete başlayanlar bir yıl içinde odaya üye olur',
            'D': 'Yeminli mali müşavirler oda yerine doğrudan Birliğe üye olur',
            'E': 'Odaya üye olmayan meslek mensupları mesleki faaliyette bulunamaz',
        },
        'E',
        '3568 md. 15: Odalara ÜYE OLMAYAN meslek mensupları mesleki faaliyette BULUNAMAZ. Kural iki unvan için de geçerlidir; ruhsat almak üyelik yerine geçmez ve çalışma biçimine göre bir ayrım yapılmamıştır.',
        ref='3568 sayılı Kanun md. 15',
    ),
    # düzey 1
    '0022': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, oda yönetim kurulunun toplantılarıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Normal olarak üç ayda bir toplanır',
            'B': 'Kararlar, toplantıya katılanların salt çoğunluğuyla alınır',
            'C': 'Oylarda eşitlik hâlinde başkanın bulunduğu taraf üstün tutulur',
            'D': 'Bir olağan toplantıya özürsüz katılmayan üye istifa etmiş sayılır',
            'E': 'Üyeler, ilgili oldukları işlerin görüşülmesine katılabilir',
        },
        'C',
        '3568 md. 24: Oda yönetim kurulu normal olarak ayda bir toplanabilir, üye tam sayısının salt çoğunluğuyla karar verir; EŞİTLİKTE BAŞKANIN BULUNDUĞU TARAF üstün tutulur. Üyeler ilgili oldukları işlerin görüşülmesine katılamaz. Ardı ardına üç olağan toplantıya özürsüz katılmayan üye istifa etmiş sayılır.',
        ref='3568 sayılı Kanun md. 24',
    ),
    # düzey 2
    '0023': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, oda ve Birlik organlarının görevlerini kanun hükümlerine uygun olarak yapıp yapmadıklarını denetlemeye aşağıdakilerden hangisi yetkilidir?',
        {
            'A': 'Hazine ve Maliye Bakanlığı',
            'B': 'Kamu Gözetimi, Muhasebe ve Denetim Standartları Kurumu',
            'C': 'Sermaye Piyasası Kurulu',
            'D': 'Yükseköğretim Kurulu',
            'E': 'Ticaret Bakanlığı',
        },
        'A',
        '3568 md. 41: Oda ve Birlik organlarının görevlerini kanun hükümlerine uygun yapıp yapmadıklarını ve mali işlemlerini denetlemeye MALİYE BAKANLIĞI (bugünkü adıyla Hazine ve Maliye Bakanlığı) yetkilidir.',
        ref='3568 sayılı Kanun md. 41',
    ),
    # düzey 2
    '0024': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, kesinleşen geçici olarak mesleki faaliyetten alıkoyma cezasıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Serbest muhasebeci mali müşavir, ceza süresince kaşesini kullanabilir',
            'B': 'Ceza, ilgili kurum ve kuruluşlara duyurulmaz',
            'C': 'Meslek mensubu, ceza süresince yeni iş kabul edebilir',
            'D': 'Ceza, kesinleşmesi beklenmeden karar tarihinde uygulanmaya başlar',
            'E': 'Ceza, Resmî Gazete’de ilan olunur',
        },
        'E',
        'Disiplin Yönetmeliği md. 12: Geçici alıkoyma, meslekten çıkarma ve yeminli sıfatını kaldırma cezaları RESMÎ GAZETE’DE İLAN OLUNUR ve ilgili kurumlara duyurulur. Ceza, kesinleştiğine ilişkin yazının tebliğini izleyen gün uygulanmaya başlar; bu dönemde iş kabul edilemez, mühür ya da kaşe kullanılamaz.',
        ref='Disiplin Yönetmeliği md. 12',
    ),
    # düzey 2
    '0025': patch(
        'I. Odalar, tüzel kişiliğe sahip kamu kurumu niteliğinde meslek kuruluşlarıdır.\nII. Odanın en yüksek organı genel kuruldur.\nIII. Odalar, genel kurul kararıyla kuruluş amaçları dışında faaliyette bulunabilir.\n\n3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, yukarıdaki ifadelerden hangileri doğrudur?',
        {
            'A': 'Yalnız I',
            'B': 'I ve III',
            'C': 'II ve III',
            'D': 'I ve II',
            'E': 'I, II ve III',
        },
        'D',
        'I doğrudur (md. 14) ve II doğrudur (md. 18). III YANLIŞ: Odalar kuruluş amaçları DIŞINDA FAALİYETTE BULUNAMAZ (md. 14); genel kurul kararı bunun istisnası değildir.',
        ref='3568 sayılı Kanun md. 14, 18',
    ),
    # düzey 2
    '0026': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, aşağıdakilerden hangisi Birliğin görevlerinden biri değildir?',
        {
            'A': 'Oda üyelerinin yıllık aidatlarını tahsil etmek',
            'B': 'Odalar arasında çıkacak mesleki anlaşmazlıkları kesin olarak çözümlemek',
            'C': 'Odaları ilgilendiren konularda yetkili mercilere görüş bildirmek',
            'D': 'Milletlerarası mesleki toplantılara katılmak',
            'E': 'Uyulması zorunlu meslek kurallarını belirlemek',
        },
        'A',
        '3568 md. 29: Odalar arasındaki anlaşmazlıkları kesin olarak çözümlemek, uyulması zorunlu meslek kurallarını belirlemek, yetkili mercilere görüş bildirmek ve milletlerarası toplantılara katılmak Birliğin görevleridir. YILLIK ÜYE AİDATLARI odaların geliridir (md. 16).',
        ref='3568 sayılı Kanun md. 16, 29',
    ),
    # düzey 3
    '0027': patch(
        'Bir disiplin dosyasında, verilebilecek cezaların ağırlığına göre sıralanması istenmiştir. Buna göre en hafiften en ağıra doğru doğru sıralama aşağıdakilerden hangisidir?',
        {
            'A': 'Kınama – uyarma – geçici olarak mesleki faaliyetten alıkoyma – meslekten çıkarma – yeminli sıfatını kaldırma',
            'B': 'Uyarma – geçici olarak mesleki faaliyetten alıkoyma – kınama – meslekten çıkarma – yeminli sıfatını kaldırma',
            'C': 'Geçici olarak mesleki faaliyetten alıkoyma – uyarma – kınama – yeminli sıfatını kaldırma – meslekten çıkarma',
            'D': 'Uyarma – kınama – meslekten çıkarma – geçici olarak mesleki faaliyetten alıkoyma – yeminli sıfatını kaldırma',
            'E': 'Uyarma – kınama – geçici olarak mesleki faaliyetten alıkoyma – yeminli sıfatını kaldırma – meslekten çıkarma',
        },
        'E',
        "3568 md. 48 cezaları hafiften ağıra şöyle sıralar: uyarma (dikkat çekme), kınama (kusurun bildirilmesi), geçici olarak meslekî faaliyetten alıkoyma (belirli süre faaliyet yasağı), yeminli sıfatının kaldırılması (YMM'ye özgü) ve meslekten çıkarma (en ağır ceza; ruhsat geri alınır).",
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 2
    '0028': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, disiplin soruşturması açılmasıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Oda yönetim kurulu, gerek gördüğünde kendiliğinden soruşturma yapabilir',
            'B': 'Birlik kurullarından birinin isteği üzerine soruşturma yapılabilir',
            'C': 'Hazine ve Maliye Bakanlığının isteği üzerine soruşturma yapılabilir',
            'D': 'Sözlü ihbar ve şikâyet üzerine soruşturma yapılamaz',
            'E': 'Şikâyet edenin kimliği ve imzası bulunmayan şikâyet işleme konulmaz',
        },
        'D',
        'Disiplin Yönetmeliği md. 17: İhbar veya şikâyet SÖZLÜ veya yazılı yapılabilir; sözlü başvuru tutanağa geçirilip imzalanır. Kimliği, adresi ve imzası bulunmayan şikâyet işleme konulmaz; oda yönetim kurulu gerek gördüğünde kendiliğinden soruşturma yapabilir. Birlik kurullarının ve Bakanlığın isteği md. 15’te sayılmıştır.',
        ref='Disiplin Yönetmeliği md. 15, 17',
    ),
    # düzey 1
    '0029': patch(
        'Bir serbest muhasebeci mali müşavir, bir kamu kurumunda çalışmaktadır. 3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, bu kişinin odaya giriş ücreti ve yıllık üye aidatıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Giriş ücretini tam, yıllık aidatı yüzde elli indirimli öder',
            'B': 'Giriş ücretini yüzde elli indirimli, yıllık aidatı tam öder',
            'C': 'Giriş ücretini de yıllık aidatı da yüzde elli indirimli öder',
            'D': 'Giriş ücretini de yıllık aidatı da ödemez',
            'E': 'Giriş ücretini de yıllık aidatı da tam öder',
        },
        'C',
        '3568 md. 16: Kamu kurum ve kuruluşlarında çalışan meslek mensupları ile mesleği fiilen icra etmeyenler, odaya GİRİŞ ÜCRETİ ve YILLIK ÜYE AİDATLARINI yüzde elli indirimli olarak öder.',
        ref='3568 sayılı Kanun md. 16',
    ),
    # düzey 3
    '0030': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, disiplin kovuşturmasının yapılmasıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Mali tatil dönemi içinde savunma istenemez',
            'B': 'Savunma süresi geçse de karar verilinceye kadar savunma dosyaya sunulabilir',
            'C': 'Duruşma, ilgili meslek mensubu istemedikçe herkese açık yapılır',
            'D': 'Savunma hakkının kullanılmaması, ayrı bir disiplin kovuşturması nedeni sayılmaz',
            'E': 'Meslek mensubunun savunması alınmadan disiplin cezası verilemez',
        },
        'C',
        'Disiplin Yönetmeliği md. 23: İnceleme kural olarak evrak üzerinde yapılır; duruşma yapılırsa GİZLİ olur. Savunma alınmadan ceza verilemez, mali tatilde savunma istenemez, süre geçse de karar verilmeden önce sunulan savunma süresinde verilmiş sayılır ve savunma hakkının kullanılmaması nedeniyle ayrıca kovuşturma yapılamaz.',
        ref='Disiplin Yönetmeliği md. 23',
    ),
    # düzey 2
    '0031': patch(
        'Bir meslek mensubu, mesleki faaliyeti sırasında disiplin cezasını gerektiren bir eylemde bulunmuş; soruşturma başlamadan meslekten ayrılmış ve oda kaydı silinmiştir. Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, bu durumda aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Oda kaydı silindiğinden hakkında soruşturma yapılamaz',
            'B': 'Hakkında soruşturma yapılabilir, ancak ceza verilemez',
            'C': 'Soruşturma yetkisi, odadan Birlik Yönetim Kuruluna geçer',
            'D': 'Hakkında soruşturma yapılabilir ve ceza verilebilir',
            'E': 'Soruşturma, yeniden odaya kaydolması hâlinde yapılabilir',
        },
        'D',
        'Disiplin Yönetmeliği md. 14: Meslek mensubunun meslekten ayrılması ve odadan kaydının silinmesi, mesleği ifa sırasındaki eylemlerinden dolayı disiplin soruşturması ve kovuşturması yapılmasına veya ceza verilmesine ENGEL DEĞİLDİR.',
        ref='Disiplin Yönetmeliği md. 14',
    ),
    # düzey 3
    '0032': patch(
        'I. İhbar ve şikâyet konusu, ivedi durumlar hariç en geç iki ay içinde incelenir.\nII. Soruşturmada bilgi alınmak üzere meslek mensubuna verilecek süre yedi günden az olamaz.\nIII. Duruşma gün ve saati, en az 15 gün önce ilgiliye bildirilir.\nIV. Tedbir niteliğinde geçici alıkoyma kararını oda yönetim kurulu verir.\n\nSerbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, yukarıdaki ifadelerden hangileri yanlıştır?',
        {
            'A': 'II ve III',
            'B': 'II ve IV',
            'C': 'I ve III',
            'D': 'I, II ve IV',
            'E': 'Yalnız II',
        },
        'B',
        'II YANLIŞ: Bilgi almak için verilecek süre 15 GÜNDEN az olamaz (md. 19). IV YANLIŞ: Tedbir niteliğinde alıkoyma, oda yönetim kurulunun isteği üzerine veya resen DİSİPLİN KURULU kararıyla uygulanır (md. 30). I (md. 18) ve III (md. 23) doğrudur.',
        ref='Disiplin Yönetmeliği md. 18, 19, 23, 30',
    ),
    # düzey 2
    '0033': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, disiplin soruşturmasında zamanaşımıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Eylemin öğrenilmesinden itibaren beş yıl geçmişse kural olarak soruşturma yapılamaz',
            'B': 'Eylem için ceza kanununda daha uzun süre öngörülmüşse yine beş yıllık süre uygulanır',
            'C': 'Eylemin işlenmesinden itibaren üç yıl geçmişse kural olarak soruşturma yapılamaz',
            'D': 'Şikâyet dilekçesinin oda kayıtlarına girmesi zamanaşımını etkilemez',
            'E': 'Eylemin işlenmesinden itibaren beş yıl geçmişse kural olarak soruşturma yapılamaz',
        },
        'E',
        'Disiplin Yönetmeliği md. 14: Eylemin İŞLENMESİNDEN itibaren BEŞ YIL geçmişse soruşturma yapılamaz. Şikâyet dilekçesinin oda kayıtlarına girdiği tarihten itibaren zamanaşımı durur. Eylem aynı zamanda suçsa ve kanun daha uzun bir süre öngörmüşse o süre uygulanır.',
        ref='Disiplin Yönetmeliği md. 14',
    ),
    # düzey 2
    '0034': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, oda yönetim kurulu üyeleri hakkında bu görevleriyle ilgili yapılan şikâyetlerin oda genel kuruluna sunulmasının gerekip gerekmediğini aşağıdakilerden hangisi inceler?',
        {
            'A': 'Birlik Yönetim Kurulu',
            'B': 'Birlik Disiplin Kurulu',
            'C': 'Oda denetleme kurulu',
            'D': 'Oda disiplin kurulu',
            'E': 'Hazine ve Maliye Bakanlığı',
        },
        'A',
        'Disiplin Yönetmeliği md. 16 (14.01.2026 değişikliği): Oda yönetim ve denetleme kurulu başkan ve üyeleri hakkında görevleriyle ilgili şikâyetler, oda genel kuruluna sunulmasının gerekip gerekmediği yönünden BİRLİK YÖNETİM KURULUNCA incelenir. Genel kurul soruşturmaya karar verirse dosyaya o odanın disiplin kurulu bakar.',
        ref='Disiplin Yönetmeliği md. 16',
    ),
    # düzey 2
    '0035': patch(
        'I. Mevzuata aykırı tabela kullanılması – Uyarma\nII. Beyanname imzalama yetkisinin kasten gerçeğe aykırı olarak kullanılması – Kınama\nIII. Başka bir meslek mensubunun ad ve unvanı kullanılarak beyanname düzenlenip imzalanması – Meslekten çıkarma\n\nSerbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, yukarıdaki eylem – disiplin cezası eşleştirmelerinden hangileri doğrudur?',
        {
            'A': 'Yalnız I',
            'B': 'Yalnız II',
            'C': 'I ve III',
            'D': 'II ve III',
            'E': 'I, II ve III',
        },
        'C',
        'Disiplin Yönetmeliği: Mevzuata aykırı tabela uyarma (md. 5/e), başka meslek mensubunun ad ve unvanıyla beyanname düzenlenip imzalanması meslekten çıkarma (md. 9/e) cezasını gerektirir. II YANLIŞ: beyanname imzalama yetkisinin kasten gerçeğe aykırı kullanılması GEÇİCİ OLARAK MESLEKİ FAALİYETTEN ALIKOYMA cezasını gerektirir (md. 7/f).',
        ref='Disiplin Yönetmeliği md. 5, 7, 9',
    ),
    # düzey 1
    '0036': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, oda genel kurulunun toplanmasıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Toplantının yeri, günü, saati ve gündemi odanın resmî internet sitesinde ilan edilir',
            'B': 'Yönetim kurulu üyeleri, toplantının başkanlık divanına seçilemez',
            'C': 'İkinci toplantı, katılan üye sayısına bakılmaksızın yapılır',
            'D': 'Üyelerin beşte birinin yazılı talebi üzerine genel kurulun toplantıya çağrılması zorunludur',
            'E': 'Olağan toplantı, üç yılda bir Mayıs ayı içinde yapılır',
        },
        'C',
        '3568 md. 20: İkinci toplantıda çoğunluk aranmaz; ancak katılan üye sayısı yönetim, disiplin ve denetleme kurulları asıl üyeleri toplamının İKİ KATINDAN AŞAĞI OLAMAZ. Olağan toplantı üç yılda bir Mayısta yapılır, beşte bir üyenin talebiyle çağrı zorunludur, ilan resmî internet sitesinde yapılır ve yönetim kurulu üyeleri divana seçilemez.',
        ref='3568 sayılı Kanun md. 20',
    ),
    # düzey 2
    '0037': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, aşağıdakilerden hangisi oda genel kurulunun görevlerinden biri değildir?',
        {
            'A': 'Birliğe gönderilecek ücret tarifesini hazırlamak',
            'B': 'Birlik temsilcilerini seçmek',
            'C': 'Oda yönetim kurulunu ibra etmek',
            'D': 'Taşınmaz satın alınması için yönetim kuruluna yetki vermek',
            'E': 'Bütçeyi ve kesin hesapları tasdik etmek',
        },
        'A',
        '3568 md. 46: Ücret tarifesini hazırlayıp Birliğe göndermek her odanın YÖNETİM KURULUNUN işidir. Birlik temsilcilerini seçmek, yönetim kurulunu ibra etmek, taşınmaz işlemleri için yetki vermek ve bütçe ile kesin hesapları tasdik etmek genel kurulun görevleridir (md. 19).',
        ref='3568 sayılı Kanun md. 19, 46',
    ),
    # düzey 2
    '0038': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, aşağıdakilerden hangisi geçici olarak mesleki faaliyetten alıkoyma cezasını gerektirir?',
        {
            'A': 'Meslek ruhsatnamesinin bir başkasına kiraya verilmesi',
            'B': 'Yeminli mali müşavirin bir muhasebe bürosuna ortak olması',
            'C': 'Müşterilerden toplanan paranın kendisine mal edilmesi',
            'D': 'Başka bir meslek mensubu hakkında asılsız şikâyette bulunulması',
            'E': 'Mevzuata aykırı tabela kullanılması',
        },
        'C',
        'Disiplin Yönetmeliği md. 7/d: Müşterilerden toplanan paranın kendisine veya bir başkasına mal edilmesi GEÇİCİ ALIKOYMA cezasını gerektirir. Asılsız şikâyet (md. 6/v) ve yeminli mali müşavirin muhasebe bürosuna ortak olması (md. 6/j) kınama, mevzuata aykırı tabela (md. 5/e) uyarma, ruhsatnamenin kiraya verilmesi (md. 9/d) meslekten çıkarma cezasını gerektirir.',
        ref='Disiplin Yönetmeliği md. 5, 6, 7, 9',
    ),
    # düzey 2
    '0039': patch(
        'Bir meslek mensubu hakkında disiplin kovuşturması açılmasına yer olmadığına karar verilmiştir. Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, aynı eylemden dolayı yeniden inceleme yapılabilmesi için aşağıdakilerden hangisi gereklidir?',
        {
            'A': 'Şikâyetçinin yeniden başvurması',
            'B': 'Yeni kanıtların elde edilmesi',
            'C': 'Meslek mensubunun yazılı onay vermesi',
            'D': 'Birlik Yönetim Kurulunun izin vermesi',
            'E': 'Kararın üzerinden en az bir yıl geçmesi',
        },
        'B',
        'Disiplin Yönetmeliği md. 31: Disiplin kovuşturması açılmasına yer olmadığına ilişkin kararın konusunu oluşturan eylemlerden dolayı yeniden inceleme yapılabilmesi için YENİ KANITLARIN elde edilmesi gerekir.',
        ref='Disiplin Yönetmeliği md. 31',
    ),
    # düzey 3
    '0040': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, bir meslek mensubu hakkında yapılan soruşturma sonucunda disiplin kovuşturması açılmasına ya da açılmamasına ilk olarak aşağıdakilerden hangisi karar verir?',
        {
            'A': 'Birlik Disiplin Kurulu',
            'B': 'Birlik Yönetim Kurulu',
            'C': 'Oda genel kurulu',
            'D': 'Oda disiplin kurulu',
            'E': 'Oda yönetim kurulu',
        },
        'E',
        'Disiplin Yönetmeliği md. 15: Disiplin soruşturmasını ODA YÖNETİM KURULU yaptırır ve sonucunda kovuşturma açılıp açılmamasına karar verir. Kovuşturmayı yapmak ve ceza verilip verilmemesine karar vermek oda disiplin kurulunun görevidir (md. 22). Birlik Disiplin Kurulu, kovuşturmaya yer olmadığı kararına yapılan itirazı inceler (md. 21).',
        ref='Disiplin Yönetmeliği md. 15, 21, 22',
    ),
    # düzey 1
    '0041': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, oda yönetim kurulu disiplin soruşturmasını ihbar, şikâyet veya istek tarihinden itibaren en geç ne kadar sürede sonuçlandırır?',
        {
            'A': 'Üç ay',
            'B': 'Altı ay',
            'C': 'Dokuz ay',
            'D': 'Bir yıl',
            'E': 'İki yıl',
        },
        'B',
        'Disiplin Yönetmeliği md. 19: Yönetim kurulu soruşturmayı ihbar, şikâyet veya istek tarihinden itibaren en geç ALTI AY içinde sonuçlandırır. Bir yıllık süre, oda disiplin kurulunun kovuşturmayı sonuçlandırması içindir ve yönetim kurulu kararından itibaren işler (md. 23).',
        ref='Disiplin Yönetmeliği md. 19, 23',
    ),
    # düzey 2
    '0042': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, aşağıdakilerden hangisi odanın organlarından biri değildir?',
        {
            'A': 'Haysiyet kurulu',
            'B': 'Denetleme kurulu',
            'C': 'Disiplin kurulu',
            'D': 'Yönetim kurulu',
            'E': 'Genel kurul',
        },
        'A',
        '3568 md. 17: Odaların organları GENEL KURUL, YÖNETİM KURULU, DİSİPLİN KURULU ve DENETLEME KURULUDUR. Kanun’da haysiyet kurulu adında bir oda organı yoktur.',
        ref='3568 sayılı Kanun md. 17',
    ),
    # düzey 2
    '0043': patch(
        "3568 sayılı Kanun'a göre meslek mensuplarına verilebilecek disiplin cezaları belirlenmektedir. Buna göre aşağıdakilerden hangisi bu cezalardan biri değildir?",
        {
            'A': 'Geçici olarak mesleki faaliyetten alıkoyma',
            'B': 'Kınama cezası',
            'C': 'Uyarma cezası',
            'D': 'Meslekten çıkarma',
            'E': 'Ruhsatın süresiz olarak askıya alınması',
        },
        'E',
        "3568 md. 48: disiplin cezaları UYARMA, KINAMA, GEÇİCİ OLARAK MESLEKÎ FAALİYETTEN ALIKOYMA, YEMİNLİ SIFATINI KALDIRMA ve MESLEKTEN ÇIKARMA'dır. 'Ruhsatın süresiz askıya alınması' kanunda öngörülmüş bir disiplin cezası değildir.",
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 1
    '0044': patch(
        'Bir meslek mensubuna, mesleğin yürütülmesinde daha dikkatli davranması gerektiğinin yazıyla bildirilmesine karar verilmiştir. Buna göre uygulanan disiplin cezası aşağıdakilerden hangisidir?',
        {
            'A': 'Kınama cezası',
            'B': 'Yeminli sıfatını kaldırma',
            'C': 'Uyarma cezası',
            'D': 'Geçici olarak mesleki faaliyetten alıkoyma',
            'E': 'Meslekten çıkarma',
        },
        'C',
        '3568 md. 48: UYARMA, meslek mensubuna mesleğin yürütülmesinde daha dikkatli davranması gerektiğinin yazı ile bildirilmesidir. KINAMA ise meslek mensubuna görevinde ve davranışında kusurlu sayıldığının yazı ile bildirilmesidir; uyarmadan bir derece ağırdır.',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 2
    '0045': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, meslekten çıkarma cezasıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Mesleki sıfat saklı kalır, bir yıl süreyle faaliyette bulunulamaz',
            'B': 'Ruhsatname geri alınmaz, meslek mensubunun oda kaydı silinir',
            'C': 'Ruhsatname geri alınır, beş yıl geçince yeniden verilir',
            'D': 'Ruhsatname geri alınır ve mesleğin bir daha icrasına izin verilmez',
            'E': 'Yeminli sıfatı kaldırılır, serbest muhasebeci mali müşavir olarak çalışılabilir',
        },
        'D',
        '3568 md. 48/e: Meslekten çıkarma, ruhsatnamenin GERİ ALINARAK bir daha bu mesleği icra etmesine izin verilmemesidir. Mesleki sıfatın saklı kaldığı ceza geçici alıkoymadır (c); yeminli sıfatını kaldırma ayrı bir cezadır (d).',
        ref='3568 sayılı Kanun md. 48',
    ),
    # düzey 2
    '0046': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, oda yönetim kurulunun soruşturma sonunda verdiği disiplin kovuşturması açılması kararıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Karara karşı 30 gün içinde Birlik Yönetim Kuruluna itiraz edilebilir',
            'B': 'Karar kesindir ve dosya oda disiplin kuruluna gönderilir',
            'C': 'Karar, oda genel kurulunun onayıyla kesinleşir',
            'D': 'Karara karşı 30 gün içinde Birlik Disiplin Kuruluna itiraz edilebilir',
            'E': 'Karar kesindir ve dosya Birlik Disiplin Kuruluna gönderilir',
        },
        'B',
        'Disiplin Yönetmeliği md. 20: Oda yönetim kurulunun disiplin kovuşturması AÇILMASI kararı KESİNDİR ve soruşturma dosyası ODA DİSİPLİN KURULUNA gönderilir. 30 günlük itiraz, kovuşturmaya YER OLMADIĞINA ilişkin kararlar içindir (md. 21).',
        ref='Disiplin Yönetmeliği md. 20, 21',
    ),
    # düzey 2
    '0047': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, oda denetleme kuruluyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Odanın işlem ve hesaplarını denetleyip Birlik Denetleme Kuruluna rapor verir',
            'B': 'Üyeleri arasında en az bir Bakanlık temsilcisi bulunur',
            'C': 'Odanın işlem ve hesaplarını denetleyip yönetim kuruluna rapor verir',
            'D': 'Üyelerini, oda yönetim kurulu kendi üyeleri arasından görevlendirir',
            'E': 'Odanın işlem ve hesaplarını denetleyip genel kurula rapor verir',
        },
        'E',
        '3568 md. 27: Denetleme kurulu, üç yıl için seçilen üç üyeden oluşur; odanın işlem ve hesaplarını denetler ve bu hususta GENEL KURULA rapor verir. Üyelerini genel kurul seçer (md. 19); Kanun Bakanlık temsilcisi öngörmez.',
        ref='3568 sayılı Kanun md. 19, 27',
    ),
    # düzey 3
    '0048': patch(
        'Disiplin cezaları ile ilgili aşağıdaki ifadelerden hangileri yanlıştır? I. Uyarma, meslek mensubuna daha dikkatli davranması gerektiğinin yazıyla bildirilmesidir. II. Meslekten çıkarma cezasında meslek mensubunun ruhsatnamesi geri alınır. III. Disiplin cezasını ilk derecede Birlik disiplin kurulu verir. IV. Kesinleşen disiplin cezalarına karşı yargı yolu kapalıdır.',
        {
            'A': 'I ve II',
            'B': 'Yalnız III',
            'C': 'III ve IV',
            'D': 'I, III ve IV',
            'E': 'II ve III',
        },
        'C',
        'III YANLIŞ: disiplin cezasını ilk derecede ODA DİSİPLİN KURULU verir; Birlik disiplin kurulu itiraz merciidir. IV YANLIŞ: kesinleşen disiplin cezası idari işlem olduğundan Anayasa md. 125 ve İYUK uyarınca idari yargıda iptal davasına konu edilebilir. I ve II (md. 48) doğrudur.',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 2
    '0049': patch(
        'Bölgesinde 250 meslek mensubu bulunan ve büyükşehir belediyesi sınırları dışında kalan bir ilçede oda kurulmak istenmektedir. 3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, bunun için ilçedeki en az kaç meslek mensubunun yazılı başvurusu gerekir?',
        {
            'A': '25',
            'B': '50',
            'C': '75',
            'D': '100',
            'E': '125',
        },
        'D',
        '3568 md. 15: Bölgesi içinde 250 meslek mensubu bulunan ve büyükşehir belediyesi sınırları dışındaki ilçelerde oda kurulabilmesi için ayrıca o ilçedeki en az 100 MESLEK MENSUBUNUN yazılı başvurusu aranır.',
        ref='3568 sayılı Kanun md. 15',
    ),
    # düzey 2
    '0050': patch(
        "TÜRMOB ve odalar ile ilgili aşağıdaki ifadelerden hangileri doğrudur? I. Odaların en yetkili karar organı genel kuruldur. II. Odaların üye olduğu üst kuruluş TÜRMOB'dur. III. Mesleğin genel gözetim ve denetimi Hazine ve Maliye Bakanlığına aittir.",
        {
            'A': 'I, II ve III',
            'B': 'II ve III',
            'C': 'I ve II',
            'D': 'Yalnız I',
            'E': 'I ve III',
        },
        'A',
        "Üç ifade de doğrudur. 3568 md. 18 genel kurulu odanın en yetkili karar organı sayar, md. 28 odaların üst kuruluşu olarak TÜRMOB'u düzenler, md. 41 ise mesleğin ve meslek örgütünün genel gözetim ve denetimini Bakanlığa bırakır.",
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 3
    '0051': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, uyulması mecburi mesleki kararları almak aşağıdakilerden hangisinin görevidir?',
        {
            'A': 'Birlik Yönetim Kurulu',
            'B': 'Birlik Disiplin Kurulu',
            'C': 'Birlik Genel Kurulu',
            'D': 'Hazine ve Maliye Bakanlığı',
            'E': 'Oda genel kurulu',
        },
        'C',
        '3568 md. 33/f: Uyulması mecburi mesleki kararları almak BİRLİK GENEL KURULUNUN görevidir. Oda genel kurulu bu konuda Birliğe teklifte bulunabilir (md. 19/e). Birlik Yönetim Kurulu genel kurul kararlarını yerine getirir (md. 36/a).',
        ref='3568 sayılı Kanun md. 19, 33, 36',
    ),
    # düzey 2
    '0052': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, aşağıdakilerden hangisi uyarma cezasını gerektiren hâllerden biri değildir?',
        {
            'A': 'Adres değişikliğinin süresinde bildirilmemesi',
            'B': 'Mevzuata aykırı tabela kullanılması',
            'C': 'Sosyal sorumluluk hükümlerine uyulmaması',
            'D': 'İki kez yazıyla istenen aidat borcunun haklı gerekçe olmaksızın ödenmemesi',
            'E': 'Büro Tescil Belgesi’nin süresinde vize ettirilmemesi',
        },
        'E',
        'Disiplin Yönetmeliği md. 5: Mevzuata aykırı tabela (e), sosyal sorumluluk hükümlerine uyulmaması (g), iki kez yazıyla istenen aidatın haklı gerekçe olmaksızın ödenmemesi (h) ve adres değişikliğinin süresinde bildirilmemesi (i) uyarma cezasını gerektirir. Büro Tescil Belgesi’nin süresinde vize ettirilmemesi KINAMA cezasını gerektirir (md. 6/r).',
        ref='Disiplin Yönetmeliği md. 5, 6',
    ),
    # düzey 1
    '0053': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, aşağıdakilerden hangisi kınama cezasını gerektiren hâllerden biri değildir?',
        {
            'A': 'Ticari faaliyet yasağına uyulmaması',
            'B': 'Sahip olunmayan unvanların kullanılması',
            'C': 'Yazılı hizmet sözleşmesi yapılmadan iş kabul edilmesi',
            'D': 'Üçüncü kişilere çıkar sağlanarak iş alınması',
            'E': 'Asgari ücret tarifesinin altında iş kabul edilmesi',
        },
        'A',
        'Disiplin Yönetmeliği md. 6: Sahip olunmayan unvanın kullanılması (b), yazılı sözleşme yapılmadan iş kabulü (d), tarifenin altında iş kabulü (g) ve üçüncü kişilere çıkar sağlanarak iş alınması (u) kınama cezasını gerektirir. Ticari faaliyet yasağına uyulmaması GEÇİCİ OLARAK MESLEKİ FAALİYETTEN ALIKOYMA cezasını gerektirir (md. 7/e).',
        ref='Disiplin Yönetmeliği md. 6, 7',
    ),
    # düzey 2
    '0054': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, Birlik Disiplin Kuruluyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Süresi dolan üyesi yeniden seçilebilir',
            'B': 'Asıl üyelerinin tamamının yeminli mali müşavir olması zorunludur',
            'C': 'Üyeleri üç yıl için seçilir',
            'D': 'Beş asıl ve beş yedek üyeden oluşur',
            'E': 'Oda disiplin kurulu kararlarına yapılan itirazları inceler',
        },
        'B',
        '3568 md. 38: Birlik Disiplin Kurulu, üç yıl için seçilen beş asıl ve beş yedek üyeden oluşur. Asıl üyelerin ÜÇÜNÜN yeminli mali müşavir olması mecburidir; genel kurulda bu sayıda yeminli mali müşavir yoksa bulunanlarla yetinilir. Kurul, oda disiplin kurullarının kararlarına yapılan itirazları inceler.',
        ref='3568 sayılı Kanun md. 38',
    ),
    # düzey 2
    '0055': patch(
        'I. Üye sayısı 50’den fazla olan odalarda disiplin kurulu beş üyeden oluşur.\nII. Oda denetleme kurulu üç üyeden oluşur.\nIII. Oda yönetim kurulu başkanını Birlik Yönetim Kurulu atar.\n\n3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, yukarıdaki ifadelerden hangileri doğrudur?',
        {
            'A': 'Yalnız I',
            'B': 'I ve III',
            'C': 'II ve III',
            'D': 'I ve II',
            'E': 'I, II ve III',
        },
        'D',
        'I doğrudur (md. 25) ve II doğrudur (md. 27). III YANLIŞ: Oda yönetim kurulu başkanını, kurul KENDİ ÜYELERİ ARASINDAN gizli oyla seçer (md. 21).',
        ref='3568 sayılı Kanun md. 21, 25, 27',
    ),
    # düzey 3
    '0056': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, hakkındaki altı aylık geçici olarak mesleki faaliyetten alıkoyma cezası kesinleşen serbest muhasebeci mali müşavirin elindeki işlerle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Elindeki işleri ceza süresince yürütebilir, ancak yeni iş kabul edemez',
            'B': 'Elindeki işleri, cezanın kesinleşmesinden itibaren 60 gün içinde bağlı olduğu odaya teslim eder',
            'C': 'Elindeki işleri, cezanın kesinleşmesinden itibaren 60 gün içinde kendi seçtiği bir meslek mensubuna devreder',
            'D': 'Elindeki işleri, cezanın kesinleşmesinden itibaren 30 gün içinde Birliğe teslim eder',
            'E': 'Elindeki defter ve belgeleri, ceza süresi doluncaya kadar bürosunda saklar',
        },
        'B',
        'Disiplin Yönetmeliği md. 12: Bu cezayı alan meslek mensubu elindeki işlerini, cezanın kesinleşme tarihinden itibaren 60 gün içinde bağlı bulunduğu odaya teslim eder. Oda, iş veya defter ve belgeleri iş sahiplerine geri verir; iş sahibi isterse bunlar oda yönetim kurulunun görevlendireceği bir meslek mensubuna teslim edilir. İşlerin devredileceği kişiyi ceza alan meslek mensubu seçmez. Ceza kesinleştikten sonra iş kabul edilemez, kaşe kullanılamaz.',
        ref='Disiplin Yönetmeliği md. 12',
    ),
    # düzey 2
    '0057': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, Birlik Genel Kurulunu oluşturan temsilcilerin seçimiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Temsilci olarak görev yapanlar, izleyen dönemde yeniden seçilemez',
            'B': 'Her oda, üye sayısına bakılmaksızın eşit sayıda temsilci seçer',
            'C': 'Temsilcileri, oda yönetim kurulları kendi üyeleri arasından belirler',
            'D': 'Temsilciler, her odanın olağan genel kurulunda iki yıl için seçilir',
            'E': 'Her oda, üç temsilciye ek olarak üyelerinin 1/75’i oranında temsilci seçer',
        },
        'E',
        '3568 md. 32: Her oda, üye sayısına bağlı olmaksızın seçeceği ÜÇ temsilciye ilave olarak üyelerinin YETMİŞ BEŞTE BİRİ oranında temsilci seçer. Temsilciler odanın olağan genel kurul toplantısında üç yıl için seçilir ve yeniden seçilebilir.',
        ref='3568 sayılı Kanun md. 32',
    ),
    # düzey 3
    '0058': patch(
        'Meslekten çıkarma cezası kesinleşen bir kişi, bu cezanın gereklerini yerine getirmeyip mesleki faaliyete devam etmektedir. Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, bu durumda aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Cumhuriyet savcılığına suç duyurusunda bulunulur',
            'B': 'Kişiye odaca idari para cezası verilir',
            'C': 'Kişinin cezası Birlik Genel Kurulunda yeniden görüşülür',
            'D': 'Kişinin durumu Kamu Gözetimi Kurumuna bildirilir',
            'E': 'Kişiye geçici alıkoyma cezası verilir',
        },
        'A',
        'Disiplin Yönetmeliği md. 13: Meslekten çıkarılanlar, yeminli sıfatı kaldırılanlar ve geçici olarak alıkonulanlar yasakların gereklerini derhâl yerine getirir. Yerine getirmeyenler hakkında odalar veya Birlik tarafından CUMHURİYET SAVCILIĞINA SUÇ DUYURUSUNDA bulunulur.',
        ref='Disiplin Yönetmeliği md. 13',
    ),
    # düzey 2
    '0059': patch(
        '3568 sayılı Kanun ile Serbest Muhasebeci Mali Müşavirler Odaları Yönetmeliği’ne göre, yıllık üye aidatını zamanında ödemeyen meslek mensubuyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Odadaki üyelik kaydı, borcun ait olduğu mali yılın sonunda kendiliğinden silinir',
            'B': 'Borcunu ödeyinceye kadar oda genel kuruluna katılamaz ve oy kullanamaz',
            'C': 'Borcu genel hükümlere göre tahsil edilir, genel kurula katılma hakkı ise devam eder',
            'D': 'Ruhsatı, borcunu ödeyinceye kadar oda yönetim kurulunca geri alınır',
            'E': 'Borcu, bir sonraki genel kurulda alınacak kararla kendiliğinden ortadan kalkar',
        },
        'C',
        'Odalar Yönetmeliği md. 34: Zamanında ödenmeyen aidatlar genel hükümlere göre tahsil edilir. 3568 md. 18: Genel kurul, odaya kayıtlı BÜTÜN meslek mensuplarının katılmasıyla oluşur; aidat borcu bu hakkı kaldırmaz. Borç, üyelik kaydının silinmesine veya ruhsatın geri alınmasına da yol açmaz. En az iki kez yazıyla istendiği hâlde haklı gerekçe olmaksızın ödenmemesi uyarma cezasını gerektirir (Disiplin Yönetmeliği md. 5/h).',
        ref='3568 sayılı Kanun md. 18; SMMM Odaları Yönetmeliği md. 34; Disiplin Yönetmeliği md. 5/h',
    ),
    # düzey 3
    '0060': patch(
        'Meslek örgütü ve disiplin ile ilgili aşağıdaki ifadelerden hangileri yanlıştır? I. Disiplin cezalarının en ağırı meslekten çıkarmadır. II. Yeminli sıfatının kaldırılması cezası tüm meslek mensuplarına uygulanabilir. III. Mecburi meslek kararları bağlayıcı olmayıp tavsiye değeri taşır. IV. Kesinleşen disiplin cezasına karşı idari yargı yolu açıktır.',
        {
            'A': 'Yalnız II',
            'B': 'I, II ve III',
            'C': 'III ve IV',
            'D': 'I ve IV',
            'E': 'II ve III',
        },
        'E',
        'II YANLIŞ: yeminli sıfatının kaldırılması niteliği gereği yalnızca YEMİNLİ MALİ MÜŞAVİRLERE uygulanabilir. III YANLIŞ: 3568 md. 33 uyarınca mecburi meslek kararları bağlayıcıdır ve uymamak disiplin sorumluluğu doğurur. I (md. 48) ve IV (İYUK) doğrudur.',
        '3568 sayili SMMM ve YMM Kanunu',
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
    print(f"1 paket / {len(PATCHES)} soru ('Meslek Orgutu ve Disiplin' yapisal kalibrasyon) iki repoda dogrulandi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
