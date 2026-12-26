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
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, aşağıdakilerden hangisi meslek mensubu olabilmenin genel şartlarından biri değildir?',
        {
            'A': 'Kamu haklarından mahrum bulunmamak',
            'B': 'Meslek şeref ve haysiyetine uymayan durumları bulunmamak',
            'C': 'Medeni hakları kullanma ehliyetine sahip bulunmak',
            'D': 'En az üç yıl staj yapmış olmak',
            'E': 'Ceza veya disiplin soruşturması sonucunda memuriyetten çıkarılmış olmamak',
        },
        'D',
        '3568 md. 4 genel şartları sayar: vatandaşlık, medeni hakları kullanma ehliyeti, kamu haklarından mahrum bulunmamak, sayılan suçlardan mahkûm olmamak, memuriyetten çıkarılmış olmamak ve meslek şeref ve haysiyetine uymayan durumları bulunmamak. Üç yıl STAJ, serbest muhasebeci mali müşavir olabilmenin ÖZEL şartıdır (md. 5).',
        ref='3568 sayılı Kanun md. 4, 5',
    ),
    # düzey 1
    '0005': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, yeminli mali müşavirlerin yapabileceği ve yapamayacağı işlerle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Muhasebe bürosu açabilirler, ancak defter tutamazlar',
            'B': 'Muhasebe sistemi kuramazlar ve müşavirlik yapamazlar',
            'C': 'Yönetiminde görev almamak koşuluyla muhasebe bürosuna ortak olabilirler',
            'D': 'Tasdik etmedikleri mükelleflerin defterlerini tutabilirler',
            'E': 'Muhasebe bürolarına ortak olamazlar',
        },
        'E',
        '3568 md. 2/B: Yeminli mali müşavirler muhasebe ile ilgili defter tutamaz, muhasebe bürosu açamaz ve muhasebe bürolarına ORTAK OLAMAZ; yasak için bir istisna öngörülmemiştir. Muhasebe sistemi kurmak, müşavirlik yapmak ve tasdik işleri ise mesleklerinin konusudur.',
        ref='3568 sayılı Kanun md. 2',
    ),
    # düzey 2
    '0006': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, asgari ücret tarifesiyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Yeni tarife tasdik edilinceye kadar tarife uygulanmaz',
            'B': 'Bakanlık, tarifeyi gerekli gördüğü değişikliklerle tasdik edebilir',
            'C': 'Tarife, Resmî Gazete’de yayımlanarak yürürlüğe girer',
            'D': 'Tarifedeki asgari miktarın altında iş kabulü disiplin cezasını gerektirir',
            'E': 'Bakanlığa gönderilecek tarifeyi Birlik Yönetim Kurulu hazırlar',
        },
        'A',
        '3568 md. 46: Yeni tarifenin tasdikine kadar MEVCUT TARİFE uygulanmaya devam eder. Tarifeyi, odaların önerilerini de göz önüne alarak Birlik Yönetim Kurulu hazırlar; Bakanlık aynen veya değişiklikle tasdik eder ve tarife Resmî Gazete’de yayımlanır. Asgari miktarın altında iş kabulü yasaktır ve disiplin cezasını gerektirir.',
        ref='3568 sayılı Kanun md. 46',
    ),
    # düzey 3
    '0007': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, mesleki faaliyetini fiilen sürdüren meslek mensuplarının mesleki geliştirme eğitimiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Seminerlere katılma zorunluluğu, yeminli mali müşavirlerle sınırlıdır',
            'B': 'Katılmaları zorunlu olan seminerleri Yükseköğretim Kurulu düzenler',
            'C': 'Birlik ve odalarca düzenlenecek seminerlere katılmaları isteğe bağlıdır',
            'D': 'Birlik ve odalarca düzenlenecek seminerlere katılmaları zorunludur',
            'E': 'Seminerlere katılma zorunluluğu, ruhsatı izleyen ilk üç yılla sınırlıdır',
        },
        'D',
        '3568 md. 44: Meslek mensuplarının, mesleki faaliyetlerini fiilen devam ettirmeleri için BİRLİK VE ODALAR tarafından düzenlenecek mesleki geliştirme ve eğitim seminerlerine katılmaları ZORUNLUDUR. Konular, programlar ve süreler yönetmelikle belirlenir; Kanun unvana veya kıdeme göre bir sınır koymaz.',
        ref='3568 sayılı Kanun md. 44',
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
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, aşağıdakilerden hangisi sözleşmenin feshinde meslek mensubunun haklı gerekçesi olarak sayılmıştır?',
        {
            'A': 'İş sahibinin işyerini başka bir ile taşıması',
            'B': 'İş sahibinin başka bir meslek mensubundan görüş istemesi',
            'C': 'İş sahibinin ticaret unvanını veya şirket türünü değiştirmesi',
            'D': 'İş sahibinin işlem hacminin önceki yıla göre azalması',
            'E': 'Kendisine tevdi edilen belgelerin sağlıklı ve güvenilir olmaması',
        },
        'E',
        'Çalışma Usul Yönetmeliği md. 26: Ücretin ödenmemesi ve meslek mensubuna tevdi edilen BELGELERİN SAĞLIKLI VE GÜVENİLİR OLMAMASI fesihte meslek mensubunun haklı gerekçesidir. Öteki durumlar maddede sayılmamıştır.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 26',
    ),
    # düzey 2
    '0012': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, serbest muhasebeci mali müşavirin dosya ve belge düzeniyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Defter tutma işini müşterisinin işyerinde de yapabilir',
            'B': 'İşlerini yaptığı kişiler için dosya tutması isteğe bağlıdır',
            'C': 'Tuttuğu defterleri ve ilgili belgeleri itinalı şekilde muhafaza eder',
            'D': 'Kendisine tevdi edilen defter ve belgeleri işin bitiminde iade eder',
            'E': 'Çalışma kâğıtlarını ve yazışmaları dosyada saklar',
        },
        'B',
        'Çalışma Usul Yönetmeliği md. 28: Meslek mensupları, işlerini yaptıkları gerçek ve tüzel kişiler için düzenli dosya tutmak ZORUNDADIR; çalışma kâğıtları ve yazışmalar bu dosyada saklanır. Defterlerin itinayla muhafazası ve işin müşterinin işyerinde de yapılabilmesi md. 20’de, işin bitiminde iade md. 27’de düzenlenmiştir.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 20, 27, 28',
    ),
    # düzey 2
    '0013': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, meslek mensubu olabilmenin genel şartlarıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Hırsızlık suçundan mahkûm olan kişi, affa uğramışsa bu şartı taşır',
            'B': 'Kamu haklarından mahrum olan kişi, genel şartları taşımaz',
            'C': 'Medeni hakları kullanma ehliyeti bulunmayan kişi, genel şartları taşımaz',
            'D': 'Disiplin soruşturması sonucunda memuriyetten çıkarılmış kişi, genel şartları taşımaz',
            'E': 'Kasten işlediği suçtan iki yıl hapis cezası alan kişi, genel şartları taşımaz',
        },
        'A',
        '3568 md. 4/d: Hırsızlık gibi maddede sayılan suçlardan mahkûm olmamak şartı AFFA UĞRAMIŞ OLSA BİLE aranır. Kasten işlenen suçtan bir yıl veya daha fazla hapis cezası, kamu haklarından mahrumiyet, memuriyetten çıkarılma ve medeni hakları kullanma ehliyetinin bulunmaması da mesleğe engeldir.',
        ref='3568 sayılı Kanun md. 4',
    ),
    # düzey 3
    '0014': patch(
        'Çalışanlar listesine kayıtlı bir yeminli mali müşavir; unvanını ve tasdik yetkisini kullanarak bir holdingin mesleki işlerini hizmet akdiyle yürütmeyi ve ayrıca bir muhasebe bürosuna ortak olmayı düşünmektedir. 3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, bu iki planla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Büroya ortak olabilir, hizmet akdiyle çalışamaz',
            'B': 'Hizmet akdiyle çalışabilir, büroya ortak olamaz',
            'C': 'İkisini de izin almaksızın yapabilir',
            'D': 'Hizmet akdi de büro ortaklığı da yasaktır',
            'E': 'İkisini de bağlı olduğu odanın izniyle yapabilir',
        },
        'D',
        '3568 md. 45: Yeminli mali müşavirler bu unvan ve tasdik yetkisiyle, mesleki işlerin yürütülmesi için gerçek ve tüzel kişilere bağlı olarak HİZMET AKDİYLE ÇALIŞAMAZ. Md. 2/B: Muhasebe bürolarına ORTAK OLAMAZLAR. Kanun oda iznini istisna olarak düzenlememiştir.',
        ref='3568 sayılı Kanun md. 2, 45',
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
        'Bir yeminli mali müşavir hakkında, tasdikten doğan sorumluluğun tespiti için sorumluluk raporu düzenlenecektir. 3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, savunmayla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Yazılı savunması istenir; 30 gün içinde savunma yapmazsa bu hakkından vazgeçmiş sayılır',
            'B': 'Yazılı savunması istenir; 15 gün içinde savunma yapmazsa bu hakkından vazgeçmiş sayılır',
            'C': 'Yazılı savunma yapmazsa hakkında sorumluluk raporu düzenlenemez',
            'D': 'Savunma istenmesi, raporu düzenleyenin takdirine bırakılmıştır',
            'E': 'Yazılı savunması, sorumluluk raporu düzenlendikten sonra istenir',
        },
        'A',
        '3568 md. 12: Yeminli mali müşavir hakkında sorumluluk raporu yazılabilmesi için YAZILI SAVUNMASI istenir. Savunma isteme yazısının tebliğinden itibaren OTUZ GÜN içinde savunma yapılmazsa savunma hakkından vazgeçilmiş sayılır.',
        ref='3568 sayılı Kanun md. 12',
    ),
    # düzey 2
    '0021': patch(
        'Bir oda, meslek ruhsatı bulunmayan bir kişinin serbest muhasebeci mali müşavir unvanını kullandığını öğrenmiştir. 3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, odanın yapması gerekenle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Kişiye yazılı uyarıda bulunmakla yetinir',
            'B': 'Durumu Birlik Disiplin Kuruluna bildirmek zorundadır',
            'C': 'Kişiyi odaya kaydolmaya davet etmekle yetinir',
            'D': 'Kişi hakkında disiplin kovuşturması açmak zorundadır',
            'E': 'Durumu Cumhuriyet savcılığına bildirmek zorundadır',
        },
        'E',
        '3568 md. 3: Yetkisi olmayanların meslek unvanlarını kullanması yasaktır. Odalar bu yasağa aykırı davranışları öğrendiklerinde CUMHURİYET SAVCILIĞINA bildirmek mecburiyetindedir. Kanun bu durumda disiplin kovuşturması değil, savcılığa bildirim öngörür.',
        ref='3568 sayılı Kanun md. 3',
    ),
    # düzey 3
    '0022': patch(
        'I. Hukuk fakültesinden lisans seviyesinde mezun olan aday\nII. Mühendislik lisansından sonra maliye dalında yüksek lisans diploması alan aday\nIII. Mühendislik lisansından sonra lisansüstü öğrenim görmeyen aday\n\n3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, yukarıdakilerden hangileri serbest muhasebeci mali müşavir olabilmek için aranan öğrenim şartını taşır?',
        {
            'A': 'Yalnız I',
            'B': 'Yalnız II',
            'C': 'I ve II',
            'D': 'II ve III',
            'E': 'I, II ve III',
        },
        'C',
        '3568 md. 5/A-a: Hukuk, iktisat, maliye, işletme, muhasebe, bankacılık, kamu yönetimi ve siyasal bilimler dallarında en az lisans mezunu olmak (I) ya da başka bir daldan lisans mezunu olup BU DALLARDA LİSANSÜSTÜ diploma almak (II) gerekir. Yalnız mühendislik lisansı bu şartı karşılamaz (III).',
        ref='3568 sayılı Kanun md. 5',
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
        'Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Mesleklerine İlişkin Haksız Rekabet ve Reklam Yasağı Yönetmeliği’ne göre, meslek mensuplarının reklam yasağından doğan yükümlülükleriyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Kartvizitini reklam niteliği taşıyacak şekilde düzenleyemez',
            'B': 'Mesleki faaliyeti hakkında reklam niteliğinde yayında bulunamaz',
            'C': 'Başkasının kendisi için yaptığı reklamı engellemesi gerekmez',
            'D': 'İş elde etmek için reklam sayılabilecek davranışlarda bulunamaz',
            'E': 'Tanıtım broşüründe gerçeğe dayanmayan ifadeler kullanamaz',
        },
        'C',
        'Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 23: Meslek mensubu, üçüncü kişilerin kendisi için reklam sayılabilecek davranışlarına izin vermemek ve bunlara ENGEL OLMAK için gerekli önlemleri almakla YÜKÜMLÜDÜR. Kartvizit md. 15’te, broşür md. 18’de, yayın yasağı md. 21’de düzenlenmiştir.',
        ref='Haksız Rekabet ve Reklam Yasağı Yönetmeliği md. 15, 18, 21, 23',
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
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, yeminli mali müşavirlik mesleğine kabul edilenlerin yeminiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Göreve fiilen başlamadan önce oda genel kurulunda yemin edilir',
            'B': 'Göreve başladıktan sonra bir ay içinde asliye ticaret mahkemesinde yemin edilir',
            'C': 'Göreve başladıktan sonra bir ay içinde Birlik Yönetim Kurulu önünde yemin edilir',
            'D': 'Göreve fiilen başlamadan önce asliye ticaret mahkemesinde yemin edilir',
            'E': 'Göreve fiilen başlamadan önce asliye hukuk mahkemesinde yemin edilir',
        },
        'D',
        '3568 md. 11: Yeminli mali müşavirlik mesleğine kabul edilenler, görevlerine FİİLEN BAŞLAMADAN ÖNCE, ASLİYE TİCARET MAHKEMESİNDE yemin eder.',
        ref='3568 sayılı Kanun md. 11',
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
        'I. Serbest muhasebeci mali müşavirler, beyannamelerle ilgili konularda yazılı görüş verebilir.\nII. Mali tabloların mevzuata uygunluğunu tasdik etmek, yeminli mali müşavirlik mesleğinin konusudur.\nIII. Meslek unvanlarına benzer ibarelerin yetkisi olmayanlarca kullanılması yasaktır.\n\n3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, yukarıdaki ifadelerden hangileri doğrudur?',
        {
            'A': 'I, II ve III',
            'B': 'I ve II',
            'C': 'Yalnız I',
            'D': 'II ve III',
            'E': 'I ve III',
        },
        'A',
        'Üç ifade de doğrudur. Yazılı görüş vermek md. 2/A-c’de serbest muhasebeci mali müşavirliğin konusudur (I). Tasdik işleri md. 2/B ve 12’ye göre yeminli mali müşavirlerindir (II). Md. 3, unvanlara karışacak veya BENZER her türlü unvan ve ibarenin yetkisiz kullanımını yasaklar (III).',
        ref='3568 sayılı Kanun md. 2, 3, 12',
    ),
    # düzey 3
    '0038': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, serbest muhasebeci mali müşavirlerin katma değer vergisi iadesine dayanak rapor düzenlemesiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Raporun doğru olmaması hâlinde sorumluluk, yalnız mükellefe aittir',
            'B': 'Rapor düzenlenebilecek iade türlerini tespit etmeye Birlik yetkilidir',
            'C': 'Rapor doğru değilse, rapor kapsamıyla sınırlı olarak mükellefle birlikte sorumlu olurlar',
            'D': 'Raporu, beyannamesini imzalamadıkları mükellefler için de düzenleyebilirler',
            'E': 'Raporun doğru olmaması hâlinde, mükellefin bütün vergi borçlarından sorumlu olurlar',
        },
        'C',
        '3568 md. 8/A: Bakanlık, serbest muhasebeci mali müşavirlere beyannamelerini imzaladıkları dönem ve mükelleflerle sınırlı olmak üzere KDV iadesine dayanak rapor düzenlettirmeye ve iade türlerini tespite yetkilidir. Rapor doğru değilse meslek mensubu, RAPOR KAPSAMIYLA SINIRLI olarak ziyaa uğratılan vergi ve cezalardan mükellefle birlikte sorumlu olur.',
        ref='3568 sayılı Kanun md. 8/A',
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
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, serbest muhasebeci mali müşavirlerin yapabileceği işlerle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'İşletmelerin bilanço ve beyannamelerini düzenleyebilirler',
            'B': 'Muhasebe sistemlerini kurup geliştirebilirler',
            'C': 'Tahkim ve bilirkişilik işlerini yapabilirler',
            'D': 'Belgelerine dayanarak inceleme ve denetim yapabilirler',
            'E': 'Mali tabloların mevzuata uygunluğunu tasdik edebilirler',
        },
        'E',
        '3568 md. 2/A: Defter tutmak, bilanço ve beyannameleri düzenlemek, muhasebe sistemi kurmak, inceleme ve denetim yapmak, tahkim ve bilirkişilik serbest muhasebeci mali müşavirliğin konusudur. TASDİK işleri yeminli mali müşavirlik mesleğinin konusudur (md. 2/B, 12).',
        ref='3568 sayılı Kanun md. 2, 12',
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
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, aşağıdakilerden hangisi yeminli mali müşavir olabilmek için aranan on yıllık süreye sayılmaz?',
        {
            'A': 'Serbest muhasebeci mali müşavirin bir işyerine bağlı olarak çalıştığı süre',
            'B': 'Serbest muhasebeci mali müşavir olarak bağımsız çalışılan süre',
            'C': 'Maliye dalında öğretim üyeliğinde geçen süre',
            'D': 'Hukuk dalında öğretim görevliliğinde geçen süre',
            'E': 'Serbest muhasebeci mali müşavirlik stajında geçen süre',
        },
        'E',
        '3568 md. 9: En az on yıl serbest muhasebeci mali müşavirlik yapmış olmak gerekir. Bir işyerine bağlı çalışılan süre ile hukuk ve maliye gibi sayılan dallarda öğretim üyeliği veya görevliliğinde geçen süre de bu süreden sayılır. STAJDA geçen süre, meslek unvanı kazanılmadan önceki dönemdir ve maddede sayılmamıştır.',
        ref='3568 sayılı Kanun md. 9',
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
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, mesleki ruhsatları vermek aşağıdakilerden hangisinin görevidir?',
        {
            'A': 'Oda genel kurulu',
            'B': 'Oda yönetim kurulu',
            'C': 'Hazine ve Maliye Bakanlığı',
            'D': 'Birlik Genel Kurulu',
            'E': 'Birlik Yönetim Kurulu',
        },
        'E',
        '3568 md. 36/h: Mesleki ruhsatları vermek BİRLİK YÖNETİM KURULUNUN görevidir. Birlik Genel Kurulunun görevleri md. 33’te, oda genel kurulu ile oda yönetim kurulunun görevleri md. 19 ve 23’te sayılmıştır; ruhsat vermek bunlar arasında yoktur.',
        ref='3568 sayılı Kanun md. 19, 23, 33, 36',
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
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, ortaklık bürosu veya şirket kurularak yürütülen mesleki faaliyetle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Yapılan işten doğan cezai sorumluluk, bütün ortaklara birlikte aittir',
            'B': 'Hisse kendisine miras kalan kişi, tasfiyeye kadar meslek mensubu sayılır',
            'C': 'Mesleğin icrasına ilişkin işlerde büro veya şirket, ancak ortaklar tarafından temsil edilebilir',
            'D': 'Şirket, Kanun’daki faaliyet konuları dışında kalan işlerle de uğraşabilir',
            'E': 'Mesleğin icrasına ilişkin işlerde şirketi, meslek mensubu olmayan bir müdür de temsil edebilir',
        },
        'C',
        'Çalışma Usul Yönetmeliği md. 30: Şirket veya ortaklık bürosu, mesleğin icrasına ilişkin işlerde ancak ORTAK VEYA ORTAKLARCA temsil edilir. Cezai sorumluluk işi yapan meslek mensubuna aittir, faaliyet konuları dışında başka işlerle uğraşılamaz ve mirasçılar meslek mensubu sayılmaz.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 30',
    ),
    # düzey 0
    '0049': patch(
        'Aşağıdakilerden hangisi 3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’nun amaçlarından biri değildir?',
        {
            'A': 'İşletmelerde faaliyet ve işlemlerin güvenilir şekilde işleyişini sağlamak',
            'B': 'Faaliyet sonuçlarına ilişkin gerçek durumu ilgililere tarafsız şekilde sunmak',
            'C': 'Yüksek mesleki standartları gerçekleştirmek',
            'D': 'Bağımsız denetim standartlarını belirleyip yayımlamak',
            'E': 'Odaların ve Birliğin kurulmasına ilişkin esasları düzenlemek',
        },
        'D',
        '3568 md. 1: Kanun; işletmelerde faaliyetlerin sağlıklı ve güvenilir işleyişini sağlamak, gerçek durumu ilgililere ve resmî mercilere tarafsız biçimde sunmak ve yüksek mesleki standartları gerçekleştirmek üzere mesleklerin, odaların ve Birliğin esaslarını düzenler. BAĞIMSIZ DENETİM STANDARTLARINI belirlemek bu amaçlar arasında yer almaz.',
        ref='3568 sayılı Kanun md. 1',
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
        'I. Yeminli mali müşavirler muhasebe bürosu açamaz.\nII. Meslek mensupları anonim şirketlere ortak olabilir.\nIII. Meslek mensupları ticari mümessillik yapabilir.\n\n3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu ile Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, yukarıdaki ifadelerden hangileri doğrudur?',
        {
            'A': 'Yalnız I',
            'B': 'I ve III',
            'C': 'II ve III',
            'D': 'I, II ve III',
            'E': 'I ve II',
        },
        'E',
        'I doğrudur: Yeminli mali müşavirler muhasebe bürosu açamaz (3568 md. 2/B). II doğrudur: Limited ve anonim şirketlerde ortaklık meslekle bağdaşan işlerdendir (Yönetmelik md. 47/b). III YANLIŞ: Meslek mensupları TİCARİ MÜMESSİLLİK, ticari vekillik ve acentelik yapamaz (Yönetmelik md. 43).',
        ref='3568 sayılı Kanun md. 2; Çalışma Usul ve Esasları Hakkında Yönetmelik md. 43, 47',
    ),
    # düzey 3
    '0053': patch(
        'Bir yeminli mali müşavirin amcası, (X) firmasının hem ortağı hem de yöneticisidir. 3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, yeminli mali müşavirin bu firmaya hizmet vermesiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Firmanın işlerine bakamaz',
            'B': 'Amcasının payı yarıdan azsa firmanın işlerine bakabilir',
            'C': 'Durumu odasına bildirirse firmanın işlerine bakabilir',
            'D': 'Amcası yasak kapsamındaki derecede olmadığından işlerine bakabilir',
            'E': 'Tasdik yapamaz, ancak müşavirlik hizmeti verebilir',
        },
        'A',
        '3568 md. 45: Yeminli mali müşavirler, üçüncü dereceye kadar (bu derece dâhil) kan ve sıhri hısımlarının ortak oldukları firmaların İŞLERİNE BAKAMAZ. Amca ÜÇÜNCÜ derece kan hısmıdır. Yasak hizmetin türüne, pay oranına veya odaya bildirime göre değişmez.',
        ref='3568 sayılı Kanun md. 45',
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
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, meslek mensuplarının görevleri sırasında işledikleri suçlarla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Türk Ceza Kanunu’nun kamu görevlilerine ait hükümleri uygulanır',
            'B': 'Disiplin cezası uygulanır, ayrıca ceza hükümleri uygulanmaz',
            'C': 'Türk Ticaret Kanunu’nun tacirlere ait hükümleri uygulanır',
            'D': 'Türk Borçlar Kanunu’nun vekillere ait hükümleri uygulanır',
            'E': 'Vergi Usul Kanunu’nun mükelleflere ait hükümleri uygulanır',
        },
        'A',
        '3568 md. 47: Meslek mensupları, görevleri sırasında veya görevleri sebebiyle işledikleri suçlardan dolayı fiillerinin niteliğine göre Türk Ceza Kanunu’nun KAMU GÖREVLİLERİNE ait hükümleri uyarınca cezalandırılır.',
        ref='3568 sayılı Kanun md. 47',
    ),
    # düzey 2
    '0059': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, serbest muhasebeci mali müşavirler ile yeminli mali müşavirler karşılaştırıldığında aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'İkisi de mali mevzuat konusunda müşavirlik yapabilir',
            'B': 'İkisi de asgari ücret tarifesinin altında iş kabul edemez',
            'C': 'İkisi de muhasebe ile ilgili defter tutabilir',
            'D': 'İkisi de muhasebe sistemlerini kurup geliştirebilir',
            'E': 'İkisi de odaya üye olmadan mesleki faaliyette bulunamaz',
        },
        'C',
        '3568 md. 2: Defter tutmak serbest muhasebeci mali müşavirliğin konusudur; YEMİNLİ MALİ MÜŞAVİRLER DEFTER TUTAMAZ. Müşavirlik ve muhasebe sistemi kurmak iki mesleğin de konusudur. Odaya üyelik (md. 15) ve asgari ücret tarifesi (md. 46) iki unvanı da bağlar.',
        ref='3568 sayılı Kanun md. 2, 15, 46',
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
