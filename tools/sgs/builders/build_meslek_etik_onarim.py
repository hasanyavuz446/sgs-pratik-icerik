#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mesleki Degerler ve Etik — YAPISAL kalibrasyon (kalip kok -> kural uygulamasi).

Hukuk ailesi yapisal kalibrasyon turu. Paketin 60 sorusunun TAMAMI yeniden
yazildi. tools/sgs/yapisal_pipeline.py ile uretildi.

Agustos yapisal kalibrasyonundaki olay tabanli 60 soru korunarak onarildi: genisletilmis ELEME_ISARETI olcutune gore 54 mutlak ifadeli sik ayni dogruluk degerini koruyacak bicimde yeniden yazildi; gerekce tasiyan 11 dogru sik kisaltildi. Kor ogrenci %31 -> %25.

IKI KAPI: §5 boy (beraberlik + oncul secicileri DAHIL) · §1 bilissel duzey
(60'lik pakette duzey 0 <=6, duzey 0+1 <=24, duzey 2 >=24, duzey 3 >=12).

Dayanak: TURMOB Meslek Ahlak Kurallari · IESBA Etik Kurallari · 3568 sayili Kanun md. 1, 43-48 · VUK mukerrer md. 227 · TBK md. 502 vd.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
APP_ROOT = ROOT.parent / "smmm_sgs_pratik" / "assets"
RELATIVE_PATH = "content/meslek_hukuku/mesleki_degerler_etik.json"
STYLE_REF = 'SGS Meslek Hukuku (gercek sinav yapisina kalibre: olay + kural uygulamasi)'
ONEK = "mh-etik-gen-"


def patch(stem, options, answer, solution, ref='TURMOB Meslek Ahlak Kurallari'):
    return {
        "stem": stem, "options": options, "answer": answer, "solution": solution,
        "source": {"kind": "generated", "styleRef": STYLE_REF,
                   "legislationRef": ref},
        "validYear": 2026, "mockExamId": None,
    }


_PATCHES = {
    # düzey 2
    '0001': patch(
        'Bir meslek mensubu; iş sahibinin uygunsuz baskısıyla rapordaki görüşünü değiştirmiş, gerekli bilgi ve beceriye sahip olmadığı bir işi kabul etmiş ve müşterisinin gizli bilgisini kendi yatırımında kullanmıştır. Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, bu davranışlarla doğrudan ihlal edilen temel etik ilkeler sırasıyla aşağıdakilerden hangisidir?',
        {
            'A': 'Mesleki davranış – Tarafsızlık – Gizlilik',
            'B': 'Tarafsızlık – Mesleki yeterlilik ve özen – Gizlilik',
            'C': 'Tarafsızlık – Gizlilik – Mesleki davranış',
            'D': 'Mesleki yeterlilik ve özen – Mesleki davranış – Dürüstlük',
            'E': 'Gizlilik – Mesleki yeterlilik ve özen – Tarafsızlık',
        },
        'B',
        'Etik İlkeler md. 1: Üçüncü kişilerin uygunsuz baskısının mesleki kararı etkilemesi TARAFSIZLIK, gerekli bilgi ve beceriye sahip olmadan iş kabulü MESLEKİ YETERLİLİK VE ÖZEN, gizli bilginin kişisel çıkar için kullanılması GİZLİLİK ilkesini ihlal eder (md. 8, 10, 12).',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 1, 8, 10, 12',
    ),
    # düzey 3
    '0002': patch(
        'I. Müşteri bilgisini, yasal bir süreçte kanıt sağlamak amacıyla açıklamak\nII. Müşteri bilgisini, ücret karşılığında rakip bir firmaya açıklamak\nIII. Müşteri bilgisini, meslek örgütünün yürüttüğü soruşturma için vermek\n\nSerbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, yukarıdakilerden hangileri gizlilik ilkesine aykırıdır?',
        {
            'A': 'Yalnız II',
            'B': 'I ve II',
            'C': 'II ve III',
            'D': 'I ve III',
            'E': 'I, II ve III',
        },
        'A',
        'Etik İlkeler md. 12: Müşteri bilgisi ÇIKAR KARŞILIĞINDA üçüncü kişilere açıklanamaz (II). Yasal süreçte belge veya kanıt sağlamak (I) ve meslek örgütünün yürüttüğü soruşturmaya veri sağlamak (III) ise açıklamanın gerekli veya uygun olabileceği hâllerdendir (md. 14).',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 12, 14',
    ),
    # düzey 2
    '0003': patch(
        'Bir mesleki şirketin üç ortağından biri, (Y) AŞ’nin bağımsız yönetim kurulu üyesidir. Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, (Y) AŞ’ye mesleki hizmet verilmesiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Mesleki şirket de şirketin öteki ortakları da hizmet verebilir',
            'B': 'Mesleki şirket hizmet veremez, öteki ortaklar kendi adlarına hizmet verebilir',
            'C': 'Mesleki şirket de şirketin öteki ortakları da hizmet veremez',
            'D': 'Mesleki şirket, işi öteki ortaklardan birinin yürütmesi koşuluyla hizmet verebilir',
            'E': 'Mesleki şirket hizmet verebilir, öteki ortaklar kendi adlarına hizmet veremez',
        },
        'C',
        'Çalışma Usul Yönetmeliği md. 43 (14.01.2026 değişikliği): MESLEKİ ŞİRKETLER ve bu şirketlerin ORTAKLARI, şirket ortaklarından herhangi birinin bağımsız yönetim kurulu üyesi olduğu anonim şirketlere hizmet veremez. İşi hangi ortağın yürüttüğü sonucu değiştirmez.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 43',
    ),
    # düzey 2
    '0004': patch(
        'Çalışanlar listesine kayıtlı olmayan bir serbest muhasebeci mali müşavir, (M) AŞ’de hizmet akdiyle çalışmaktadır. (M) AŞ, (N) Ltd. Şti.’nin ortağıdır. Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, meslek mensubunun Kanun’un 2’nci maddesi kapsamında hizmet vermesiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': '(M) AŞ’ye de (N) Ltd. Şti.’ye de hizmet verebilir',
            'B': '(M) AŞ’ye hizmet verebilir, (N) Ltd. Şti.’ye hizmet veremez',
            'C': '(M) AŞ’ye hizmet veremez, (N) Ltd. Şti.’ye hizmet verebilir',
            'D': '(M) AŞ’ye de (N) Ltd. Şti.’ye de hizmet veremez',
            'E': '(N) Ltd. Şti.’ye, (M) AŞ’nin yazılı izniyle hizmet verebilir',
        },
        'D',
        'Çalışma Usul Yönetmeliği md. 44 (14.01.2026 değişikliği): Bir işyerine bağlı hizmet akdiyle çalışan meslek mensupları, ÇALIŞTIKLARI İŞLETMELERE ve bu işletmelerin doğrudan ya da dolaylı HİSSEDARI ya da iştiraki olduğu işletmelere Kanun’un 2’nci maddesi kapsamında hizmet veremez. İşverenin izni istisna olarak düzenlenmemiştir.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 44',
    ),
    # düzey 3
    '0005': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, meslek mensuplarının işyerlerinde çalıştırabilecekleri kişilerle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Mesleği yapması yetkili mercilerce yasaklanan kişiler, mesleki olmayan büro işlerinde çalıştırılabilir',
            'B': 'Mesleki faaliyet için gerekli olmayan yardımcı elemanlar da çalıştırılabilir',
            'C': 'Yardımcı eleman çalıştırılması, bağlı olunan odanın iznine tabidir',
            'D': 'Çalıştırılacak kişilerin en az yarısının ruhsatlı meslek mensubu olması gerekir',
            'E': 'Çalıştırılacak kişilerde öncelik, ruhsatlı meslek mensubu veya stajyer meslek mensubunundur',
        },
        'E',
        'Çalışma Usul Yönetmeliği md. 22: Yalnız mesleki faaliyet için gerekli yardımcı elemanlar çalıştırılabilir ve öncelik RUHSATLI veya STAJYER meslek mensubunundur. Mesleği yapması yasaklananlar, hangi işte olursa olsun meslek mensubunun yanında çalıştırılamaz. Yönetmelik oda izni veya oran şartı öngörmez.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 22',
    ),
    # düzey 2
    '0006': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, aşağıdakilerden hangisi meslekle ve meslek onuruyla bağdaşmayan hâllerden biri değildir?',
        {
            'A': 'Bilimsel bir kuruluşun yönetim kurulu üyeliği görevinde bulunmak',
            'B': 'Mesleki etik ve mesleki bağımsızlık kurallarını ihlal etmek',
            'C': 'İlgili mevzuat gereğince müşterisine vermesi gereken bilgiyi vermemek',
            'D': 'Kanunlara göre yapılması yasak olan işlerden herhangi birini yapmak',
            'E': 'Yanında çalıştırdığı kişilere karşı uygunsuz davranışlarda bulunmak',
        },
        'A',
        'Çalışma Usul Yönetmeliği md. 42; çalışanlara karşı uygunsuz davranışı (a), bilgi vermemeyi veya kasten yanıltıcı bilgi vermeyi (c), yasak işleri yapmayı (d) ve etik ile bağımsızlık kurallarını ihlali (e) bağdaşmayan hâller olarak sayar. Hayri ve İLMÎ KURULUŞLARIN yönetim kurulu üyeliği ise meslekle bağdaşan işlerdendir (md. 47/a).',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 42, 47',
    ),
    # düzey 2
    '0007': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, aşağıdakilerden hangisi meslekle bağdaşan işlerden biri değildir?',
        {
            'A': 'Seminer ve konferanslara katılmak',
            'B': 'Komandit şirkette komanditer ortak olmak',
            'C': 'Bilirkişilik yapmak',
            'D': 'Anonim şirkette yönetim kurulu başkanlığı',
            'E': 'Tasfiye memurluğu yapmak',
        },
        'D',
        'Çalışma Usul Yönetmeliği md. 43: Meslek mensupları anonim şirketlerin YÖNETİM KURULU ÜYELİĞİ VE BAŞKANLIĞI görevinde bulunamaz; bağımsız yönetim kurulu üyeliği ticari faaliyet sayılmaz (14.01.2026 değişikliği). Kamu payı bulunan kurumlardaki görevler için 3568 sayılı Kanun md. 45’teki istisna saklıdır. Bilirkişilik ve tasfiye memurluğu (a), komanditer ortaklık (b) ile seminer ve konferanslara katılma (f) md. 47’de meslekle bağdaşan işler arasında sayılmıştır.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 43, 47',
    ),
    # düzey 2
    '0008': patch(
        'I. Limited şirkette ortak olmak\nII. Limited şirkette müdür olmak\nIII. Üyesi olduğu ve kurumlar vergisinden muaf yapı kooperatifinin yönetim kurulu üyeliğinde bulunmak\nIV. Acentelik yapmak\n\nSerbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, yukarıdakilerden hangileri meslek mensuplarının yapabileceği, meslekle bağdaşan işlerdendir?',
        {
            'A': 'I ve II',
            'B': 'I ve III',
            'C': 'II ve IV',
            'D': 'I, II ve III',
            'E': 'I, III ve IV',
        },
        'B',
        'Çalışma Usul Yönetmeliği md. 47: Limited şirkette ortak olmak (I) ve üyesi olunan, kurumlar vergisinden muaf yapı kooperatifinin yönetim kurulu üyeliği (III) meslekle bağdaşır. Limited şirkette MÜDÜRLÜK (II) ve ACENTELİK (IV) md. 43’te yasaklanmıştır.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 43, 47',
    ),
    # düzey 3
    '0009': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, çalışanlar listesine kayıtlı serbest muhasebeci mali müşavirlerin hizmet akdiyle çalışmasıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Bir ticaret şirketinin muhasebe biriminde bu unvanla hizmet akdiyle çalışabilirler',
            'B': 'Bağımsız denetim kuruluşunun denetim ekibinde hizmet akdiyle çalışmaları yasak kapsamındadır',
            'C': 'Müşterilerinin işyerinde, odaya bildirimde bulunarak hizmet akdiyle çalışabilirler',
            'D': 'Hizmet akdiyle çalışma yasağı, yeminli mali müşavirler için öngörülmüştür; onları kapsamaz',
            'E': 'Ortağı oldukları mesleki şirkette hizmet akdiyle çalışmaları yasak kapsamında değildir',
        },
        'E',
        'Çalışma Usul Yönetmeliği md. 44 (14.01.2026 değişikliği): Çalışanlar listesine kayıtlı SMMM’ler bu unvanla, mesleki işlerin yürütülmesi için gerçek ve tüzel kişilere bağlı olarak hizmet akdiyle çalışamaz. ORTAĞI OLDUKLARI MESLEKİ ŞİRKETTEKİ ve bağımsız denetim kuruluşlarının denetim ekiplerindeki çalışmalar bu yasak kapsamında değerlendirilmez.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 44',
    ),
    # düzey 2
    '0010': patch(
        'Bir firmanın, defter tutma işi için meslek mensubu (K) ile sözleşmesi devam etmektedir. Meslek mensubu (L), aynı iş için bu firmaya hizmet vermeye girişmiştir. Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, (L)’nin davranışı aşağıdaki kurallardan hangisine doğrudan aykırıdır?',
        {
            'A': 'Ticari faaliyette bulunmama',
            'B': 'Mesleki bilgiyi eğitimle geliştirme',
            'C': 'Haksız rekabetten kaçınma',
            'D': 'Sır saklama yükümlülüğü',
            'E': 'Büro edinme zorunluluğu',
        },
        'C',
        'Çalışma Usul Yönetmeliği md. 10 “HAKSIZ REKABET” başlığı altında, başka bir meslek mensubuyla mesleki sözleşmesi devam eden gerçek ve tüzel kişilere mesleki hizmet vermeye girişilmesini yasaklar. (L)’nin davranışı bu nedenle haksız rekabet kuralına aykırıdır.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 10',
    ),
    # düzey 2
    '0011': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, aşağıdakilerden hangisi gizli bir bilgiyi açıklama kararı verilirken dikkate alınması gereken noktalardan biri değildir?',
        {
            'A': 'Bilgilerin uygun ve doğrulanmış olup olmadığı',
            'B': 'İlgili tarafların çıkarlarının zarar görüp görmeyeceği',
            'C': 'Bilginin kime verileceği',
            'D': 'Bilginin hangi yöntemle verileceği',
            'E': 'Açıklamanın meslek mensubuna sağlayacağı ekonomik yarar',
        },
        'E',
        'Etik İlkeler md. 15: Açıklama kararında tarafların çıkarlarının zarar görüp görmeyeceği, bilgilerin uygun ve doğrulanmış olup olmadığı ve bilginin kime, hangi yöntemle verileceği dikkate alınır. Meslek mensubunun EKONOMİK YARARI ölçüt değildir; gizli bilgi kişisel çıkar için kullanılamaz (md. 12).',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 12, 15',
    ),
    # düzey 2
    '0012': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, yeminli mali müşavirlere ilişkin aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Tasdik işlerinde Birlik tarafından verilen mührü kullanırlar',
            'B': 'Doğru olmayan tasdikte, tasdikin kapsamını aşan vergilerden de sorumludurlar',
            'C': 'Eşleri olan serbest muhasebeci mali müşavirin baktığı işleri tasdik edemezler',
            'D': 'Yaptıkları tasdikin kapsamını raporda açıkça belirtirler',
            'E': 'Kardeşlerinin yöneticisi olduğu firmaların işlerine bakamazlar',
        },
        'B',
        'Çalışma Usul Yönetmeliği md. 41: Tasdikin doğru olmaması hâlinde sorumluluk TASDİKİN KAPSAMI İLE SINIRLIDIR; bu kapsamda ziyaa uğratılan vergilerden ve cezalardan mükellefle birlikte müştereken ve müteselsilen sorumlu olunur, kapsam raporda belirtilir. Mührü Birlik verir (md. 40). Eşin (boşanmış olsa dahi), usul ve füruun ve üçüncü dereceye kadar (bu derece dâhil) kan ve sıhri hısımların yönetici olduğu firmaların işlerine bakılamaz; bu kişiler serbest muhasebeci mali müşavirse baktıkları işler tasdik edilemez (md. 39).',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 39, 40, 41',
    ),
    # düzey 2
    '0013': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, meslek mensuplarının ticari faaliyette bulunamamasıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Komandit şirketlerde komandite ortak olabilirler',
            'B': 'Ticari vekillik ve acentelik yapamazlar',
            'C': 'Limited şirketlerde müdürlük görevinde bulunamazlar',
            'D': 'Kendi mesleki faaliyetleri dışında serbest meslek faaliyetinde bulunamazlar',
            'E': 'Kolektif şirketlerde ortak olamazlar',
        },
        'A',
        'Çalışma Usul Yönetmeliği md. 43: Meslek mensupları adi ve kolektif şirketlerde ortak, komandit şirketlerde KOMANDİTE ortak olamaz. Ticari mümessillik, ticari vekillik ve acentelik ile limited şirket müdürlüğü yapamaz, mesleki faaliyetleri dışında serbest meslek faaliyetinde bulunamazlar. Komanditer ortaklık ise serbesttir (md. 47/b).',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 43, 47',
    ),
    # düzey 1
    '0014': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, reklam yasağıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Meslek mensupları yayıncılık yapamazlar',
            'B': 'Meslek mensupları, iş elde etmek için dolaylı yöntemlerle de reklam yapamazlar',
            'C': 'Meslek mensupları, tanıtıcı broşürlerinde hâlen iş yaptıkları müşterileri açıklayamazlar',
            'D': 'Meslek mensupları, gazetelerde devamlılık arz edecek şekilde mesleki yazı yazabilirler',
            'E': 'Meslek mensuplarının kartvizitlerine akademik unvanlarını yazmaları reklam sayılmaz',
        },
        'D',
        'Çalışma Usul Yönetmeliği md. 45: Meslek mensupları unvanlarını kullanarak mesleki konularda ve bilimsel nitelikte, gazete ve dergilerde DEVAMLILIK ARZ ETMEMEK üzere yazı yazabilir; yayıncılık yapamaz. Dolaylı yöntemlerle de reklam yapılamaz, kartvizitte akademik unvan reklam sayılmaz ve broşürlerde müşteriler açıklanamaz.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 45',
    ),
    # düzey 0
    '0015': patch(
        'Güvence sağlama sözleşmesini yürüten firmanın eski bir ortağı, müşteri işletmede yönetici olarak göreve başlamıştır. Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, bu durum aşağıdaki tehditlerden hangisine örnek gösterilmiştir?',
        {
            'A': 'Yakınlık tehdidi',
            'B': 'Kişisel çıkar tehdidi',
            'C': 'Taraf tutma tehdidi',
            'D': 'Yeniden değerlendirme tehdidi',
            'E': 'Yıldırma tehdidi',
        },
        'A',
        'Etik İlkeler md. 24/c: Firmanın ESKİ BİR ORTAĞININ müşterinin yöneticisi veya sözleşme konusu üzerinde önemli etki yapabilecek çalışanı olması YAKINLIK tehdidi örneğidir.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 24',
    ),
    # düzey 3
    '0016': patch(
        'Bir müşteri, vergi borcunun ödenmesi için bir miktar parayı bağımsız çalışan meslek mensubuna emanet etmek istemektedir. Bu işlem için yasal bir izin bulunmamaktadır. Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, meslek mensubunun davranışıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Parayı emanet olarak alamaz',
            'B': 'Müşterinin yazılı talebi üzerine emanet alabilir',
            'C': 'Ayrı bir banka hesabında tutarak emanet alabilir',
            'D': 'Bağlı olduğu odaya bildirerek emanet alabilir',
            'E': 'Müşteriye makbuz vererek emanet alabilir',
        },
        'A',
        'Etik İlkeler md. 47: Yasal olarak izin verilmediği sürece bağımsız çalışan meslek mensubu, müşterisine ait PARA VEYA DİĞER VARLIKLARI EMANET OLARAK ALAMAZ. Bunu yasaklayan Mecburi Meslek Kararı’na uymak da zorunludur. Makbuz, yazılı talep, bildirim veya ayrı hesap istisna olarak düzenlenmemiştir.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 47',
    ),
    # düzey 2
    '0017': patch(
        'I. İşletme sahip ve yöneticilerine karşı sorumluluk – İsabetli karar alabilmeleri için doğru ve güvenilir bilgiler sağlamak\nII. Sosyal sorumluluk – Mesleki eğitimde diğer meslek mensuplarına bilgi aktarmak\nIII. Meslektaşlara karşı sorumluluk – Mesleğin gelişmesi için aralarında gerekli dayanışmayı kurmak\n\nSerbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, yukarıdaki sorumluluk – içerik eşleştirmelerinden hangileri doğrudur?',
        {
            'A': 'Yalnız I',
            'B': 'Yalnız II',
            'C': 'I ve III',
            'D': 'II ve III',
            'E': 'I, II ve III',
        },
        'C',
        'Çalışma Usul Yönetmeliği md. 8: İşletme sahip ve yöneticilerine isabetli karar için doğru ve güvenilir bilgi sağlanır (I). Meslektaşlar arasında gerekli dayanışma kurulur (III). II YANLIŞ: mesleki eğitimde bilgi aktarmak MESLEKTAŞLARA karşı sorumluluktur; sosyal sorumluluk toplum ve Devlete karşıdır.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 8',
    ),
    # düzey 2
    '0018': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, güvence sağlama sözleşmelerinde bağımsızlıkla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Bağımsızlık, sözleşme dönemi süresince aranır',
            'B': 'Sözleşme ekibinin bağımsız olması yeterlidir, firmanın bağımsızlığı aranmaz',
            'C': 'Tehdidi azaltacak bir önlem yoksa sözleşme kabul edilmez veya tehdidi doğuran faaliyete son verilir',
            'D': 'Meslek mensubunun hem fikren hem görünüş itibarıyla bağımsız olması gerekir',
            'E': 'Tehdide rağmen sözleşme kabul edilirse bu kararın belgelenmesi gerekir',
        },
        'B',
        'Etik İlkeler md. 59: Sözleşme dönemi süresince güvence sağlama sözleşmesi EKİBİ VE FİRMA müşteriden bağımsız olmalıdır. Fikren ve görünüş itibarıyla bağımsızlık md. 49’da, tehdide rağmen kabul kararının belgelenmesi md. 58’de, önlem bulunamazsa sözleşmenin kabul edilmemesi md. 57’de düzenlenmiştir.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 49, 57, 58, 59',
    ),
    # düzey 2
    '0019': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, müşterinin yaptığı hediye teklifiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Teklifin arkasındaki amaç, tehdidin önem düzeyi belirlenirken dikkate alınmaz',
            'B': 'Değeri ne olursa olsun her hediye teklifi, temel etik ilkelere aykırı kabul edilir',
            'C': 'Önemli bir tehdit oluştursa da hediye, odaya bildirilerek kabul edilebilir',
            'D': 'Teklifin yakın bir aile üyesine yapılması, tehdit değerlendirmesinin dışında kalır',
            'E': 'Önlemlere rağmen tehdit kabul edilebilir düzeye indirilemiyorsa hediye kabul edilmez',
        },
        'E',
        'Etik İlkeler md. 46: Hediye teklifi meslek mensubuna veya yakın aile üyesine yapılabilir. Tehdidin önemi teklifin özelliğine, değerine ve ARKASINDAKİ AMACA bağlıdır; üçüncü bir grupça önemsiz kabul edilen hediye tehdit oluşturmayabilir. Alınan önlemlere rağmen tehdit kabul edilebilir düzeye indirilemiyorsa hediye KABUL EDİLMEZ.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 46',
    ),
    # düzey 1
    '0020': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, meslek mensuplarının sır saklama yükümlülüğüyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Adli yargıya göre suç teşkil eden hâllerin yetkili mercilere duyurulması mecburidir',
            'B': 'Meslek mensubunun tanıklık yapması, sırrın ifşası sayılmaz',
            'C': 'Yükümlülük, meslek mensubunun yanında çalışanları da kapsar',
            'D': 'Meslek mensubu, öğrendiği bilgiler için muhbirlere tanınan haklardan yararlanabilir',
            'E': 'Sır saklamaya ilişkin hükümler, Odalar ve Birlik personeli hakkında da uygulanır',
        },
        'D',
        'Çalışma Usul Yönetmeliği md. 7: Meslek mensupları ve yanlarında çalışanlar öğrendikleri sırları ifşa edemez; çeşitli kanunlarla MUHBİRLERE TANINAN HAK VE MENFAATLERDEN FAYDALANAMAZ. Suç teşkil eden hâllerin yetkili mercilere duyurulması mecburidir. Tanıklık sırrın ifşası sayılmaz ve hükümler Odalar ile Birlik personeline de uygulanır.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 7',
    ),
    # düzey 2
    '0021': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, finansal tablo denetimi dışındaki bir güvence sağlama sözleşmesinde ekibin müşteriden bağımsız olması gereken sözleşme döneminin başlangıcı ve sonuyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Güvence hizmetlerine başlanmasıyla başlar, ücretin tahsil edilmesiyle sona erer',
            'B': 'Sözleşmenin imzalanmasıyla başlar, güvence raporunun yayınlanmasıyla sona erer',
            'C': 'Sözleşmenin imzalanmasıyla başlar, ücretin tahsil edilmesiyle sona erer',
            'D': 'Müşterinin kabul edilmesiyle başlar, izleyen hesap döneminin başlamasıyla sona erer',
            'E': 'Güvence hizmetlerine başlanmasıyla başlar, güvence raporunun yayınlanmasıyla sona erer',
        },
        'E',
        'Etik İlkeler md. 59: Sözleşme dönemi, sözleşme ekibinin güvence hizmetlerini YERİNE GETİRMEYE BAŞLAMASIYLA başlar ve güvence raporunun YAYINLANMASIYLA son bulur. Finansal tablo denetiminde bu döneme finansal tabloların kapsadığı dönem de dâhil edilir (md. 60).',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 59, 60',
    ),
    # düzey 1
    '0022': patch(
        'Bir meslek mensubu, iş sahibinin uygunsuz baskısı nedeniyle mesleki kararından ödün vermiştir. Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, bu davranışla doğrudan ihlal edilen temel etik ilke aşağıdakilerden hangisidir?',
        {
            'A': 'Gizlilik',
            'B': 'Mesleki davranış',
            'C': 'Tarafsızlık',
            'D': 'Mesleki yeterlilik ve özen',
            'E': 'Dürüstlük',
        },
        'C',
        'Etik İlkeler md. 8: TARAFSIZLIK ilkesi; yanlı olma, çıkar çatışması veya üçüncü kişilerin uygunsuz baskı ve etkileri nedeniyle mesleki kararlardan ödün vermeme sorumluluğunu yükler.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 8',
    ),
    # düzey 2
    '0023': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, bağımsız çalışan meslek mensubunun müşteri kabulüyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Kabul edilen müşteriyle yenilenen sözleşmeler için kabul kararı yeniden gözden geçirilmez',
            'B': 'Kabulün temel etik ilkelere tehdit yaratıp yaratmayacağı, kabulden önce değerlendirilir',
            'C': 'Tehdit kabul edilebilir bir düzeye indirilemezse müşteriyi kabul etmekten kaçınılır',
            'D': 'Müşterinin tartışmalı finansal raporlama uygulamaları, etik ilkeleri tehdit eden konulardandır',
            'E': 'Müşterinin para aklama gibi yasa dışı faaliyetleri, etik ilkeleri tehdit eden konulardandır',
        },
        'A',
        'Etik İlkeler md. 33: Yenilenen sözleşmelerde müşteri kabulüyle ilgili kararlar PERİYODİK OLARAK GÖZDEN GEÇİRİLİR. Kabulden önce tehdit değerlendirilir; yasa dışı faaliyet, dürüst olmama ve tartışmalı raporlama tehdit yaratan konulardır; tehdit kabul edilebilir düzeye indirilemezse müşteri kabul edilmez.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 33',
    ),
    # düzey 3
    '0024': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, aşağıdakilerden hangisi gizli bilgilerin açıklanmasının gerekli veya uygun olabileceği durumlardan biri değildir?',
        {
            'A': 'Kanuna aykırı bir durumu ilgili kamu otoritesine bildirmek',
            'B': 'Yeni bir müşteriye sunulan hizmetin niteliğini göstermek',
            'C': 'Meslek örgütünün yürüttüğü soruşturmaya veri sağlamak',
            'D': 'Yasal bir süreçte meslek mensubunun mesleki çıkarlarını korumak',
            'E': 'Yasal süreçte belge veya diğer kanıtları sağlamak',
        },
        'B',
        'Etik İlkeler md. 14: Yasal süreçte kanıt sağlamak, kanuna aykırı durumu kamu otoritesine bildirmek, meslek örgütünün soruşturmasına veri sağlamak ve yasal bir süreçte mesleki çıkarlarını korumak için açıklama gerekli veya uygun olabilir. YENİ MÜŞTERİYE HİZMET TANITIMI bu durumlar arasında yer almaz.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 14',
    ),
    # düzey 2
    '0025': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, aşağıdakilerden hangisi güvence sağlama sözleşmelerinde şarta bağlı ücretten doğan tehditlere karşı alınabilecek önlemlerden biri değildir?',
        {
            'A': 'Sunulan hizmetin tarafsız üçüncü bir grup tarafından incelenmesi',
            'B': 'Ücretlendirme esaslarının hedeflenen kullanıcılara açıklanması',
            'C': 'Müşteriyle ücret esaslarını gösteren bir ön anlaşma yapılması',
            'D': 'Kalite kontrol politika ve süreçlerinin uygulanması',
            'E': 'Ücret tutarının, hizmetin sonucu belli olduktan sonra kararlaştırılması',
        },
        'E',
        'Etik İlkeler md. 42/2; müşteriyle ücret esaslarını gösteren ön anlaşmayı, işin ve ücretlendirme esaslarının hedeflenen kullanıcılara açıklanmasını, kalite kontrol politika ve süreçlerini ve hizmetin tarafsız üçüncü bir grupça incelenmesini önlem olarak sayar. Ücretin SONUCA GÖRE SONRADAN belirlenmesi önlem değil, şarta bağlı ücretin kendisidir (md. 4/1-n).',
        ref='Etik İlkeler Hakkında Yönetmelik md. 4 ve eki md. 42',
    ),
    # düzey 2
    '0026': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, aşağıdakilerden hangisi iş çevresinde alınabilecek, sözleşmeye özgü önlemlerden biri değildir?',
        {
            'A': 'Mesleğe giriş için staj zorunluluğu getirilmesi',
            'B': 'Başka bir meslek mensubunun yapılan işi gözden geçirmesi',
            'C': 'Etik konuların müşterinin yönetiminden sorumlu kişilerle tartışılması',
            'D': 'Üst düzey sözleşme ekibinin rotasyona tabi tutulması',
            'E': 'Hizmetin bir kısmının başka bir firma tarafından yerine getirilmesi',
        },
        'A',
        'Etik İlkeler md. 30; işin başka meslek mensubunca gözden geçirilmesini, müşterinin yönetiminden sorumlu kişilerle tartışmayı, hizmetin bir kısmının başka firmaca yerine getirilmesini ve ekibin rotasyonunu sözleşmeye özgü önlemler olarak sayar. STAJ ve tecrübe gereksinimi, MEVZUATLA oluşturulabilecek önlemlerdendir (md. 4).',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 4, 30',
    ),
    # düzey 3
    '0027': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, etik ilkelere yönelik tehditlerin değerlendirilmesiyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Uygun önlem alamayan bağımsız çalışan meslek mensubu, hizmetin ifasını azaltır veya sona erdirir',
            'B': 'Önemsiz olmayan tehditler için bunları kabul edilebilir düzeye indirecek önlemler uygulanır',
            'C': 'Yönetmelik’te verilen örnekler, tehdit yaratabilecek bütün koşulların tam listesi değildir',
            'D': 'Bir ilkenin istemeyerek ihlal edildiği tespit edilirse ihlal kısa sürede düzeltilir',
            'E': 'Tehdidin önemi, niteliksel etkenler dışarıda bırakılarak niceliksel etkenlere göre değerlendirilir',
        },
        'E',
        'Etik İlkeler md. 2: Tehdidin önemi değerlendirilirken HEM NİTELİKSEL HEM NİCELİKSEL etkenler dikkate alınır. Önemsiz olmayan tehditler için önlem uygulanır, istemeden yapılan ihlal kısa sürede düzeltilir, örnekler tam liste değildir ve uygun önlem alınamıyorsa bağımsız çalışan meslek mensubu hizmeti azaltır veya sona erdirir.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 2',
    ),
    # düzey 2
    '0028': patch(
        'Bir meslek mensubu, başka bir meslek mensubunun haksız rekabeti nedeniyle müşterilerini kaybetme tehlikesiyle karşı karşıyadır. Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’ne göre, sahip olduğu haklarla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Zarar henüz gerçekleşmediğinden odaya şikâyette bulunamaz',
            'B': 'Odaya şikâyette bulunursa dava haklarından vazgeçmiş sayılır',
            'C': 'Odaya şikâyette bulunabilir, ancak dava haklarını onun adına oda kullanır',
            'D': 'Odaya şikâyette bulunabilir ve dava haklarını kullanabilir',
            'E': 'Dava haklarını kullanabilmesi için önce odasından izin alması gerekir',
        },
        'D',
        'Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 10: Haksız rekabet nedeniyle iktisadi menfaatleri zarar gören veya ZARAR GÖRME TEHLİKESİ olan meslek mensubu, ilgili odaya şikâyette bulunabilir VE/VEYA Türk Ticaret Kanunu’nda düzenlenen dava haklarını kullanabilir.',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 10',
    ),
    # düzey 2
    '0029': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, mesleki yeterlilik ve özen ilkesiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Mesleki yeterlilik, mesleğe giriş şartlarının sağlanmasıyla tamamlanmış olur',
            'B': 'Meslek mensubu, otoritesi altında çalışanların mesleki eğitiminden sorumlu değildir',
            'C': 'Mesleki yeterliliğin korunması, mesleki gelişmelerin sürekli olarak izlenmesini gerektirir',
            'D': 'Mesleki özen, hizmetin zaman esasına göre yerine getirilmesini kapsamaz',
            'E': 'Mesleki yeterliliğin elde edilmesi, meslek içi eğitim programlarının tamamlanmasına bağlıdır',
        },
        'C',
        'Etik İlkeler md. 11: Mesleki yeterliliğin elde edilmesi mesleğe giriş şartlarının sağlanmasını, KORUNMASI ise ulusal ve uluslararası gelişmelerin sürekli izlenmesini gerektirir. Mesleki özen, zaman esasına göre hareket etmeyi de kapsar. Meslek mensubu, otoritesi altında çalışanların uygun eğitim almasını sağlar.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 11',
    ),
    # düzey 2
    '0030': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, bağımsız çalışan meslek mensubunun, müşterisinin aldığı önlemlere güvenmesiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Bu önlemler varsa kendisinin tehdidi değerlendirmesi gerekmez',
            'B': 'Bu önlemlere güvenebilir, ancak tehdidi azaltmak için yalnız bunlara güvenemez',
            'C': 'Bu önlemler, tehdidi kabul edilebilir düzeye indirmek için tek başına yeterlidir',
            'D': 'Bu önlemlere, sözleşmenin özelliği ne olursa olsun güvenemez',
            'E': 'Bu önlemlere, meslek odasının onayını almak koşuluyla güvenebilir',
        },
        'B',
        'Etik İlkeler md. 31: Sözleşmenin özelliğine bağlı olarak meslek mensubu müşterisinin aldığı önlemlere de güvenebilir. Ancak tehditlerin kabul edilebilir düzeye indirilmesinde SADECE BU TÜR ÖNLEMLERE güvenilmesi mümkün değildir. Yönetmelik oda onayı aramaz.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 31',
    ),
    # düzey 2
    '0031': patch(
        'Bir serbest muhasebeci mali müşavir, (X) AŞ’nin bağımsız yönetim kurulu üyeliğine seçilmiştir. (X) AŞ, (Z) AŞ’nin ortağıdır. Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, bu durumla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Üyelik ticari faaliyet sayılmaz; (X) AŞ’ye mesleki hizmet verebilir, (Z) AŞ’ye veremez',
            'B': 'Üyelik ticari faaliyet sayılmaz; (X) AŞ’ye de (Z) AŞ’ye de mesleki hizmet verebilir',
            'C': 'Üyelik ticari faaliyet sayılmaz; (X) AŞ’ye mesleki hizmet veremez, (Z) AŞ’ye verebilir',
            'D': 'Üyelik ticari faaliyet sayılmaz; (X) AŞ’ye de (Z) AŞ’ye de mesleki hizmet veremez',
            'E': 'Üyelik ticari faaliyet sayılır; bu görevi kabul edemez',
        },
        'D',
        'Çalışma Usul Yönetmeliği md. 43 (14.01.2026 değişikliği): Anonim şirketlerde BAĞIMSIZ yönetim kurulu üyeliği ticari faaliyet sayılmaz. Ancak meslek mensubu, üyesi olduğu şirkete ve bu şirketin doğrudan veya dolaylı hissedarı ya da iştiraki olduğu şirketlere Kanun’un 2’nci maddesi kapsamında hizmet VEREMEZ. (X) AŞ, (Z) AŞ’nin hissedarı olduğundan yasak ikisini de kapsar.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 43',
    ),
    # düzey 3
    '0032': patch(
        'Bağımsızlık tehditleri ile ilgili aşağıdaki ifadelerden hangileri yanlıştır? I. Kişisel çıkar tehdidi, meslek mensubunun mali menfaatinden doğabilir. II. Kendi kendini denetleme tehdidi, meslek mensubunun daha önce yaptığı işi değerlendirmesinden doğar. III. Tehdit belirlendiğinde iş her hâlükârda reddedilir. IV. Yakınlık tehdidi yalnızca meslek mensubu pay sahibiyse doğar.',
        {
            'A': 'II ve III',
            'B': 'III ve IV',
            'C': 'I ve II',
            'D': 'I, III ve IV',
            'E': 'Yalnız III',
        },
        'B',
        'III YANLIŞ: kavramsal çerçeve yaklaşımı uyarınca tehdit belirlenir, önemliliği değerlendirilir ve önlem alınır; her tehdit otomatik red doğurmaz. IV YANLIŞ: yakınlık tehdidi uzun süreli ya da yakın ilişkilerden doğar, pay sahipliği koşulu aranmaz. I ve II doğrudur.',
        '3568 sayili Kanun / Meslek Ahlak Kurallari',
    ),
    # düzey 2
    '0033': patch(
        'Bağımsız çalışan bir meslek mensubu, aralarında çıkar çatışması bulunan iki müşteriye hizmet verecektir. Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, bu müşterilerin bilgilendirilmesiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'İki müşteriye de bilgi verilir, onaylarının alınması gerekmez',
            'B': 'Sözleşmesi daha eski olan müşteriye bilgi verilir ve onayı alınır',
            'C': 'Müşteriler yerine meslek odasına bilgi verilir ve onayı alınır',
            'D': 'Sözleşmesi daha yeni olan müşteriye bilgi verilir ve onayı alınır',
            'E': 'İki müşteriye de bilgi verilir ve iki müşterinin de onayı alınır',
        },
        'E',
        'Etik İlkeler md. 37/b: Çıkar çatışması içinde olan iki ya da daha fazla müşteriye hizmet verilmesi durumunda, durum hakkında İLGİLİ TÜM TARAFLARA bilgi verilir ve ONAYLARI alınır.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 37',
    ),
    # düzey 0
    '0034': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, bağımlı çalışan meslek mensuplarıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Hatalı ya da yanıltıcı olmamak kaydıyla, işletmeyi daha iyi gösterecek ifadeler kullanabilirler',
            'B': 'İşveren işletmeyle ilişkilerinin yasal biçimi, etik sorumluluklarının kapsamını belirler',
            'C': 'İşletmenin durumunu olumlu gösteren ifadeler kullanmaları, her durumda taraf tutma tehdidi yaratır',
            'D': 'İşletmede üst düzey görevde olanların etik kültürün oluşmasını desteklemesi beklenmez',
            'E': 'İşveren işletmenin yasal amaçlarını ileriye götürmek gibi bir sorumlulukları bulunmaz',
        },
        'A',
        'Etik İlkeler md. 65: Bağımlı çalışan meslek mensupları, HATALI YA DA YANILTICI OLMAMASI kaydıyla işletmenin durumunu daha iyi gösterecek ifadeler kullanabilir; bu genellikle taraf tutma tehdidi yaratmaz. Md. 62’ye göre işveren işletmenin yasal amaçlarını ileriye götürme sorumlulukları vardır, ilişkinin yasal biçimi etik sorumlulukları etkilemez ve üst düzeydekilerin etik kültürü desteklemesi beklenir.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 62, 65',
    ),
    # düzey 0
    '0035': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, Etik Kuruluyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Üyeleri, meslek mensupları arasından belirlenir',
            'B': 'Etik ilke ihlali iddiasıyla odalardan gelen başvuruları inceler',
            'C': 'Üyeleri, Birlik Genel Kurulunca seçilir',
            'D': 'En az yedi, en fazla on bir üyeden oluşur',
            'E': 'Ayda en az bir kez toplanır',
        },
        'C',
        'Etik İlkeler Hakkında Yönetmelik md. 5, 6 ve 7: Etik Kurulu, meslek mensupları arasından BİRLİK YÖNETİM KURULU tarafından atanan en az yedi, en fazla on bir üyeden oluşur ve ayda en az bir kez toplanır. Etik ilkelerin ihlal edildiği iddiasıyla odalardan yapılan başvuruları inceleyip sonucu Birlik Yönetim Kurulu aracılığıyla odalara bildirir.',
        ref='Etik İlkeler Hakkında Yönetmelik md. 5, 6, 7',
    ),
    # düzey 2
    '0036': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, gizlilik ilkesiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Gizlilik sorumluluğu, müşteriyle ilişkinin sona ermesiyle birlikte biter',
            'B': 'Meslek odasının yürüttüğü soruşturmaya bilgi verilmesi, gizliliğin ihlali sayılır',
            'C': 'Müşterinin izni bulunsa da mesleki ilişki sonucu elde edilen bilgi açıklanamaz',
            'D': 'Meslek mensubu, danıştığı üçüncü kişilerin de gizliliğe uymasını sağlar',
            'E': 'Gizli bilgi, üçüncü kişilere açıklanmamak kaydıyla kişisel çıkar için kullanılabilir',
        },
        'D',
        'Etik İlkeler md. 13: Meslek mensubu, kontrolü altındaki elemanların ve danışmanlık veya TAVSİYE HİZMETİ ALDIĞI kişilerin gizliliğe saygı göstermesini sağlamakla yükümlüdür; sorumluluk ilişki sona erse de sürer. Müşteri izniyle açıklama yapılabilir ve oda soruşturmasına veri sağlanabilir (md. 14). Bilgi kişisel çıkar için kullanılamaz (md. 12).',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 12, 13, 14',
    ),
    # düzey 2
    '0037': patch(
        'Bağımsız çalışan bir meslek mensubuna müşterisi, daha düşük ücret ödemek için sunulan hizmetin kapsamını uygunsuz biçimde daraltması yönünde baskı yapmaktadır. Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, bu durum aşağıdaki tehditlerden hangisini yaratabilir?',
        {
            'A': 'Yıldırma tehdidi',
            'B': 'Yeniden değerlendirme tehdidi',
            'C': 'Kişisel çıkar tehdidi',
            'D': 'Yakınlık tehdidi',
            'E': 'Taraf tutma tehdidi',
        },
        'A',
        'Etik İlkeler md. 25/b: Daha düşük ücret ödenmesi için hizmet kapsamının uygunsuz biçimde azaltılması yönünde baskıya maruz kalmak YILDIRMA tehdidine örnektir. Yıldırma, meslek mensubunun gerçek veya hissedilen tehditler nedeniyle tarafsız davranmaktan kaçınmaya zorlanmasıdır (md. 3/d).',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 3, 25',
    ),
    # düzey 2
    '0038': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, aşağıdakilerden hangisi mesleğin temelini oluşturduğu belirtilen nitelikleri bir arada verir?',
        {
            'A': 'Güvenilirlik, dayanışma ve süreklilik',
            'B': 'Tarafsızlık, uzmanlık ve rekabet',
            'C': 'Dürüstlük, güvenilirlik ve tarafsızlık',
            'D': 'Dürüstlük, uzmanlık ve süreklilik',
            'E': 'Dayanışma, uzmanlık ve güvenilirlik',
        },
        'C',
        'Çalışma Usul Yönetmeliği md. 6: DÜRÜSTLÜK, GÜVENİLİRLİK ve TARAFSIZ OLMA şartı mesleğin temelini oluşturur. Meslek mensupları çıkar çatışmalarından uzak kalır ve gereken mesleki özen ve titizliği gösterir.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 6',
    ),
    # düzey 3
    '0039': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, aşağıdakilerden hangisi bağımsız çalışan meslek mensubu için kişisel çıkar tehdidi yaratabilecek durumlara verilen örneklerden biri değildir?',
        {
            'A': 'Müşteriyle ortak bir finansal çıkarın paylaşılması',
            'B': 'Müşteri tarafından istihdam edilme olasılığının bulunması',
            'C': 'Ekip üyesinin, müşterinin yöneticisiyle yakın aile ilişkisinin olması',
            'D': 'Güvence sağlama sözleşmesiyle ilgili şarta bağlı ücret alınması',
            'E': 'Tek bir müşteriden alınacak toplam ücrete aşırı bağlı olunması',
        },
        'C',
        'Etik İlkeler md. 24/a: Sözleşme ekibi üyesinin müşterinin yöneticisiyle yakın aile ilişkisinin olması YAKINLIK tehdidi örneğidir. Finansal çıkar paylaşımı (a), ücrete aşırı bağlılık (b), istihdam edilme olasılığı (d) ve şarta bağlı ücret (e) md. 21’de kişisel çıkar tehdidi örnekleri arasında sayılmıştır.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 21, 24',
    ),
    # düzey 2
    '0040': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, aşağıdakilerden hangisi bağımlı çalışan meslek mensubu için yıldırma tehdidi yaratabilecek durumlara örnektir?',
        {
            'A': 'İşveren işletmede finansal çıkarı bulunmak',
            'B': 'Mesleki kararlarını etkileyen taraflarla uzun süreli ilişki içinde olmak',
            'C': 'Şirket varlıklarını kişisel amaçlarla uygunsuz biçimde kullanmak',
            'D': 'Kendi hazırladığı işletme verilerini inceleyip değerlendirmek',
            'E': 'Muhasebe politikası anlaşmazlığı nedeniyle işten çıkarılmakla tehdit edilmek',
        },
        'E',
        'Etik İlkeler md. 67/a: Bir muhasebe politikasının uygulanmasına ilişkin anlaşmazlık nedeniyle işten çıkarılmakla tehdit edilmek YILDIRMA tehdididir. Finansal çıkar ve şirket varlıklarının kişisel kullanımı kişisel çıkar (md. 63), kendi verisini incelemek yeniden değerlendirme (md. 64), uzun süreli ilişki yakınlık tehdidi (md. 66) örneğidir.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 63, 64, 66, 67',
    ),
    # düzey 2
    '0041': patch(
        'Bir meslek mensubu, kendisine sunulan bilginin önemli bir hata içerdiğini düşünmektedir. Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, bu bilgiyle hazırlanmış raporla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Raporu müşterisi onaylarsa dikkate alabilir',
            'B': 'Raporu dikkate almaması gerekir',
            'C': 'Raporu bağlı olduğu odaya bildirerek dikkate alabilir',
            'D': 'Raporu kendisi hazırlamamışsa dikkate alabilir',
            'E': 'Raporu hatayı sözlü olarak bildirerek dikkate alabilir',
        },
        'B',
        'Etik İlkeler md. 7 (dürüstlük): Meslek mensubu, bir bilginin önemli bir hata ya da yanıltıcı biçimde hazırlanmış veya gizlenmiş ifadeler içerdiğini düşünüyorsa bu bilgiyi veya bu bilgiyle hazırlanmış raporu DİKKATE ALMAMALIDIR.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 7',
    ),
    # düzey 2
    '0042': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, bağımsız çalışan meslek mensubunun ücretiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Diğer bir meslek mensubundan daha düşük ücret istemek, kendi içinde etik dışı bir davranış değildir',
            'B': 'Müşteriye ücretin hangi temele göre belirlendiğinin açıklanması, etik ilkelere aykırıdır',
            'C': 'Güvence sağlama sözleşmesindeki şarta bağlı ücret, tarafsızlık ilkesine yönelik tehdit yaratmaz',
            'D': 'Ücretin çok düşük olması, mesleki yeterlilik ve özen ilkesine yönelik bir tehdit yaratmaz',
            'E': 'Meslek mensubu, uygun gördüğü ücreti Birliğin ilan ettiği asgari düzeyin altında da belirleyebilir',
        },
        'A',
        'Etik İlkeler md. 40: Bir meslek mensubunun diğerine göre daha düşük ücret istemesi KENDİ İÇİNDE etik olmayan bir davranış değildir; ancak ücret Birliğin ilan ettiği asgari düzeyin altında olamaz ve çok düşük ücret mesleki yeterlilik ve özen ilkesine tehdit yaratabilir. Müşterinin ücretin temeli hakkında bilgilendirilmesi bir önlemdir (md. 41). Şarta bağlı ücret tarafsızlığa tehdit yaratabilir (md. 42).',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 40, 41, 42',
    ),
    # düzey 3
    '0043': patch(
        'I. Müşterisiyle ortak bir finansal çıkarı paylaşmak\nII. Tasarımına katıldığı finansal sistemin işleyişi hakkında rapor vermek\nIII. Müşteri tarafından görevi başkasına vermekle tehdit edilmek\n\nSerbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, bağımsız çalışan meslek mensubu için yukarıdaki durumların yaratabileceği tehditler sırasıyla aşağıdakilerden hangisidir?',
        {
            'A': 'Yakınlık – Yeniden değerlendirme – Yıldırma',
            'B': 'Kişisel çıkar – Taraf tutma – Yakınlık',
            'C': 'Kişisel çıkar – Yeniden değerlendirme – Taraf tutma',
            'D': 'Taraf tutma – Kişisel çıkar – Yıldırma',
            'E': 'Kişisel çıkar – Yeniden değerlendirme – Yıldırma',
        },
        'E',
        'Etik İlkeler: Müşteriyle ortak finansal çıkar KİŞİSEL ÇIKAR (md. 21/a), tasarımına katılınan sistem hakkında rapor YENİDEN (TEKRAR) DEĞERLENDİRME (md. 22/b), görevi başkasına vermekle tehdit edilmek YILDIRMA (md. 25/a) tehdidi örneğidir.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 21, 22, 25',
    ),
    # düzey 3
    '0044': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, “sunulan bir hizmetin veya bir işlemin sonucuna göre sonradan hesaplanan ücret” aşağıdakilerden hangisini ifade eder?',
        {
            'A': 'Asgari ücret',
            'B': 'Peşin ücret',
            'C': 'Şarta bağlı ücret',
            'D': 'Müşteri gönderme bedeli',
            'E': 'Komisyon',
        },
        'C',
        'Etik İlkeler Hakkında Yönetmelik md. 4/n: Sunulan bir hizmetin veya bir işlemin sonucuna göre sonradan hesaplanan ücret ŞARTA BAĞLI ÜCRETTİR. Bu tür ücretler tarafsızlık ilkesine yönelik kişisel çıkar tehdidi yaratabilir (ek md. 42).',
        ref='Etik İlkeler Hakkında Yönetmelik md. 4 ve eki md. 42',
    ),
    # düzey 2
    '0045': patch(
        'I. Dürüstlük – Mesleki ve iş ilişkilerinde doğru sözlü ve dürüst davranmak\nII. Mesleki davranış – Mevcut yasa ve yönetmeliklere uymak ve mesleğin itibarını zedeleyecek davranışlardan kaçınmak\nIII. Tarafsızlık – Mesleki faaliyetleri teknik ve mesleki standartlara uygun olarak özen ve gayret içinde yerine getirmek\n\nSerbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, yukarıdaki temel etik ilke – içerik eşleştirmelerinden hangileri doğrudur?',
        {
            'A': 'Yalnız I',
            'B': 'I ve II',
            'C': 'I ve III',
            'D': 'II ve III',
            'E': 'I, II ve III',
        },
        'B',
        'Etik İlkeler md. 1: Dürüstlük doğru sözlü ve dürüst davranmayı (I), mesleki davranış yasa ve yönetmeliklere uymayı ve mesleğin itibarını zedeleyecek davranışlardan kaçınmayı (II) ifade eder. III YANLIŞ: Standartlara uygun, özenli çalışmak MESLEKİ YETERLİLİK VE ÖZEN ilkesidir; tarafsızlık, yanlı davranmamak ve uygunsuz baskıların mesleki kararları etkilemesine izin vermemektir.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 1',
    ),
    # düzey 3
    '0046': patch(
        'Bir iş sahibi, meslek mensubu (K) ile olan sözleşmesini sona erdirmiş, ancak (K)’ye olan ücret borcunu ödememiştir. İş sahibi, aynı işler için meslek mensubu (L)’ye başvurmuştur. Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’ne göre (L)’nin durumuyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Ücret borcu önceki sözleşmeden doğduğundan, hizmet vermesi haksız rekabet sayılmaz',
            'B': 'Ücret borcu ödenmemişken iş sahibine hizmet vermesi haksız rekabet sayılır',
            'C': '(K)’ye yazılı bildirimde bulunursa, borç ödenmeden hizmet vermesi haksız rekabet sayılmaz',
            'D': 'Hizmet vermeye başladığında, (K)’nin ücret alacağından iş sahibiyle birlikte sorumlu olur',
            'E': 'Asgari ücret tarifesine uyarsa, borç ödenmeden hizmet vermesi haksız rekabet sayılmaz',
        },
        'B',
        'Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 7/1-c: Bir meslek mensubuna olan ücret borcunu ödememiş iş sahibine hizmet vermek haksız rekabettir. Hüküm, bildirimde bulunulmasını veya tarifeye uyulmasını istisna saymamıştır. Tarifenin altında ücret istemek ayrı bir haksız rekabet hâlidir (md. 7/1-a). Yönetmelik, borcu yeni meslek mensubuna yüklemez; borçlu iş sahibidir.',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 7',
    ),
    # düzey 2
    '0047': patch(
        'Bağımsız çalışan bir meslek mensubundan, müşterisi olmayan bir işletme için ikincil görüş istenmiştir. Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, bu durumla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Müşteriden izin alarak mevcut meslek mensubuyla görüşebilir',
            'B': 'Görüşün bir kopyasını mevcut meslek mensubuna sunabilir',
            'C': 'Görüşle ilgili sınırlamaları müşteriyle görüşebilir',
            'D': 'Görüşün yetersiz kanıta dayanması, mesleki yeterlilik ve özen ilkesini tehdit edebilir',
            'E': 'İşletme, mevcut meslek mensubuyla iletişime izin vermezse görüş bildirmek zorundadır',
        },
        'E',
        'Etik İlkeler md. 39: Müşteri mevcut meslek mensubuyla iletişime izin vermiyorsa meslek mensubu, tüm koşulları dikkate alarak görüş bildirmenin UYGUN OLUP OLMAYACAĞINA KARAR VERİR; görüş bildirmek zorunda değildir. Öteki şıklar aynı maddede sayılan tehdit ve önlemlerdir.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 39',
    ),
    # düzey 2
    '0048': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, bağımsız çalışan meslek mensubunun mesleki hizmetlerini pazarlamasıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'İş tecrübesi hakkında doğru ve dürüst açıklama yapar',
            'B': 'Mesleki hizmetlerin pazarlamasında mesleğin itibarını zedeleyemez',
            'C': 'Diğer meslek mensuplarının hizmetleriyle ilgili küçültücü atıflar yapabilir',
            'D': 'Sahip olduğu özelliklerle ilgili abartılı iddialarda bulunamaz',
            'E': 'Tanıtımda, haksız rekabet ve reklam yasağına ilişkin yönetmelik hükümlerine uyar',
        },
        'C',
        'Etik İlkeler md. 45: Meslek mensubu doğru ve dürüst olmalı, abartılı iddialarda bulunmamalı ve diğer meslek mensuplarının hizmetleriyle ilgili asılsız karşılaştırmalar ve KÜÇÜLTÜCÜ ATIFLAR YAPMAMALIDIR. Tanıtımda Haksız Rekabet ve Reklam Yasağı Yönetmeliği hükümlerine uyar.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 45',
    ),
    # düzey 2
    '0049': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, “gerekli tüm bilgilere sahip ve uygulanan önlemleri bilen üçüncü bir grup tarafından da firmanın ve sözleşme ekibinin dürüstlük, tarafsızlık ve mesleki şüpheciliğinin onaylanması” aşağıdakilerden hangisini ifade eder?',
        {
            'A': 'Fikren bağımsızlık',
            'B': 'Kalite güvencesi',
            'C': 'Mesleki davranış',
            'D': 'Görünümde bağımsızlık',
            'E': 'Mesleki yeterlilik',
        },
        'D',
        'Etik İlkeler md. 53: Bağımsızlık, fikren bağımsızlık ve görünümde bağımsızlık olarak ikiye ayrılır. Üçüncü bir grubun da firmanın ve ekibin dürüstlük, tarafsızlık ve mesleki şüpheciliğini onaylaması GÖRÜNÜMDE bağımsızlıktır. Fikren bağımsızlık, mesleki kararın dış etkilerden bağımsız verilmesidir.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 53',
    ),
    # düzey 2
    '0050': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, aşağıdakilerden hangisi tarafsızlığa yönelik tehditleri yok edecek veya azaltacak önlemlerden biri değildir?',
        {
            'A': 'Tehdide yol açan iş ilişkisinin müşteriden gizlenerek sürdürülmesi',
            'B': 'Gözetim süreçlerinin uygulanması',
            'C': 'Tehdide neden olan finansal ilişkinin ortadan kaldırılması',
            'D': 'Sözleşme ekibinden çekilme',
            'E': 'Konunun firma içindeki daha üst yönetim düzeylerinde tartışılması',
        },
        'A',
        'Etik İlkeler md. 50; sözleşme ekibinden çekilmeyi, gözetim süreçlerini, tehdide neden olan finansal veya iş ilişkisinin ORTADAN KALDIRILMASINI ve konunun üst yönetim düzeylerinde ya da müşterinin yönetiminden sorumlu kişilerle tartışılmasını önlem olarak sayar. İlişkiyi gizleyerek sürdürmek önlem değildir.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 50',
    ),
    # düzey 2
    '0051': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, aşağıdakilerden hangisi bağımsız çalışan meslek mensubu için taraf tutma tehdidi yaratabilecek durumlara örnektir?',
        {
            'A': 'Sözleşmenin konusu olan kayıtların ilk verilerini hazırlamış olmak',
            'B': 'Güvence sağlama müşterisinin yöneticisinden borç almak',
            'C': 'Hukuki bir anlaşmazlıkta güvence sağlama müşterisi adına taraf olmak',
            'D': 'Müşteri tarafından görevi başkasına vermekle tehdit edilmek',
            'E': 'Müşterinin yöneticisiyle yakın aile ilişkisi içinde olmak',
        },
        'C',
        'Etik İlkeler md. 23/b: Üçüncü taraflarla ilgili hukuki anlaşmazlıklarda güvence sağlama müşterisi adına taraf olmak TARAF TUTMA tehdididir. Borç almak kişisel çıkar (md. 21/f), ilk verileri hazırlamış olmak tekrar değerlendirme (md. 22/c), müşterinin yöneticisiyle yakın aile ilişkisi yakınlık (md. 24/a), görevi başkasına vermekle tehdit edilmek yıldırma tehdidi (md. 25/a) örneğidir.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 21, 22, 23, 24, 25',
    ),
    # düzey 3
    '0052': patch(
        'I. Tarifedeki asgari miktarın altında ücretle iş kabul edemez.\nII. İş elde etmek için reklam sayılabilecek faaliyetlerde bulunamaz.\nIII. Mesleği yapması yasaklananlarla mesleki iş birliği yapamaz.\nIV. Suç teşkil eden hâlleri yetkili mercilere duyuramaz.\n\n3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, meslek mensubuyla ilgili yukarıdaki ifadelerden hangileri doğrudur?',
        {
            'A': 'II ve IV',
            'B': 'Yalnız I',
            'C': 'I ve II',
            'D': 'I, II, III ve IV',
            'E': 'I, II ve III',
        },
        'E',
        'I (md. 46), II (md. 45) ve III (md. 13) doğrudur. IV YANLIŞ: Suç teşkil eden hâllerin yetkili mercilere DUYURULMASI MECBURİDİR; bu, meslek sırrının ifşası sayılmaz (md. 43).',
        ref='3568 sayılı Kanun md. 13, 43, 45, 46',
    ),
    # düzey 2
    '0053': patch(
        'I. Meslek mensubu hakkında başlamış ceza kovuşturması, disiplin işlemlerine engel oluşturmaz.\nII. Disiplin kovuşturması ceza davası nedeniyle bekletilirse kurulun karar verme süresi durur.\nIII. Tedbir uygulanan dosyalar öncelikle incelenip karara bağlanır.\n\nSerbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu Disiplin Yönetmeliği’ne göre, yukarıdaki ifadelerden hangileri doğrudur?',
        {
            'A': 'I, II ve III',
            'B': 'II ve III',
            'C': 'Yalnız I',
            'D': 'I ve II',
            'E': 'I ve III',
        },
        'A',
        'Üç ifade de Disiplin Yönetmeliği md. 30’a uygundur: Ceza kovuşturması disiplin işlemlerine ENGEL DEĞİLDİR (I), bekletme hâlinde karar verme süresi DURUR (II) ve 14.01.2026 değişikliğine göre tedbir uygulanan dosyalar ÖNCELİKLE karara bağlanır (III).',
        ref='Disiplin Yönetmeliği md. 30',
    ),
    # düzey 2
    '0054': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, başka bir meslek mensubunun yerine geçmesi istenen meslek mensubunun sözleşmeyi kabul süreciyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Sözleşmeyi kabul etmemesini gerektiren nedenler bulunup bulunmadığını belirler',
            'B': 'Mevcut meslek mensubu, müşterinin izni aranmaksızın müşteriye ilişkin her bilgiyi ona açıklar',
            'C': 'Değişime ilişkin gerçeklerin ortaya konulması için mevcut meslek mensubuyla doğrudan iletişim kurulur',
            'D': 'Karar vermeden önce, bilmesi gereken gerçeklerle ilgili mevcut meslek mensubundan bilgi isteyebilir',
            'E': 'Temel etik ilkelere yönelik tehditleri belirler ve bunların önemini değerlendirir',
        },
        'B',
        'Etik Yönetmeliği md. 35: Mevcut meslek mensubu gizlilik ilkesine uymakla yükümlüdür. Müşterisi hakkında yapabileceği görüşmenin kapsamı, müşterinin izin vermesine ya da bu iletişime izin veren yasal veya etik gerekliliklere bağlıdır. Öteki şıklar aynı maddede yer alır: kabul etmemeyi gerektiren nedenler ve tehditler belirlenir, önemleri değerlendirilir, mevcut meslek mensubuyla doğrudan iletişim kurulur ve gerekli bilgi istenir.',
        ref='Etik İlkeler Hakkında Yönetmelik md. 35',
    ),
    # düzey 1
    '0055': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, aşağıdakilerden hangisi tehditlere karşı mevzuat ile oluşturulabilecek önlemlere verilen örneklerden biri değildir?',
        {
            'A': 'Sürekli mesleki gelişim gereksinimleri',
            'B': 'Mesleğe giriş için staj ve tecrübe gereksinimleri',
            'C': 'Raporların yetkili üçüncü bir kurumca dış kontrolden geçirilmesi',
            'D': 'Üst düzey sözleşme ekibinin rotasyona tabi tutulması',
            'E': 'Mesleki izleme ve disiplin prosedürleri',
        },
        'D',
        'Etik İlkeler md. 4/a; mesleğe giriş için eğitim, staj ve tecrübeyi, sürekli mesleki gelişimi, izleme ve disiplin prosedürlerini ve raporların yetkili üçüncü bir kurumca dış kontrolünü mevzuatla oluşturulabilecek önlemler olarak sayar. Üst düzey ekibin ROTASYONU, iş çevresinde sözleşmeye özgü bir önlemdir (md. 30/e).',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 4, 30',
    ),
    # düzey 0
    '0056': patch(
        'Bağımsız çalışan bir meslek mensubu, tasarımına ve kurulmasına katıldığı finansal bilgi sisteminin işleyişi hakkında rapor hazırlayacaktır. Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, bu durum aşağıdaki tehditlerden hangisini yaratabilir?',
        {
            'A': 'Taraf tutma tehdidi',
            'B': 'Yeniden değerlendirme tehdidi',
            'C': 'Kişisel çıkar tehdidi',
            'D': 'Yakınlık tehdidi',
            'E': 'Yıldırma tehdidi',
        },
        'B',
        'Etik İlkeler md. 22/b: Bir finansal sistemin tasarım ve uygulamasına katıldıktan sonra sistemin işleyişi hakkında rapor verilmesi, YENİDEN (TEKRAR) DEĞERLENDİRME tehdidine örnektir. Meslek mensubu kendi işini değerlendirmektedir.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 3, 22',
    ),
    # düzey 2
    '0057': patch(
        'Aşağıdakilerden hangisi Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’nde meslek mensupları arasında ve iş sahipleriyle ilişkilerde haksız rekabet teşkil eden hâllerden biri olarak sayılmamıştır?',
        {
            'A': 'Başka bir meslek mensubuyla sözleşmesi bulunan iş sahibini, sözleşme yapmak amacıyla mevcut sözleşmesini feshetmeye yöneltmek',
            'B': 'Menfaat karşılığında meslek mensubu olmayan bir kişiye mesleki faaliyette bulunma imkânı sağlamak',
            'C': 'Bağımlı çalışırken aynı anda birden çok işletmede mesleki sorumluluk üstlenmek',
            'D': 'Başka bir meslek mensubunun çalışanını, iş sahiplerinin iş sırlarını açıklamaya yöneltmek',
            'E': 'Kendisine getirilen iş teklifini, iş sahibine gerekçe göstermeden reddetmek',
        },
        'E',
        'Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 6, sözleşmesi bulunan iş sahibini feshe yöneltmeyi (b), meslek mensubu olmayana faaliyet imkânı sağlamayı (d), başka meslek mensubunun çalışanını sır açıklamaya yöneltmeyi (ğ) ve bağımlı çalışırken birden çok işletmede sorumluluk üstlenmeyi (h) sayar. İş teklifini gerekçe göstermeden reddetmek ise serbesttir; ret kararı iş sahibine gecikmeden bildirilir (Çalışma Usul ve Esasları Yönetmeliği md. 23).',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 6; Çalışma Usul ve Esasları Yönetmeliği md. 23',
    ),
    # düzey 2
    '0058': patch(
        'Serbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, etik çatışmanın çözümlenmesiyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Çatışma çözümlenemese de meslek mensubu, belirli bir görevden çekilmeye karar veremez',
            'B': 'Meslek mensubu, bağlı olduğu meslek odasından mesleki öneriler alabilir',
            'C': 'Meslek mensubu, firma içindeki uygun kişilerden yardım isteyebilir',
            'D': 'Çatışma, temel etik ilkeler esas alınarak çözüme kavuşturulur',
            'E': 'İşletmeyle ilgili çatışmada, işletmenin yönetiminden sorumlu organlarla görüşülür',
        },
        'A',
        'Etik İlkeler md. 5: Etik çatışma temel ilkeler esas alınarak çözülür; uygun kişilerden yardım, yönetimden sorumlu organlarla görüşme ve meslek odasından öneri alma yolları vardır. Çatışma çözümlenemezse meslek mensubu konu ile ilgisini sürdürmeyi reddedebilir, sözleşme ekibinden ya da belirli bir görevden ÇEKİLEBİLİR.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 5',
    ),
    # düzey 2
    '0059': patch(
        'Yetkili bir idare, yürüttüğü inceleme kapsamında meslek mensubundan müşterisiyle ilgili bilgi istemiştir. 3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, meslek mensubunun bu bilgiyi vermesiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Müşterisinin yazılı onayını almadıkça bilgiyi veremez',
            'B': 'Bilgiyi verirse muhbirlere tanınan haklardan yararlanır',
            'C': 'İdari inceleme sır saklama dışında olduğundan bilgiyi verebilir',
            'D': 'Mahkeme kararı bulunmadıkça bilgiyi veremez',
            'E': 'Bağlı olduğu odanın izni bulunmadıkça bilgiyi veremez',
        },
        'C',
        '3568 md. 43: ADLİ VEYA İDARİ HER TÜRLÜ İNCELEME VEYA SORUŞTURMA, sır saklama hükmünün DIŞINDADIR. Kanun bunun için müşteri onayı, mahkeme kararı veya oda izni aramaz. Meslek mensupları muhbirlere tanınan haklardan yararlanamaz.',
        ref='3568 sayılı Kanun md. 43',
    ),
    # düzey 3
    '0060': patch(
        'I. Gizlilik sorumluluğu, müşteriyle ilişki sona erse de devam eder.\nII. İstemeyerek yapılan bir ilke ihlali tespit edilirse kısa sürede düzeltilir.\nIII. Mesleki yeterlilik, ruhsat alınmasıyla kendiliğinden korunmuş olur.\nIV. Önemli bir tehdit belirlenince önlem aranmadan hizmete son verilir.\n\nSerbest Muhasebeci Mali Müşavirler ve Yeminli Mali Müşavirlerin Mesleki Faaliyetlerinde Uyacakları Etik İlkeler Hakkında Yönetmelik’e göre, yukarıdaki ifadelerden hangileri yanlıştır?',
        {
            'A': 'II ve III',
            'B': 'Yalnız III',
            'C': 'I, III ve IV',
            'D': 'I ve II',
            'E': 'III ve IV',
        },
        'E',
        'III YANLIŞ: Mesleki yeterliliğin korunması, gelişmelerin SÜREKLİ İZLENMESİNİ gerektirir (md. 11). IV YANLIŞ: Önemli tehditlerde önce bunları ortadan kaldıracak veya azaltacak ÖNLEMLER uygulanır; hizmet, uygun önlem alınamıyorsa azaltılır veya sona erdirilir (md. 2). I (md. 13) ve II (md. 2) doğrudur.',
        ref='Etik İlkeler Hakkında Yönetmelik eki md. 2, 11, 13',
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
    print(f"1 paket / {len(PATCHES)} soru ('Mesleki Degerler ve Etik' yapisal kalibrasyon) iki repoda dogrulandi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
