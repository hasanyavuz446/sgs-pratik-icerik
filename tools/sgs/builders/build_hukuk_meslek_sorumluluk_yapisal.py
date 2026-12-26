#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sorumluluk ve Yasaklar — YAPISAL kalibrasyon (kalip kok -> kural uygulamasi).

Hukuk ailesi yapisal kalibrasyon turunun 7. konusu. Paketin 60 sorusunun TAMAMI
yeniden yazildi.

    olcut                gercek   once   sonra
    medyan kok              257    122     156
    olumsuz kok           %41,5     %0     %42
    ayni kok kalibi           —  51/60       —

⚠️ ASIL KUSUR OLCUM DUZELTMESI: 51/60 soru "...bakimindan asagidakilerden hangisi
dogrudur?" kalibindaydi (§2). Onceki turlarda kullandigim tanim-regex'i bu
ifadeyi KACIRIYORDU ve paketi "%2 tanim" diye temiz gosteriyordu; kalip tekrari
bu turda dogrudan olculdu.

⚠️ SAHIPLIK DEVRI — bu pakette BES builder soru tutuyordu:
  · fix_meslek_length_quality      39 soru  -> blok CIKARILDI
  · build_legal_oncul_cleanup      sorum-gen-0005 -> blok CIKARILDI
  · build_option_balance_cleanup   sorum-gen-0037 -> blok CIKARILDI
  · fix_lexical_tell / fix_bekleyen_denge  paket duzeyi mekanik listeler,
    yerinde birakildi (yeni metin yasak kalip tasimadigi icin idempotent).
Bir sorunun tek sahibi olmali; aksi hâlde iki builder ayni metne yazar.

IKI KAPI: §5 boy (ilk tasarim 44/60 = %73 cikip uretimi DURDURDU; 44 celdirici
dogru sikla PARALEL yapiya tasinarak %28) · §1 bilissel duzey (0 = 4 <=6,
0+1 = 8 <=24, duzey 2 = 39 >=24, duzey 3 = 13 >=12).

Dayanak: 3568 sayili Kanun md. 1, 12, 43, 44, 45, 46, 47, 48 · VUK mukerrer
md. 227 ve md. 359 · TBK md. 49 vd., 162 vd., 502 vd., 506 · Anayasa md. 129 ·
Meslek Ahlak Kurallari.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
APP_ROOT = ROOT.parent / "smmm_sgs_pratik" / "assets"
RELATIVE_PATH = "content/meslek_hukuku/sorumluluk_ve_yasaklar.json"
STYLE_REF = "SGS Meslek Hukuku (gercek sinav yapisina kalibre: olay + kural uygulamasi)"
ONEK = "sorum-gen-"


def patch(stem, options, answer, solution, ref="3568 sayili Kanun / VUK mukerrer md. 227"):
    return {
        "stem": stem, "options": options, "answer": answer, "solution": solution,
        "source": {"kind": "generated", "styleRef": STYLE_REF,
                   "legislationRef": ref},
        "validYear": 2026, "mockExamId": None,
    }


