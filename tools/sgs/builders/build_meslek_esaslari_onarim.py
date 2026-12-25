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
        'Staja Giriş Sınavı (SGS) ve meslek stajı bakımından aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Sınav, meslek stajına başlayabilmek için aranan bir aşamadır',
            'B': 'Sınavı kazanmak tek başına meslek unvanı kazandırmaz',
            'C': 'Sınav, yeminli mali müşavirliğe geçiş için düzenlenir',
            'D': 'Sınavı kazananların meslek stajını tamamlaması gerekir',
            'E': 'Staja giriş sınavı, staj öncesinde yapılan bir yeterlik ölçümüdür',
        },
        'C',
        '3568 md. 5 ve staj yönetmeliği: staja giriş sınavı, adayın üç yıllık meslek stajına başlayabilmesi için aranan ve staj öncesinde yapılan bir sınavdır. Sınavı kazanmak unvan kazandırmaz ve staj yükümlülüğünü kaldırmaz. Yeminli mali müşavirlik ayrı bir sınavla kazanılır; staja giriş sınavı bu amaçla düzenlenmez.',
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
        'Meslek hukuku bakımından aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Meslek mensupları meslek icrası sırasında ticari faaliyette bulunamaz ve acente olarak çalışamaz',
            'B': 'Meslek mensupları arasında haksız rekabet yasaktır',
            'C': 'Meslek mensupları, iş elde etmek amacıyla reklam sayılabilecek faaliyetlerde bulunabilir',
            'D': 'Meslek mensupları asgari ücret tarifesinin altında iş kabul edemez',
            'E': 'Meslek mensupları işleri dolayısıyla öğrendikleri sırları ifşa edemez',
        },
        'C',
        '3568 md. 45 iş elde etmek amacıyla REKLAM sayılabilecek faaliyetleri açıkça yasaklar. Diğer seçenekler doğrudur: aynı madde ticaret yasağını, md. 46 asgari ücret tarifesini, Haksız Rekabet Yönetmeliği haksız rekabet yasağını, md. 43 ise sır saklama yükümlülüğünü düzenler.',
        '3568 sayili SMMM ve YMM Kanunu',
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
        'Bir yeminli mali müşavir, bir mükellefin beyannamesinin gerçeği yansıtmadığını bildiği hâlde tasdik etmiş; idare bu tasdike dayanarak işlem tesis etmiştir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Tasdikin gerçeğe aykırı olması disiplin sorumluluğu doğurur; mali sorumluluk doğmaz',
            'B': 'Fiil koşulları varsa cezai sorumluluk da doğurabilir',
            'C': 'Fiil ayrıca disiplin cezası uygulanmasını gerektirebilir',
            'D': 'YMM, ziyaa uğratılan vergilerden ve kesilen cezalardan mükellefle birlikte müteselsilen sorumlu olur',
            'E': 'Sorumluluk, yapılan tasdikin kapsamı ile sınırlıdır',
        },
        'A',
        '3568 md. 12/4: yanlış tasdik hâlinde YMM, tasdikin kapsamıyla sınırlı olmak üzere ziyaa uğratılan vergilerden ve cezalardan mükellefle müteselsilen MALİ olarak sorumludur. Bu sorumluluk disiplin (md. 48) ve cezai sorumluluğu ORTADAN KALDIRMAZ; üçü birlikte gündeme gelebilir.',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 1
    '0017': patch(
        'Bir meslek mensubu, hazırladığı raporda iş sahibinin lehine olacak biçimde bazı bulguları yumuşatmıştır. Buna göre tarafsızlık ilkesi bakımından aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Meslek mensubu iş sahibinin çıkarını gözetmekle yükümlüdür',
            'B': 'Tarafsızlık ilkesi yeminli mali müşavirlere özgüdür',
            'C': 'Meslek mensubu bulgularını taraf tutmaksızın raporlamalıdır; lehe yumuşatma tarafsızlığa aykırıdır',
            'D': 'Tarafsızlık kamu kurumlarına verilen raporlarda aranır, diğerlerinde aranmaz',
            'E': 'Bulguların iş sahibi lehine yumuşatılması, iş sahibinin yazılı onayı bulunması hâlinde hukuka uygundur',
        },
        'C',
        'Meslek ahlak kuralları: TARAFSIZLIK (objektiflik), meslek mensubunun mesleki yargısını önyargı, çıkar çatışması ya da başkalarının etkisi altında bırakmamasını gerektirir. Bulguların taraflardan biri lehine değiştirilmesi bu ilkeyi ihlal eder; iş sahibinin onayı ihlali hukuka uygun kılmaz.',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 1
    '0018': patch(
        'Bir meslek mensubu, mesleki faaliyetinden doğabilecek zararlara karşı mesleki sorumluluk sigortası yaptırmayı değerlendirmektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Sigorta, tasdikten doğan müteselsil sorumluluğu iş sahibine devreder',
            'B': 'Mesleki sorumluluk sigortası, meslek mensubunun mevzuattan doğan sorumluluğunu ortadan kaldırmaz',
            'C': 'Sigorta yaptıran meslek mensubu disiplin sorumluluğundan da kurtulur',
            'D': 'Sigorta, meslek mensubunun kanuni sorumluluğunu ortadan kaldırır',
            'E': "Mesleki sorumluluk sigortası yeminli mali müşavirlere özgü olup SMMM'ler bu sigortayı yaptıramaz",
        },
        'B',
        "Mesleki sorumluluk sigortası, meslek mensubunun mesleki faaliyetinden doğan ZARARIN karşılanmasına yöneliktir. Sigorta ilişkisi meslek mensubunun 3568 md. 12'den ve VUK mükerrer 227'den doğan KANUNİ sorumluluğunu ortadan kaldırmaz; disiplin ve cezai sorumluluğu ise hiç etkilemez.",
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 2
    '0019': patch(
        'Aşağıdakilerden hangisi meslek mensuplarının uyması gereken temel mesleki etik ilkelerden biri değildir?',
        {
            'A': 'Sır saklama ve mesleğe uygun davranış',
            'B': 'Dürüstlük ve doğru sözlülük',
            'C': 'Mesleki yeterlik ve mesleki faaliyette gerekli özeni gösterme',
            'D': 'Tarafsızlık ve bağımsızlık',
            'E': 'İş sahibinin çıkarını kamu yararının önünde tutmak',
        },
        'E',
        'Meslek ahlak kurallarının temel ilkeleri dürüstlük, tarafsızlık, mesleki yeterlik ve özen, gizlilik (sır saklama) ve mesleğe uygun davranıştır. Meslek mensubu iş sahibinin temsilcisi değil, KAMU YARARINI da gözeten bir meslek mensubudur; iş sahibinin çıkarını kamu yararının önünde tutmak ilke değil, ilkelere aykırılıktır.',
        '3568 sayili SMMM ve YMM Kanunu',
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
        'Bir kişinin serbest muhasebeci mali müşavir unvanını kazanıp mesleği fiilen yapabilmesi için gereken aşamalar belirlenmektedir. Buna göre aşağıdakilerden hangisi bu aşamalardan biri değildir?',
        {
            'A': 'En az on yıl bir yeminli mali müşavirin yanında çalışmış olmak',
            'B': 'Staja giriş sınavını kazanıp üç yıllık meslek stajını tamamlamış olmak',
            'C': 'Serbest muhasebeci mali müşavirlik sınavını kazanmak',
            'D': 'Ruhsat alarak bağlı olunacak odaya kaydolmak',
            'E': 'İlgili dallarda lisans düzeyinde öğrenim görmüş olmak',
        },
        'A',
        "3568 md. 4, 5, 6 ve 15: SMMM olmanın aşamaları öğrenim, staja giriş sınavı, üç yıllık staj, SMMM sınavı, ruhsat ve odaya kayıttır. ON YILLIK çalışma md. 9'da YEMİNLİ MALİ MÜŞAVİR olmak için aranan bir şarttır; SMMM için böyle bir aşama yoktur.",
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 2
    '0024': patch(
        'Bir yeminli mali müşavir, bir mükellefin mali tablolarının ve beyannamelerinin mevzuata, muhasebe ilkelerine ve standartlarına uygunluğunu inceleyip onaylamıştır. Buna göre bu işlem bakımından aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Tasdik, mali tablo ve beyannamelerin mevzuata ve muhasebe standartlarına uygunluğunun onaylanmasıdır',
            'B': 'Tasdik edilen şirketin bağımsız denetim yükümlülüğü kendiliğinden sona erer',
            'C': 'Tasdik yetkisi yeminli mali müşavirlere aittir',
            'D': 'Tasdikin kapsamı ilgili mevzuatla belirlenir',
            'E': 'Yanlış tasdik hâlinde YMM, mükellefle birlikte müteselsilen sorumlu olur',
        },
        'B',
        '3568 md. 12: tasdik, mali tabloların ve beyannamelerin mevzuat hükümleri, muhasebe prensipleri ile muhasebe standartlarına UYGUNLUĞUNUN ve hesapların denetim standartlarına göre incelendiğinin onaylanmasıdır. BAĞIMSIZ DENETİM ayrı bir mevzuata tabidir; YMM tasdiki onun yerine geçmez. Tasdikin doğru olmaması hâlinde YMM, tasdikin kapsamıyla sınırlı olarak ziyaa uğratılan vergi ve cezalardan mükellefle birlikte müteselsilen sorumlu olur.',
        '3568 sayılı Kanun md. 12',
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
        'Bir serbest muhasebeci mali müşavir, bir anonim şirkette haftada 45 saat hizmet akdiyle çalışmakta; aynı dönemde kendi bürosunda üç mükellefe serbest olarak hizmet vermeyi sürdürmektedir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Meslek mensupları ticari mümessil, ticari vekil veya acente olarak çalışamaz',
            'B': 'Meslek mensubu ya bağımsız ya da bağımlı olarak çalışır; ikisi bir arada yürütülemez',
            'C': 'Bağımlı çalışan meslek mensubu ruhsatını korur ancak serbest meslek faaliyeti yapamaz',
            'D': 'Yeminli mali müşavirler mesleklerini bağımsız olarak yürütür',
            'E': 'Meslek mensubu bağımlı çalışırken kendi adına serbest meslek faaliyetini de sürdürebilir',
        },
        'E',
        'Meslek mevzuatı uyarınca SMMM bir işletmede hizmet akdiyle (bağımlı) çalışabilir; bu durumda ruhsatını korur ancak aynı anda kendi adına SERBEST MESLEK FAALİYETİ yürütemez, iki çalışma biçimi bir arada olamaz. Ticari mümessillik, ticari vekillik ve acentelik yasaktır (Çalışma Usul ve Esasları Yönetmeliği md. 43); yeminli mali müşavirler ise unvan ve tasdik yetkisiyle hizmet akdine bağlı çalışamaz (md. 45).',
        '3568 sayili SMMM ve YMM Kanunu',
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
        'Bir mükellefin defterlerini tutan serbest muhasebeci mali müşavir, mükellefin vergi beyannamesini imzalamıştır. Beyannamede, defter kayıtlarına ve belgelere aykırı bir beyan bulunduğu tespit edilmiştir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Meslek mensubu, kayıtsal uygunluğun yanında belgelerin gerçeği yansıtıp yansıtmadığını da araştırmakla yükümlüdür',
            'B': 'Beyannamedeki bilgilerin defter kayıtlarına ve belgelere uygunluğundan sorumludur',
            'C': 'Sorumluluk yeminli mali müşavirlerin tasdik ettiği beyannamelerle sınırlıdır',
            'D': 'Beyannamenin imzalanması meslek mensubuna sorumluluk yüklemez',
            'E': 'Meslek mensubunun sorumluluğu beyannameyi süresinde vermekle sınırlıdır',
        },
        'B',
        'VUK mükerrer md. 227: beyannameyi imzalayan meslek mensubu, beyannamedeki bilgilerin DEFTER KAYITLARINA ve bu kayıtların dayanağı BELGELERE uygun olmamasından doğan vergi ziyaından mükellefle birlikte müteselsilen sorumludur. Bu hüküm belgelerin gerçekliğini araştırma konusunda genel bir yükümlülük getirmez; ancak bilerek kullanılan ya da dış araştırma gerektirmeden yanıltıcı olduğu anlaşılabilen belgeler ile iş hacmiyle orantısız veya ticari teamüle aykırı belgelerden de sorumluluk doğabilir (4 sıra no.lu imza tebliği).',
        '213 sayılı VUK mükerrer md. 227; Vergi Beyannamelerinin SM ve SMMM’lerce İmzalanması Hakkında Genel Tebliğ (Sıra No: 4)',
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
        'Bir iş sahibi, meslek mensubundan gerçeğe aykırı bir kayıt yapmasını istemiş; talebin reddi hâlinde sözleşmeyi sona erdireceğini bildirmiştir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Meslek mensubu iş sahibinin talimatına uymakla yükümlüdür',
            'B': 'Meslek mensubu talebi reddeder; ısrar hâlinde sözleşmeyi sona erdirebilir ve gerekiyorsa odaya bildirir',
            'C': 'Meslek mensubu sözleşme süresince talebi reddedemez; süre sonunda ilişkiyi bitirir',
            'D': 'Meslek mensubu talebi yerine getirip durumu sonradan odaya bildirebilir',
            'E': 'Meslek mensubu, iş sahibi talimatı yazılı olarak verdiği takdirde talebi yerine getirebilir ve sorumluluktan kurtulur',
        },
        'B',
        'Meslek mensubu iş sahibinin talimatıyla değil MEVZUAT ve mesleki ilkelerle bağlıdır. Dürüstlük ve tarafsızlık ilkeleri gereği hukuka aykırı talep reddedilir; yazılı talimat sorumluluğu kaldırmaz. Israr hâlinde meslek mensubu işi bırakabilir. Gerçeğe aykırı kayıt ayrıca VUK ve TCK sorumluluğu doğurabilir.',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 2
    '0033': patch(
        'Bir meslek mensubuna, hiç deneyiminin bulunmadığı ve uzmanlık gerektiren karmaşık bir iş teklif edilmiştir. Buna göre mesleki yeterlik ilkesi bakımından aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Meslek mensubu işi kabul edip sorumluluğu iş sahibine devredebilir',
            'B': 'Mesleki yeterlik değerlendirmesi yeminli mali müşavirler için aranır; SMMM her işi kabul edebilir',
            'C': 'Ruhsat sahibi olmak her işi kabul etmek için yeterlidir',
            'D': 'İş ancak odanın uygun görüşü alınarak kabul edilebilir',
            'E': 'Meslek mensubu yeterliği bulunmayan işi kabul etmemeli ya da uzman desteğiyle yürütmelidir',
        },
        'E',
        'Meslek ahlak kuralları (mesleki yeterlik ve özen ilkesi): meslek mensubu, gerekli bilgi, beceri ve deneyime sahip olmadığı işleri kabul etmemeli; kabul edecekse konunun uzmanından destek almalıdır. Sorumluluk iş sahibine devredilemez. Ruhsat sahipliği tek başına her işte yeterlik anlamına gelmez.',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 3
    '0034': patch(
        'Bir meslek mensubu, bir müşterisinin işleri dolayısıyla öğrendiği ticari sırları, ticari rakibi olan başka bir müşterisine aktarmıştır. Meslek mensubu, iki müşterinin de kendi müvekkili olduğunu ileri sürmektedir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Bilgi aynı meslek mensubunun başka bir müşterisine aktarıldığı için sır ifşası sayılmaz',
            'B': 'Bu davranış disiplin cezası uygulanmasını gerektirebilir',
            'C': 'Bu davranış aynı zamanda haksız rekabet oluşturabilir',
            'D': 'Sır saklama yükümlülüğü meslek mensubunun yanında çalışanları da kapsar',
            'E': 'Meslek mensubu, işleri dolayısıyla öğrendiği bilgi ve sırları üçüncü kişilere ifşa edemez',
        },
        'A',
        "3568 md. 43: yükümlülük 'işleri dolayısıyla öğrenilen' tüm bilgi ve sırları kapsar; bilginin aktarıldığı kişinin de müşteri olması ifşayı hukuka uygun hâle GETİRMEZ. Yükümlülük meslek mensubunun yanında çalışanları da bağlar. Fiil ayrıca Haksız Rekabet Yönetmeliği anlamında haksız rekabet ve md. 48 uyarınca disiplin sorumluluğu doğurabilir.",
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 1
    '0035': patch(
        "Meslek mensubu olmayan bir kişi, kartvizitinde ve tabelasında 'mali müşavir' ibaresini kullanmakta ve müşteri kabul etmektedir. Buna göre aşağıdakilerden hangisi yanlıştır?",
        {
            'A': 'Ruhsatsız kişiler kanunda sayılan unvanları kullanamaz',
            'B': 'Unvanlarla karışıklığa yol açacak ibareler de kullanılamaz',
            'C': 'Unvanın ticaret siciline tescil edilmesi kullanımını hukuka uygun kılar',
            'D': 'Ruhsatsız kişiler meslek mensuplarına tanınan yetkileri kullanamaz',
            'E': 'Odaya bildirimde bulunmak ruhsat yerine geçmez',
        },
        'C',
        '3568 md. 3: Kanunda belirtilen unvanları taşımayanlar bu unvanları ya da bunlarla iltibasa yol açacak ibareleri kullanamaz, meslek mensuplarına tanınan yetkileri de kullanamazlar. Ticaret sicili tescili ya da odaya bildirim bu yasağı kaldırmaz.',
    ),
    # düzey 1
    '0036': patch(
        'Meslek mensubunun dürüstlük ilkesi tartışılmaktadır. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Dürüstlük ilkesi, meslek mensubunun beyanlarının doğruluğunu da kapsar',
            'B': 'Meslek mensubu, önemli ölçüde yanıltıcı veya gerçeğe aykırı bilgi içeren beyan ve raporlara adını koymamalıdır',
            'C': 'Meslek mensubu tüm mesleki ilişkilerinde doğru ve dürüst davranmalıdır',
            'D': 'Dürüstlük ilkesinin ihlali disiplin sorumluluğu doğurabilir',
            'E': 'Dürüstlük ilkesi kamu kurumlarıyla ilişkilerde geçerli olup iş sahibiyle ilişkilerde uygulanmaz',
        },
        'E',
        'Meslek ahlak kuralları: DÜRÜSTLÜK, meslek mensubunun tüm mesleki ve iş ilişkilerinde açık sözlü ve doğru olmasını gerektirir; muhatap ayrımı yapmaz. Meslek mensubu, önemli ölçüde yanlış ya da yanıltıcı bilgi içeren beyan ve raporlarla ilişkilendirilmemelidir. İhlal md. 48 uyarınca disiplin sorumluluğu doğurur.',
        '3568 sayili SMMM ve YMM Kanunu',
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
        'Bir meslek mensubuna, bağımsızlığını koruyamayacağı bir iş teklif edilmiştir. Meslek mensubu işi reddetmeyi düşünmekte, ancak reddin haksız rekabet sayılabileceğinden endişe etmektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Red ancak odanın izniyle mümkündür',
            'B': 'Meslek mensubu bağımsızlığını koruyamayacağı işi reddetmekle yükümlüdür; bu red haksız rekabet oluşturmaz',
            'C': 'Bağımsızlık değerlendirmesi tasdik işlerine özgüdür',
            'D': 'Meslek mensubu işi reddetmekte serbesttir; ancak red gerekçesini iş sahibine açıklaması mesleki yasağa girer',
            'E': 'Meslek mensubu kendisine teklif edilen işi reddedemez',
        },
        'B',
        'Meslek ahlak kuralları: meslek mensubu, bağımsızlığını ve tarafsızlığını koruyamayacağı ya da mesleki yeterliğinin yetmediği işleri KABUL ETMEMELİDİR. İşin reddi mesleki bir yükümlülüktür; oda izni gerekmez ve haksız rekabet oluşturmaz.',
        '3568 sayili SMMM ve YMM Kanunu',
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
        'Bir aday, 2023 yılında lisans öğrenimini tamamlamış ve aynı yıl staja giriş sınavını kazanmıştır. Aday, iki yıllık staj sonunda doğrudan ruhsat alabileceğini düşünmektedir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'İki yıllık staj süresinin dolmasıyla aday doğrudan ruhsat almaya hak kazanır',
            'B': 'Ruhsat, genel ve özel şartların tamamını taşıyanlara verilir',
            'C': 'Staj süresi üç yıldır',
            'D': 'Staj tamamlandıktan sonra ayrıca serbest muhasebeci mali müşavirlik sınavı kazanılmalıdır',
            'E': 'Staja giriş sınavını kazanmak tek başına unvan kazandırmaz',
        },
        'A',
        "3568 md. 5/A: SMMM olabilmek için staj amacıyla ÜÇ YIL çalışmış olmak ve SMMM SINAVINI kazanmış olmak gerekir. İki yıllık süre yeterli değildir; staj tek başına da ruhsat hakkı doğurmaz. Ruhsat, md. 4'teki genel ve md. 5'teki özel şartların tamamı gerçekleşince verilir.",
        '3568 sayili SMMM ve YMM Kanunu',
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
        'Bir meslek mensubu, mesleğin gereği ve onuruyla bağdaşmayan bir işle uğraşmaktadır. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Yasak bağımsız çalışan meslek mensuplarına özgüdür',
            'B': 'Aykırılık disiplin sorumluluğu doğurmaz; meslek ruhsatının doğrudan düşmesi sonucunu doğurur',
            'C': 'Mesleğin gereği ve onuruyla bağdaşmayan işlerle uğraşılamaz',
            'D': 'Yasak ticari faaliyetlerle sınırlıdır',
            'E': 'Meslek mensubunun mesleki faaliyeti dışındaki işleri denetlenemez',
        },
        'C',
        '3568 md. 45: meslek mensupları, mesleğin gereği ve onuruyla BAĞDAŞMAYAN işlerle uğraşamazlar. Yasak ticari faaliyetle sınırlı olmayıp mesleğin saygınlığını zedeleyen her davranışı kapsar ve tüm meslek mensuplarını bağlar. Aykırılık md. 48 uyarınca disiplin cezası gerektirir; ruhsat kendiliğinden düşmez.',
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 3
    '0045': patch(
        'Bir meslek mensubu ile iş sahibi arasında, üç yıl süreyle muhasebe hizmeti verilmesine ilişkin yazılı bir sözleşme yapılmıştır. Sözleşmede meslek mensubunun belirli bir vergi avantajı sağlayacağı da taahhüt edilmiştir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Sözleşmeye konulan sonuç taahhüdü, meslek mensubunun mevzuattan doğan kanuni sorumluluğunu değiştirmez',
            'B': 'Meslek mensubu, iş sahibinin mevzuata aykırı talimatlarıyla bağlı değildir',
            'C': 'İlişki kural olarak vekâlet sözleşmesidir',
            'D': 'İlişki eser sözleşmesi olduğundan meslek mensubu taahhüt ettiği sonucu sağlamakla yükümlüdür',
            'E': 'Meslek mensubu belirli bir sonucu değil, işi özenle görmeyi üstlenir',
        },
        'D',
        'Meslek mensubu ile iş sahibi arasındaki ilişki kural olarak VEKÂLET sözleşmesidir (TBK md. 502 vd.): meslek mensubu belirli bir SONUCU değil, işi özenle görmeyi üstlenir. Eser sözleşmesinde ise sonuç taahhüt edilir. Vekil kural olarak açık talimata uyar (md. 505); ancak emredici hükümlere aykırı talimat meslek mensubunu bağlamaz (md. 27). Sözleşmeye konulan sonuç kaydı, meslek mensubunun mevzuattan doğan yükümlülüklerini ve sorumluluğunu değiştirmez.',
        '6098 sayılı TBK md. 27, 502, 505, 506',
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
        'Bir meslek mensubu, başka bir meslek mensubunun müşterisine ulaşarak tarifenin altında ücret teklif etmiş ve rakibinin mesleki yeterliği hakkında olumsuz beyanda bulunmuştur. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Serbest piyasa koşullarında her iki davranış da hukuka uygundur',
            'B': 'Haksız rekabet ticari işletmeler arasında söz konusu olup meslek mensupları arasında uygulanmaz',
            'C': 'Her iki davranış da haksız rekabet oluşturur ve disiplin sorumluluğu doğurur',
            'D': 'Rakip hakkındaki olumsuz beyan haksız rekabettir, ücret teklifi değildir',
            'E': 'Tarifenin altında ücret teklifi haksız rekabettir, olumsuz beyan değildir',
        },
        'C',
        'Haksız Rekabet Yönetmeliği: meslek mensupları arasında haksız rekabet yasaktır. Diğer meslek mensubunun müşterisini elde etmeye yönelik girişimler, tarifenin altında ücret teklif ederek iş almaya çalışmak (md. 46) ve meslektaşı hakkında küçük düşürücü beyanda bulunmak haksız rekabet sayılır; md. 48 uyarınca disiplin cezası gerektirir.',
        '3568 sayili SMMM ve YMM Kanunu',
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
        'Serbest muhasebeci (SM) unvanının bugünkü durumu değerlendirilmektedir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Değişiklik tarihinde unvanı taşıyanların kazanılmış hakları korunmuştur',
            'B': 'Bu unvanla mesleğe yeni giriş hâlen mümkün olup önlisans mezunları bu yoldan mesleğe girer',
            'C': '5786 sayılı Kanun değişikliğiyle bu unvanla mesleğe yeni giriş kapanmıştır',
            'D': "Mesleğe yeni girecekler bakımından kullanılabilen unvanlar SMMM ve YMM'dir",
            'E': 'Öngörülen şartları taşıyan serbest muhasebecilere SMMM unvanına geçiş imkânı tanınmıştır',
        },
        'B',
        "5786 sayılı Kanun'la 3568 sayılı Kanun'da yapılan değişiklikten sonra SERBEST MUHASEBECİ unvanıyla mesleğe YENİ GİRİŞ KAPANMIŞTIR. O tarihte unvanı taşıyanların kazanılmış hakları korunmuş, şartları taşıyanlara SMMM unvanına geçiş imkânı tanınmıştır. Bugün mesleğe yeni girecekler yalnızca SMMM ve YMM unvanlarını kullanabilir.",
        '3568 sayili SMMM ve YMM Kanunu',
    ),
    # düzey 1
    '0055': patch(
        'Meslek mensuplarının sürekli mesleki gelişim ve eğitim yükümlülüğü ile ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Meslek mensubu mesleki bilgi ve becerisini sürekli güncel tutmalıdır',
            'B': 'Yükümlülük, mesleki yeterlik ve özen ilkesinin bir gereğidir',
            'C': 'Yükümlülük serbest muhasebeci mali müşavirleri de kapsar',
            'D': 'Ruhsat alındıktan sonra eğitim yükümlülüğü sona erer',
            'E': 'Mevzuat değişikliği olmayan dönemlerde de yükümlülük sürer',
        },
        'D',
        'Meslek ahlak kuralları (mesleki yeterlik ve özen ilkesi): meslek mensubu, iş sahibine yeterli düzeyde hizmet verebilmek için mesleki bilgi ve becerisini sürekli güncel tutmakla yükümlüdür. Yükümlülük ruhsatla sona ermez, mevzuat değişikliğine bağlı değildir ve tüm meslek mensuplarını kapsar.',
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
