#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Meslek Hukuku Esaslari — YAPISAL kalibrasyon (kalip kok -> kural uygulamasi).

Hukuk ailesi yapisal kalibrasyon turu. Paketin 60 sorusunun TAMAMI yeniden
yazildi. tools/sgs/yapisal_pipeline.py ile uretildi.

Agustos yapisal kalibrasyonundaki olay tabanli 60 soru korunarak onarildi: genisletilmis ELEME_ISARETI olcutune gore 62 mutlak ifadeli sik ayni dogruluk degerini koruyacak bicimde yeniden yazildi; gerekce tasiyan 10 dogru sik kisaltildi. Kor ogrenci %28 -> %26.

IKI KAPI: §5 boy (beraberlik + oncul secicileri DAHIL) · §1 bilissel duzey
(60'lik pakette duzey 0 <=6, duzey 0+1 <=24, duzey 2 >=24, duzey 3 >=12).

Dayanak: 3568 sayili SMMM ve YMM Kanunu · VUK mukerrer md. 227 · Meslek Ahlak Kurallari · 5786 sayili Kanun degisikligi
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
APP_ROOT = ROOT.parent / "smmm_sgs_pratik" / "assets"
RELATIVE_PATH = "content/meslek_hukuku/meslek_hukuku_esaslari.json"
STYLE_REF = 'SGS Meslek Hukuku (gercek sinav yapisina kalibre: olay + kural uygulamasi)'
ONEK = "mh-esas-gen-"


def patch(stem, options, answer, solution, ref='3568 sayili SMMM ve YMM Kanunu'):
    return {
        "stem": stem, "options": options, "answer": answer, "solution": solution,
        "source": {"kind": "generated", "styleRef": STYLE_REF,
                   "legislationRef": ref},
        "validYear": 2026, "mockExamId": None,
    }


_PATCHES = {
    # düzey 3
    '0001': patch(
        'Bir mükellef; 2026 hesap dönemine ilişkin defterlerinin tutulmasını, mali tablolarının düzenlenmesini ve kurumlar vergisi beyannamesinin tasdik edilmesini istemektedir. Mükellef bu üç iş için tek bir meslek mensubuyla anlaşmayı planlamakta; ayrıca meslek mensubunun şirkete ortak olmasını da teklif etmektedir. Buna göre 3568 sayılı Kanun uyarınca aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Yeminli mali müşavirler muhasebe ile ilgili defterleri tutamaz ve muhasebe bürosuna ortak olamaz',
            'B': 'Üç işin tamamı tek bir yeminli mali müşavir tarafından yürütülebilir',
            'C': 'Meslek mensupları anonim ve limited şirketlere ortak olabilir',
            'D': 'Beyannamenin tasdiki yeminli mali müşavire ait bir yetkidir',
            'E': 'Defter tutma ve mali tablo düzenleme işleri serbest muhasebeci mali müşavirin görev alanındadır',
        },
        'B',
        "3568 md. 2/A defter tutma ve tablo düzenlemeyi SMMM'nin, md. 2/B ile md. 12 tasdiki YMM'nin görev alanına verir. md. 2/B YMM'nin defter tutmasını, muhasebe bürosu açmasını ve muhasebe bürolarına ortak olmasını yasaklar; bu nedenle üç iş tek bir YMM tarafından YÜRÜTÜLEMEZ. Meslek mensuplarının anonim ve limited şirketlere ortak olması ise serbesttir (Çalışma Usul ve Esasları Yönetmeliği md. 43).",
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 2
    '0002': patch(
        'Aşağıdakilerden hangisi serbest muhasebeci mali müşavirin 3568 sayılı Kanun uyarınca yapabileceği işlerden biri değildir?',
        {
            'A': 'Mali tabloların ve beyannamelerin vergi dairesine karşı doğruluğunu tasdik etmek',
            'B': 'Gerçek ve tüzel kişilere ait teşebbüs ve işletmelerin muhasebe defterlerini tutmak',
            'C': 'Muhasebe sistemleri kurmak, geliştirmek ve bu konularda müşavirlik yapmak',
            'D': 'Belgelere dayanarak inceleme, tahlil ve denetim yapıp yazılı görüş vermek',
            'E': 'Mali tablolarla ilgili konularda bilirkişilik ve tahkim işlerini yürütmek',
        },
        'A',
        "3568 md. 2/A: SMMM'nin işleri defter tutmak, mali tablo ve beyanname düzenlemek, muhasebe sistemi kurmak ve müşavirlik yapmak, inceleme-tahlil-denetim yaparak yazılı görüş vermek, rapor düzenlemek, tahkim ve bilirkişilik yapmaktır. TASDİK (md. 2/B ve md. 12) yalnızca yeminli mali müşavirlere tanınmış bir yetkidir.",
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 0
    '0003': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, serbest muhasebeci mali müşavirler ile yeminli mali müşavirlerin birlikte faaliyette bulunmasıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Birlikte kurdukları şirket, ortaklık payına bakılmaksızın yeminli mali müşavirler odasına kaydedilir',
            'B': 'Birlikte ortaklık bürosu kurabilirler, ancak bu büroda tasdik hizmeti verilemez',
            'C': 'Birlikte şirket kurabilirler, ancak bu şirkette tasdik hizmeti verilemez',
            'D': 'Birlikte ne ortaklık bürosu ne de şirket kurabilirler',
            'E': 'Birlikte kurdukları şirkette defter tutma hizmeti verilebilir',
        },
        'C',
        'Çalışma Usul Yönetmeliği md. 30/b: Ortaklık bürosu ancak aynı unvana sahip meslek mensupları arasında kurulur. SMMM ve YMM birlikte ŞİRKET kurabilir; bu şirkette TASDİK hizmeti verilemez ve defter tutma işleri yapılamaz. Şirket, hisselerin çoğunluğuna sahip olan meslek grubunun odasına kaydedilir.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 30',
    ),
    # düzey 2
    '0004': patch(
        'Meslek mensubu olabilmenin genel şartları belirlenmektedir. Buna göre aşağıdakilerden hangisi bu genel şartlardan biri değildir?',
        {
            'A': 'Kamu haklarından mahrum bulunmamak',
            'B': 'Medeni hakları kullanma ehliyetine sahip bulunmak',
            'C': 'Ceza veya disiplin soruşturması sonucunda memuriyetten çıkarılmamış olmak',
            'D': 'Belirli bir tutarın üzerinde sermaye veya teminat göstermiş olmak',
            'E': 'Türkiye Cumhuriyeti vatandaşı olmak veya yabancı serbest muhasebeci mali müşavirlik hakkı tanınmış olmak',
        },
        'D',
        '3568 md. 4: genel şartlar; T.C. vatandaşı olmak (yabancılar için karşılıklılık), medeni hakları kullanma ehliyetine sahip olmak, kamu haklarından mahrum bulunmamak, sayılan suçlardan hüküm giymemiş olmak, memuriyetten çıkarılmamış olmak ve meslek şeref ve haysiyetine uymayan durumlarda bulunmamaktır. SERMAYE veya TEMİNAT şartı öngörülmemiştir.',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 1
    '0005': patch(
        'Bir yeminli mali müşavirin defter tutma bakımından durumu belirlenmektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Yeminli mali müşavirler defter tutabilir ancak muhasebe bürosu açamaz',
            'B': 'Yeminli mali müşavirler tasdik etmedikleri mükelleflerin defterlerini tutabilir',
            'C': 'Yeminli mali müşavirler tüm mükelleflerin defterlerini tutabilir',
            'D': "Defter tutma yasağı vergi inceleme yetkisi bulunan YMM'lere özgüdür",
            'E': "YMM'ler muhasebe defterlerini tutamaz ve muhasebe bürosu açamaz",
        },
        'E',
        "3568 md. 2/B: yeminli mali müşavirler, md. 2/A'nın (a) bendinde belirtilen işleri (defter tutmak vb.) YAPAMAZLAR; muhasebe bürosu açamaz ve muhasebe bürolarına ortak olamazlar. Yasak geneldir; tasdik ilişkisine ya da vergi inceleme yetkisine bağlı değildir.",
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 2
    '0006': patch(
        'Bir meslek mensubu, bir iş sahibiyle asgari ücret tarifesinde öngörülen tutarın altında bir ücret üzerinde anlaşmıştır. Meslek mensubu, sözleşme serbestisi bulunduğunu ileri sürmektedir. Buna göre asgari ücret tarifesi bakımından aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Tarife üst sınırı gösterir; altında ücret kararlaştırmak serbesttir',
            'B': 'Tarifedeki asgari tutarın altında ücretle iş kabul edilemez',
            'C': 'Tarife, meslek mensubunun alabileceği en düşük ücreti gösterir',
            'D': 'Tarifeye aykırı ücretle iş kabulü disiplin sorumluluğu doğurur',
            'E': 'Sözleşme serbestisi, asgari tutarın altına inmeye imkân vermez',
        },
        'A',
        '3568 md. 46: ücretin asgari tutarı tarifeyle belirlenir ve meslek mensupları tarifede yazılı asgari ücretin ALTINDA iş kabul edemezler. Tarife taban tutarı gösterir, üst sınırı değil; sözleşme serbestisi bu sınırın altına inmeye imkân vermez. Aykırılık md. 48 uyarınca disiplin sorumluluğu doğurur.',
    ),
    # düzey 3
    '0007': patch(
        'Bir meslek mensubu, müşterisinin işleri dolayısıyla öğrendiği bir bilgiyi; bir yandan yürütülen adli soruşturmada tanık sıfatıyla açıklamış, diğer yandan aynı bilgiyi kendi yatırım kararında kullanmıştır. Buna göre sır saklama yükümlülüğü bakımından aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Bilgiyi kendi yatırım kararında kullanmak yasaktır',
            'B': 'Yükümlülük meslek mensubunun yanında çalışanları da kapsar',
            'C': 'Yükümlülük, iş ilişkisi sona erdikten sonra da devam eder',
            'D': 'Adli soruşturmada tanık olarak bilgi vermek sırrın ifşası sayılır',
            'E': 'Meslek mensupları muhbirlere tanınan haklardan yararlanamaz',
        },
        'D',
        "3568 md. 43: meslek mensupları ve yanlarında çalışanlar, işleri dolayısıyla öğrendikleri bilgi ve sırları ifşa edemez, muhbirlere tanınan hak ve menfaatlerden yararlanamaz; suç teşkil eden hâlleri ise yetkili mercilere duyurmak zorundadır. Adli veya idari inceleme ve soruşturma bu yasağın dışındadır; TANIKLIK sırrın ifşası sayılmaz. Etik İlkeler Yönetmeliği'ne göre gizli bilgi kişisel çıkar için de kullanılamaz (Ek md. 12) ve gizlilik, iş ilişkisi sona erdikten sonra da sürer (Ek md. 13).",
        '3568 sayılı Kanun md. 43; Etik İlkeler Yönetmeliği Ek md. 12, 13',
    ),
    # düzey 3
    '0008': patch(
        'Bir serbest muhasebeci mali müşavir; kendi adına bir market işletmeyi, bir anonim şirkete sermaye ortağı olmayı ve bir limited şirkette ticari vekil sıfatıyla görev almayı planlamaktadır. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Market işletebilir ancak şirkete ortak olamaz ve ticari vekil olamaz',
            'B': 'Anonim şirkete ortak olabilir; market işletemez ve ticari vekil olarak çalışamaz',
            'C': 'Üç işi de yapabilir; meslek mevzuatı ortaklık ve ticareti serbest bırakmıştır',
            'D': 'Üçü de yasaktır; meslek mensubu bir şirkete ortak olamaz',
            'E': 'Ticari vekil olarak çalışabilir; market işletme ve ortaklık ise yasaktır',
        },
        'B',
        '3568 md. 45 meslek mensuplarının TİCARİ FAALİYETTE bulunmasını yasaklar; Çalışma Usul ve Esasları Yönetmeliği md. 43 ayrıca ticari mümessil, ticari vekil ya da acente olarak çalışmayı yasaklar. Aynı hüküm yalnız adi ve kolektif şirketlerde ortaklığı ve komandit şirkette komandite ortaklığı yasakladığından meslek mensupları limited ve anonim şirketlerde ORTAK, komandit şirkette komanditer ortak olabilir. Sermaye ortaklığı ile bizzat ticaret yapmak farklı şeylerdir.',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 2
    '0009': patch(
        'Bir meslek mensubu, mesleki faaliyetini bireysel olarak kendi bürosunda yürütmekte ve ikinci bir ilde şube büro açmayı planlamaktadır. Buna göre büro açma yükümlülüğü bakımından aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Meslek mensubu mesleki faaliyeti için büro açmakla yükümlüdür',
            'B': 'Büro yerine posta adresi bildirmek yükümlülüğü karşılamaz',
            'C': "Büro açma yükümlülüğü hem SMMM'leri hem YMM'leri bağlar",
            'D': 'Büro, belirlenen büro standartlarına uygun olmalıdır',
            'E': 'Bireysel çalışan meslek mensubu ikinci bir ilde şube büro açabilir',
        },
        'E',
        'Çalışma Usul ve Esasları Yönetmeliği md. 14: her meslek mensubu, faaliyetine başlamadan önce oda bilgisinde işyeri açmak zorundadır ve birden fazla bürosu olamaz. Başka ilde şube açma imkânı, o ilde koşulları taşıyan bir ortak görevlendiren MESLEK ŞİRKETLERİNE tanınmıştır; bireysel çalışanı kapsamaz. Ev-ofis ve paylaşımlı ofis kullanımının şartlarını belirleme yetkisi 14.01.2026 değişikliğiyle Birlik Yönetim Kuruluna verilmiştir.',
        'Çalışma Usul ve Esasları Hakkında Yönetmelik md. 14',
    ),
    # düzey 2
    '0010': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, işin bitiminden itibaren bir ay içinde sahipleri tarafından alınmayan defter ve belgelerle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Tutanakla, meslek mensubunun bürosunda beş yıl süreyle saklanır',
            'B': 'Bir yazıyla, iş sahibinin kayıtlı olduğu ticaret sicili müdürlüğüne teslim edilir',
            'C': 'Bir yazıyla, ilgilinin bağlı olduğu vergi dairesine teslim edilir',
            'D': 'Bir yazıyla, meslek mensubunun bağlı olduğu odaya teslim edilir',
            'E': 'Tutanakla, işyerinin bulunduğu yerdeki notere teslim edilir',
        },
        'C',
        'Çalışma Usul Yönetmeliği md. 27: İşin bitiminden itibaren bir ay içinde sahipleri tarafından alınmayan defter ve belgeler, bir yazı ile ilgililerin bağlı olduğu VERGİ DAİRESİNE teslim edilir.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 27',
    ),
    # düzey 3
    '0011': patch(
        'İş sahibiyle sözleşmesi sona eren bir meslek mensubu, iş sahibine ait defter ve belgeleri ücret alacağı ödenene kadar teslim etmeyeceğini bildirmiştir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Defter ve belgeler iş ilişkisi sona erdiğinde tutanakla geri verilir',
            'B': 'Meslek mensubu belgeleri iş ilişkisi süresince özenle saklamalıdır',
            'C': "Belgeleri geri verme yükümlülüğü SMMM'leri de bağlar",
            'D': 'Belgeleri geri vermek yerine imha etmek yükümlülüğe aykırıdır',
            'E': 'Meslek mensubu ücreti ödenene kadar defter ve belgeleri alıkoyabilir',
        },
        'E',
        'Meslek mensubu, iş sahibine ait defter ve belgeleri özenle saklamak ve iş ilişkisi sona erdiğinde tutanakla geri vermekle yükümlüdür; yükümlülük tüm meslek mensuplarını bağlar. Ücret alacağı, yasal saklama yükümlülüğü bulunan bu belgeler üzerinde alıkoyma (hapis) hakkı vermez.',
    ),
    # düzey 2
    '0012': patch(
        'Bir meslek mensubu, mesleki faaliyeti sırasında tuttuğu kayıt ve belgelerin düzenine ilişkin yükümlülüklerini belirlemektedir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'İş sahibinden alınan belgeler tutanakla teslim alınır ve tutanakla geri verilir',
            'B': 'Meslek mensubu, iş sahibine ait defter ve belgeleri kendi bürosunda süresiz olarak alıkoyabilir',
            'C': 'Meslek mensubu düzenlediği belgelerde gerçeğe uygunluğu gözetmekle yükümlüdür',
            'D': 'Meslek mensubu, mesleki faaliyetine ilişkin kayıtları mevzuatta öngörülen süre boyunca saklar',
            'E': 'Meslek mensubu, aldığı ve verdiği belgeleri düzenli biçimde kayda geçirmelidir',
        },
        'B',
        'Meslek mevzuatı: meslek mensubu, iş sahibinden aldığı defter ve belgeleri TUTANAKLA teslim alır, mesleki kayıtlarını düzenli tutar ve mevzuatta öngörülen süre boyunca saklar. İş ilişkisi sona erdiğinde bu belgeler iş sahibine TUTANAKLA GERİ VERİLİR; süresiz alıkoyma hakkı yoktur.',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 2
    '0013': patch(
        'Bir aday, geçmişte hüküm giydiği bir suç nedeniyle kamu haklarından yoksun bırakılmış; ancak bu ceza affa uğramıştır. Aday meslek mensubu olmak için başvurmuştur. Buna göre mesleğe kabulün genel şartları bakımından aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Af, kanunda sayılan suçlardan mahkûmiyete bağlı engeli ortadan kaldırır',
            'B': 'Türkiye Cumhuriyeti vatandaşı olmak genel şartlar arasındadır',
            'C': 'Medeni hakları kullanma ehliyetine sahip olmak aranır',
            'D': 'Kamu haklarından yasaklı bulunmamak aranır',
            'E': 'Meslekten veya memuriyetten çıkarılmamış olmak aranır',
        },
        'A',
        "3568 md. 4 genel şartlar arasında Türk vatandaşı olmayı, medeni hakları kullanma ehliyetini, kamu haklarından yasaklı bulunmamayı ve meslekten veya memuriyetten çıkarılmamış olmayı sayar. Md. 4/d'ye göre kanunda sayılan suçlardan mahkûm olmamak şartı 'affa uğramış olsa bile' aranır; af bu engeli kaldırmaz.",
    ),
    # düzey 3
    '0014': patch(
        'Çalışanlar listesine kayıtlı bir yeminli mali müşavir, unvanını ve tasdik yetkisini kullanmayı sürdürürken bir holdingin mesleki işlerini tam zamanlı hizmet akdiyle yürütmeyi ve bir muhasebe bürosuna ortak olmayı planlamaktadır. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Bağımlı çalışabilir ancak muhasebe bürosuna ortak olamaz',
            'B': "Her iki plan da hukuka uygundur; md. 45'teki yasaklar SMMM'lere ilişkindir",
            'C': 'Muhasebe bürosuna ortak olabilir ancak bağımlı çalışamaz',
            'D': 'Her iki plan da hukuka aykırıdır; bu koşullarda ne hizmet akdi ne büro ortaklığı mümkündür',
            'E': 'Her iki plan da odanın izniyle hukuka uygun hâle gelir',
        },
        'D',
        "3568 md. 45: yeminli mali müşavirler, bu unvan ve tasdik yetkisiyle md. 2'deki işleri yürütmek amacıyla gerçek ve tüzel kişilere bağlı olarak HİZMET AKDİ ile çalışamaz; Çalışma Usul ve Esasları Yönetmeliği md. 44 bu yasağı çalışanlar listesine kayıtlı olanlar için düzenler. Muhasebe bürosu açma ve muhasebe bürolarına ORTAK OLMA yasağı ise md. 2'dedir. Ortağı olunan mesleki şirkette ve bağımsız denetim ekiplerinde çalışma hizmet akdi yasağının dışındadır; holding bu istisnaya girmez. Oda izni de yasakları kaldırmaz.",
        '3568 sayılı Kanun md. 2, 45; Çalışma Usul ve Esasları Hakkında Yönetmelik md. 44',
    ),
    # düzey 2
    '0015': patch(
        'Aşağıdakilerden hangisi serbest muhasebeci mali müşavir unvanıyla mesleği yapabilmek için aranan şartlardan biri değildir?',
        {
            'A': 'Serbest muhasebeci mali müşavirlik sınavını kazanmış olmak',
            'B': 'Serbest muhasebeci mali müşavirlik ruhsatını almış olmak',
            'C': 'En az on yıl bir meslek mensubunun yanında bağımlı olarak çalışmış olmak',
            'D': 'Hukuk, iktisat, maliye veya işletme gibi ilgili dallarda en az lisans düzeyinde öğrenim görmüş olmak',
            'E': 'Staj amacıyla üç yıl çalışmış olmak',
        },
        'C',
        "3568 md. 5/A: SMMM'nin özel şartları ilgili dallarda öğrenim, en az üç yıl staj, SMMM sınavını kazanmak ve SMMM ruhsatını almaktır (md. 5/A-a, b, c, d). ON YILLIK çalışma şartı md. 9'da YEMİNLİ MALİ MÜŞAVİR olmak için aranan bir koşuldur; SMMM için böyle bir şart yoktur.",
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 3
    '0016': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, ortaklık bürosu veya şirket kurularak mesleki faaliyette bulunulmasıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Bir mesleki şirket, başka bir mesleki şirkete ortak olabilir',
            'B': 'Unvanda meslek unvanının açık şekilde kullanılması zorunludur',
            'C': 'Yapılan işlerden doğacak cezai sorumluluk, işi yapan meslek mensubuna aittir',
            'D': 'Varislere intikal eden hisselerin en geç bir yıl içinde tasfiye edilmesi gerekir',
            'E': 'Ortaklık büroları şube açamaz',
        },
        'A',
        'Çalışma Usul Yönetmeliği md. 30: 14.01.2026’da eklenen hükme göre mesleki şirketler ve ortaklık büroları, başka mesleki şirket ve ortaklık bürolarına ORTAK OLAMAZ. Ortaklık bürolarının şube açamaması, varislere geçen hisselerin bir yıl içinde tasfiyesi, cezai sorumluluğun işi yapana ait olması ve unvan zorunluluğu aynı maddededir.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 30',
    ),
    # düzey 1
    '0017': patch(
        'Bir meslek mensubu, kendisine tevdi edilen defter ve belgeleri geri almasını 10 Nisan’da iş sahibine yazıyla bildirmiştir. Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, meslek mensubunun saklama yükümlülüğü hangi tarihte sona erer?',
        {
            'A': '10 Nisan',
            'B': '25 Nisan',
            'C': '10 Mayıs',
            'D': '10 Haziran',
            'E': '31 Aralık',
        },
        'C',
        'Çalışma Usul Yönetmeliği md. 27: Defter ve belgelerin geri alınması sahibine yazı ile bildirilmişse saklama mükellefiyeti, bildirme tarihinden itibaren BİR AY içinde sona erer. 10 Nisan’da yapılan bildirimde bu tarih 10 Mayıs’tır.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 27',
    ),
    # düzey 1
    '0018': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, aşağıdakilerden hangisi mesleki konularda yapılacak sözleşmelerde yer verilmesi gereken asgari bilgilerden biri değildir?',
        {
            'A': 'Tarafların vergi daireleri ve vergi dairesi sicil numaraları',
            'B': 'İş sahibinin önceki yıla ait net satış tutarı',
            'C': 'Yapılacak işlerin amacı ve kapsamı',
            'D': 'Sözleşmenin yeri, tarihi ve süresi',
            'E': 'Tarafların karşılıklı sorumluluk ve yükümlülükleri',
        },
        'B',
        'Çalışma Usul Yönetmeliği md. 25; tarafların adresleri ile vergi dairesi bilgilerini, işin amacı ve kapsamını, karşılıklı sorumluluk ve yükümlülükleri, ücret tutarı ve ödeme şeklini, sözleşmenin yeri, tarihi ve süresini asgari bilgi olarak sayar. İş sahibinin SATIŞ TUTARI bu bilgiler arasında yer almaz.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 25',
    ),
    # düzey 2
    '0019': patch(
        'Bir meslek mensubu, bağımlı çalıştığı mesleki bürodan 1 Mart 2026’da ayrılmış ve 1 Eylül 2026’da kendi bürosunu açmıştır. Ayrıldığı büronun bir müşterisi kendisinden hizmet almak istemektedir. Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, bu müşteriyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': '1 Eylül 2028’e kadar, ayrıldığı meslek mensubunun rızası olmadan hizmet veremez',
            'B': '1 Mart 2027’ye kadar, ayrıldığı meslek mensubunun rızası olmadan hizmet veremez',
            'C': 'Teklif müşteriden geldiği için rıza aranmaksızın hizmet verebilir',
            'D': '1 Eylül 2027’ye kadar, ayrıldığı meslek mensubunun rızası olmadan hizmet veremez',
            'E': '1 Mart 2028’e kadar, ayrıldığı meslek mensubunun rızası olmadan hizmet veremez',
        },
        'E',
        'Çalışma Usul Yönetmeliği md. 23: Mesleki bürolarda bağımlı çalışırken ayrılan meslek mensupları, İŞTEN ÇIKIŞ TARİHİNDEN itibaren İKİ YIL geçmedikçe, ayrıldıkları meslek mensubunun rızası olmadan onun müşterilerine hizmet veremez. Süre 1 Mart 2026’da başlar ve 1 Mart 2028’de dolar; yeni büronun açılış tarihi veya teklifin müşteriden gelmesi sonucu değiştirmez.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 23',
    ),
    # düzey 2
    '0020': patch(
        'Bir serbest muhasebeci mali müşavir, tuttuğu defterlerdeki kayıtların ve düzenlediği belgelerin doğruluğundan sorumlu tutulmuştur. Meslek mensubu, kendisine ibraz edilen belgelere dayandığını ileri sürmektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Meslek mensubu, kayıtların kendisine ibraz edilen belgelere uygunluğundan sorumludur; belgelerin gerçekliğini araştırma yükümlülüğü bulunmaz',
            'B': 'Sorumluluk ancak beyanname imzalanmışsa doğar',
            'C': 'Sorumluluk, iş sahibiyle yapılan sözleşmeyle kaldırılabilir',
            'D': 'Meslek mensubu, kayıtların belgelere uygunluğunun yanında kendisine ibraz edilen belgelerin gerçeği yansıtıp yansıtmadığından da ayrıca sorumludur',
            'E': 'Belgelere dayanan meslek mensubunun sorumluluğu doğmaz',
        },
        'A',
        'VUK mükerrer md. 227 ve meslek mevzuatı: meslek mensubu, kayıtların kendisine ibraz edilen BELGELERE uygunluğundan sorumludur; belgelerin muhteviyatının maddi gerçeğe uygun olup olmadığını araştırma yükümlülüğü yoktur. Ancak sorumluluk sözleşmeyle tümüyle kaldırılamaz; kanuni bir sorumluluktur.',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 2
    '0021': patch(
        'Bir kişi, 3568 sayılı Kanun kapsamında mesleğe yeni girmek istemektedir. Kişi, kullanabileceği unvanları araştırmaktadır. Buna göre meslek unvanları bakımından aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Kanun SMMM ve YMM mesleklerini düzenler',
            'B': 'Mevcut serbest muhasebecilerin kazanılmış hakları korunmuştur',
            'C': 'YMM olabilmek için kural olarak en az on yıl SMMM olarak çalışmış olmak gerekir',
            'D': 'Unvanlar, kanunda aranan şartlar taşınarak kazanılır',
            'E': 'Mesleğe yeni girecekler serbest muhasebeci unvanını kullanabilir',
        },
        'E',
        "3568 md. 1: Kanun serbest muhasebeci mali müşavirlik ve yeminli mali müşavirlik mesleklerini düzenler. 5786 sayılı Kanun'la serbest muhasebeci unvanıyla mesleğe yeni giriş kapanmış, mevcut serbest muhasebecilerin kazanılmış hakları korunmuştur. YMM olabilmek için en az on yıl SMMM'lik yapmış olmak, sınavı vermek ve ruhsat almak gerekir; vergi inceleme yetkisiyle geçen kamu hizmeti gibi bazı süreler SMMM'likte geçmiş sayılır (md. 9).",
        '3568 sayılı Kanun md. 1, 9, geçici md. 11',
    ),
    # düzey 3
    '0022': patch(
        'SMMM olmak isteyen üç aday bulunmaktadır: (A) hukuk lisansı mezunu, (B) mühendislik lisansını tamamladıktan sonra maliye alanında yüksek lisans yapmış, (C) iki yıllık muhasebe önlisans programı mezunu. Üçü de staja giriş sınavına başvurmuştur. Buna göre öğrenim şartı bakımından aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Öğrenim şartı en az lisans düzeyini gerektirir',
            'B': 'Lisans öğrenimi farklı alanda olanlar için ilgili dallarda alınmış lisansüstü diploma yeterli sayılır',
            'C': 'İki yıllık önlisans programı mezunu C, öğrenim şartını karşıladığından staja başlayabilir',
            'D': 'Hukuk lisansı mezunu A öğrenim şartını karşılar',
            'E': 'Maliye alanında yüksek lisans yapan B öğrenim şartını karşılar',
        },
        'C',
        '3568 md. 5/A-a: hukuk, iktisat, maliye, işletme, muhasebe, bankacılık, kamu yönetimi ve siyasal bilimler dallarında EN AZ LİSANS düzeyinde öğrenim görmüş olmak ya da bu dallar dışındaki lisans öğrenimini tamamlayıp bu alanlarda LİSANSÜSTÜ diploma almış olmak gerekir. İki yıllık ÖNLİSANS bu şartı karşılamaz.',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 1
    '0023': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, aşağıdakilerden hangisi meslek mensubunun çalışanlar listesinden silinmesini gerektiren hâllerden biri değildir?',
        {
            'A': 'Hakkında uyarma cezası verilmiş olması',
            'B': 'Çalışma bürosunu kapatmış olması',
            'C': 'Mesleki faaliyette bulunmayacağını yazılı olarak bildirmesi',
            'D': 'Çalışma bürosunu oda bölgesi dışına nakletmesi',
            'E': 'Kanun’un aradığı şartları sonradan kaybetmesi',
        },
        'A',
        'Çalışma Usul Yönetmeliği md. 35: Faaliyette bulunmayacağını yazılı bildirme veya büroyu kapatma (a), büroyu oda bölgesi dışına nakletme (b), meslekten çıkarmayı gerektiren ceza (c) ve Kanun’un aradığı şartların sonradan kaybedilmesi (d) silinme nedenleridir. UYARMA CEZASI bu hâller arasında sayılmamıştır.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 35',
    ),
    # düzey 2
    '0024': patch(
        'Aşağıdakilerden hangisi Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’te sözleşme yapılması zorunlu olduğu belirtilen çalışma konularından biri değildir?',
        {
            'A': 'İnceleme, tahlil ve denetim yapma',
            'B': 'Süreklilik arz etmeyen müşavirlik hizmeti',
            'C': 'Süreklilik arz eden müşavirlik hizmeti',
            'D': 'Defter tutma',
            'E': 'Yeminli mali müşavirlerin tasdik işlemleri',
        },
        'B',
        'Çalışma Usul Yönetmeliği md. 24: Defter tutmak, SÜREKLİLİK ARZ EDEN müşavirlik hizmeti, inceleme, tahlil ve denetim ile bunlara ilişkin raporların düzenlenmesi ve yeminli mali müşavirlerin tasdik işlemleri için sözleşme yapılması zorunludur. Süreklilik arz etmeyen müşavirlik bu maddede sayılmamıştır.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 24',
    ),
    # düzey 3
    '0025': patch(
        "Bir yeminli mali müşavir, gerçeği yansıtmadığını bildiği bir beyannameyi tasdik etmiştir. Tasdik nedeniyle vergi ziyaı doğmuş ve mükellef adına vergi ile ceza tarh edilmiştir. Buna göre YMM'nin sorumluluğu bakımından aşağıdakilerden hangisi yanlıştır?",
        {
            'A': 'YMM, tasdikin kapsamıyla sınırlı olarak sorumludur',
            'B': 'Sorumluluk, tasdikin doğru olmaması hâlinde doğar',
            'C': "YMM'nin sorumluluğu tasdik ücretiyle sınırlı değildir",
            'D': "YMM'nin sorumluluğu, mükellefin malvarlığı tükendikten sonra doğar",
            'E': "Mali sorumluluk, YMM'nin disiplin sorumluluğunu ortadan kaldırmaz",
        },
        'D',
        '3568 md. 12/4: yeminli mali müşavirler yaptıkları tasdikin doğru olmaması hâlinde, tasdikin kapsamıyla sınırlı olmak üzere ziyaa uğratılan vergilerden ve kesilecek cezalardan mükellefle birlikte müteselsilen sorumludur. Sorumluluk ikinci derecede değildir ve ücretle sınırlanamaz; disiplin ve cezai sorumluluk saklıdır.',
    ),
    # düzey 2
    '0026': patch(
        'Bir meslek mensubu, iş elde etmek amacıyla yerel bir gazeteye ilan vermeyi ve bürosunun girişine tabela asmayı planlamaktadır. Buna göre reklam yasağı bakımından aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Meslek mensupları reklam sayılabilecek faaliyetlerde bulunamaz',
            'B': 'Tabela, yönetmelikte belirlenen ölçüler içinde kullanılabilir',
            'C': 'Meslek mensubu iş elde etmek amacıyla gazeteye ilan verebilir',
            'D': 'Kartvizit, belirlenen ölçüler içinde reklam sayılmaz',
            'E': 'Yasak, dolaylı yollarla yapılan tanıtımı da kapsar',
        },
        'C',
        '3568 md. 45: meslek mensupları iş elde etmek için açık veya kapalı, dolaylı olarak reklam sayılabilecek faaliyetlerde bulunamazlar; gazeteye iş elde etme amaçlı ilan bu kapsamdadır. Tabela ve kartvizit gibi mesleki tanıtım araçları, yönetmelikte belirlenen ölçüler içinde kalmak koşuluyla reklam sayılmaz.',
    ),
    # düzey 3
    '0027': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, tabela asılmasıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Tabelada yabancı dillerde yazılmış ifadelere yer verilemez',
            'B': 'Tabelalar mavi zemin üzerine beyaz yazılı olur',
            'C': 'Tabelada Birlik adına tescilli Mm logosu kullanılır',
            'D': 'Işıklı tabela kullanılamaz',
            'E': 'Büro edinen meslek mensupları tabela asmak zorundadır',
        },
        'E',
        'Çalışma Usul Yönetmeliği md. 15: Tabela asılması İHTİYARİDİR. Asılması hâlinde tabelanın mavi zemin üzerine beyaz yazılı olması ve Birlik adına tescilli Mm logosunun kullanılması zorunludur; ışıklı tabela kullanılamaz ve yabancı dillerde ifadelere yer verilemez.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 15',
    ),
    # düzey 2
    '0028': patch(
        'Bir yeminli mali müşavire; muhasebe sistemi kurulması, mali tabloların tasdiki ve bir işletmenin defterlerinin tutulması için ayrı ayrı teklifler gelmiştir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': "Tasdik teklifini kabul edebilir; muhasebe sistemi kurma ve defter tutma işleri SMMM'ye özgüdür",
            'B': 'Muhasebe sistemi kurma işi için ayrıca odadan izin alması gerekir',
            'C': 'Üç teklifi de kabul edebilir',
            'D': 'Sistem kurma ve tasdik işlerini alabilir; defter tutma işini alamaz',
            'E': 'Defter tutma ve tasdik tekliflerini kabul edebilir',
        },
        'D',
        "3568 md. 2/B: yeminli mali müşavirlik mesleğinin konusu, md. 2/A'nın (b) ve (c) bentlerindeki işler (muhasebe sistemi kurmak, müşavirlik yapmak, inceleme-tahlil-denetim, yazılı görüş, tahkim ve bilirkişilik) ile TASDİK işidir. (a) bendindeki DEFTER TUTMA işi YMM'ye kapalıdır; aynı fıkra YMM'nin defter tutamayacağını açıkça belirtir.",
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 2
    '0029': patch(
        'Meslek mensubu olma şartları ile ilgili aşağıdaki ifadelerden hangileri doğrudur? I. SMMM olmak için ilgili dallarda en az lisans düzeyinde öğrenim görmüş olmak gerekir. II. SMMM olmak için üç yıl staj yapmış olmak gerekir. III. YMM olmak için en az beş yıl SMMM olarak çalışmış olmak gerekir.',
        {
            'A': 'II ve III',
            'B': 'Yalnız I',
            'C': 'I ve II',
            'D': 'I, II ve III',
            'E': 'I ve III',
        },
        'C',
        'I doğrudur (3568 md. 5/A-a). II doğrudur (md. 5/A-b). III YANLIŞTIR: md. 9 uyarınca yeminli mali müşavir olabilmek için en az ON YIL serbest muhasebeci mali müşavirlik yapmış olmak gerekir.',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 3
    '0030': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, mesleki konularda yapılan sözleşmenin feshiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Devir teslim gerçekleşmezse, durumu iş sahibi odaya bildirir',
            'B': 'Defter ve belgeler, bir ay içinde devir teslim tutanağıyla sahiplerine geri verilir',
            'C': 'Tarafların tazminat istemleri, oda yönetim kurulunca karara bağlanır',
            'D': 'Ücretin ödenmemesi, meslek mensubu için haklı fesih gerekçesi sayılmaz',
            'E': 'Defter ve belgeler, ücretin tamamı ödendikten sonra sahiplerine geri verilir',
        },
        'B',
        'Çalışma Usul Yönetmeliği md. 26: Fesih hâlinde defter ve belgeler BİR AY içinde devir teslim tutanağıyla sahiplerine geri verilir; devir teslim gerçekleşmezse durumu MESLEK MENSUBU odaya bildirir. Ücretin ödenmemesi meslek mensubunun haklı gerekçesidir. Tazminat hakları genel hukuk kurallarına tabidir.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 26',
    ),
    # düzey 2
    '0031': patch(
        'Yeminli mali müşavirlik ruhsatını yeni alan bir meslek mensubu, mesleki faaliyete başlamak üzeredir. Meslek mensubu, yemin yükümlülüğünü her tasdik işi için ayrı ayrı yerine getireceğini düşünmektedir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Yemin yükümlülüğü yeminli mali müşavirlere özgüdür',
            'B': 'Yemin, ruhsatın alınmasından sonra ve faaliyete başlamadan önce yerine getirilir',
            'C': 'Serbest muhasebeci mali müşavirler için yemin yükümlülüğü bulunmaz',
            'D': 'Yemin, her tasdik işine başlamadan önce ayrı ayrı tekrarlanır',
            'E': 'Yeminli mali müşavirler mesleki faaliyete başlamadan önce yemin eder',
        },
        'D',
        '3568 md. 11: yeminli mali müşavirler mesleki faaliyete başlamadan ÖNCE yemin ederler. Yemin bir kez edilir; her iş için tekrarlanmaz. Yükümlülük YMM unvanına özgüdür ve serbest muhasebeci mali müşavirler için öngörülmemiştir.',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 3
    '0032': patch(
        'Merkezi İzmir’de bulunan bir mesleki şirket, Ankara’da şube açmak istemektedir. Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, bu şubenin açılabilmesi için aşağıdakilerden hangisinin görevlendirilmesi gerekir?',
        {
            'A': 'İzmir’de ikamet eden, Ankara’daki odanın çalışanlar listesine kayıtlı ve şirketi temsile yetkili bir ortak',
            'B': 'Ankara’da ikamet eden, oradaki odanın çalışanlar listesine kayıtlı ve şirketi temsile yetkili bir ortak',
            'C': 'Ankara’da ikamet eden, oradaki odanın çalışanlar listesine kayıtlı ve ortak olmayan bir çalışan',
            'D': 'Ankara’da ikamet eden, meslek mensubu olmayan ve şirketi temsile yetkili bir müdür',
            'E': 'İzmir’de ikamet eden, oradaki odanın çalışanlar listesine kayıtlı ve şirketi temsile yetkili bir ortak',
        },
        'B',
        'Çalışma Usul Yönetmeliği md. 14: Şirketin başka bir ilde şube açabilmesi; o ildeki ilgili odanın çalışanlar listesine KAYITLI, şirketi temsil ve ilzama YETKİLİ bir ORTAK görevlendirmesiyle mümkündür. Şubeden sorumlu ortağın şubenin bulunduğu ilde İKAMET etmesi de zorunludur.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 14',
    ),
    # düzey 2
    '0033': patch(
        'Bir meslek mensubunun adı, çalışma bürosunu oda bölgesi dışına naklettiği gerekçesiyle çalışanlar listesinden silinmiştir. Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, meslek mensubunun bu karara itirazıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Kararın tebliğinden itibaren on beş gün içinde Hazine ve Maliye Bakanlığına itiraz edebilir',
            'B': 'Kararın tebliğinden itibaren otuz gün içinde Hazine ve Maliye Bakanlığına itiraz edebilir',
            'C': 'Kararın tebliğinden itibaren on beş gün içinde oda genel kuruluna itiraz edebilir',
            'D': 'Kararın tebliğinden itibaren otuz gün içinde Birliğe itiraz edebilir',
            'E': 'Kararın tebliğinden itibaren on beş gün içinde Birliğe itiraz edebilir',
        },
        'E',
        'Çalışma Usul Yönetmeliği md. 36: Meslek mensubu, büronun oda bölgesi dışına nakli nedeniyle verilen silme kararına karşı, tebliğden itibaren ON BEŞ GÜN içinde BİRLİĞE itiraz edebilir. Birlik itirazı on beş gün içinde nihai olarak karara bağlar.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 35, 36',
    ),
    # düzey 3
    '0034': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, iş kabulüyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Meslek mensubu, iş teklifini reddederse gerekçesini iş sahibine bildirmek zorundadır',
            'B': 'İki meslek mensubunun reddettiği iş sahibi odaya başvurursa, oda ona meslek mensubu belirler',
            'C': 'İş kabulü ve reddine ilişkin uygulama esasları, Birliğin mecburi meslek kararıyla belirlenir',
            'D': 'Meslek mensubu, gerek duyması hâlinde müşterinin kim olduğunu önceki meslek mensubundan sorup öğrenir',
            'E': 'Ret kararı, iş sahibine gecikmeden bildirilir',
        },
        'A',
        'Çalışma Usul Yönetmeliği md. 23: Meslek mensupları iş teklifini GEREKÇE GÖSTERMEDEN reddedebilir; ret kararı iş sahibine gecikmeden bildirilir. Müşterinin gerek duyulursa önceki meslek mensubundan sorulması, iki retten sonra odanın meslek mensubu belirlemesi ve esasların mecburi meslek kararıyla belirlenmesi aynı maddededir.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 23',
    ),
    # düzey 1
    '0035': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, ev-ofis ve paylaşımlı ofis kullanımıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Paylaşımlı ofis için şart belirlenebilir, ev-ofis için belirlenemez',
            'B': 'Kullanım şartlarını Hazine ve Maliye Bakanlığı belirler',
            'C': 'Kullanım şartlarını belirlemeye Birlik Yönetim Kurulu yetkilidir',
            'D': 'Kullanım şartlarını her oda kendi bölgesi için belirler',
            'E': 'Kullanım için meslek mensubunun odaya bildirimde bulunması yeterlidir',
        },
        'C',
        'Çalışma Usul Yönetmeliği md. 14: Mesleki faaliyetler kural olarak ev olarak kullanılan ikametgâhta yürütülemez. 14.01.2026 değişikliğiyle BİRLİK YÖNETİM KURULU; mesleki kıdem, müşteri ve çalışan sayısı gibi kriterleri dikkate alarak ev-ofis veya paylaşımlı ofis kullanım şartlarını belirlemeye yetkili kılınmıştır.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 14',
    ),
    # düzey 1
    '0036': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, büro edinme zorunluluğuyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Meslek mensuplarının kurduğu şirketler irtibat bürosu açamaz',
            'B': 'Bir meslek mensubunun birden fazla bürosu olamaz',
            'C': 'Meslek mensubu, mesleki faaliyetine başlamadan önce bağlı olduğu oda bölgesinde işyeri açar',
            'D': 'İşyeri açılış ve kapanışları en geç otuz gün içinde odaya bildirilir',
            'E': 'Birlikte çalışan meslek mensupları ayrı ayrı büro edinebilir',
        },
        'E',
        'Çalışma Usul Yönetmeliği md. 14: Bir meslek mensubunun birden fazla bürosu olamaz; birlikte çalışan meslek mensupları da AYRI BÜRO EDİNEMEZ. Faaliyete başlamadan önce işyeri açılması zorunludur, irtibat bürosu açılamaz ve işyeri açılış ile kapanışları en geç otuz gün içinde odaya bildirilir.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 14',
    ),
    # düzey 2
    '0037': patch(
        'Meslek unvanları ve yetkileri ile ilgili aşağıdaki ifadelerden hangileri doğrudur? I. Mesleğe yeni girecekler serbest muhasebeci unvanını kullanamaz. II. Tasdik yetkisi yalnızca yeminli mali müşavirlere aittir. III. Meslek unvanlarını taşımayanlar bu unvanları kullanamaz.',
        {
            'A': 'I, II ve III',
            'B': 'I ve II',
            'C': 'Yalnız I',
            'D': 'II ve III',
            'E': 'I ve III',
        },
        'A',
        "Üç ifade de doğrudur. 5786 sayılı Kanun değişikliğiyle serbest muhasebeci unvanına yeni giriş kapanmış (I), tasdik yetkisi 3568 md. 2/B ve md. 12 uyarınca yalnızca YMM'ye tanınmış (II), md. 3 ise unvanların yetkisiz kişilerce kullanılmasını yasaklamıştır (III).",
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 3
    '0038': patch(
        'Bir serbest muhasebeci mali müşavir, defterlerini tuttuğu bir limited şirkete ortak olmayı planlamaktadır. Meslek mensubu, şirkette yönetici sıfatı almayacağını belirtmektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Ortak olabilir; ancak defter tutmayı sürdürmesi odaya bildirim yapılmasına bağlıdır',
            'B': 'Meslek mensubu limited şirketlere ortak olamaz',
            'C': 'Ortak olabilir; ortaklık, bu şirkete mesleki hizmet vermesine engel oluşturmaz',
            'D': 'Ortaklık ilişkisi tarafsızlığı zedelediğinden meslek mensubu bu şirkete mesleki hizmet veremez',
            'E': 'Ortaklık, meslek mensubunun bu şirkette ticari vekil olarak çalışmasına da imkân verir',
        },
        'C',
        'Meslek mevzuatı (Çalışma Usul ve Esasları Yönetmeliği md. 43) yalnız adi ve kolektif şirket ortaklığını ve komandite ortaklığı yasaklar; meslek mensupları limited ve anonim şirketlere ORTAK olabilir. Ortağı olunan firmaların işlerine bakma yasağı yalnızca YEMİNLİ MALİ MÜŞAVİRLER için öngörülmüştür; bu nedenle SMMM için ortaklık, aynı şirketin defterlerini tutmaya engel değildir ve odaya bildirim gibi ek bir koşul da aranmaz. Ortaklık ticari vekillik yasağını kaldırmaz (Çalışma Usul ve Esasları Yönetmeliği md. 43). Ortağı olunan şirkette sınırlama bağımsız denetimde doğar: ortaklar o şirkette denetçi olamaz (TTK md. 400).',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 2
    '0039': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, büro edinen meslek mensuplarının Büro Tescil Belgesi’yle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Odaya kayıttan itibaren altı ay içinde alınır ve her yıl vize ettirilir',
            'B': 'Odaya kayıttan itibaren üç ay içinde alınır ve iki yılda bir vize ettirilir',
            'C': 'Odaya kayıttan itibaren altı ay içinde alınır ve iki yılda bir vize ettirilir',
            'D': 'Odaya kayıttan itibaren üç ay içinde alınır ve her yıl vize ettirilir',
            'E': 'Odaya kayıttan itibaren bir ay içinde alınır ve üç yılda bir vize ettirilir',
        },
        'B',
        'Çalışma Usul Yönetmeliği md. 14: Büro edinen meslek mensupları, odaya kayıt olduktan itibaren ÜÇ AY içinde Büro Tescil Belgesi almak zorundadır. Belgeler İKİ YILDA BİR vize ettirilir.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 14',
    ),
    # düzey 2
    '0040': patch(
        'Meslek hukuku esasları bakımından aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Yeminli mali müşavirler muhasebe ile ilgili defterleri tutamaz',
            'B': 'Yeminli mali müşavir olabilmek için en az on yıl serbest muhasebeci mali müşavir olarak çalışmış olmak gerekir',
            'C': 'Tasdik yetkisi yeminli mali müşavirlere aittir',
            'D': 'Serbest muhasebeci mali müşavir olabilmek için üç yıl staj yapmak gerekir',
            'E': 'Serbest muhasebeci mali müşavirler mali tablo ve beyannameleri tasdik etmeye yetkilidir',
        },
        'E',
        "3568 md. 2/B ve md. 12: TASDİK yetkisi yalnızca yeminli mali müşavirlere aittir; SMMM'nin böyle bir yetkisi yoktur. Diğer seçenekler doğrudur: md. 2/B YMM'nin defter tutma yasağını, md. 9 on yıllık çalışma şartını, md. 5 üç yıllık staj şartını düzenler.",
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 2
    '0041': patch(
        'Bir yeminli mali müşavir, bir mükellefin hem defterlerini tutmak hem de tasdik işlemini yapmak istemektedir. Ayrıca bu amaçla bir muhasebe bürosuna ortak olmayı planlamaktadır. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'YMM defter tutabilir ancak kendi tuttuğu defterleri tasdik edemez',
            'B': 'YMM defter tutamaz, muhasebe bürosuna ortak olamaz; tasdik yapabilir',
            'C': 'YMM hem defter tutabilir hem tasdik yapabilir; büro ortaklığı da mümkündür',
            'D': "YMM'nin defter tutma yasağı kendi tasdik ettiği mükelleflerle sınırlıdır",
            'E': 'YMM, muhasebe bürosuna ortak olmak koşuluyla defter tutabilir',
        },
        'B',
        "3568 md. 2/B: yeminli mali müşavirler, md. 2/A'nın (a) bendinde belirtilen MUHASEBE İLE İLGİLİ DEFTERLERİ TUTAMAZLAR, muhasebe bürosu açamazlar ve muhasebe bürolarına ORTAK OLAMAZLAR. Bu yasak tasdik ettikleri mükelleflerle sınırlı değil, genel bir yasaktır. Tasdik yetkisi ise md. 12 uyarınca yalnızca YMM'ye aittir.",
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 3
    '0042': patch(
        'Bir meslek mensubu, bireysel bürosunda mesleki faaliyetini sürdürürken bağımsız denetim amacı taşımayan bir mesleki şirkete ortak olup orada da mesleki faaliyette bulunmak istemektedir. Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, bu durumla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Şirket bireysel büroyla aynı adresteyse mümkündür, farklı adresteyse mümkün değildir',
            'B': 'Şirket farklı adresteyse, odaya bildirim yapılması koşuluyla mümkündür',
            'C': 'Şirketin adresi ne olursa olsun mümkün değildir',
            'D': 'Şirket bireysel büroyla farklı adresteyse mümkündür, aynı adresteyse mümkün değildir',
            'E': 'Şirketin adresi ne olursa olsun mümkündür',
        },
        'A',
        'Çalışma Usul Yönetmeliği md. 30 (14.01.2026 değişikliği): Bireysel büro faaliyetini sürdüren meslek mensubu, FARKLI ADRESTE şirket kurarak veya kurulu şirkete ortak olarak orada mesleki faaliyette bulunamaz; AYNI ADRESTE bulunabilir. Bağımsız denetim amacıyla kurulmuş mesleki şirkette ise adrese bakılmaksızın yetki kullanabilir.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 30',
    ),
    # düzey 2
    '0043': patch(
        'Bir serbest muhasebeci mali müşavir, yeminli mali müşavir olmak için başvurmak istemektedir. Meslek mensubu sekiz yıldır SMMM olarak çalışmaktadır. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Sekiz yıllık çalışma yeterlidir; aday doğrudan YMM sınavına girebilir',
            'B': 'On yıllık süre lisansüstü diploması bulunmayanlar için aranır',
            'C': 'YMM olmak için çalışma süresi aranmaz; sınav yeterlidir',
            'D': 'On yıllık çalışma süresi şartı vergi inceleme yetkisi bulunmayan adaylara özgüdür',
            'E': 'On yıllık SMMM çalışma şartı gerçekleşmediğinden henüz başvuramaz',
        },
        'E',
        '3568 md. 9: yeminli mali müşavir olabilmek için en az ON YIL serbest muhasebeci mali müşavirlik yapmış olmak, yeminli mali müşavirlik sınavını vermiş olmak ve YMM ruhsatını almış olmak gerekir. Vergi inceleme yetkisini almış olanlar da YMM ruhsatı için on yıllık süreyi tamamlamak zorundadır (md. 9 son fıkra).',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 2
    '0044': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, ortaklık bürosu veya şirket kuran meslek mensuplarının kuruluş belgelerini vermesiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Üç ay içinde, merkez ve şubelerin bağlı olduğu odalara verilir',
            'B': 'Bir ay içinde, Birlik Yönetim Kuruluna verilir',
            'C': 'Bir ay içinde, merkez ve şubelerin bağlı olduğu odalara verilir',
            'D': 'Altı ay içinde, merkezin bağlı olduğu vergi dairesine verilir',
            'E': 'Üç ay içinde, Birlik Yönetim Kuruluna verilir',
        },
        'C',
        'Çalışma Usul Yönetmeliği md. 13: Ortaklık bürosunda sözleşmenin noterden tasdikli örneği, şirkette ticaret sicili belgeleri; merkez ve şubelerin bağlı olduğu ODALARA, ortaklar tarafından BİR AY içinde dilekçe ekinde verilir.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 13',
    ),
    # düzey 3
    '0045': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, meslek mensubunun ruhsatının iptaliyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'İptal kararını, meslek mensubunun kayıtlı olduğu odanın yönetim kurulu verir',
            'B': 'İptal kararına karşı, on beş gün içinde Hazine ve Maliye Bakanlığına itiraz edilebilir',
            'C': 'Meslekten ayrılma talebini içeren dilekçe verilmesi, iptal nedeni sayılmaz',
            'D': 'İptal kararına karşı, yasal süresi içinde idari yargı mercilerine başvurulabilir',
            'E': 'Kanun’un aradığı şartların sonradan kaybedilmesi, iptal nedeni sayılmaz',
        },
        'D',
        'Çalışma Usul Yönetmeliği md. 63/A: Ruhsat, BİRLİK YÖNETİM KURULU kararıyla iptal edilir. Meslekten ayrılma talebini içeren dilekçe veya ölüm, ruhsatın verilmemesini gerektiren sebebin sonradan tespiti ve Kanun’un aradığı şartların sonradan kaybedilmesi iptal nedenidir. Karar kesindir; ilgililer yasal süresi içinde İDARİ YARGIYA başvurabilir.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 63/A',
    ),
    # düzey 1
    '0046': patch(
        'Mesleğe giriş şartlarını tamamlayan bir aday, ruhsatını almak için başvurmuştur. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Ruhsat, Kanunda aranan genel ve özel şartları taşıyanlara verilir',
            'B': 'Ruhsat hem SMMM hem YMM için düzenlenir',
            'C': 'Sınavı kazanmak, genel şartlar taşınmıyorsa ruhsat almaya yetmez',
            'D': 'Ruhsat, mesleki faaliyete başlamanın ön koşuludur',
            'E': 'Ruhsat alan meslek mensubunun ayrıca odaya kaydolması gerekmez',
        },
        'E',
        '3568 md. 4 ve 5: ruhsat, Kanunda aranan genel ve özel şartların tamamını taşıyanlara verilir; sınavı kazanmak tek başına yetmez. Ruhsat hem SMMM hem YMM için düzenlenir. Meslek mensubunun mesleki faaliyette bulunabilmesi için ayrıca bağlı olacağı odaya kaydolması gerekir.',
    ),
    # düzey 2
    '0047': patch(
        "Meslek hukuku ile ilgili aşağıdaki ifadelerden hangileri yanlıştır? I. Mesleğin dayanağı 3568 sayılı Kanun'dur. II. Tasdik yetkisi serbest muhasebeci mali müşavirlere aittir. III. Meslek mensupları meslek icrası sırasında ticari faaliyette bulunamaz. IV. Meslek mensupları iş elde etmek için reklam yapabilir.",
        {
            'A': 'Yalnız II',
            'B': 'I, II ve IV',
            'C': 'III ve IV',
            'D': 'I ve III',
            'E': 'II ve IV',
        },
        'E',
        'II YANLIŞ: 3568 md. 2/B ve md. 12 uyarınca tasdik yetkisi yalnızca YEMİNLİ MALİ MÜŞAVİRLERE aittir. IV YANLIŞ: md. 45 iş elde etmek amacıyla reklam sayılabilecek faaliyetleri yasaklar. I ve III (md. 1 ve md. 45) doğrudur.',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 3
    '0048': patch(
        'Dört kişi, muhasebe mesleğini birlikte yürütecek bir ortaklık kurmak istemektedir. Ortaklardan üçü serbest muhasebeci mali müşavir, biri ise meslek mensubu olmayan bir yatırımcıdır. Grup, ortaklık bürosu ya da şirket kurmayı değerlendirmektedir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Meslek mensupları mesleği ortaklık bürosu ya da şirket biçiminde birlikte yürütebilir',
            'B': 'Bu birlikteliklerde ortakların tamamının meslek mensubu olması gerekir',
            'C': 'Meslek mensubu olmayan yatırımcı, sermaye koyarak meslek şirketine ortak olabilir',
            'D': 'Her meslek mensubu tek bir büro edinebilir',
            'E': 'Mesleki faaliyet için işyeri açma yükümlülüğü bulunur',
        },
        'C',
        '3568 ve ilgili yönetmelik: meslek mensupları mesleklerini ortaklık bürosu ya da şirket biçiminde birlikte yürütebilir; ancak bu yapılarda ORTAKLARIN TAMAMI meslek mensubu olmak zorundadır. Meslek dışından sermayedar ortak alınamaz. Ayrıca her meslek mensubu tek büro edinebilir.',
        '3568 sayılı Kanun md. 45; Çalışma Usul ve Esasları Hakkında Yönetmelik md. 3, 14, 30',
    ),
    # düzey 0
    '0049': patch(
        "3568 sayılı Kanun'un amacı aşağıdakilerden hangisidir?",
        {
            'A': 'Vergi matrahlarını idare adına resen belirlemek',
            'B': 'Kamu kurumlarının bütçe ve harcama usullerini belirlemek',
            'C': 'Ticaret şirketlerinin kuruluş, tescil ve ilan işlemlerinin usul ve esaslarını belirleyerek sicil düzenini kurmak',
            'D': 'İşletmelerde faaliyetlerin sağlıklı biçimde yürütülmesi ile mali tabloların gerçeği yansıtmasını sağlamak',
            'E': 'Bağımsız denetim kuruluşlarının yetkilendirilmesini düzenlemek',
        },
        'D',
        '3568 md. 1: Kanunun amacı, işletmelerde faaliyetlerin ve işlemlerin sağlıklı ve güvenilir biçimde işleyişini sağlamak, faaliyet sonuçlarını ilgili mevzuat çerçevesinde denetlemeye, değerlendirmeye tabi tutarak gerçek durumu ilgililerin ve resmî mercilerin istifadesine tarafsız biçimde sunmak ve yüksek meslekî standartları gerçekleştirmektir.',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 3
    '0050': patch(
        'Bir aday ilgili lisans öğrenimini tamamlamış ve staja giriş sınavını kazanmıştır. Aday, bundan sonraki süreçte izlemesi gereken adımları belirlemek istemektedir. Buna göre doğru sıralama aşağıdakilerden hangisidir?',
        {
            'A': 'Üç yıllık staj → SMMM sınavını kazanma → ruhsat alma → odaya kayıt',
            'B': 'Üç yıllık staj → ruhsat alma → SMMM sınavını kazanma → odaya kayıt',
            'C': 'Odaya kayıt → SMMM sınavını kazanma → üç yıllık staj → ruhsat alma',
            'D': 'Ruhsat alma → üç yıllık staj → SMMM sınavını kazanma → odaya kayıt',
            'E': 'SMMM sınavını kazanma → üç yıllık staj → ruhsat alma → odaya kayıt',
        },
        'A',
        '3568 md. 5, 6 ve 15: staja giriş sınavını kazanan aday üç yıllık stajını tamamlar, ardından serbest muhasebeci mali müşavirlik sınavını kazanır. Bu şartları taşıyanlara ruhsat verilir ve meslek mensubu, mesleki faaliyette bulunabilmek için bağlı olduğu odaya kaydolur.',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 2
    '0051': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, meslek kütüğü ve çalışanlar listesiyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Odaya kayıtlı her meslek mensubu meslek kütüğüne kaydedilir',
            'B': 'Fiilen mesleki faaliyette bulunanlar çalışanlar listesine yazılır',
            'C': 'Ortaklık büroları, meslek kütüğünün ayrı bir bölümüne kaydolunur',
            'D': 'Çalışanlar listesine kayıt için işyerinin bağlı olduğu odaya başvurulur',
            'E': 'Başvuru dilekçesi elektronik sistemler üzerinden alınabilir',
        },
        'C',
        'Çalışma Usul Yönetmeliği md. 11: Odaya kayıtlı her meslek mensubu meslek kütüğüne, fiilen mesleki faaliyette bulunanlar çalışanlar listesine yazılır. Ortaklık büroları ve şirketler ÇALIŞANLAR LİSTESİNİN ayrı bir bölümüne kaydolunur. Başvuru işyerinin bağlı olduğu odaya dilekçeyle yapılır; dilekçe elektronik sistemler üzerinden alınabilir.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 11',
    ),
    # düzey 2
    '0052': patch(
        'Meslek mensuplarının yetkileri ve yasakları ile ilgili aşağıdaki ifadelerden hangileri doğrudur? I. Yeminli mali müşavirler muhasebe ile ilgili defterleri tutamaz. II. Meslek mensupları limited ve anonim şirketlere ortak olabilir. III. Meslek mensupları ticari mümessil veya acente olarak çalışabilir.',
        {
            'A': 'Yalnız I',
            'B': 'I ve III',
            'C': 'II ve III',
            'D': 'I, II ve III',
            'E': 'I ve II',
        },
        'E',
        'I doğrudur (3568 md. 2/B). II doğrudur: Çalışma Usul ve Esasları Yönetmeliği md. 43 yalnız adi ve kolektif şirketlerde ortaklığı ve komandite ortaklığı yasaklar; limited ve anonim şirketlerde ortaklık serbesttir. III YANLIŞTIR: Çalışma Usul ve Esasları Yönetmeliği md. 43 meslek mensuplarının ticari mümessil, ticari vekil veya acente olarak çalışmasını yasaklar.',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 3
    '0053': patch(
        'Bir yeminli mali müşavir, tasdik hizmeti verdiği bir anonim şirkette önemli oranda pay sahibidir ve aynı zamanda şirketin yönetim kurulu üyesidir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Bağımsızlık zedelendiğinden meslek mensubu bu şirkete tasdik hizmeti veremez',
            'B': 'Pay sahipliği bağımsızlığı etkilemez; tasdik yapılabilir',
            'C': 'Yönetim kurulu üyeliğinden ayrılması hâlinde pay sahipliği tek başına engel oluşturmaz',
            'D': 'Bağımsızlık bağımsız denetim işlerinde aranır; tasdikte aranmaz',
            'E': 'Durum iş sahibine yazılı olarak bildirilirse tasdik hizmeti verilebilir',
        },
        'A',
        'Meslek ahlak kuralları ve 3568 md. 45: meslek mensubu, tarafsızlığını ve bağımsızlığını zedeleyecek ilişkiler içinde bulunamaz. Tasdik hizmeti verilen işletmeye ORTAK olmak ya da YÖNETİMİNDE görev almak bağımsızlığı doğrudan ortadan kaldırır; bildirim veya rıza bu sakatlığı gidermez. Bağımsızlık tasdik işlerinin kurucu koşuludur.',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 2
    '0054': patch(
        'Mesleki faaliyette bulunan bir meslek mensubu, işyerini başka bir oda bölgesine taşıyacağı için o odaya nakil başvurusu yapmıştır. Başvurulan oda yönetim kurulu, talebin odaya varışından itibaren bir ay içinde karar vermemiştir. Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, bu durumda aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Nakil talebi geri alınmış sayılır',
            'B': 'Nakil talebi kabul edilmiş sayılır',
            'C': 'Nakil talebi hakkında Birlik karar verir',
            'D': 'Nakil talebi reddedilmiş sayılır',
            'E': 'Nakil talebi hakkında eski oda karar verir',
        },
        'B',
        'Çalışma Usul Yönetmeliği md. 33: Başvurulan oda yönetim kurulu, nakil talebinin odaya varış tarihinden itibaren bir ay içinde karar vermezse talep KABUL EDİLMİŞ sayılır. Birliğe başvuru, talebin reddedilmesi hâlinde on beş gün içinde yapılacak itirazla ilgilidir (md. 34).',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 33, 34',
    ),
    # düzey 1
    '0055': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, meslek mensuplarının bildirim mecburiyetiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Sözleşme bilgilerinin iletilmesi, tasdik sözleşmeleriyle sınırlıdır',
            'B': 'Sözleşme bilgilerinin iletilmesine ilişkin usul ve esasları her oda kendisi belirler',
            'C': 'Sözleşme bilgilerinin iletilmesi, müşterinin yazılı onayına bağlıdır',
            'D': 'Müşterilerle düzenlenen sözleşmelerin bilgileri, bağlı olunan odaya iletilir',
            'E': 'Müşterilerle düzenlenen sözleşmelerin bilgileri, müşterinin vergi dairesine iletilir',
        },
        'D',
        'Çalışma Usul Yönetmeliği md. 20: Meslek mensupları, müşterileriyle düzenleyecekleri sözleşmelerin bilgilerini BAĞLI OLDUKLARI ODALARA iletmek zorundadır. Usul ve esasları Birlik belirler; müşterinin onayı aranmaz ve yükümlülük tasdik sözleşmeleriyle sınırlı değildir.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 20',
    ),
    # düzey 3
    '0056': patch(
        'Meslek mevzuatı ile ilgili aşağıdaki ifadelerden hangileri yanlıştır? I. Meslek mensubu ile iş sahibi arasındaki ilişki kural olarak vekâlet sözleşmesidir. II. Meslek mensupları asgari ücret tarifesinin altında iş kabul edebilir. III. YMM yaptığı yanlış tasdikten mükellefle birlikte müteselsilen sorumludur. IV. Meslek mensubu, ücret alacağı için iş sahibinin defterlerini alıkoyabilir.',
        {
            'A': 'II ve III',
            'B': 'II ve IV',
            'C': 'I ve III',
            'D': 'Yalnız II',
            'E': 'I, II ve IV',
        },
        'B',
        'II YANLIŞ: 3568 md. 46 uyarınca tarifede yazılı asgari ücretin altında iş kabul edilemez. IV YANLIŞ: iş sahibine ait defter ve belgeler talep hâlinde tutanakla geri verilir; ücret alacağı alıkoyma hakkı vermez. I doğrudur (TBK md. 502 vd.), III doğrudur (md. 12/4).',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 2
    '0057': patch(
        'Bir meslek mensubu, başka bir meslek mensubuyla sözleşmesi sona eren iş sahibinin işlerini devralmak istemektedir. Önceki meslek mensubunun ücret alacağı henüz ödenmemiştir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Meslek mensubu, gerek duyarsa önceki meslek mensubundan bilgi alarak işi kabul eder',
            'B': 'Ücret borcunu ödememiş iş sahibine hizmet vermek haksız rekabet sayılır',
            'C': 'Meslek mensubu, getirilen iş teklifini gerekçe göstermeden reddedebilir',
            'D': 'İş devri için oda kararı gerekmez',
            'E': 'Önceki meslek mensubunun ücret alacağı işi devralana geçer',
        },
        'E',
        'Çalışma Usul ve Esasları Yönetmeliği md. 23: meslek mensubu, gerek duyması hâlinde müşteriyi önceki meslek mensubundan sorup öğrenerek işi kabul eder; iş teklifini gerekçe göstermeden reddedebilir. Haksız Rekabet ve Reklam Yasağı Yönetmeliği, bir meslek mensubuna olan ücret borcunu ödememiş iş sahibine hizmet vermeyi haksız rekabet sayar. Önceki meslek mensubunun ücret ALACAĞI kendisinde kalır; işi devralana geçmez.',
        'Çalışma Usul ve Esasları Hakkında Yönetmelik md. 23; Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 7',
    ),
    # düzey 2
    '0058': patch(
        'Bir meslek mensubu, verdiği hizmet karşılığındaki ücretini iş sahibinden tahsil edememiştir. Meslek mensubu izleyeceği yolu belirlemek istemektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Ücret alacağı için genel hükümlere göre dava veya icra yoluna başvurabilir; oda arabuluculuk yapabilir',
            'B': 'Meslek mensubu, ücret alacağını tahsil edene kadar iş sahibine ait defter ve belgeleri elinde tutma hakkına sahiptir',
            'C': 'Ücret uyuşmazlıkları zorunlu tahkime tabidir',
            'D': 'Meslek mensubu odaya başvurabilir; yargı yolu kapalıdır',
            'E': 'Ücret alacakları için icra yoluna başvurulabilir, dava açılamaz',
        },
        'A',
        'Ücret alacağı özel hukuk alacağıdır; meslek mensubu genel hükümlere göre dava açabilir ya da icra takibi yapabilir. Odalar uyuşmazlıklarda arabuluculuk yapabilir. Ancak meslek mensubu, iş sahibine ait defter ve belgeleri ücret alacağı nedeniyle ALIKOYAMAZ; bunlar talep hâlinde geri verilir.',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 2
    '0059': patch(
        'Serbest muhasebeci mali müşavir ile yeminli mali müşavirin ortak ve ayrı yönleri karşılaştırılmaktadır. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': "Muhasebe defterlerini tutmak SMMM'nin görev alanındadır, YMM'nin değildir",
            'B': 'Her ikisi de sır saklama, reklam ve ticaret yasaklarına uyar',
            'C': 'Her ikisi de muhasebe ile ilgili defterleri tutmaya ve mali tabloları tasdik etmeye yetkilidir',
            'D': 'Tasdik yetkisi yeminli mali müşavire aittir',
            'E': "Her ikisi de 3568 sayılı Kanun'a tabi olup ruhsat alır ve odaya kaydolur",
        },
        'C',
        "SMMM ve YMM aynı Kanuna tabidir, ruhsat alır, odaya kaydolur ve md. 43, 45 ve 46'daki yükümlülüklere uyar. Ancak yetkiler AYRIDIR: TASDİK yalnızca YMM'ye (md. 2/B, md. 12), DEFTER TUTMA ise yalnızca SMMM'ye aittir (md. 2/A ve 2/B). Hiçbir unvan iki yetkiyi birden taşımaz.",
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 3
    '0060': patch(
        'Meslek hukuku esasları ile ilgili aşağıdaki ifadelerden hangileri yanlıştır? I. Meslek mensupları işleri dolayısıyla öğrendikleri sırları ifşa edemez. II. Meslek mensubunun tanıklık yapması sırrın ifşası sayılır. III. Meslek mensupları arasında haksız rekabet serbesttir. IV. Yeminli mali müşavirler muhasebe bürolarına ortak olamaz.',
        {
            'A': 'Yalnız II',
            'B': 'III ve IV',
            'C': 'II ve III',
            'D': 'I, II ve III',
            'E': 'I ve IV',
        },
        'C',
        'II YANLIŞ: 3568 md. 43 uyarınca adli veya idari inceleme ve soruşturmalar sır saklama hükmünün kapsamı dışındadır ve TANIKLIK sırrın ifşası sayılmaz. III YANLIŞ: Haksız Rekabet ve Reklam Yasağı Yönetmeliği meslek mensupları arasında haksız rekabeti yasaklar. I (md. 43) ve IV (md. 2) doğrudur.',
        '3568 sayılı Kanun md. 2, 43',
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
    print(f"1 paket / {len(PATCHES)} soru ('Meslek Hukuku Esaslari' yapisal kalibrasyon) iki repoda dogrulandi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