_PATCHES = {
    # düzey 3
    '0001': patch(
        'Serbest Muhasebeci, Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavir Ücretlerinin Esasları Hakkında Yönetmelik’e göre, ücret sözleşmesinin yapılmasına ilişkin aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Sözleşmenin yazılı şekilde yapılması ve belli bir meblağı kapsaması şarttır',
            'B': 'Yabancı firmalarla yabancı dilde ve yabancı paralı sözleşme yapılması mümkündür',
            'C': 'Sözleşme, münferit bir iş için ya da süreli olarak yapılabilir',
            'D': 'Sözleşmeye, hizmet karşılığı meslek mensubuna ortaklık payı verileceğine dair hüküm konulamaz',
            'E': 'Sözleşmenin sözlü yapıldığı belirlenirse, meslek mensubu hakkında disiplin cezası uygulanmaz',
        },
        'E',
        'Ücret Yönetmeliği md. 13: Ücret sözleşmesinin yazılı yapılması ve belli bir meblağı kapsaması şarttır; sözlü yapıldığı belirlenirse meslek mensubu hakkında disiplin cezası UYGULANIR. Ortaklık payı verileceğine dair hüküm konulamaz, yabancı firmalarla yabancı dilde ve yabancı paralı sözleşme yapılabilir. Sözleşmenin münferit ya da süreli yapılabileceği md. 14’te düzenlenmiştir.',
        ref='Ücretlerin Esasları Hakkında Yönetmelik md. 13, 14',
    ),
    # düzey 2
    '0002': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, disiplin cezalarıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Üç yıl içinde yinelenen davranışlarda, bir öncekinden daha ağır ceza uygulanabilir',
            'B': 'Disiplin kurulu, bir derece hafif disiplin cezası uygulanmasına karar verebilir',
            'C': 'Disiplin cezası, kesinleştiği meslek mensubuna bildirildikten sonra uygulanır',
            'D': 'Hakkında ceza takibatı yapılan meslek mensubuna, takibat bitmeden disiplin cezası verilemez',
            'E': 'Meslek mensubunun savunması alınmadan disiplin cezası verilemez',
        },
        'D',
        '3568 md. 48: Takibat ve hüküm tesisi, disiplin soruşturması yapılmasına ve disiplin cezası uygulanmasına ENGEL DEĞİLDİR. Savunma alınmadan ceza verilemez, kurul bir derece ağır veya hafif ceza verebilir ve ceza kesinleştiği bildirildikten sonra uygulanır.',
        ref='3568 sayılı Kanun md. 48',
    ),
    # düzey 3
    '0003': patch(
        'I. Eleman/saat esasına göre hizmetlerin maliyeti\nII. O bölgedeki genel ücret düzeyi\nIII. Yaşama standardı\nIV. İş sahibinin ödeme gücü\n\nSerbest Muhasebeci, Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavir Ücretlerinin Esasları Hakkında Yönetmelik’e göre, yukarıdakilerden hangileri tarifedeki ücretler tespit edilirken göz önünde tutulur?',
        {
            'A': 'I ve II',
            'B': 'II ve IV',
            'C': 'I, II ve III',
            'D': 'II, III ve IV',
            'E': 'I, II, III ve IV',
        },
        'C',
        'Ücret Yönetmeliği md. 9: Tarifedeki ücretler tespit edilirken eleman/saat esasına göre hizmetlerin maliyeti, o bölgedeki genel ücret düzeyi ve yaşama standardı göz önünde tutulur (I, II, III). İş sahibinin ödeme gücü bu esaslar arasında SAYILMAMIŞTIR (IV).',
        ref='Ücretlerin Esasları Hakkında Yönetmelik md. 9',
    ),
    # düzey 2
    '0004': patch(
        'Aşağıdakilerden hangisi Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’nde sayılan, ücret ve diğer mali nitelikteki uygulamalar ile haksız rekabet hâllerinden biri değildir?',
        {
            'A': 'Çalışanlara iş mevzuatında öngörülen ücret ve sosyal hakları vermemek',
            'B': 'İş sahiplerine menfaat sağlamayı vaat ederek iş almak',
            'C': 'Meslek mensupları hakkında asılsız ihbar ve şikâyette bulunmak',
            'D': 'İş sahiplerinden elde edilen bilgileri kullanarak ekonomik çıkar sağlamak',
            'E': 'Ücret tarifesindeki düzenlemeler dışında, iş sonucu elde edilen menfaat üzerinden iş sahibiyle pay anlaşması yapmak',
        },
        'C',
        'Asılsız ihbar ve şikâyette bulunmak, REKLAM YOLUYLA haksız rekabet hâllerindendir (md. 8/1-c). Öteki şıklar ücret ve diğer mali nitelikteki uygulamalar arasında sayılmıştır: bilgi kullanarak çıkar sağlamak (md. 7/1-g), çalışanların haklarını vermemek (ğ), menfaat vaadiyle iş almak (f) ve pay anlaşması yapmak (b).',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 7, 8',
    ),
    # düzey 2
    '0005': patch(
        'Serbest Muhasebeci, Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavir Ücretlerinin Esasları Hakkında Yönetmelik’e göre, ücret sözleşmesinin kapsamıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Sözleşme, ait olduğu işlemin dışındaki bir işleme uygulanamaz; bunun için yeni sözleşme yapılması gerekir',
            'B': 'Sözleşmeye, ücrete mahsuben avans verileceğine dair hüküm konulamaz',
            'C': 'Sözleşmeye, iş sahibi adına yapılacak giderlerin sonradan ondan tahsil edileceğine dair hüküm konulamaz',
            'D': 'Süreli sözleşme, tarafların anlaşması hâlinde altı ay için de yapılabilir',
            'E': 'Sözleşme, aynı iş sahibinin sonradan ortaya çıkan işlemlerine de kendiliğinden uygulanır',
        },
        'A',
        'Ücret Yönetmeliği md. 14: Sözleşmeler ait oldukları işlemleri ve sürelerini kapsar; diğer işlem ve sürelere uygulanamaz, bu durumda YENİ SÖZLEŞME yapılır. Avansa ve iş sahibi adına yapılacak giderlerin sonradan tahsiline ilişkin özel hükümler konulabilir. Süreli sözleşme en az bir yıllık olur.',
        ref='Ücretlerin Esasları Hakkında Yönetmelik md. 14',
    ),
    # düzey 3
    '0006': patch(
        'Aşağıdakilerden hangisi Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’nde sayılan reklam yoluyla haksız rekabet hâllerinden biridir?',
        {
            'A': 'Mesleği yapmaları yasaklananlarla mesleki iş birliği yapmak',
            'B': 'Üçüncü şahısları yanıltacak şekilde gerçeğe aykırı belge düzenlemek',
            'C': 'Asgari ücret tarifesinin altında ücret talep etmek',
            'D': 'Mesleki faaliyetin yürütülmesinde gereken mesleki özeni göstermemek',
            'E': 'Meslek mensuplarının güvenirliği hakkında yanlış beyanlarda bulunmak',
        },
        'E',
        'Meslek mensuplarının dürüstlüğü, güvenirliği ve tarafsızlığı hakkında yanlış ve asılsız beyanlarda bulunmak md. 8/1-a’da REKLAM YOLUYLA haksız rekabet olarak sayılmıştır. Tarifenin altında ücret istemek md. 7’de; yasaklılarla iş birliği, gerçeğe aykırı belge düzenlemek ve özen göstermemek md. 6’da yer alır.',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 6, 7, 8',
    ),
    # düzey 3
    '0007': patch(
        'Bir yeminli mali müşavirin yaptığı tasdikin doğru olmadığı anlaşılmıştır. 3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, yeminli mali müşavirin sorumluluğuyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Diğer kanunlardan doğan sorumlulukları da saklıdır',
            'B': 'Ziyaa uğratılan vergiden sorumludur, kesilecek cezalardan sorumlu değildir',
            'C': 'Mali sorumluluğu ile disiplin sorumluluğu, ayrı ayrı müstakil raporla tespit edilir',
            'D': 'Mükellefle birlikte müştereken ve müteselsilen sorumlu olur',
            'E': 'Sorumluluğu, tasdikin kapsamıyla sınırlıdır',
        },
        'B',
        '3568 md. 12: Tasdik doğru değilse yeminli mali müşavir, tasdikin kapsamıyla sınırlı olarak ziyaa uğratılan vergilerden VE KESİLECEK CEZALARDAN mükellefle birlikte müştereken ve müteselsilen sorumludur. Mali sorumluluk ile disiplin sorumluluğu ayrı ayrı müstakil raporla tespit edilir; diğer kanunlardaki sorumluluklar saklıdır.',
        ref='3568 sayılı Kanun md. 12',
    ),
    # düzey 2
    '0008': patch(
        'Bir meslek mensubu, yabancı bir firmayla ücreti döviz üzerinden belirlenen bir sözleşme yapmıştır. Serbest Muhasebeci, Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavir Ücretlerinin Esasları Hakkında Yönetmelik’e göre, kararlaştırılan ücretin tarifedeki en az ücrete uygun olup olmadığı aşağıdakilerden hangisi esas alınarak kontrol edilir?',
        {
            'A': 'Sözleşme süresindeki ortalama döviz kuru',
            'B': 'Ücretin tahsil edildiği tarihteki döviz kuru',
            'C': 'Sözleşmenin yapıldığı andaki döviz kuru',
            'D': 'Hizmetin tamamlandığı tarihteki döviz kuru',
            'E': 'Tarifenin ilan edildiği tarihteki döviz kuru',
        },
        'C',
        'Ücret Yönetmeliği md. 13: Yabancı firmalarla sözleşmeler yabancı dilde ve yabancı paralı yapılabilir. Bu takdirde tarifedeki en az ücret kontrolü, sözleşmenin YAPILDIĞI ANDAKİ döviz kuruna göre yapılır.',
        ref='Ücretlerin Esasları Hakkında Yönetmelik md. 13',
    ),
    # düzey 2
    '0009': patch(
        'Aşağıdakilerden hangisi Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’nde sayılan reklam yoluyla haksız rekabet hâllerinden biri değildir?',
        {
            'A': 'Başka bir meslek mensubunun çalışanlarını iş sırlarını açıklamaya yöneltmek',
            'B': 'Meslek mensuplarının hizmetlerini yersiz açıklamalarla kötülemek',
            'C': 'Sahip olmadığı meslek unvanını kullanmak',
            'D': 'Meslek mensuplarının tarafsızlığı hakkında asılsız beyanda bulunmak',
            'E': 'Kendi hizmetleri ve faaliyetleri hakkında yanıltıcı açıklamada bulunmak',
        },
        'A',
        'Başka bir meslek mensubunun çalışanlarını iş sırlarını açıklamaya yöneltmek, MESLEK MENSUPLARI ARASINDA ve iş sahipleriyle ilişkilerde haksız rekabettir (md. 6/1-ğ). Asılsız beyan (a), yersiz açıklamayla kötüleme (b), yanıltıcı açıklama (ç) ve sahip olmadığı unvanı kullanma (d) md. 8’de reklam yoluyla haksız rekabet olarak sayılmıştır.',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 6, 8',
    ),
    # düzey 3
    '0010': patch(
        'I. Yeminli mali müşavir, yaptığı tasdikin kapsamını raporda açıkça belirtir.\nII. Kamu kurumlarına verilen tasdik edilmiş mali tablolar, tasdikin kapsamı ölçüsünde incelenmiş belge kabul edilir.\nIII. Tasdik edilen konularda kamu idaresi, teftiş ve inceleme yetkisini kullanamaz.\nIV. Yeminli mali müşavirin yazılı savunması istenmeden sorumluluk raporu yazılabilir.\n\n3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, yukarıdaki ifadelerden hangileri yanlıştır?',
        {
            'A': 'I ve II',
            'B': 'II ve III',
            'C': 'Yalnız III',
            'D': 'I, III ve IV',
            'E': 'III ve IV',
        },
        'E',
        '3568 md. 12: III YANLIŞ: Kamu idaresine tanınan TEFTİŞ VE İNCELEME YETKİLERİ saklıdır, gerektiğinde inceleme tekrarlanabilir. IV YANLIŞ: Sorumluluk raporu yazılabilmesi için YAZILI SAVUNMA istenir. I ve II aynı maddede yer alır ve doğrudur.',
        ref='3568 sayılı Kanun md. 12',
    ),
    # düzey 2
    '0011': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’ne göre, aşağıdakilerden hangisi meslek mensubunun tabelasında yer alamaz?',
        {
            'A': 'Oda ve Birlik amblemi',
            'B': 'Elektronik posta adresi',
            'C': 'Akademik unvanı',
            'D': 'Büronun telefon numarası',
            'E': 'Eski kamu görevinin adı',
        },
        'E',
        'Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 14: Tabelada oda ve Birlik amblemi, meslek unvanı, ad ve soyadı, varsa akademik unvan, adres, telefon, internet ve elektronik posta adresi yer alabilir. Yönetmelikte belirlenenlerin dışında unvan ve deyimlere yer verilemez; GEÇMİŞ KAMU GÖREVİ bunlar arasında sayılmamıştır.',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 14',
    ),
    # düzey 3
    '0012': patch(
        'Serbest Muhasebeci, Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavir Ücretlerinin Esasları Hakkında Yönetmelik’e göre, ücret tarifesinin hazırlanmasıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Bakanlık, kendisine gönderilen tarifeyi değişiklik yapmaksızın tasdik eder',
            'B': 'Tarife bütün ülke için tek olarak düzenlenir, bölgelere göre birden çok tarife düzenlenemez',
            'C': 'Odalar, hazırladıkları yeni tarifeleri Kasım ayı sonuna kadar yollar',
            'D': 'Bir yılın tarifesinin hazırlanmasına, önceki yılın Eylül ayında odalarca başlanır',
            'E': 'Yeni kurulan oda, coğrafi olarak en yakın odanın tarifesini uygular',
        },
        'D',
        'Ücret Yönetmeliği md. 7: Hazırlığa önceki yılın EYLÜL ayında odalarca başlanır ve tarifeler Ekim ayı sonuna kadar yollanır. Ülke için tek ya da bölgelere göre birden çok tarife düzenlenebilir. Bakanlık tarifeyi aynen veya gerekli gördüğü değişikliklerle tasdik eder. Yeni kurulan odalar, ayrıldıkları odanın tarifesini uygular.',
        ref='Ücretlerin Esasları Hakkında Yönetmelik md. 7',
    ),
    # düzey 2
    '0013': patch(
        'Serbest Muhasebeci, Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavir Ücretlerinin Esasları Hakkında Yönetmelik’e göre, aşağıdakilerden hangisi tarifelerde ücret farklılaştırması yapılırken esas alınan ölçütlerden biri değildir?',
        {
            'A': 'Hizmetin işyerinde ya da meslek mensubunun bürosunda yapılması',
            'B': 'Firmanın münferit ya da şirket şeklinde olması',
            'C': 'İş sahibinin aynı meslek mensubuyla çalıştığı yıl sayısı',
            'D': 'İşyeri ve şube sayısı ile işlem hacmi',
            'E': 'Kaydın bilgisayarla ya da elle yapılması',
        },
        'C',
        'Ücret Yönetmeliği md. 8/e; firmanın münferit ya da şirket olmasını, faaliyet türünü, işyeri ve şube sayısı ile yardımcı defter sayısını ve işlem hacmini, hizmetin yapıldığı yeri ve kaydın bilgisayarla ya da elle yapılmasını sayar. İş sahibiyle çalışılan yıl sayısı bu ölçütler arasında YER ALMAZ.',
        ref='Ücretlerin Esasları Hakkında Yönetmelik md. 8',
    ),
    # düzey 2
    '0014': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’ne göre, aşağıdakilerden hangisi haksız rekabetin varlığı hâlinde odaların açmaya yetkili olduğu davalardan biri değildir?',
        {
            'A': 'Haksız rekabete yol açan yanıltıcı beyanların düzeltilmesi',
            'B': 'Haksız rekabetin men’i',
            'C': 'Fiilin haksız olup olmadığının tespiti',
            'D': 'Haksız rekabetin sonucu olan maddi durumun ortadan kaldırılması',
            'E': 'Haksız rekabet nedeniyle uğranılan zararın tazmini',
        },
        'E',
        'Yönetmelik md. 9: Odalar; fiilin haksız olup olmadığının tespiti, haksız rekabetin men’i, maddi durumun ortadan kaldırılması ve yanlış veya yanıltıcı beyanların düzeltilmesi davalarını açabilir. Zararın TAZMİNİ odaların açabileceği davalar arasında sayılmamıştır; zarar gören meslek mensubu Türk Ticaret Kanunu’ndaki dava haklarını kendisi kullanır (md. 10).',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 9, 10',
    ),
    # düzey 3
    '0015': patch(
        'Meslek mensupları için öngörülen yasaklar ile ilgili aşağıdaki ifadelerden hangileri doğrudur? I. Meslek mensupları meslek icrası sırasında ticari faaliyette bulunamaz. II. Meslek mensupları ticari mümessil, ticari vekil veya acente olarak çalışamaz. III. Meslek mensupları limited ve anonim şirketlere ortak olamaz. IV. Meslek mensupları iş elde etmek için reklam yapamaz.',
        {
            'A': 'I, II, III ve IV',
            'B': 'I ve III',
            'C': 'Yalnız I',
            'D': 'I, II ve IV',
            'E': 'II ve III',
        },
        'D',
        'I ve IV 3568 md. 45 uyarınca, II Çalışma Usul ve Esasları Yönetmeliği md. 43 uyarınca doğrudur. III YANLIŞTIR: aynı yönetmelik yalnız adi ve kolektif şirket ortaklığını ve komandite ortaklığı yasaklar; limited ve anonim şirketlere ORTAK olmak serbesttir.',
    ),
    # düzey 3
    '0016': patch(
        'I. Mahkemede tanık olarak bilgi vermek\nII. Suç teşkil eden bir hâli yetkili mercie duyurmak\nIII. Müşterisinin ticari sırrını meslektaşına anlatmak\n\n3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, meslek mensubunun yukarıdaki davranışlarından hangileri meslek sırrının hukuka aykırı biçimde açıklanmasıdır?',
        {
            'A': 'Yalnız III',
            'B': 'Yalnız I',
            'C': 'I ve II',
            'D': 'II ve III',
            'E': 'I, II ve III',
        },
        'A',
        '3568 md. 43: TANIKLIK sırrın ifşası sayılmaz (I) ve suç teşkil eden hâllerin yetkili mercilere DUYURULMASI MECBURİDİR (II). İş dolayısıyla öğrenilen sırrın bir meslektaşa anlatılması ise ifşadır ve yasaktır (III).',
        ref='3568 sayılı Kanun md. 43',
    ),
    # düzey 2
    '0017': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre yeminli mali müşavirlerin bakamayacakları işlerle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Kayınbiraderinin yöneticisi olduğu firmanın işlerine bakabilir',
            'B': 'Boşandığı eşinin yöneticisi olduğu firmanın işlerine bakamaz',
            'C': 'Kardeşinin yönetimde görev alarak ortak olduğu firmanın işlerine, durumu odaya bildirerek bakabilir',
            'D': 'Amcası olan serbest muhasebeci mali müşavirin baktığı işleri tasdik edebilir',
            'E': 'Kendisinin yöneticisi olduğu firmanın işlerine, tasdik dışındaki hizmetler için bakabilir',
        },
        'B',
        'Çalışma Usul ve Esasları Yönetmeliği md. 39: Yeminli mali müşavir; kendisinin, BOŞANMIŞ OLSA DAHİ eşinin, usul ve füruunun ve üçüncü dereceye kadar (üçüncü derece dâhil) kan ve sıhri hısımlarının veya bunların yönetici oldukları ya da yönetimde görev alarak ortak oldukları firmaların işlerine bakamaz. Kardeş ve kayınbirader ikinci, amca üçüncü derecededir. Bu yakınlıktaki serbest muhasebeci mali müşavirin baktığı işler de tasdik edilemez. Yönetmelik, bildirimi veya hizmetin türünü istisna saymamıştır.',
        ref='Çalışma Usul ve Esasları Yönetmeliği md. 39',
    ),
    # düzey 2
    '0018': patch(
        'Bir meslek mensubunun çalışanı, büronun iş alması için başka bir meslek mensubu hakkında asılsız beyanlarda bulunmuştur. Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’ne göre, meslek mensubunun bu eylemden sorumluluğuyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Hem bağlı bulunduğu odaya hem de zarar görenlere karşı sorumludur',
            'B': 'Çalışanın iş sözleşmesini feshederse odaya ve zarar görenlere karşı sorumlu olmaz',
            'C': 'Bağlı bulunduğu odaya karşı sorumludur, zarar görenlere karşı çalışan sorumludur',
            'D': 'Zarar görenlere karşı sorumludur, bağlı bulunduğu odaya karşı sorumlu değildir',
            'E': 'Eylem çalışana ait olduğundan odaya ve zarar görenlere karşı sorumlu değildir',
        },
        'A',
        'Yönetmelik md. 11: Meslek mensubu, istihdam ettiği personelin gerçekleştirdiği haksız rekabet eylemleri nedeniyle de bağlı bulunduğu ODAYA ve ZARAR GÖRENLERE karşı sorumludur. İş sözleşmesinin feshi bu sorumluluğu kaldıran bir hâl olarak düzenlenmemiştir.',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 11',
    ),
    # düzey 2
    '0019': patch(
        'Serbest Muhasebeci, Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavir Ücretlerinin Esasları Hakkında Yönetmelik’e göre, tarifelerin hazırlanmasında uyulacak ilkelerle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Hizmetin özelliği gerektirse bile tarifedeki ücret, işin yüzdesi olarak belirlenemez',
            'B': 'Kanun’un 2’nci maddesinde sayılan hizmetler ayrı ayrı dikkate alınır',
            'C': 'Danışma, denetim, tasdik ve belge düzenleme hizmetleri için ayrı ücretler tespit edilir',
            'D': 'Serbest muhasebeci mali müşavirler ve yeminli mali müşavirler için ayrı tarifeler hazırlanır',
            'E': 'Denetim ücretleri, denetim çeşitlerine göre kademelendirilir',
        },
        'A',
        'Ücret Yönetmeliği md. 9: Tarifelerde genel ilke olarak yüzde oranı biçiminde ücret belirlenmez; ancak hizmetin özelliğine göre ücret, işin yüzdesi olarak BELİRLENEBİLİR. Hizmetlerin ayrı ayrı dikkate alınması, denetim ücretlerinin kademelendirilmesi, hizmet türlerine ve unvanlara göre ayrı belirleme yapılması md. 8’deki ilkelerdendir.',
        ref='Ücretlerin Esasları Hakkında Yönetmelik md. 8, 9',
    ),
    # düzey 2
    '0020': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, meslek mensubunun hizmetine karşılık alacağı ücretle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'En az miktar, yeminli mali müşavirlerin ücretleri için uygulanmaz',
            'B': 'En az miktarın üzerindeki ücret, iş sahibiyle serbestçe belirlenebilir',
            'C': 'En az miktarın altında ücret, bağlı olunan odanın izniyle belirlenebilir',
            'D': 'En az miktarın üzerinde ücret alınabilmesi, odanın onayına bağlıdır',
            'E': 'En az miktarın altında ücret, iş sahibinin yazılı isteğiyle belirlenebilir',
        },
        'B',
        'Çalışma Usul Yönetmeliği md. 46: Ücretin en az miktarının ALTINDA iş kabulü yasaktır; bunun ÜZERİNDEKİ ücret, meslek mensubu ile iş sahibi arasında SERBESTÇE belirlenebilir. Oda izni ya da unvana göre bir istisna öngörülmemiştir.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 46',
    ),
    # düzey 3
    '0021': patch(
        'Serbest Muhasebeci, Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavir Ücretlerinin Esasları Hakkında Yönetmelik’e göre, bir sonraki yıl uygulanacak ücretlere ait tarife en geç hangi tarihe kadar Resmî Gazete ile ilan olunur?',
        {
            'A': 'Önceki yılın 31 Ekim gününe kadar',
            'B': 'Önceki yılın 30 Kasım gününe kadar',
            'C': 'Önceki yılın 20 Aralık gününe kadar',
            'D': 'Önceki yılın 31 Aralık gününe kadar',
            'E': 'Uygulanacağı yılın 20 Ocak gününe kadar',
        },
        'C',
        'Ücret Yönetmeliği md. 10: Tarife, en geç önceki yılın ARALIK AYININ 20’SİNE kadar Resmî Gazete ile ilan olunur. Ekim sonu odaların tarifelerini yollama, Kasım sonu tarifenin düzenlenip Bakanlığa gönderilme süresidir (md. 7).',
        ref='Ücretlerin Esasları Hakkında Yönetmelik md. 7, 10',
    ),
    # düzey 2
    '0022': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’ne göre, reklam kurallarına ilişkin ilkelerle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Meslek mensubu, bilimsel ve düşünsel tartışmalar organize edebilir',
            'B': 'Sirküler ve bültenlerin, mesleki ilişkilerin sürdürüldüğü kimselere gönderilmesi reklam sayılmaz',
            'C': 'Meslek mensubu, düzenlediği seminer ve eğitim programlarını basın ve yayın yoluyla üçüncü kişilere duyurabilir',
            'D': 'Toplumun ilgilendiği konulardaki demeçlerine haber programlarında yer verilmesi reklam sayılmaz',
            'E': 'Meslek mensubu, nesnel ve mesleğine ilişkin olduğu sürece işi ve şahsı hakkında açıklama yapabilir',
        },
        'C',
        'Yönetmelik md. 13: Meslek mensubu bilimsel tartışma, seminer ve eğitim programı düzenleyebilir; ancak bu faaliyetleri basın ve yayın yoluyla üçüncü kişilere DUYURAMAZ. Aynı maddeye göre meslek mensubu nesnel ve mesleğine ilişkin açıklama yapabilir; ilişkinin sürdüğü kişilere sirküler gönderilmesi ve toplumun ilgilendiği konulardaki demeçlere haber programlarında yer verilmesi reklam sayılmaz.',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 13',
    ),
    # düzey 3
    '0023': patch(
        'Bir serbest muhasebeci mali müşavir, mesleği yapması yasaklanmış bir kişiyle çalışmak istemektedir. 3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, bu istekle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Bu kişiyi bağlı olduğu odaya bildirerek bürosunda çalıştırabilir',
            'B': 'Bu kişiyi bürosunda çalıştıramaz ve onunla mesleki iş birliği yapamaz',
            'C': 'Bu kişiyi ortak büroda çalıştırabilir, kişisel bürosunda çalıştıramaz',
            'D': 'Bu kişiyi ücret ödememek koşuluyla bürosunda çalıştırabilir',
            'E': 'Bu kişiyi bürosunda çalıştıramaz, ancak onunla mesleki iş birliği yapabilir',
        },
        'B',
        '3568 md. 13: Meslek mensupları, KİŞİSEL VEYA ORTAK bürolarında mesleği yapmaları yasaklananları ÇALIŞTIRAMAYACAKLARI gibi, bunlarla her ne şekilde olursa olsun meslekleriyle ilgili İŞ BİRLİĞİ de yapamaz.',
        ref='3568 sayılı Kanun md. 13',
    ),
    # düzey 2
    '0024': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’ne göre, meslek mensuplarının kullanacakları tabelalarla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Tabelada büronun internet adresine yer verilemez',
            'B': 'Ortaklık şeklinde çalışılması durumunda ortaklık unvanının yazılması isteğe bağlıdır',
            'C': 'Aynı büroda birlikte çalışanlardan yalnız birinin ad ve soyadının yazılması yeterlidir',
            'D': 'Tabelada yabancı dilde yazılmış ifadelere yer verilebilir',
            'E': 'Bina cephesine birden fazla tabela asılamaz',
        },
        'E',
        'Yönetmelik md. 14: Bina cephelerine, büro balkonu ve pencerelerine BİRDEN FAZLA tabela asılamaz. Yabancı dilde ifadelere yer verilemez; internet adresi yazılabilir. Birlikte çalışanların ad ve soyadlarının, ortaklıkta ise ortaklık unvanının tabelada yer alması zorunludur.',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 14',
    ),
    # düzey 3
    '0025': patch(
        'Bir serbest muhasebeci mali müşavir, mesleğin konusuna giren bir alanda hizmet akdiyle çalışmaktadır. Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, mesleki unvanını kullanmasıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'İşyerini belirtmesi gerekmeksizin mesleki unvanını kullanabilir',
            'B': 'Hizmet akdiyle çalıştığı sürece mesleki unvanını kullanamaz',
            'C': 'Çalıştığı işyerinin unvanını belirtmek koşuluyla mesleki unvanını kullanabilir',
            'D': 'Bağlı olduğu odanın iznini almak koşuluyla mesleki unvanını kullanabilir',
            'E': 'İşvereninin yazılı iznini almak koşuluyla mesleki unvanını kullanabilir',
        },
        'C',
        'Çalışma Usul Yönetmeliği md. 61 (24.02.2025 değişikliği): Mesleğin konusuna giren alanlarda hizmet akdiyle çalışan meslek mensupları, ÇALIŞTIKLARI İŞYERİNİN UNVANINI BELİRTMEK koşuluyla mesleki unvanlarını kullanabilir. Yönetmelik oda veya işveren izni aramaz.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 61',
    ),
    # düzey 2
    '0026': patch(
        'Bir meslek mensubu, Ocak ayında yeni bir iş sahibiyle ücret sözleşmesi yapacaktır. O yıl uygulanacak ücret tarifesi henüz kesinleşmemiştir. Serbest Muhasebeci, Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavir Ücretlerinin Esasları Hakkında Yönetmelik’e göre, meslek mensubunun uygulayacağı tarifeyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Yeni tarife kesinleşinceye kadar odanın hazırladığı taslak uygulanır',
            'B': 'Yeni tarife kesinleşinceye kadar eski tarife uygulanır',
            'C': 'Yeni tarife kesinleşinceye kadar ücret sözleşmesi yapılamaz',
            'D': 'Yeni tarife kesinleşinceye kadar ücret, tarifeye bağlı olmaksızın belirlenir',
            'E': 'Eski tarife, oda yönetim kurulunun belirleyeceği oranda artırılarak uygulanır',
        },
        'B',
        'Ücret Yönetmeliği md. 5: Yeni tarife kesinleşinceye kadar ESKİ TARİFE uygulanır. Yönetmelik bu dönem için taslağın uygulanmasını, eski tarifenin oda kararıyla artırılmasını veya sözleşme yapılmamasını öngörmez.',
        ref='Ücretlerin Esasları Hakkında Yönetmelik md. 5',
    ),
    # düzey 2
    '0027': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’ne göre, meslek mensuplarının başlıklı kâğıt ve kartvizitleriyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Bağlı bulunulan odayla ilgili sicil numarası ve ruhsat numarası yer alabilir',
            'B': 'Varsa akademik unvan yer alabilir',
            'C': 'Oda organlarında geçmişte görev alan meslek mensubu bu unvanını kullanamaz',
            'D': 'Ortaklık şeklinde çalışılması hâlinde ortaklığın unvanının yazılması zorunludur',
            'E': 'Siyasi partilerdeki görevler, görev devam ettiği sürece kartvizitte belirtilebilir',
        },
        'E',
        'Yönetmelik md. 15: Başlıklı kâğıt, kartvizit ve diğer basılı evrakta kamu ve özel kurumlar ile siyasi partilerdeki geçmiş ve MEVCUT görevler belirtilemez. Sicil ve ruhsat numarası ile akademik unvan yer alabilir, ortaklık unvanının yazılması zorunludur. Odalar ve Birlik organlarında geçmişte görev alanlar bu unvanlarını kullanamaz.',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 15',
    ),
    # düzey 2
    '0028': patch(
        'Serbest Muhasebeci, Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavir Ücretlerinin Esasları Hakkında Yönetmelik’e göre, muhasebecilik ve müşavirlik ücretiyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Sözleşmelerde hangi iş için, hangi şartlarla, ne miktar ücret alınacağı açıkça belirtilir',
            'B': 'Ücretin tespitinde tarifeye uyulması zorunludur',
            'C': 'Meslek mensubu, tarifedeki belgeleri düzenlemek ve işleri yapmakla ücretin tümünü hak eder',
            'D': 'İş sahibi ödeme güçlüğü içindeyse meslek mensubu işlemi ücretsiz yapabilir',
            'E': 'Tarifedeki asgari miktarın altında kalan ücretle çalışmak disiplin cezasını gerektirir',
        },
        'D',
        'Ücret Yönetmeliği md. 11: Meslek mensupları ÜCRETSİZ İŞLEM YAPAMAZ; iş sahibinin ödeme güçlüğü istisna olarak düzenlenmemiştir. Tarifeye uyulması zorunludur ve asgari miktarın altında çalışmak disiplin cezasını gerektirir. Ücretin tümünün hak edilmesi md. 12’de, sözleşmede işin, şartların ve miktarın belirtilmesi md. 15’te yer alır.',
        ref='Ücretlerin Esasları Hakkında Yönetmelik md. 11, 12, 15',
    ),
    # düzey 2
    '0029': patch(
        'Meslek mensubunun yasaklar bakımından durumu değerlendirilmektedir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Meslek mensubu, bir ticari işletmenin ticari mümessili olarak çalışabilir',
            'B': 'Meslek mensubu, meslek icrası sırasında kendi adına ya da başkası hesabına ticari faaliyette bulunamaz',
            'C': 'Meslek mensubu limited ve anonim şirketlere ortak olabilir',
            'D': 'Meslek mensubu mesleğin onuruyla bağdaşmayan işlerle uğraşamaz',
            'E': 'Meslek mensubu hizmet akdiyle bağlı çalışırken serbest meslek faaliyeti yapamaz',
        },
        'A',
        'Çalışma Usul ve Esasları Yönetmeliği md. 43: meslek mensupları TİCARİ MÜMESSİL, ticari vekil ya da acente olarak ÇALIŞAMAZLAR. Buna karşılık aynı hüküm limited ve anonim şirketlere ortak olmayı yasaklamaz; ticari faaliyet ise 3568 md. 45 uyarınca yasaktır.',
    ),
    # düzey 2
    '0030': patch(
        'Bir mesleki şirket, sunduğu serbest muhasebeci mali müşavirlik hizmetini marka olarak tescil ettirmek istemektedir. Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’ne göre, bu istemle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Hizmet hangi ad altında sunulursa sunulsun, marka olarak tescil ettirilemez',
            'B': 'Hizmet marka olarak tescil ettirilebilir, ancak marka tabelada kullanılamaz',
            'C': 'Hizmet, bağlı olunan odanın uygun görüşü alınırsa marka olarak tescil ettirilebilir',
            'D': 'Hizmet, marka şirketin unvanıyla aynı olursa marka olarak tescil ettirilebilir',
            'E': 'Hizmeti meslek mensubu tescil ettiremez, mesleki şirket ise tescil ettirebilir',
        },
        'A',
        'Yönetmelik md. 16: Serbest muhasebeci mali müşavirlik ve yeminli mali müşavirlik hizmeti HİÇBİR SIFAT ALTINDA marka olarak tescil ettirilemez. Oda görüşü, şirket unvanı veya markanın kullanım yeri için istisna öngörülmemiştir.',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 16',
    ),
    # düzey 1
    '0031': patch(
        'I. Kendisinin öz geçmişi\nII. Geçmiş müşterilerinin unvanları\nIII. Mevcut müşterilerinin unvanları\nIV. Bölgenin en başarılı bürosu olduğuna ilişkin, gerçeğe dayanmayan ifade\n\nSerbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’ne göre, yukarıdakilerden hangilerine meslek mensubunun mesleki faaliyetlerini tanıtmak için hazırladığı broşürde yer verilemez?',
        {
            'A': 'Yalnız IV',
            'B': 'I ve II',
            'C': 'II ve III',
            'D': 'II, III ve IV',
            'E': 'I, II, III ve IV',
        },
        'D',
        'Yönetmelik md. 18/2: Mesleki faaliyetlerin tanıtımı için hazırlanan kitapçık ve broşürlerde MEVCUT ve GEÇMİŞ müşterilerin isim ve unvanları açıklanamaz (II, III); gerçeğe dayanmayan, haksız ve reklam sayılabilecek ifadeler kullanılamaz (IV). Meslek mensubunun öz geçmişini kapsayan broşür, yalnız iş tekliflerinde kullanılmak ve yayın araçlarıyla yayınlanmamak üzere bastırılabilir (I; Çalışma Usul ve Esasları Yönetmeliği md. 45).',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 18; Çalışma Usul ve Esasları Yönetmeliği md. 45',
    ),
    # düzey 1
    '0032': patch(
        'Serbest Muhasebeci, Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavir Ücretlerinin Esasları Hakkında Yönetmelik’e göre, bürolarda ve ortaklıklarda ücret sözleşmesiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Ortaklıkta ücret sözleşmesi, ortaklık statüsüne bakılmaksızın en kıdemli ortakça imzalanır',
            'B': 'Ortaklıkta ücret sözleşmesinin geçerliliği, bağlı olunan odanın onayına tabidir',
            'C': 'Büroda ücret sözleşmesi, meslek mensubu olmayan büro çalışanıyla da yapılabilir',
            'D': 'Büroda ücret sözleşmesi, büroyu oluşturan meslek mensuplarından birisiyle yapılabilir',
            'E': 'Büroda ücret sözleşmesinin, büroyu oluşturan bütün meslek mensuplarınca imzalanması zorunludur',
        },
        'D',
        'Ücret Yönetmeliği md. 16: Bürolarda ücret sözleşmesi, büroyu oluşturan meslek mensuplarından BİRİSİ ile yapılabilir. Ortaklıklarda sözleşme, ortaklık statüsüne göre yetkili olanlarca imzalanır; oda onayı aranmaz.',
        ref='Ücretlerin Esasları Hakkında Yönetmelik md. 16',
    ),
    # düzey 1
    '0033': patch(
        'Serbest Muhasebeci, Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavir Ücretlerinin Esasları Hakkında Yönetmelik’e göre, meslek mensubunun bulunmadığı illerde hangi meslek mensuplarının iş yapacağı aşağıdakilerden hangisi tarafından belirtilir?',
        {
            'A': 'Birlik Yönetim Kurulu',
            'B': 'Bu illerin bağlı olduğu oda',
            'C': 'Hazine ve Maliye Bakanlığı',
            'D': 'İlin defterdarlığı',
            'E': 'Hizmet almak isteyen iş sahibi',
        },
        'B',
        'Ücret Yönetmeliği md. 24: Meslek mensubunun bulunmadığı illerde veya gerekli hâllerde hangi meslek mensuplarının iş yapacağı, bu illerin BAĞLI OLDUĞU ODACA belirtilir.',
        ref='Ücretlerin Esasları Hakkında Yönetmelik md. 24',
    ),
    # düzey 1
    '0034': patch(
        'Bir meslek mensubu, mesleki bilgi içeren bir sirküler hazırlamıştır. Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’ne göre, sirkülerin aşağıdakilerden hangisine gönderilmesi reklam kurallarına aykırıdır?',
        {
            'A': 'Müşterisi olmayan ve yazılı talepte bulunmayan bir şirkete elektronik postayla',
            'B': 'Yazılı talepte bulunmayan başka bir meslek mensubuna postayla',
            'C': 'Yazılı talepte bulunmayan mevcut bir müşterisine elektronik postayla',
            'D': 'Müşterisi olmayan ve yazılı talepte bulunan bir şirkete elektronik postayla',
            'E': 'Yazılı talepte bulunan mevcut bir müşterisine postayla',
        },
        'A',
        'Yönetmelik md. 18: Mesleki bilgi içeren sirküler, kitapçık ve benzerleri mevcut müşterilere ve diğer meslek mensuplarına posta ve elektronik posta gibi yöntemlerle dağıtılabilir. Müşterisi olmayan kişi ve kurumlara ise ancak bunların YAZILI TALEPLERİ hâlinde verilebilir.',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 18',
    ),
    # düzey 2
    '0035': patch(
        'Bir meslek mensubu, bir yıllık defter tutma işi için 240.000 TL ücretle sözleşme yapmış ve 100.000 TL’yi peşin almıştır. Meslek mensubu, dördüncü ayın sonunda haklı bir sebep olmaksızın işi bırakmıştır. Serbest Muhasebeci, Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavir Ücretlerinin Esasları Hakkında Yönetmelik’e göre, ücretle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Peşin aldığı ücretin yarısını geri verir, kalan ücreti talep edemez',
            'B': 'Peşin aldığı 100.000 TL’yi alıkoyar, kalan ücreti talep edemez',
            'C': 'Peşin aldığı 100.000 TL’yi alıkoyar ve kalan 140.000 TL’yi talep eder',
            'D': 'Ücret talep edemez ve peşin aldığı 100.000 TL’yi geri verir',
            'E': 'Dört aylık hizmetin karşılığı olan 80.000 TL’yi alıkoyar, 20.000 TL’yi geri verir',
        },
        'D',
        'Ücret Yönetmeliği md. 17: Üzerine aldığı işi haklı bir sebep olmaksızın bırakan meslek mensubu HİÇBİR ÜCRET talep edemez ve peşin aldığı ücreti, avanslar dâhil, geri vermek zorundadır. Çalışılan süreye göre oranlama (240.000 / 12 × 4 = 80.000 TL) yapılmaz; 100.000 TL’nin tamamı iade edilir.',
        ref='Ücretlerin Esasları Hakkında Yönetmelik md. 17',
    ),
    # düzey 2
    '0036': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’ne göre, meslek mensuplarının kitap ve makale yayınıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Meslek mensubu, başka yazarların mesleki kitaplarını yayımlayarak yayıncılık yapabilir',
            'B': 'Meslek mensubu, mesleki kitabında çalıştığı büronun unvanını kullanabilir',
            'C': 'Meslek mensubu, mesleki kitabında akademik unvanını kullanamaz',
            'D': 'Meslek mensubunun yazdığı kitabı kendisinin bastırıp satması yayıncılık faaliyeti sayılmaz',
            'E': 'Meslek mensubu, ortağı olduğu mesleki şirketin unvanını yayınevine kullandırabilir',
        },
        'D',
        'Yönetmelik md. 19: Meslek mensupları yayıncılık yapamaz; ancak tek başına veya başka bir meslek mensubuyla yazdıkları kitapları bastırıp satmaları yayıncılık faaliyeti SAYILMAZ. Mesleki ve akademik unvan kullanılabilir; büro, şirket veya kurumun ad ve unvanı kullanılamaz ve yayınevlerine kullandırılamaz.',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 19',
    ),
    # düzey 2
    '0037': patch(
        'Meslek mensubu (K) ile (L)’nin ücret sözleşmeleri, iş sahiplerince süresi dolmadan feshedilmiştir. (K)’nin feshe yol açan bir kusuru yoktur; (L) ise feshe kendi kusur ve ihmaliyle yol açmıştır. Serbest Muhasebeci, Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavir Ücretlerinin Esasları Hakkında Yönetmelik’e göre, ücretle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': '(K)’ye ücretin tamamı, (L)’ye çalıştığı süreye düşen ücret ödenir',
            'B': '(K)’ye ve (L)’ye ücretin tamamı ödenir',
            'C': '(K)’ye çalıştığı süreye düşen ücret ödenir, (L)’ye ücret ödenmez',
            'D': '(K)’ye ve (L)’ye çalıştıkları süreye düşen ücret ödenir',
            'E': '(K)’ye ücretin tamamı ödenir, (L)’ye ücret ödenmez',
        },
        'E',
        'Ücret Yönetmeliği md. 17: Sözleşmenin iş sahibince feshi hâlinde meslek mensubunun ücretinin TAMAMI ödenir (K). Meslek mensubu bu duruma kendi kusur ve ihmaliyle yol açmışsa ücret ÖDENMEZ (L). Çalışılan süreye göre bölüştürme öngörülmemiştir.',
        ref='Ücretlerin Esasları Hakkında Yönetmelik md. 17',
    ),
    # düzey 2
    '0038': patch(
        'Serbest Muhasebeci, Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavir Ücretlerinin Esasları Hakkında Yönetmelik’e göre işin bırakılması ve devriyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Üzerine aldığı işi haklı bir sebep olmaksızın bırakan meslek mensubu, peşin aldığı ücreti geri verir',
            'B': 'İş sahibi, faaliyete başka bir meslek mensubunu katarsa sözleşmedeki ücretin onunla paylaşılmasını isteyebilir',
            'C': 'Sözleşmeyi iş sahibi feshederse, buna kusur ve ihmaliyle yol açmamış meslek mensubuna ücretin tamamı ödenir',
            'D': 'Anlaşmaya göre peşin verilmesi gereken ücret ödenmezse, meslek mensubu işe başlamak zorunda değildir',
            'E': 'İş sahibinin zorunlu bir durumda başka meslek mensubu katmaya yönelik yazılı istemi bir hafta cevapsız kalırsa sözleşme sona ermiş sayılır',
        },
        'B',
        'Ücret Yönetmeliği md. 19: İş sahibi, zorunlu durumlarda faaliyete başka meslek mensubu katmak isterse sözleşme yaptığı meslek mensubunun olurunu alır; ancak sözleşmedeki ücretin azaltılmasını ya da yeni meslek mensubuyla paylaşılmasını İSTEYEMEZ. Yazılı istem bir hafta içinde kabul edilmez veya cevapsız kalırsa sözleşme sona ermiş sayılır. İşi haklı sebep olmaksızın bırakma, iş sahibinin feshi ve peşin ücretin ödenmemesi md. 17’de düzenlenmiştir.',
        ref='Ücretlerin Esasları Hakkında Yönetmelik md. 17, 19',
    ),
    # düzey 2
    '0039': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’ne göre, meslek mensuplarının telefon rehberindeki kayıtlarıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Elektronik posta adresini yayınlatabilir',
            'B': 'Rehberin meslekler kısmında yer alabilir',
            'C': 'Kayıtların alfabetik sırada dizilmesi gerekir',
            'D': 'Büro adresini ve faks numarasını yayınlatabilir',
            'E': 'Kaydını diğerlerinden ayıran bir sembol kullanabilir',
        },
        'E',
        'Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 17: Meslek mensupları, alfabetik sırada dizilmek ve diğer meslek mensuplarından AYIRT EDİCİ ifade, SEMBOL veya işaret KULLANMAMAK koşuluyla rehberin meslekler kısmında ad, soyad, adres, telefon, faks, internet ve elektronik posta bilgilerini yayınlatabilir.',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 17',
    ),
    # düzey 2
    '0040': patch(
        'Serbest Muhasebeci, Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavir Ücretlerinin Esasları Hakkında Yönetmelik’e göre, işyeri merkezi dışındaki işlerin o yerdeki başka bir meslek mensubuna yaptırılmasıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Diğer yerdeki meslek mensubunun ücreti sözleşmeyle artırılabilir',
            'B': 'Ücret, tarifedeki esaslara göre paylaşılır',
            'C': 'İş sahibinden, sözleşmeyle belirlenmiş ücrete ek bir ödeme talep edilebilir',
            'D': 'Meslek mensupları, işin o kesiminden müşterek ve müteselsil sorumludur',
            'E': 'Diğer yerdeki meslek mensubunun ücreti, esaslara aykırı bir sözleşmeyle azaltılamaz',
        },
        'C',
        'Ücret Yönetmeliği md. 18: Meslek mensubu, işyeri merkezi dışındaki işleri anlaştığı o yerdeki meslek mensuplarına yaptırabilir; bu durumda iş sahibinden sözleşmedeki ücrete EK ÖDEME TALEP EDİLMEZ. Ücret tarifedeki esaslara göre paylaşılır; diğer meslek mensubunun ücreti bu esaslara aykırı biçimde azaltılamaz, artırılabilir. İşin o kesiminden müşterek ve müteselsil sorumluluk doğar.',
        ref='Ücretlerin Esasları Hakkında Yönetmelik md. 18',
    ),
    # düzey 2
    '0041': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’ne göre, personel istihdamıyla ilgili duyurular hakkında aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Meslek mensubu, personel ilanını bağlı olduğu odanın internet sitesi dışında yayınlatamaz',
            'B': 'Meslek mensubu, meslekle ilgili eğitim kurumlarının mezunlarına mesleği tanıtıcı bilgi veremez',
            'C': 'Meslek mensubu, bürosunun mesleki personel ihtiyacı için ancak bağlı olduğu odanın izniyle ilan verebilir',
            'D': 'Meslek mensubu, ortağı olduğu mesleki şirketin personel ihtiyacı için ilan veremez',
            'E': 'Meslek mensubu, meslekle ilgili eğitim kurumlarında öğrencilere bürosunu tanıtıcı bilgi verebilir',
        },
        'E',
        'Yönetmelik md. 20: Meslek mensupları, büroları, ortağı oldukları şirketler veya müşterilerinin mesleki personel ihtiyacı için ilan verebilir; bu maddede oda izni ya da ilanın yayınlanacağı yer bakımından bir sınır yoktur. Çalışma Usul ve Esasları Yönetmeliği md. 45 ise ilanın ciddiyet ve boyutunu işin gereğiyle sınırlar ve iş ilişkisinde bulunulan firmalar adına ilan verilmesine izin vermez. Meslekle ilgili eğitim kurumlarında ÖĞRENCİLERİ veya MEZUNLARI haberdar etmek amacıyla mesleği ve büro veya şirketini tanıtıcı bilgiler de verebilirler.',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 20',
    ),
    # düzey 2
    '0042': patch(
        'Bir iş sahibi, zorunlu bir durum nedeniyle faaliyete başka bir meslek mensubunu katmak istemiş ve sözleşme yaptığı meslek mensubundan yazılı olarak olur istemiştir. Meslek mensubu bir hafta içinde cevap vermemiştir. Serbest Muhasebeci, Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavir Ücretlerinin Esasları Hakkında Yönetmelik’e göre, bu durumda aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Sözleşme sona ermiş sayılır; iş sahibi başka bir meslek mensubuyla yeni sözleşme yapabilir',
            'B': 'İstem reddedilmiş sayılır; sözleşme aynı koşullarla devam eder',
            'C': 'Olur verilmiş sayılır; diğer meslek mensubu faaliyete aynı sözleşmeyle katılır',
            'D': 'Sözleşme askıya alınır; faaliyeti sürdürecek meslek mensubunu oda belirler',
            'E': 'Sözleşme devam eder; iş sahibi ücretin iki meslek mensubu arasında paylaşılmasını isteyebilir',
        },
        'A',
        'Ücret Yönetmeliği md. 19: Muvafakat, yazılı istemden itibaren bir hafta içinde verilmezse ya da süre cevapsız geçerse sözleşme SONA ERMİŞ SAYILIR ve iş sahibi başka bir meslek mensubuyla yeni sözleşme yapabilir. İş sahibi, ücretin azaltılmasını veya paylaşılmasını isteyemez.',
        ref='Ücretlerin Esasları Hakkında Yönetmelik md. 19',
    ),
    # düzey 2
    '0043': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’ne göre, meslek mensuplarının medya ilişkileriyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Kazançları hakkında reklam niteliğinde yayında bulunamaz',
            'B': 'Eskiden hizmet verdiği müşterisi hakkında tekzip yayınlayamaz',
            'C': 'Büro açılışını, ücret bilgisi içermeyen bir gazete ilanıyla duyurabilir',
            'D': 'İş sahibinin adını reklam olabilecek nitelikte kullanamaz',
            'E': 'Katıldığı televizyon programında reklam sayılabilecek açıklamalardan kaçınmak zorundadır',
        },
        'C',
        'Yönetmelik md. 21/1-a: Meslek mensupları büro açılışlarını basın ve yayın yoluyla DUYURAMAZ; ilanda ücret bilgisi bulunmaması bir istisna değildir. Tekzip yayınlama ve reklam niteliğinde yayın yasağı (b), programlarda reklamdan kaçınma (c) ve iş sahibinin adını reklam olabilecek nitelikte kullanmama (ç) aynı maddede düzenlenmiştir.',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 21',
    ),
    # düzey 2
    '0044': patch(
        'Bağımlı çalışan bir meslek mensubuna, kararlarını etkilemek amacıyla teşvik teklif edilmiştir. Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, aşağıdakilerden hangisi alınabilecek önlemlerden biri değildir?',
        {
            'A': 'Teklifin hemen üst yönetime bildirilmesi',
            'B': 'Teklif alabilecek yakın aile üyelerine tehditler hakkında bilgi verilmesi',
            'C': 'İşverenin yönetişimden sorumlu olanlarına bilgi verilmesi',
            'D': 'Yasal tavsiye alındıktan sonra meslek örgütüne bilgi verilmesi',
            'E': 'Teklifin, işverene bildirilmeden kabul edilmesi',
        },
        'E',
        'Etik İlkeler md. 85: Teşvik teklifinde üst yönetime veya yönetişimden sorumlu olanlara bilgi verilmesi, yasal tavsiye alınarak meslek örgütüne bilgi verilmesi ve yakın aile üyelerinin bilgilendirilmesi önlemler arasındadır. Tehdit kabul edilebilir düzeye indirilemiyorsa teşvik KABUL EDİLMEMELİDİR.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 84, 85',
    ),
    # düzey 0
    '0045': patch(
        'Bir meslek mensubu, internet sitesini arama motorlarına kaydettirmektedir. Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’ne göre, aşağıdakilerden hangisini anahtar kelime olarak kullanamaz?',
        {
            'A': 'Adını ve soyadını',
            'B': 'Sunduğu hizmetin türünü',
            'C': 'Büro unvanını',
            'D': 'Bulunduğu şehri',
            'E': 'Kayıtlı olduğu odayı',
        },
        'B',
        'Yönetmelik md. 22/3-b: Anahtar kelime olarak ad, soyad, büro unvanı, ortaklık büro unvanı, mesleki şirket unvanı, bulunulan şehir ve kayıtlı olunan oda dışında bir sözcük ya da tanıtım amaçlı ibare kullanılamaz. HİZMETİN TÜRÜ bu sayılanlar arasında değildir.',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 22',
    ),
    # düzey 0
    '0046': patch(
        'Serbest Muhasebeci, Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavir Ücretlerinin Esasları Hakkında Yönetmelik’e göre, ücretin bir işe hasredilmesiyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'İş sahibine ait giderler için meslek mensubu avans isterse, iş sahibi avans vermek zorunda değildir',
            'B': 'Birden çok işe ait ücretlerle ilgili olarak tek bir sözleşme yapılması mümkündür',
            'C': 'Meslek mensubunun işle ilgili seyahat giderlerinin iş sahibince ödenmesi zorunludur',
            'D': 'Sözleşmede aksine hüküm yoksa, işle ilgili olarak sonradan ortaya çıkacak işler ayrıca ücrete tabidir',
            'E': 'İşin yapılması sırasında ödenen, iş sahibine ait vergi, resim ve harçlar iş sahibinin sorumluluğundadır',
        },
        'A',
        'Ücret Yönetmeliği md. 20: İş sahibine ait vergi, resim, harç ve giderler için meslek mensubunca istenmesi hâlinde avans verilmesi ZORUNLUDUR. Sonradan ortaya çıkan işlerin ayrıca ücrete tabi olması, giderlerin ve işle ilgili seyahat giderlerinin iş sahibince karşılanması ve birden çok iş için tek sözleşme yapılabilmesi aynı maddededir.',
        ref='Ücretlerin Esasları Hakkında Yönetmelik md. 20',
    ),
    # düzey 0
    '0047': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, yeminli mali müşavirlerin tasdik edecekleri belgeler ile tasdike ilişkin usul ve esaslar aşağıdakilerden hangisince çıkarılacak yönetmeliklerle belirlenir?',
        {
            'A': 'Hazine ve Maliye Bakanlığı',
            'B': 'Sermaye Piyasası Kurulu',
            'C': 'Birlik Yönetim Kurulu',
            'D': 'Kamu Gözetimi, Muhasebe ve Denetim Standartları Kurumu',
            'E': 'Birlik Genel Kurulu',
        },
        'A',
        '3568 md. 12: Tasdik edilecek belgeler, tasdik konuları ve tasdike ilişkin usul ve esaslar MALİYE BAKANLIĞINCA (bugünkü adıyla Hazine ve Maliye Bakanlığı) çıkarılacak yönetmeliklerle belirlenir.',
        ref='3568 sayılı Kanun md. 12',
    ),
    # düzey 0
    '0048': patch(
        'I. Meslek ruhsatını kiralamak – Meslek mensupları arasında ve iş sahipleriyle ilişkilerde haksız rekabet\nII. Ücretsiz hizmet vermek – Ücret ve diğer mali nitelikteki uygulamalar ile haksız rekabet\nIII. Muhasebe standartlarına uymamak – Reklam yoluyla haksız rekabet\n\nSerbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’ne göre, yukarıdaki davranış – haksız rekabet türü eşleştirmelerinden hangileri doğrudur?',
        {
            'A': 'Yalnız I',
            'B': 'Yalnız III',
            'C': 'I ve II',
            'D': 'II ve III',
            'E': 'I, II ve III',
        },
        'C',
        'Ruhsatın kiralanması meslek mensupları arasında ve iş sahipleriyle ilişkilerde (md. 6/1-d), ücretsiz hizmet vermek ücret ve diğer mali nitelikteki uygulamalarda (md. 7/1-a) haksız rekabettir. III YANLIŞ: Muhasebe ve denetim standartlarına uymamak md. 6/1-a’da, meslek mensupları arasında ve iş sahipleriyle ilişkilerde haksız rekabet olarak sayılmıştır.',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 6, 7',
    ),
    # düzey 2
    '0049': patch(
        'Serbest Muhasebeci, Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavir Ücretlerinin Esasları Hakkında Yönetmelik’e göre, bir iş sahibiyle süreli ücret sözleşmesi yapacak meslek mensubu, sözleşme süresini en az ne kadar belirlemelidir?',
        {
            'A': 'Üç ay',
            'B': 'Altı ay',
            'C': 'Bir yıl',
            'D': 'İki yıl',
            'E': 'Üç yıl',
        },
        'C',
        'Ücret Yönetmeliği md. 14: Ücret sözleşmeleri münferit ya da süreli olarak yapılabilir. Süreli sözleşmelerin en az BİR YILLIK olması şarttır.',
        ref='Ücretlerin Esasları Hakkında Yönetmelik md. 14',
    ),
    # düzey 2
    '0050': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’ne göre, meslek mensuplarının internet uygulamalarıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'İnternet sitesinde mezun olduğu üniversiteye ve bildiği yabancı dile yer verebilir',
            'B': 'Mesleki faaliyetini sürdüreceği internet sitesini “.com” uzantısıyla kurabilir',
            'C': 'İş sağlama amacıyla ve haksız rekabete yol açacak şekilde sitesine yönlendiren kısa yollar kullanamaz',
            'D': 'İnternet sitesinde mesleki makalelerini ve bilimsel çalışmalarını yayınlayabilir',
            'E': 'Sanal ofis benzeri uygulamaları, ilgilisinin dışındakilerin kullanımına açamaz',
        },
        'B',
        'Yönetmelik md. 22/2: Mesleki faaliyetin internet üzerinden sürdürülmesi amacıyla yalnızca MESLEKİUNVANI.TR uzantılı site kurulabilir. Mezun olunan üniversite ve yabancı dil bilgisi (md. 22/3-a), makale yayını ve sanal ofis uygulamalarının başkalarına kapalı olması (md. 22/2) ile yönlendirici kısa yol yasağı (md. 22/3-c) aynı maddededir.',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 22',
    ),
    # düzey 2
    '0051': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, kanunen yetkisi olmadığı hâlde meslek unvanlarını kullananlar hakkında aşağıdakilerden hangisi uygulanır?',
        {
            'A': 'Bir yıldan iki yıla kadar hapis ve adlî para cezası',
            'B': 'Üç aydan altı aya kadar hapis ve adlî para cezası',
            'C': 'Yüz güne kadar adlî para cezası',
            'D': 'İdari para cezası',
            'E': 'Altı aydan bir yıla kadar hapis ve adlî para cezası',
        },
        'E',
        '3568 md. 49: Md. 3’ün birinci fıkrasına aykırı davrananlar, yani meslek unvanlarını yetkisi olmadan kullananlar hakkında ALTI AYDAN BİR YILA kadar hapis VE adlî para cezasına hükmolunur. Yüz güne kadar adlî para cezası, md. 49’da sayılan başka aykırılıklar içindir.',
        ref='3568 sayılı Kanun md. 3, 49',
    ),
    # düzey 2
    '0052': patch(
        'Serbest Muhasebeci, Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavir Ücretlerinin Esasları Hakkında Yönetmelik’e göre, ücretin ödenme zamanıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Peşin ödeme esastır ve taksitle ödeme kararlaştırılamaz',
            'B': 'Aylık taksitle ödeme esastır, ancak iş bitiminde ödeneceği kararlaştırılabilir',
            'C': 'Peşin ödeme esastır, ancak iş yapıldıkça taksitle ödeneceği kararlaştırılabilir',
            'D': 'İş bitiminde ödeme esastır, ancak peşin ödeneceği kararlaştırılabilir',
            'E': 'Ödeme zamanı, sözleşmeye bakılmaksızın ücret tarifesine göre belirlenir',
        },
        'C',
        'Ücret Yönetmeliği md. 21: Ücretin PEŞİN olarak ödenmesi esastır. Ancak sözleşmeye, ücretin iş yapıldıkça taksit taksit ödeneceğine dair hüküm konulabilir.',
        ref='Ücretlerin Esasları Hakkında Yönetmelik md. 21',
    ),
    # düzey 2
    '0053': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’ne göre, oda haksız rekabetle mücadele kurulunun oluşumu ve görev süresiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Görev süresi biten üye yeniden görevlendirilemez',
            'B': 'Üyelerinin görev süresi, oda yönetim kurulununkinden bağımsız olarak iki yıldır',
            'C': 'Üyeleri, en az üç yıl kıdemli meslek mensupları arasından oda genel kurulunca seçilir',
            'D': 'Üyeleri, en az üç yıl kıdemli meslek mensupları arasından oda yönetim kurulunca görevlendirilir',
            'E': 'Üye sayısı, biri başkan olmak üzere en az beştir',
        },
        'D',
        'Yönetmelik md. 25: Kurul, biri başkan olmak üzere en az üç üyeden oluşur; üye sayısı binden fazla olan odalarda kurul üye sayısını oda yönetim kurulu belirler. Üyeler en az ÜÇ YIL kıdemli meslek mensupları arasından ODA YÖNETİM KURULU tarafından görevlendirilir (kıdem şartı 24.02.2025 değişikliğiyle beş yıldan üç yıla indirilmiştir). En az beş üye şartı Birlik kurulu içindir (md. 28). Görev süresi oda yönetim kurulununki kadardır ve süresi biten üye yeniden görevlendirilebilir (md. 27).',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 25, 27, 28',
    ),
    # düzey 2
    '0054': patch(
        'Bir iş sahibinin, ücret sözleşmesinde belirttiği tebligat adresi değişmiştir. Serbest Muhasebeci, Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavir Ücretlerinin Esasları Hakkında Yönetmelik’e göre, iş sahibinin bu değişikliği bildirmesiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'En geç üç gün içinde, taahhütlü mektupla meslek mensubuna bildirir',
            'B': 'En geç on beş gün içinde, taahhütlü mektupla meslek mensubuna bildirir',
            'C': 'En geç on beş gün içinde, dilekçeyle meslek mensubunun bağlı olduğu odaya bildirir',
            'D': 'En geç bir ay içinde, taahhütlü mektupla meslek mensubuna bildirir',
            'E': 'En geç üç gün içinde, dilekçeyle meslek mensubunun bağlı olduğu odaya bildirir',
        },
        'A',
        'Ücret Yönetmeliği md. 23: İş sahibinin tebligat adresi sözleşmede belirttiği adrestir. Adres değişikliği en geç ÜÇ GÜN içinde, iş sahibi tarafından TAAHHÜTLÜ MEKTUPLA meslek mensubuna bildirilir.',
        ref='Ücretlerin Esasları Hakkında Yönetmelik md. 23',
    ),
    # düzey 2
    '0055': patch(
        'Bir meslek mensubu, iş almak için asgari ücret tarifesinin altında ücret istemiş ve aynı işi yürüten meslektaşının hizmetlerini yanıltıcı açıklamalarla kötülemiştir. Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’ne göre, bu iki davranışla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Ücret istemi haksız rekabettir, meslektaşı hakkındaki açıklaması değildir',
            'B': 'Ücret istemi de meslektaşı hakkındaki açıklaması da haksız rekabettir',
            'C': 'Meslektaşı hakkındaki açıklaması haksız rekabettir, ücret istemi değildir',
            'D': 'İkisi de ancak meslektaşı müşterisini kaybederse haksız rekabet sayılır',
            'E': 'İkisi de iş sahibinin bilgisi dâhilindeyse haksız rekabet sayılmaz',
        },
        'B',
        'Haksız Rekabet ve Reklam Yasağı Yönetmeliği: Asgari ücret tarifesinin ALTINDA ücret talep etmek md. 7/a’da, meslek mensuplarının hizmetlerini yanıltıcı açıklamalarla KÖTÜLEMEK md. 8/b’de haksız rekabet olarak sayılmıştır. Zararın gerçekleşmesi veya iş sahibinin bilgisi koşul değildir.',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 7, 8',
    ),
    # düzey 2
    '0056': patch(
        'I. Sözleşme değerinin altında serbest meslek makbuzu düzenlemek\nII. Üçüncü kişilere menfaat sağlayarak iş almak\nIII. Sahip olmadığı meslek unvanını kullanmak\nIV. İş sahiplerinden emanet para toplamak\n\nSerbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’ne göre, yukarıdakilerden hangileri ücret ve diğer mali nitelikteki uygulamalar ile haksız rekabet hâllerindendir?',
        {
            'A': 'I ve II',
            'B': 'II ve III',
            'C': 'III ve IV',
            'D': 'I, II ve IV',
            'E': 'I, II, III ve IV',
        },
        'D',
        'Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 7; emanet para toplamayı (ç), sözleşme değerinin altında makbuz veya fatura düzenlemeyi (d) ve üçüncü kişilere menfaat sağlayarak iş almayı (e) sayar. Sahip olmadığı meslek unvanını kullanmak ise REKLAM YOLUYLA haksız rekabettir (md. 8/1-d).',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 7, 8',
    ),
    # düzey 3
    '0057': patch(
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’ne göre, aşağıdakilerden hangisi oda haksız rekabetle mücadele kurulunun görev ve yetkilerinden biri değildir?',
        {
            'A': 'Bülten ve sirküler yayınlanması konusunda oda yönetim kuruluna önerilerde bulunmak',
            'B': 'Reklam kurallarına aykırı davrandığını tespit ettiği meslek mensubuna disiplin cezası vermek',
            'C': 'Aykırılığın tespiti hâlinde durumu, yaptırım önerisiyle birlikte oda yönetim kuruluna sunmak',
            'D': 'Oda yönetim kurulunca görevlendirilmek kaydıyla denetim ve soruşturma yapmak',
            'E': 'Yıllık çalışma faaliyet raporunu genel kuruldan önce oda yönetim kuruluna sunmak',
        },
        'B',
        'Yönetmelik md. 26: Kurul, görevlendirilmek kaydıyla denetim ve soruşturma yapar, aykırılığı uygun gördüğü YAPTIRIM ÖNERİSİYLE oda yönetim kuruluna sunar, yıllık raporunu verir ve yayınlar konusunda önerilerde bulunur. Disiplin cezası verme yetkisi yoktur; aykırılık hâlinde odalarca disiplin soruşturması başlatılır (md. 32).',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 26, 32',
    ),
    # düzey 2
    '0058': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, bir meslek mensubu hakkında disiplin cezasını ilk derecede aşağıdakilerden hangisi verir?',
        {
            'A': 'Hazine ve Maliye Bakanlığı',
            'B': 'Birlik Disiplin Kurulu',
            'C': 'Oda yönetim kurulu',
            'D': 'Oda disiplin kurulu',
            'E': 'Birlik Yönetim Kurulu',
        },
        'D',
        '3568 md. 26: Disiplinle ilgili kararları ve cezaları vermek ODA DİSİPLİN KURULUNUN görevidir. Birlik Disiplin Kurulu, oda disiplin kurullarının kararlarına karşı yapılan itirazları inceler (md. 38).',
        ref='3568 sayılı Kanun md. 26, 38',
    ),
    # düzey 2
    '0059': patch(
        'Meslek mensubunun sorumluluğu ve yasakları bakımından aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Meslek mensubu asgari ücret tarifesinin altında iş kabul edemez',
            'B': 'Meslek mensubu iş elde etmek için reklam yapamaz',
            'C': 'Meslek mensubu, hizmet akdiyle bağlı çalışırken aynı anda serbest meslek faaliyeti yürütebilir',
            'D': 'Meslek mensubu limited ve anonim şirketlere ortak olabilir',
            'E': 'Meslek mensubu, meslek icrası sırasında kendi adına ya da başkası hesabına ticari faaliyette bulunamaz',
        },
        'C',
        '3568 md. 45: meslek mensupları gerçek ve tüzel kişilere tabi ve işyerlerine bağlı olarak hizmet akdiyle çalışamazlar. Bağımlı çalışan meslek mensubu ruhsatını korur ancak aynı anda SERBEST MESLEK FAALİYETİ yürütemez.',
    ),
    # düzey 3
    '0060': patch(
        'I. Acentelik yapabilirler.\nII. Limited şirkete ortak olabilirler.\nIII. Ticari vekillik yapabilirler.\nIV. Bilirkişilik yapabilirler.\n\nSerbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, meslek mensuplarıyla ilgili yukarıdaki ifadelerden hangileri yanlıştır?',
        {
            'A': 'I ve II',
            'B': 'I ve III',
            'C': 'I, III ve IV',
            'D': 'II ve IV',
            'E': 'Yalnız I',
        },
        'B',
        'Çalışma Usul Yönetmeliği md. 43: Meslek mensupları ACENTELİK (I) ve TİCARİ VEKİLLİK (III) yapamaz. Limited şirkete ortak olmak (II) ve bilirkişilik yapmak (IV) md. 47’de meslekle bağdaşan işler arasında sayılmıştır.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 43, 47',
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
    print(f"1 paket / {len(PATCHES)} soru (Sorumluluk ve Yasaklar yapisal kalibrasyon) iki repoda dogrulandi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
