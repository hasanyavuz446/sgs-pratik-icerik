#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Staj ve Sinavlar — YAPISAL kalibrasyon (kalip kok -> kural uygulamasi).

Hukuk ailesi yapisal kalibrasyon turunun 8. konusu; meslek_hukuku dersinin SON
konusu. Paketin 60 sorusunun TAMAMI yeniden yazildi.

    olcut                gercek   once   sonra
    medyan kok              257    115     185
    olumsuz kok           %41,5     %0     %40
    ayni kok kalibi           —  53/60       —
    kor ogrenci               —    %28       —
    boy egilimi               —  29/1        —

⚠️ ARA OLCUM DERSI: ilk tur 60 soruyu bitirdiginde medyan kok 115 -> 111'e
DUSMUSTU. Neden: son bolumde cok sayida kisa "tanima" sorusu yazilmisti. 26 kok
olay cercevesine tasinarak 185'e cikarildi — dolgu eklenmeden, her cumle surecin
hukuken anlamli bir adimini tasiyacak bicimde.

⚠️ SAHIPLIK DEVRI: fix_meslek_length_quality (37 soru) ve
build_legal_oncul_cleanup (staj-gen-0005) bu pakette soru tutuyordu; bloklari
CIKARILDI. fix_lexical_tell paket duzeyi mekanik listede yerinde birakildi.

IKI KAPI: §5 boy (ilk tasarim 44/60 = %73 cikip uretimi DURDURDU; iki turda 51
celdirici dogru sikla PARALEL yapiya tasinarak %20) · §1 bilissel duzey
(0 = 5 <=6, 0+1 = 14 <=24, duzey 2 = 33 >=24, duzey 3 = 13 >=12).

Dayanak: 3568 sayili Kanun md. 3, 4, 5, 6, 8, 9, 11, 12, 19 · TESMER ve staj
yonetmelikleri · 5786 sayili Kanun degisikligi · VUK mukerrer md. 227.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
APP_ROOT = ROOT.parent / "smmm_sgs_pratik" / "assets"
RELATIVE_PATH = "content/meslek_hukuku/staj_ve_sinavlar.json"
STYLE_REF = "SGS Meslek Hukuku (gercek sinav yapisina kalibre: olay + kural uygulamasi)"
ONEK = "staj-gen-"


def patch(stem, options, answer, solution, ref="3568 sayili SMMM ve YMM Kanunu"):
    return {
        "stem": stem, "options": options, "answer": answer, "solution": solution,
        "source": {"kind": "generated", "styleRef": STYLE_REF,
                   "legislationRef": ref},
        "validYear": 2026, "mockExamId": None,
    }


_PATCHES = {
    # düzey 3
    '0001': patch(
        'Mesleğe giriş için gereken öteki genel şartları taşıyan üç adaydan (I) hırsızlık suçundan mahkûm olmuş ve affa uğramış, (II) taksirle işlediği bir suçtan altı ay hapis cezası almış, (III) kasten işlediği bir suçtan iki yıl hapis cezası almış ve Türk Ceza Kanunu’nun 53’üncü maddesindeki süreler geçmiştir. 3568 sayılı Kanun’a göre bu adaylardan hangileri, mahkûm olmamaya ilişkin genel şartı taşır?',
        {
            'A': 'Yalnız I',
            'B': 'I ve II',
            'C': 'II ve III',
            'D': 'I, II ve III',
            'E': 'Yalnız II',
        },
        'E',
        '3568 md. 4/d: Hırsızlık gibi maddede sayılan suçlardan mahkûm olanlar AFFA UĞRAMIŞ OLSA BİLE şartı taşımaz (I). Kasten işlenen bir suçtan bir yıl veya daha fazla hapis cezasına mahkûm olanlar da Türk Ceza Kanunu md. 53’teki süreler geçmiş olsa bile şartı taşımaz (III). Taksirle işlenen suçtan alınan altı aylık hapis cezası bu bendin kapsamında değildir (II).',
        ref='3568 sayılı Kanun md. 4',
    ),
    # düzey 3
    '0002': patch(
        'Kanunları uyarınca vergi inceleme yetkisi almış bir kişi, bu yetkiyle kamuda 3 yıl çalıştıktan sonra yeterlilik sınavında başarısız olmuş; sınavdan sonra vergi inceleme yetkisi olmaksızın bir kamu kurumunda 4 yıl daha çalışmıştır. 3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, bu çalışmaların yeminli mali müşavirlik için aranan on yıllık süreye sayılmasıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'İnceleme yetkisiyle geçen üç yılın tamamı, sonraki dört yılın yarısı sayılır',
            'B': 'İnceleme yetkisiyle geçen üç yıl sayılır, sınavdan sonraki dört yıl sayılmaz',
            'C': 'Kamu kurumlarında geçtiği için yedi yılın tamamı on yıllık süreye sayılır',
            'D': 'Sınavdan sonraki dört yıl sayılır, inceleme yetkisiyle geçen üç yıl sayılmaz',
            'E': 'Yeterlilik sınavı kazanılmadığı için yedi yılın hiçbir bölümü sayılmaz',
        },
        'B',
        '3568 md. 9: Vergi inceleme yetkisi alanların bu yetkiyi aldıkları tarihten itibaren kamuda geçen süreleri serbest muhasebeci mali müşavirlikte geçmiş sayılır. Ancak yeterlilik sınavında BAŞARILI OLAMAYANLARIN, sınav tarihinden SONRA inceleme yetkisi olmaksızın kamuda geçen süreleri DİKKATE ALINMAZ. Sınavdan önceki 3 yıl sayılır, sonraki 4 yıl sayılmaz.',
        ref='3568 sayılı Kanun md. 9',
    ),
    # düzey 3
    '0003': patch(
        'Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği’ne göre, sınava girenlerin sayısında artış olması durumu dışında, sınav sonuçlarının ilanıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Sınavın bitiminden itibaren üç ay içinde yalnız Resmî Gazete’de ilan edilir',
            'B': 'Sınavın bitiminden itibaren üç ay içinde Birlik ve odaların internet sitelerinde ilan edilir',
            'C': 'Sınavın bitiminden itibaren iki ay içinde Birlik ve odaların internet sitelerinde ilan edilir',
            'D': 'Sınavın bitiminden itibaren iki ay içinde yalnız Resmî Gazete’de ilan edilir',
            'E': 'Sınavın bitiminden itibaren bir ay içinde Birlik ve odaların internet sitelerinde ilan edilir',
        },
        'C',
        'Sınav Yönetmeliği md. 17: Sınav sonuçları, sınavın bitiminden itibaren İKİ AY içinde BİRLİĞİN VE ODALARIN İNTERNET SİTELERİNDE 15 gün süreyle ilan edilir. Sınava girenlerin sayısında artış olursa açıklama süresi yirmi gün uzatılır. Resmî Gazete’de yayımlanan, sınav günleri ve yerleridir (md. 8).',
        ref='Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği md. 8, 17',
    ),
    # düzey 2
    '0004': patch(
        'Bir serbest muhasebeci mali müşavir vefat etmiştir. Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, mirasçılarla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Kimlik ve kaşeyi odaya iade eder, ruhsatın aslını kendilerinde saklarlar',
            'B': 'Ruhsatı iade edene kadar vefat edenin mesleki faaliyetini sürdürebilirler',
            'C': 'Kimlik, kaşe ve ruhsatın odaya iadesini altı ay içinde gerçekleştirirler',
            'D': 'Kimlik, kaşe ve ruhsatın odaya iadesini dört ay içinde gerçekleştirirler',
            'E': 'Kimlik, kaşe ve ruhsatın odaya iadesini otuz gün içinde gerçekleştirirler',
        },
        'D',
        'Çalışma Usul ve Esasları Hakkında Yönetmelik md. 62: ÖLÜM hâlinde mirasçılar kimlik, kaşe ve ruhsatın iadesini 4 AY içinde gerçekleştirir; başvururlarsa kendilerine çalışmaları gösteren bir belge veya ruhsatın aslı değil ONAYLI ÖRNEĞİ verilir. OTUZ GÜN, ruhsatın iptali, meslekten çıkarılma veya ayrılmada meslek mensubunun kendisi için geçerlidir. Mirasçılar meslek mensubu sayılmaz ve mesleki faaliyette bulunamaz (md. 29, 30/e).',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 29, 30, 62',
    ),
    # düzey 2
    '0005': patch(
        'Kanunları uyarınca vergi inceleme yetkisi almış ve mesleki yeterlilik sınavını vermiş bir kişi; bu yetkiyi aldıktan sonra kamuda 4 yıl, ardından bilanço esasında defter tutan bir şirketin muhasebe biriminde birinci derece imza yetkisiyle sorumlu olarak 3 yıl, son olarak bir yeminli mali müşavirlik şirketinde 2 yıl çalışmıştır. 3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, bu kişinin yeminli mali müşavir olabilmek için aranan süreyi tamamlamasıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Üç çalışma döneminin tamamı sayılır, on yıllık süre için bir yılı eksik kalır',
            'B': 'Muhasebe birimindeki üç yılı sayılmaz, on yıllık süre için dört yılı eksik kalır',
            'C': 'Yeminli mali müşavirlik şirketindeki iki yılı sayılmaz, üç yılı eksik kalır',
            'D': 'Yalnız kamudaki dört yılı sayılır, on yıllık süre için altı yılı eksik kalır',
            'E': 'Mesleki yeterlilik sınavını verdiği için on yıllık süreyi tamamlaması aranmaz',
        },
        'A',
        '3568 md. 9: Vergi inceleme yetkisi almış olanların bu yetkiden sonra KAMUDA, bilanço esasında defter tutan özel kuruluşların muhasebe biriminde BİRİNCİ DERECE İMZA YETKİSİYLE sorumlu olarak ve YEMİNLİ MALİ MÜŞAVİRLİK ŞİRKETLERİNDE geçen süreleri on yıllık süreye sayılır. 4 + 3 + 2 = 9 yıl; eksik süre 10 − 9 = 1 yıldır. Yeterlilik sınavını vermek süreyi kaldırmaz; ruhsat için on yılın tamamlanması şarttır.',
        ref='3568 sayılı Kanun md. 9',
    ),
    # düzey 2
    '0006': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, öteki genel şartları taşıyan aşağıdaki kişilerden hangisi meslek mensubu olamaz?',
        {
            'A': 'Disiplin soruşturması sonucunda memuriyetten çıkarılmış, sonra özel sektörde çalışmış kişi',
            'B': 'Memurken disiplin soruşturması geçirip uyarma cezası almış ve görevini sürdürmüş kişi',
            'C': 'Memuriyetten kendi isteğiyle ayrılmış, sonra özel sektörde çalışmış kişi',
            'D': 'Kasten işlenen bir suçtan yargılanmış ve yargılama sonunda beraat etmiş kişi',
            'E': 'Görevinden uzaklaştırılmış, soruşturma sonunda memuriyetine iade edilmiş kişi',
        },
        'A',
        '3568 md. 4/e: Ceza veya disiplin soruşturması sonucunda MEMURİYETTEN ÇIKARILMIŞ olanlar meslek mensubu olamaz; sonradan özel sektörde çalışmak bu engeli kaldırmaz. Memuriyeti sona erdirmeyen uyarma cezası, göreve iade, kendi isteğiyle ayrılma ve beraat maddede engel olarak sayılmamıştır.',
        ref='3568 sayılı Kanun md. 4',
    ),
    # düzey 2
    '0007': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, aşağıdaki kişilerden hangisi mahkûm olmamaya ilişkin genel şartı taşır?',
        {
            'A': 'İhaleye fesat karıştırma suçundan mahkûm olmuş ve affa uğramış kişi',
            'B': 'Güveni kötüye kullanma suçundan altı ay hapis cezası almış ve affa uğramış kişi',
            'C': 'Kasten yaralamadan iki yıl hapis cezası almış ve cezasını tamamen çekmiş kişi',
            'D': 'Görevi kötüye kullanma suçundan altı ay hapis cezası almış ve affa uğramış kişi',
            'E': 'Kaçakçılık suçundan mahkûm olmuş ve affa uğramış kişi',
        },
        'D',
        '3568 md. 4/d: GÜVENİ KÖTÜYE KULLANMA, İHALEYE FESAT KARIŞTIRMA ve KAÇAKÇILIK bentte adıyla sayılmıştır; bu suçlardan mahkûmiyet affa uğramış olsa bile engeldir. Kasten işlenen bir suçtan BİR YIL veya daha fazla hapis cezası almak da, ceza çekilmiş ve süreler geçmiş olsa bile engeldir. Görevi kötüye kullanma sayılan suçlardan değildir ve altı aylık ceza bir yılın altındadır.',
        ref='3568 sayılı Kanun md. 4',
    ),
    # düzey 2
    '0008': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, serbest muhasebeci mali müşavirlik sınav komisyonuyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Yedi üyesinden ikisi, Yükseköğretim Kurulunun önereceği beş aday arasından seçilir',
            'B': 'Yedi üyesinin tamamı, Birlik Genel Kurulunca meslek mensupları arasından seçilir',
            'C': 'Üyeliğe aday gösterileceklerin ilgili konularda on yıl çalışmış olması yeterlidir',
            'D': 'Yedi üyesinden ikisi, Hazine ve Maliye Bakanlığını temsil eden kişilerden oluşur',
            'E': 'Yedi üyesinden üçü, Birliğin önereceği dört aday arasından seçilir',
        },
        'D',
        '3568 md. 7: Komisyon YEDİ üyeden oluşur. İKİ üye Hazine ve Maliye Bakanlığını temsil eder; ÜÇ üye Yükseköğretim Kurulunun önereceği beş aday, İKİ üye Birliğin önereceği dört aday arasından Bakan tarafından seçilir. Adaylarda ON BEŞ yıl çalışmış olma veya bu kadar süre öğretim üyeliği ya da görevliliği yapma şartı aranır.',
        ref='3568 sayılı Kanun md. 7',
    ),
    # düzey 2
    '0009': patch(
        'Serbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği’ne göre staj süresi ve staja ara verilmesiyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Serbest muhasebeci mali müşavir adayları için staj süresi üç yıldır',
            'B': 'İşten çıkma veya çıkarılma nedeniyle staja toplamda en fazla iki yıl ara verilebilir',
            'C': 'Yönetmelikte belirtilen süreyi aşacak şekilde stajına ara veren adayın stajı iptal edilir',
            'D': 'Mücbir sebebin ortadan kalkmasından itibaren 15 gün içinde durum belgeleriyle yazılı olarak bildirilir',
            'E': 'Yurt dışında eğitim veya çalışma öncesinde TESMER’e yazılı olarak başvurulup izin alınır',
        },
        'B',
        'Staj Yönetmeliği md. 8: Stajın yapıldığı işyerinin kapanması, askerlik sonrası staja başlama, nakil, işten çıkma ya da çıkarılma gibi nedenlerle staja toplamda en fazla BİR YIL ara verilebilir. Bu süreyi aşanların stajı iptal edilir (md. 24/b). Üç yıllık staj süresi, mücbir sebebin 15 gün içinde bildirilmesi ve yurt dışı için TESMER’den izin alınması da md. 8’de düzenlenmiştir.',
        ref='SMMM Staj Yönetmeliği md. 8, 24',
    ),
    # düzey 2
    '0010': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, yeminli mali müşavirlik sınav komisyonuyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Başkan ve üyelerinin tamamı, Birlik Yönetim Kurulu tarafından seçilerek görevlendirilir',
            'B': 'Bir üyesi, Yükseköğretim Kurulunca önerilecek iki aday arasından seçilir',
            'C': 'Dört üyesi, Hazine ve Maliye Bakanlığı vergi denetim elemanları arasından seçilir',
            'D': 'İki üyesi, Birlik tarafından önerilecek dört aday arasından seçilir',
            'E': 'Biri başkan olmak üzere toplam yedi üyeden oluşan bir komisyondur',
        },
        'A',
        '3568 md. 10: Komisyon biri başkan olmak üzere yedi üyeden oluşur. Dördü Hazine ve Maliye Bakanlığı vergi denetim elemanları, biri Yükseköğretim Kurulunun önereceği iki aday, ikisi Birliğin önereceği dört aday arasından seçilir. Seçimi Birlik Yönetim Kurulu değil, HAZİNE VE MALİYE BAKANI yapar.',
        ref='3568 sayılı Kanun md. 10',
    ),
    # düzey 2
    '0011': patch(
        'Serbest muhasebeci mali müşavirlik sınav sonucuna karşı açılan davada mahkeme, bilirkişi incelemesine gerek görmüştür. 3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, tayin edilecek bilirkişi heyetiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Heyetin bütün üyeleri, dava edilen konuda uzman öğretim üyeleri arasından seçilir',
            'B': 'Heyet, sınav komisyonunda olduğu gibi biri başkan olmak üzere yedi kişiden oluşur',
            'C': 'Heyetin bütün üyeleri, Birliğin önereceği meslek mensupları arasından seçilir',
            'D': 'Heyet üyelerinin, sınav komisyonunda görev almamış kişilerden olması gerekir',
            'E': 'Heyette Hazine ve Maliye Bakanlığı vergi denetim elemanları görev alamaz',
        },
        'D',
        '3568 md. 10/son: Heyet ÜÇ kişiden oluşur: Hazine ve Maliye Bakanlığı merkezi vergi denetim elemanı, alanında uzman meslek mensubu ve dava edilen sınav konusunda ihtisas sahibi öğretim üyesi. Üyelerin sınav komisyonunda GÖREV ALMAMIŞ olması şarttır. Hüküm hem serbest muhasebeci mali müşavirlik hem yeminli mali müşavirlik sınav sonuçları için geçerlidir.',
        ref='3568 sayılı Kanun md. 10',
    ),
    # düzey 2
    '0012': patch(
        'Serbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği’ne göre, aday meslek mensubunun izinleriyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'İş Kanunu’na göre izin kullanır, odalar arasında nakil için ayrıca izin alamaz',
            'B': 'İş Kanunu’na göre izin kullanır, odalar arasında nakil için ayrıca on beş gün izin alır',
            'C': 'İş Kanunu’na göre izin kullanır, odalar arasında nakil için ayrıca yedi gün izin alır',
            'D': 'İş Kanunu’na göre izin kullanır, odalar arasında nakil için ayrıca üç gün izin alır',
            'E': 'Staj süresince izin kullanamaz, yalnız odalar arasında nakil için yedi gün izin alır',
        },
        'C',
        'Staj Yönetmeliği md. 20: Adaya 4857 sayılı İş Kanunu’na göre izin kullandırılır. Staj değerlendirmeleri ve ODALAR ARASINDA NAKİL için ayrıca YEDİŞER GÜN izin verilir.',
        ref='Serbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği md. 20',
    ),
    # düzey 2
    '0013': patch(
        'Staj dosyasını 24 Şubat 2025’ten sonra açtırmış bir aday, serbest muhasebeci mali müşavirlik sınavında başarılı olamamıştır. Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği’ne göre bu adayın yeniden sınava girmesiyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'İlk sınav tarihinden itibaren iki yıl içinde açılacak tüm sınavlara girebilir',
            'B': 'Haklı bir mazereti varsa iki yıllık sınav süresi altı ay uzatılır',
            'C': 'İki yıllık sürede başarılı olamazsa altı ay süreyle meslek sınavlarına alınmaz',
            'D': 'Altı aylık süreyi doldurduktan sonra dilerse yeniden sınavlara katılabilir',
            'E': 'Altı aylık süreden sonra yeniden katıldığında tüm konulardan sınava girer',
        },
        'B',
        'Sınav Yönetmeliği md. 21: Başarılı olamayanlar, ilk sınav tarihinden itibaren iki yıl içinde yılda üç kez açılacak tüm sınavlara girebilir; bu süre HİÇBİR NEDENLE uzatılamaz. Süresinde başarılı olamayanlar altı ay sınavlara alınmaz. Altı ayı dolduranlardan dileyenler, tüm konuları kapsamak üzere yeniden sınavlara katılabilir. 24.02.2025’ten önce staj dosyası açtırmış ve staja giriş sınavını kazanmış adaylara ise eski üç yıllık süre uygulanır (geçici md. 2).',
        ref='YMM ve SMMM Sınav Yönetmeliği md. 21, geçici md. 2',
    ),
    # düzey 2
    '0014': patch(
        'I. Birlik tarafından akredite edilen yabancı dil eğitim programı – 3 ay\nII. Muhasebe alanında, diploma ve tezi ibraz edilen tezli yüksek lisans – 1 yıl\nIII. Vergi alanında tezsiz yüksek lisans – 6 ay\n\nSerbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği’ne göre, yukarıdaki eğitim – stajdan sayılabilecek süre eşleştirmelerinden hangileri doğrudur?',
        {
            'A': 'Yalnız I',
            'B': 'I ve II',
            'C': 'I ve III',
            'D': 'II ve III',
            'E': 'I, II ve III',
        },
        'E',
        'Staj Yönetmeliği md. 9/d: Birlikçe akredite edilen yabancı dil programlarında geçen sürenin 3 AYI, sayılan alanlarda tezli yüksek lisansta geçen sürenin BİR YILI, tezsiz yüksek lisansta geçen sürenin ALTI AYI stajdan sayılır. Yüksek lisans hakkından yararlanan aday, yabancı dil hakkından ayrıca yararlanamaz.',
        ref='Serbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği md. 9',
    ),
    # düzey 3
    '0015': patch(
        'Meslek ruhsatı bulunmayan bir kişi, meslek unvanı kullanmadan birden fazla işletmenin defterlerini tutmakta ve beyannamelerini düzenlemektedir. Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, bu kişinin faaliyetiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Kanun’un yasakladığı, meslek unvanlarının haksız kullanılması sayılır',
            'B': 'Odaya bildirilmesi koşuluyla ruhsat alınıncaya kadar sürdürülebilir',
            'C': 'Beyannameleri kendisi imzalamadığı sürece mevzuata aykırı sayılmaz',
            'D': 'Birden fazla işletmede geçtiği için staj süresinden sayılan hizmet olur',
            'E': 'Unvan kullanmadığı sürece Kanun’un yasakladığı bir davranış oluşturmaz',
        },
        'A',
        'Çalışma Usul ve Esasları Hakkında Yönetmelik md. 65: Kanun’un 2’nci maddesindeki işleri, meslek mensubu unvanını kazanmaksızın BİRDEN FAZLA kuruluşta yapanların faaliyetleri, Kanun’un 3’üncü maddesindeki MESLEK UNVANLARININ HAKSIZ KULLANILMASI sayılır. Unvanın kullanılmaması, imzanın başkasınca atılması veya odaya bildirim yapılması sonucu değiştirmez.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 65',
    ),
    # düzey 3
    '0016': patch(
        'Vergi inceleme yetkisi almış ve mesleki yeterlilik sınavını vermiş bir kişi, yeminli mali müşavir olmak istemektedir. 3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, bu kişiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Yeminli mali müşavirlik sınavından muaftır, on yıllık süreyi tamamlayınca ruhsat alır',
            'B': 'Yeminli mali müşavirlik sınavını kazanınca on yıllık süre aranmadan ruhsat alır',
            'C': 'Yeminli mali müşavirlik sınavına girebilir, ruhsat için on yılı tamamlaması gerekir',
            'D': 'On yıllık süreyi tamamlamadan yeminli mali müşavirlik sınavına giremez',
            'E': 'Yeminli mali müşavirlik sınavına girebilmek için önce üç yıl staj yapması gerekir',
        },
        'C',
        '3568 md. 9: Vergi inceleme yetkisini almış ve yeterlilik sınavını vermiş olanlar, yeterlilik sınavını kazandıkları tarihten itibaren açılacak yeminli mali müşavirlik SINAVLARINA KATILABİLİR. Ancak RUHSAT alabilmeleri için on yıllık süreyi TAMAMLAMALARI şarttır.',
        ref='3568 sayılı Kanun md. 9',
    ),
    # düzey 3
    '0017': patch(
        'Kanunları uyarınca vergi inceleme yetkisini almış ve mesleki yeterlilik sınavını vermiş bir vergi müfettişi ile hukuk alanında profesör unvanı almış bir akademisyen, bugün YMM olmak istemektedir. Buna göre 3568 sayılı Kanun\'un yürürlükteki hükümleri bakımından aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Vergi müfettişi kamuda geçirdiği süre nedeniyle YMM sınavından muaftır; profesör ise sınava girmek zorundadır',
            'B': 'Profesör unvanı YMM sınavından muafiyet sağlar; vergi müfettişi ise sınava girmek zorundadır',
            'C': 'İkisi de YMM sınavını genel hükümlere göre vermek zorundadır; bugün için genel bir sınav muafiyeti yoktur',
            'D': "İkisi de hem YMM sınavından hem de on yıllık SMMM'lik süresinden muaf tutulur",
            'E': 'Vergi müfettişi YMM sınavını kazanınca on yıllık süreyi beklemeden ruhsat alabilir',
        },
        'C',
        "3568 md. 9 uyarınca YMM olmak için en az on yıl SMMM'lik, YMM sınavı ve YMM ruhsatı gerekir. Vergi inceleme yetkisini almış ve mesleki yeterlilik sınavını vermiş olanlar YMM sınavına GENEL HÜKÜMLERE göre katılır ve ruhsat için on yıllık süreyi tamamlamak zorundadır (md. 9 son fıkra); yetkiyi aldıkları tarihten sonra kamuda geçen süreleri SMMM'likte geçmiş sayılır. Profesörler ve vergi inceleme yetkilileri için sınav şartı aranmaması, Geçici Madde 9 ile yalnızca 2008'de o tarihte koşulları taşıyanlara tanınmış bir GEÇİŞ hükmüdür; bugün başvuranlar için genel bir muafiyet yoktur.",
    ),
    # düzey 3
    '0018': patch(
        '26 Temmuz 2008’den önce serbest muhasebeci unvanını almış bir kişi, serbest muhasebeci mali müşavir unvanını kazanamamıştır. 3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, bu kişi aşağıdaki işlerden hangisini yapabilir?',
        {
            'A': 'İşletmelerin muhasebe sistemlerini kurmak ve bu sistemleri geliştirmek',
            'B': 'Belgelere dayanarak inceleme ve denetim yapmak, bunlarla ilgili rapor düzenlemek',
            'C': 'Finans ve mali mevzuat uygulamalarıyla ilgili konularda müşavirlik yapmak',
            'D': 'Mali tablo ve beyannamelerle ilgili konularda yazılı görüş vermek',
            'E': 'İşletmelerin defterlerini tutmak, bilanço ve beyannamelerini düzenlemek',
        },
        'E',
        '3568 geçici md. 11: Özel sınavda başarılı olamayan veya sınava katılmayan serbest muhasebeciler yalnız bu unvanla çalışabilir ve md. 2/A’nın (b) ve (c) bentlerindeki işleri YAPAMAZ. Sistem kurma ve müşavirlik (b); inceleme, denetim, yazılı görüş ve rapor (c) bendindedir. DEFTER TUTMA ve BEYANNAME DÜZENLEME (a) bendinde olduğundan yapılabilir.',
        ref='3568 sayılı Kanun md. 2, geçici 11',
    ),
    # düzey 2
    '0019': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, yabancı bir serbest muhasebeci mali müşavirin Türkiye’de bu unvanla çalışmasına izin verilebilmesi için aşağıdakilerden hangisi aranmaz?',
        {
            'A': 'Kendi ülkesiyle Türkiye arasında karşılıklılık şartının gerçekleşmesi',
            'B': 'Yapacağı hizmetlerin Kanun’da belirtilen meslek konusuna girmesi',
            'C': 'Vatandaşı olduğu devletin bu mesleği resmen düzenlemiş bulunması',
            'D': 'Türk vatandaşı meslek mensuplarında aranan nitelikleri taşıması',
            'E': 'İzin verilmeden önce Türkiye Cumhuriyeti vatandaşlığına geçmiş olması',
        },
        'E',
        '3568 md. 8: Mesleği RESMEN DÜZENLEMİŞ bir devletin tabiiyetinde olma, T.C. vatandaşı serbest muhasebeci mali müşavirlerde aranan NİTELİKLERİ taşıma, KARŞILIKLILIK ve hizmetin md. 2 kapsamına girmesi aranır; izin Cumhurbaşkanının onayıyla verilir. Vatandaşlığa geçme aranmaz; md. 4/a da yabancılar hakkındaki hükmü saklı tutar.',
        ref='3568 sayılı Kanun md. 4, 8',
    ),
    # düzey 2
    '0020': patch(
        'Serbest muhasebeci mali müşavirlik mesleğini resmen düzenlemiş yabancı bir devletin vatandaşı, Türkiye’de serbest muhasebeci mali müşavir unvanıyla çalışmak istemektedir. 3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, öteki şartların varlığı hâlinde bu izin aşağıdakilerden hangisinin onayıyla verilebilir?',
        {
            'A': 'Dışişleri Bakanı',
            'B': 'Birlik Genel Kurulu',
            'C': 'Cumhurbaşkanı',
            'D': 'Hazine ve Maliye Bakanı',
            'E': 'Birlik Yönetim Kurulu',
        },
        'C',
        '3568 md. 8: Mesleği resmen düzenlemiş yabancı devletin vatandaşlarının, aranan nitelikleri taşımaları ve KARŞILIKLILIK şartıyla serbest muhasebeci mali müşavir unvanı altında çalışmalarına CUMHURBAŞKANININ onayı ile izin verilebilir.',
        ref='3568 sayılı Kanun md. 8',
    ),
    # düzey 2
    '0021': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, geçici maddelerdeki hükümler dışında aşağıdakilerden hangisi için serbest muhasebeci mali müşavirlik sınavını kazanmış olma şartı aranmaz?',
        {
            'A': 'Stajını bir yeminli mali müşavirin yanında tamamlayan kişi',
            'B': 'Vergi inceleme yetkisi alıp yeterlilik ve yeminli mali müşavirlik sınavlarını veren kişi',
            'C': 'Hukuk fakültesinden mezun olup avukatlık ruhsatı alan kişi',
            'D': 'Bir özel kuruluşun muhasebe biriminde on yıl birinci derece imza yetkisiyle çalışan kişi',
            'E': 'Muhasebe dalında doktora yapıp üniversitede öğretim üyesi olarak çalışan kişi',
        },
        'B',
        '3568 md. 5/A-c: Kanunları uyarınca VERGİ İNCELEME YETKİSİNİ almış ve mesleki yeterlilik sınavında başarılı olduktan sonra YEMİNLİ MALİ MÜŞAVİRLİK SINAVINI vermiş olanlarda, serbest muhasebeci mali müşavirlik sınavını kazanmış olma şartı aranmaz. Öteki durumlar için maddede böyle bir istisna yoktur.',
        ref='3568 sayılı Kanun md. 5',
    ),
    # düzey 3
    '0022': patch(
        'Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği’ne göre, serbest muhasebeci mali müşavirlik sınavında başarılı sayılmak için aşağıdakilerden hangisi gerekir?',
        {
            'A': 'Her konudan en az 50 alınması ve bütün konuların ortalamasının en az 65 olması',
            'B': 'Her konudan en az 45 alınması ve bütün konuların ortalamasının en az 60 olması',
            'C': 'Her konudan en az 60 alınması ve bütün konuların ortalamasının en az 65 olması',
            'D': 'Her konudan en az 50 alınması ve bütün konuların ortalamasının en az 70 olması',
            'E': 'Her konudan en az 50 alınması ve bütün konuların ortalamasının en az 60 olması',
        },
        'E',
        'Sınav Yönetmeliği md. 16/b: Serbest muhasebeci mali müşavirlik sınavında her konudan en az 50 almak ve tüm konuların ORTALAMASININ en az 60 olması gerekir; yanında staj yapılan meslek mensubunun verdiği tezkiye not ortalaması da AYRI BİR DERS GİBİ bu ortalamaya katılır. 50 – 65 ölçütü yeminli mali müşavirlik sınavına aittir (md. 16/a).',
        ref='Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği md. 16',
    ),
    # düzey 2
    '0023': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, aşağıdaki taahhütlerden hangisi yeminli mali müşavirlerin yemin metninde yer almaz?',
        {
            'A': 'Görevini, mesleğin bir kamu hizmeti olduğu bilinciyle yerine getireceği',
            'B': 'Türkiye Cumhuriyeti kanunlarına, mesleki kurallara ve meslek ahlakına uyacağı',
            'C': 'Üzerine aldığı işleri gereken dikkat ve özeni göstererek yapacağı',
            'D': 'İşi dolayısıyla öğrendiği bilgi ve sırları hiç kimseye açıklamayacağı',
            'E': 'Mesleğini tam bir bağımsızlık, tarafsızlık ve dürüstlükle yerine getireceği',
        },
        'D',
        '3568 md. 11: Yemin metninde mesleğin KAMU HİZMETİ olduğunun bilindiği; kanunlara, mesleki kurallara ve MESLEK AHLAKINA uyulacağı; mesleğin tam bir BAĞIMSIZLIK, TARAFSIZLIK ve DÜRÜSTLÜKLE yerine getirileceği; işlerin DİKKAT ve ÖZENLE yapılacağı yer alır. Sır saklama yemin metninde değil, md. 43’te düzenlenmiştir.',
        ref='3568 sayılı Kanun md. 11, 43',
    ),
    # düzey 2
    '0024': patch(
        'Yeminli mali müşavirlik sınavına giren adayların aldıkları en düşük konu notu ve not ortalamaları aşağıda verilmiştir. Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği’ne göre, bu adaylardan hangisi başarılı sayılır?',
        {
            'A': 'Aldığı en düşük konu notu 50, bütün konuların ortalaması 64 olan aday',
            'B': 'Aldığı en düşük konu notu 45, bütün konuların ortalaması 68 olan aday',
            'C': 'Aldığı en düşük konu notu 48, bütün konuların ortalaması 75 olan aday',
            'D': 'Aldığı en düşük konu notu 60, bütün konuların ortalaması 63 olan aday',
            'E': 'Aldığı en düşük konu notu 52, bütün konuların ortalaması 66 olan aday',
        },
        'E',
        'Sınav Yönetmeliği md. 16/a: Yeminli mali müşavirlik sınavında her konudan en az 50 alınması ve ortalamanın en az 65 olması gerekir. Yalnız 52 – 66 iki koşulu birlikte sağlar. 48 ve 45 konu barajının, 64 ve 63 ortalama barajının altındadır.',
        ref='Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği md. 16',
    ),
    # düzey 2
    '0025': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, aşağıdakilerden hangisi serbest muhasebeci mali müşavir olabilmek için aranan özel şartlardan biri değildir?',
        {
            'A': 'Serbest muhasebeci mali müşavirlik sınavını kazanmış olmak',
            'B': 'En az üç yıl staj yapmış olmak',
            'C': 'Meslekle ilgili bir işte en az on yıl çalışmış olmak',
            'D': 'Serbest muhasebeci mali müşavirlik ruhsatını almış olmak',
            'E': 'Kanun’da belirtilen öğrenim şartını taşımak',
        },
        'C',
        '3568 md. 5: Özel şartlar öğrenim, en az üç yıl staj, serbest muhasebeci mali müşavirlik sınavını kazanmak ve ruhsat almaktır. ON YILLIK süre, yeminli mali müşavir olabilmek için aranan serbest muhasebeci mali müşavirlik süresidir (md. 9).',
        ref='3568 sayılı Kanun md. 5, 9',
    ),
    # düzey 2
    '0026': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, serbest muhasebeci mali müşavirlik sınavıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Hazine ve Maliye Bakanlığı tarafından yazılı olarak yapılır',
            'B': 'Birlik tarafından yazılı olarak yapılır',
            'C': 'Odalar tarafından yazılı ve sözlü olarak yapılır',
            'D': 'Yükseköğretim Kurulu tarafından yazılı olarak yapılır',
            'E': 'Birlik tarafından sözlü olarak yapılır',
        },
        'B',
        '3568 md. 7: Serbest muhasebeci mali müşavirlik sınavı BİRLİK tarafından YAZILI olarak yapılır. Bakanlık ve Yükseköğretim Kurulu, sınavı yapmaz; sınav komisyonunun oluşumunda yer alır.',
        ref='3568 sayılı Kanun md. 7',
    ),
    # düzey 2
    '0027': patch(
        'Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği’ne göre, sınav sonuçlarına itirazla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'İtirazlar, sonuçların açıklandığı tarihten itibaren 15 gün içinde Birliğe yapılır',
            'B': 'İtirazlar, Birlik tarafından incelenerek en geç 60 gün içinde karara bağlanır',
            'C': 'İtirazlar, sonuçların açıklandığı tarihten itibaren 7 gün içinde ilgili odaya yapılır',
            'D': 'İtirazlar, sonuçların açıklandığı tarihten itibaren 7 gün içinde Birliğe yapılır',
            'E': 'İtirazların sonucu, adaylara ilgili oda aracılığıyla yazılı olarak bildirilir',
        },
        'D',
        'Sınav Yönetmeliği md. 20: İtirazlar, sonuçların açıklandığı tarihten itibaren 7 GÜN içinde elektronik sistemler üzerinden BİRLİĞE yapılır; en geç 30 GÜN içinde karara bağlanır ve sonuç itiraz edene ELEKTRONİK ortamda bildirilir.',
        ref='Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği md. 20',
    ),
    # düzey 2
    '0028': patch(
        'Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği’ne göre, sınavların zamanı ve ilanıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Sınav günleri, sınavdan en az on beş gün önce Resmî Gazete’de yayımlanır',
            'B': 'Yeminli mali müşavirlik sınavları yılda üç kez yapılır',
            'C': 'Serbest muhasebeci mali müşavirlik sınavları yılda üç kez yapılır',
            'D': 'Sınav günleri ve yerleri, Birlik ve odaların internet sitelerinde de yayımlanır',
            'E': 'Serbest muhasebeci mali müşavirlik sınavlarında staj dönemleri gözetilir',
        },
        'A',
        'Sınav Yönetmeliği md. 8: Yeminli mali müşavirlik ve serbest muhasebeci mali müşavirlik sınavları yılda ÜÇ kez yapılır; ikincisinde staj dönemleri gözetilir. Sınav günleri ve yerleri, sınav gününden en az BİR AY önce Resmî Gazete’de ve Birlik ile odaların internet sitelerinde yayımlanır.',
        ref='Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği md. 8',
    ),
    # düzey 2
    '0029': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, yeminli mali müşavir olabilmek için aranan şartlarla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Yeminli mali müşavirlik sınavını vermiş olmak gerekir',
            'B': 'Yeminli mali müşavirlik stajının tamamlanması gerekir',
            'C': 'İktisat dalında öğretim üyeliğinde geçen süre, on yıllık süreden sayılır',
            'D': 'Yeminli mali müşavir ruhsatını almış olmak gerekir',
            'E': 'En az on yıl serbest muhasebeci mali müşavirlik yapmış olmak gerekir',
        },
        'B',
        '3568 md. 9: Yeminli mali müşavir olabilmek için en az on yıl serbest muhasebeci mali müşavirlik yapmış, yeminli mali müşavirlik sınavını vermiş ve ruhsat almış olmak gerekir. Kanun bu unvan için ayrı bir STAJ ÖNGÖRMEZ. Sayılan dallarda öğretim üyeliğinde geçen süre on yıllık süreden sayılır.',
        ref='3568 sayılı Kanun md. 9',
    ),
    # düzey 2
    '0030': patch(
        'Ruhsat sahibi bir meslek mensubunun soyadı değişmiştir. Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, ruhsatını değişiklikten sonra kaç gün içinde değiştirmekle yükümlüdür?',
        {
            'A': '10',
            'B': '15',
            'C': '30',
            'D': '60',
            'E': '90',
        },
        'C',
        'Çalışma Usul Yönetmeliği md. 62 (24.02.2025 değişikliği): Başka bir oda bölgesine naklolan veya isim ya da soyadı değişen meslek mensupları, 30 GÜN içinde ruhsatlarını değiştirmekle yükümlüdür.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 62',
    ),
    # düzey 2
    '0031': patch(
        'Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği’ne göre, aşağıdakilerin hangisinde verilen iki konu da serbest muhasebeci mali müşavirlik sınavının konularındandır?',
        {
            'A': 'Muhasebe Denetimi ile İleri Düzeyde Finansal Muhasebe',
            'B': 'Finansal Muhasebe ile Yönetim Muhasebesi',
            'C': 'Maliyet Muhasebesi ile Dış Ticaret ve Kambiyo Mevzuatı',
            'D': 'Vergi Mevzuatı ve Uygulaması ile Finansal Yönetim',
            'E': 'Finansal Tablolar ve Analizi ile Sermaye Piyasası Mevzuatı',
        },
        'E',
        'Sınav Yönetmeliği md. 14: FİNANSAL TABLOLAR VE ANALİZİ ile SERMAYE PİYASASI MEVZUATI serbest muhasebeci mali müşavirlik sınav konularındandır (b). Dış Ticaret ve Kambiyo Mevzuatı, İleri Düzeyde Finansal Muhasebe, Yönetim Muhasebesi ve Finansal Yönetim ise YEMİNLİ MALİ MÜŞAVİRLİK sınavının konularıdır (a).',
        ref='Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği md. 14',
    ),
    # düzey 3
    '0032': patch(
        'Genel ve özel şartlar ile ilgili aşağıdaki ifadelerden hangileri yanlıştır? I. Kamu haklarından mahrum bulunmamak genel şartlardandır. II. Affa uğramış mahkûmiyet, mesleğe girişe engel oluşturmaz. III. SMMM olabilmek için üç yıl staj gerekir. IV. Genel şartlar arasında belirli bir sermaye tutarı gösterme yer alır.',
        {
            'A': 'II ve III',
            'B': 'I, II ve IV',
            'C': 'I ve III',
            'D': 'II ve IV',
            'E': 'Yalnız II',
        },
        'D',
        "II YANLIŞ: 3568 md. 4 sayılan suçlardan mahkûmiyeti 'affa uğramış olsa bile' engel sayar. IV YANLIŞ: genel şartlar arasında sermaye ya da teminat gösterme yoktur. I ve III doğrudur.",
    ),
    # düzey 0
    '0033': patch(
        'Stajının tamamını bir meslek mensubunun yanında yapan aday, serbest muhasebeci mali müşavirlik sınavına başvuracaktır. Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği’ne göre, adayın sınava girebilmesiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Stajını tamamlamış ve staj değerlendirme notu olarak en az 80 almış olmalıdır',
            'B': 'Stajını tamamlamış ve staj değerlendirme notu olarak en az 70 almış olmalıdır',
            'C': 'Stajını tamamlamış olması yeterlidir, staj değerlendirme notu aranmaz',
            'D': 'Stajının iki yılını tamamlamış ve değerlendirme notu en az 80 olmalıdır',
            'E': 'Stajını tamamlamış ve staj değerlendirme notu olarak en az 60 almış olmalıdır',
        },
        'A',
        'Sınav Yönetmeliği md. 9: Serbest muhasebeci mali müşavirlik sınavına girebilmek için stajı tamamlamış ve yanında staj yapılan meslek mensubundan staj değerlendirme notu olarak 100 üzerinden en az 80 almış olmak gerekir. Bu sınır 24 Şubat 2025 değişikliğiyle getirilmiştir.',
        ref='Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği md. 9',
    ),
    # düzey 0
    '0034': patch(
        'Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği’ne göre, yanında staj yapılan meslek mensubunun verdiği tezkiye notlarının ortalaması, serbest muhasebeci mali müşavirlik sınavının sonucuna nasıl yansır?',
        {
            'A': 'Sınava giriş koşulu olduğundan, sınav ortalamasına ayrıca katılmaz',
            'B': 'Adayın en düşük notu aldığı konunun notu yerine ortalamaya katılır',
            'C': 'Muhasebecilik ve Mali Müşavirlik Meslek Hukuku konusunun notuna eklenir',
            'D': 'Ayrı bir dersin notu gibi, sınav konularının not ortalamasına katılır',
            'E': 'Yalnız ortalaması 60’ın altında kalan adayların notuna eklenir',
        },
        'D',
        'Sınav Yönetmeliği md. 16/b ve 17: Yanında staj yapılan meslek mensubunun verdiği tezkiye not ortalaması AYRI BİR DERS GİBİ sınav ortalamasına dâhil edilir ve sınav tutanağında da böyle gösterilir.',
        ref='Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği md. 16, 17',
    ),
    # düzey 0
    '0035': patch(
        'Sınavı kazanan bir adayın mesleğe giriş için aranan genel şartlardan birini taşımadığı sonradan anlaşılmıştır. Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği’ne göre, bu adayla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Eksik şartı bir yıl içinde tamamlarsa sınavı geçerli sayılır',
            'B': 'Sınavı geçerli kalır, ancak eksik şart tamamlanana kadar ruhsatı askıya alınır',
            'C': 'Sınavı geçerli kalır, hakkında yalnız disiplin soruşturması açılır',
            'D': 'Sınavı geçersiz sayılır ve sınava dayanılarak yapılan işlemler iptal edilir',
            'E': 'Sınavı geçersiz sayılır, ancak sınava dayanarak kazandığı haklar korunur',
        },
        'D',
        'Sınav Yönetmeliği md. 19: Genel ve özel şartları taşımadıkları SONRADAN anlaşılanların sınavları GEÇERSİZ sayılır, sınava dayalı olarak yapılmış işlemler İPTAL edilir ve bu kişiler hiçbir hak talebinde bulunamaz.',
        ref='Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği md. 19',
    ),
    # düzey 0
    '0036': patch(
        'Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği’ne göre, sınav komisyonu ve sınavların hazırlanmasıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Komisyon, uzmanlıklarına göre üyeleri arasında görev dağılımı yapabilir',
            'B': 'Sınavların hangi illerde yapılacağı Birlikçe belirlenir',
            'C': 'Komisyon üyeleri sınav sorularını hazırlar ve soru kâğıtlarını imzalar',
            'D': 'Çoğaltılan sorular, her konu için mühürlü zarflarda saklanır',
            'E': 'Komisyon üyelerinin ücretlerini Birlik Genel Kurulu belirler',
        },
        'E',
        'Sınav Yönetmeliği md. 13: Sınav komisyonu üyelerinin ücretleri her yıl ocak ayında BİRLİK YÖNETİM KURULU tarafından belirlenir. Sınav illerini Birlik belirler; soruları komisyon üyeleri hazırlayıp imzalar, gerektiğinde uzmanlıklarına göre görev dağılımı yapar; sorular mühürlü zarflarda saklanır.',
        ref='Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği md. 13',
    ),
    # düzey 0
    '0037': patch(
        'I. Sınavların yapılması için ÖSYM’den veya sınav merkezi oluşturmuş üniversitelerden hizmet alınabilir.\nII. Sınav gider karşılığının miktarını her yıl odalar belirler.\nIII. Sınava katılanların belgeleri Birlikçe beş yıl saklanır.\n\nYeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği’ne göre, sınavların yapılmasıyla ilgili yukarıdaki ifadelerden hangileri doğrudur?',
        {
            'A': 'Yalnız I',
            'B': 'Yalnız II',
            'C': 'I ve III',
            'D': 'II ve III',
            'E': 'I, II ve III',
        },
        'C',
        'Sınav Yönetmeliği md. 15: Sınavların bir bölümü ya da tamamı için ÖSYM’den veya sınav merkezi oluşturmuş üniversitelerden HİZMET ALINABİLİR (I). Sınav gider karşılığı her yıl odalarca değil, BİRLİKÇE belirlenir (md. 23; II yanlış). Sınava katılanların belgeleri Birlik tarafından BEŞ YIL saklanır (md. 22; III).',
        ref='Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği md. 15, 22, 23',
    ),
    # düzey 3
    '0038': patch(
        'Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği’ne göre, sınavda kopya çeken adayla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Sınava devam eder, hakkında yalnız odasınca disiplin soruşturması açılır',
            'B': 'Sınavı geçersiz sayılır ve aday bir yıl süreyle sınavlara alınmaz',
            'C': 'Sınavı geçersiz sayılır, ancak aday izleyen ilk sınava katılabilir',
            'D': 'Sınavı geçersiz sayılır ve aday iki yıl süreyle sınavlara alınmaz',
            'E': 'Yalnız kopya çektiği konunun notu sıfır sayılır, öteki notları korunur',
        },
        'B',
        'Sınav Yönetmeliği md. 15: Kopya çekenler ve verenler hakkında tutanak düzenlenir, sınavları GEÇERSİZ sayılır ve bu kişiler sınav yerinden ÇIKARILIR. Bunlar sınavlara BİR YIL süreyle alınmaz.',
        ref='Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği md. 15',
    ),
    # düzey 1
    '0039': patch(
        'Yeminli mali müşavirlik sınavında başarılı olamayan bir adayın, ilk sınav tarihinden itibaren tanınan iki yıllık sınav süresi dolmuştur. Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği’ne göre, bu adayla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Bir yıl geçtikten sonra, tüm konuları kapsamak üzere yeniden sınavlara katılabilir',
            'B': 'Sınav hakkı sona erdiğinden, yeminli mali müşavirlik sınavına bir daha katılamaz',
            'C': 'Haklı bir mazereti varsa, iki yıllık sınav süresi altı ay daha uzatılır',
            'D': 'Altı ay geçtikten sonra, yalnız başarısız olduğu konulardan sınavlara katılabilir',
            'E': 'Altı ay geçtikten sonra, tüm konuları kapsamak üzere yeniden sınavlara katılabilir',
        },
        'E',
        'Sınav Yönetmeliği md. 21: İki yıllık sınav süresi HİÇBİR NEDENLE uzatılamaz. Süresi içinde başarılı olamayanlar ALTI AY sınavlara alınmaz; bu süreyi dolduranlar dilerlerse TÜM KONULARI kapsamak üzere yeniden sınavlara katılabilir.',
        ref='Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği md. 21',
    ),
    # düzey 1
    '0040': patch(
        'I. İlk sınava konuların tümünden başvurulması zorunludur.\nII. Sonraki sınavlara istenilen konulardan başvurulabilir.\nIII. Başvurular, bağlı olunan odaya dilekçe verilerek yapılır.\n\nYeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği’ne göre, sınav başvurusuyla ilgili yukarıdaki ifadelerden hangileri doğrudur?',
        {
            'A': 'Yalnız I',
            'B': 'I ve II',
            'C': 'I ve III',
            'D': 'II ve III',
            'E': 'I, II ve III',
        },
        'B',
        'Sınav Yönetmeliği md. 11: Adaylar İLK sınava konuların TÜMÜNDEN başvurmak zorundadır (I); sonraki sınavlara İSTEDİKLERİ konulardan başvurabilir (II). Başvurular odaya dilekçeyle değil, Birliğin oluşturduğu ELEKTRONİK SİSTEMLER üzerinden yapılır (III yanlış).',
        ref='Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği md. 11',
    ),
    # düzey 1
    '0041': patch(
        'Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği’ne göre, serbest muhasebeci mali müşavirlik sınavlarının yöntemiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Klasik yazılı, test veya ikisinin birlikte kullanımına Birlik Genel Kurulu karar verir',
            'B': 'Klasik yazılı, test veya ikisinin birlikte kullanımına Sınav Komisyonu karar verir',
            'C': 'Bütün konulardaki sınavların klasik yazılı yöntemle yapılması zorunludur',
            'D': 'Kullanılacak yöntemi, sınav için hizmet alınan üniversite veya ÖSYM belirler',
            'E': 'Klasik yazılı, test veya ikisinin birlikte kullanımına Birlik Yönetim Kurulu karar verir',
        },
        'E',
        'Sınav Yönetmeliği md. 5/c: Serbest muhasebeci mali müşavirlik sınavlarında, sınav konularına göre klasik yazılı, test veya her ikisinin birlikte kullanımına BİRLİK YÖNETİM KURULU karar verir. Sınav Komisyonu soruları hazırlar ve kâğıtları değerlendirir (md. 13, 17).',
        ref='Yeminli Mali Müşavirlik ve Serbest Muhasebeci Mali Müşavirlik Sınav Yönetmeliği md. 5, 13, 17',
    ),
    # düzey 2
    '0042': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, çalışanlar listesine kaydolmak için yapılan başvuruyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Başvuruya eklenen adli sicil belgesi, son altı ay içinde alınmış olabilir',
            'B': 'Başvuru, işyerinin bağlı olduğu odaya değil doğrudan Birliğe yapılır',
            'C': 'Başvuruya eklenen adli sicil belgesinin arşiv bilgisini içermesi aranmaz',
            'D': 'Yeminli mali müşavirler, yemin ettiklerini gösteren belgeyi de ekler',
            'E': 'Başvuru dilekçesi elektronik sistemler üzerinden alınamaz, elden verilir',
        },
        'D',
        'Çalışma Usul ve Esasları Hakkında Yönetmelik md. 11: Başvuru, işyerinin bağlı olduğu ODAYA dilekçeyle yapılır; dilekçe elektronik sistemlerden ALINABİLİR. Dilekçeye bildirim formu ile ARŞİV BİLGİSİNİ içeren ve alınmasının üzerinden 30 GÜN geçmemiş adli sicil belgesi eklenir. Yeminli mali müşavirler ayrıca YEMİN BELGESİNİ ekler.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 11',
    ),
    # düzey 1
    '0043': patch(
        'Yanında staj yapılan meslek mensubu, bir döneme ilişkin tezkiyede adaya 100 üzerinden 70 puan vermiştir. Oda incelemesinden sonra dosyayı karara bağlayan Temel Eğitim ve Staj Merkezi de notu yerinde bulmuştur. Serbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği’ne göre, bu not adayın stajını nasıl etkiler?',
        {
            'A': 'Stajın o güne kadarki bölümü geçersiz sayılır ve aday staja yeniden başlar',
            'B': 'Yalnız o döneme ait staj geçersiz sayılır ve eksik kalan süre tamamlatılır',
            'C': 'O döneme ait staj geçerli kalır, ancak aday güncelleme eğitimine alınır',
            'D': 'Aday stajına bir yıl ara verir ve başka bir meslek mensubunun yanında sürdürür',
            'E': '60 ve üzeri notlar olumlu sayıldığından o döneme ait staj geçerli kalır',
        },
        'B',
        'Staj Yönetmeliği md. 5/d: Olumlu değerlendirme için tezkiye notunun 80 VE ÜZERİ olması gerekir. Not 80’in altındaysa yalnız o DÖNEMİ kapsayan staj geçersiz sayılır ve EKSİK SÜRE tamamlatılır. Olumsuz tezkiyede oda inceleme yapar, dosyayı Temel Eğitim ve Staj Merkezi KARARA bağlar (md. 27). 60 puan, staja giriş sınavının barajıdır (md. 7).',
        ref='Serbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği md. 5, 7, 27',
    ),
    # düzey 2
    '0044': patch(
        'Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, aşağıdakilerden hangisi Birlik Yönetim Kurulunun meslek ruhsatını iptal edeceği hâllerden biri değildir?',
        {
            'A': 'Meslek mensubu olmak için aranan şartları sonradan kaybetmiş olması',
            'B': 'Meslekten ayrılma talebini içeren bir dilekçeyle başvurmuş olması',
            'C': 'Ruhsatın verilmesine engel bir sebebin varlığının sonradan belirlenmesi',
            'D': 'Hakkında geçici olarak mesleki faaliyetten alıkoyma cezası verilmiş olması',
            'E': 'Meslek mensubunun vefat etmiş olduğunun belirlenmesi',
        },
        'D',
        'Çalışma Usul ve Esasları Hakkında Yönetmelik md. 63/A: AYRILMA dilekçesi veya ÖLÜM, ruhsatın verilmesine engel sebebin sonradan TESPİTİ ve aranan şartların sonradan KAYBEDİLMESİ ruhsatın iptalini gerektirir. Geçici alıkoymada mesleki sıfat saklı kalır (3568 md. 48/c); bu ceza iptal hâlleri arasında sayılmamıştır.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 63/A; 3568 sayılı Kanun md. 48',
    ),
    # düzey 2
    '0045': patch(
        'Serbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği’ne göre, aday meslek mensubunun özlük haklarıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Adayın sigorta primini ödemeyen meslek mensubuna disiplin hükümleri uygulanır',
            'B': 'Eğitim programlarına katılma giderlerini, yanında staj yaptığı kişi karşılar',
            'C': 'Sigorta primi bildirgeleri, staj süresince Temel Eğitim ve Staj Merkezince izlenir',
            'D': 'Yanında staj yaptığı meslek mensubu, staj süresince kendisine ücret öder',
            'E': 'Sigorta primi ödenmeyen adayın staj yeri değiştirilir',
        },
        'B',
        'Staj Yönetmeliği md. 22: Temel Eğitim ve Staj Merkezinin eğitim programlarına katılma giderlerini ADAYIN KENDİSİ karşılar. Staj süresince ücret ödenir; prim bildirgelerini Merkez izler; primi ödenmeyen adayın staj yeri değiştirilir ve primi ödemeyen meslek mensubuna disiplin hükümleri uygulanır.',
        ref='Serbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği md. 22',
    ),
    # düzey 2
    '0046': patch(
        'Kanunları uyarınca vergi inceleme yetkisini almış ve mesleki yeterlilik sınavını vermiş bir vergi müfettişi, yeminli mali müşavir olmak istemektedir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'YMM sınavına genel hükümlere göre katılabilir',
            'B': 'YMM sınavını kazandığında on yıllık süreyi tamamlamadan ruhsat alabilir',
            'C': "Vergi inceleme yetkisini aldıktan sonra kamuda geçen süreleri SMMM'likte geçmiş sayılır",
            'D': 'YMM sınavını vermişse ayrıca SMMM sınavını kazanma şartı aranmaz',
            'E': 'Ruhsat alabilmesi için en az on yıllık süreyi tamamlaması gerekir',
        },
        'B',
        "3568 md. 9 son fıkrası: vergi inceleme yetkisini almış ve mesleki yeterlilik sınavını vermiş olanlar YMM sınavına genel hükümlere göre katılabilir; ancak YMM RUHSATINI alabilmeleri için on yıllık süreyi (md. 9/1-a) TAMAMLAMALARI ŞARTTIR. Yetkiyi aldıkları tarihten itibaren kamuda geçen süreleri SMMM'likte geçmiş sayılır (md. 9). md. 5/A'ya göre YMM sınavını vermiş bu kişilerde ayrıca SMMM sınavını kazanma şartı aranmaz.",
    ),
    # düzey 1
    '0047': patch(
        'Ruhsat almış bir serbest muhasebeci mali müşavir, mesleki faaliyette bulunmamakta ve mesleğin konusuna girmeyen bir işte çalışmaktadır. Serbest Muhasebeci Mali Müşavir ve Yeminli Mali Müşavirlerin Çalışma Usul ve Esasları Hakkında Yönetmelik’e göre, bu kişiyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Meslek kütüğüne kayıtlıysa oda ve Birlik faaliyetlerine katılabilir',
            'B': 'Mesleğin konusuna girmeyen bu işte mesleki unvanını kullanamaz',
            'C': 'Meslek kütüğündeki kaydını kendi isteğiyle sildirebilir',
            'D': 'Faaliyette bulunmadığı gerekçesiyle meslek kütüğündeki kaydı silinir',
            'E': 'Meslek kütüğüne kayıtlıysa üyelikten doğan haklarını kullanabilir',
        },
        'D',
        'Çalışma Usul ve Esasları Hakkında Yönetmelik md. 61: Mesleki faaliyette bulunmayan ruhsat sahibinin meslek kütüğündeki kaydı, kanunda engel bir durum yoksa kendi isteği DIŞINDA SİLİNEMEZ; kütüğe kayıtlıysa oda faaliyetlerine katılır ve üyelik haklarını kullanır. Mesleğin konusuna girmeyen alanda çalışanlar mesleki unvan kullanamaz. Kendi isteğiyle kayıt sildirme md. 63/c’dedir.',
        ref='Çalışma Usul ve Esasları Hakkında Yönetmelik md. 61, 63',
    ),
    # düzey 1
    '0048': patch(
        'I. Kendi nam ve hesabına, meslek mensuplarının yapabileceği işleri yapamaz.\nII. Yanında staj yaptığı kişi dışındaki meslek mensupları nam ve hesabına çalışamaz.\nIII. Meslek mensupları hakkındaki disiplin esasları kendisine uygulanmaz.\n\nSerbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği’ne göre, aday meslek mensubuyla ilgili yukarıdaki ifadelerden hangileri doğrudur?',
        {
            'A': 'Yalnız I',
            'B': 'Yalnız III',
            'C': 'I ve II',
            'D': 'II ve III',
            'E': 'I, II ve III',
        },
        'C',
        'Staj Yönetmeliği md. 23: Aday, KENDİ nam ve hesabına meslek mensuplarının işlerini yapamaz (I) ve yanında staj yaptığı kişi dışındaki meslek mensupları adına çalışamaz (II). Meslek mensupları hakkındaki DİSİPLİN ESASLARI adaylara DA uygulanır (md. 21); III yanlıştır.',
        ref='Serbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği md. 21, 23',
    ),
    # düzey 1
    '0049': patch(
        'Serbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği’ne göre, serbest muhasebeci mali müşavirlik stajına başlama şartlarıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Staja giriş sınavından en az 50 puan alınmış olması yeterlidir',
            'B': 'Kanun’un meslek mensupları için aradığı genel şartların taşınması gerekir',
            'C': 'Kanun’un aradığı öğrenim şartının staja başlarken taşınması gerekir',
            'D': 'Sınavı kazananlar, sonraki staj döneminden itibaren üç yıl içinde staja başlayabilir',
            'E': 'Birlik tarafından belirlenen staj giderlerinin yatırılmış olması gerekir',
        },
        'A',
        'Staj Yönetmeliği md. 7: Staja başlamak için Kanun’daki genel şartlar ile öğrenim şartını taşımak, staja giriş sınavından en az 60 PUAN almak ve staj giderlerini yatırmak gerekir. Sınavda başarılı olanlar, sonucun açıklanmasından sonraki staja başlama döneminden itibaren ÜÇ YIL içinde staja başlayabilir.',
        ref='Serbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği md. 7',
    ),
    # düzey 1
    '0050': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, serbest muhasebeci mali müşavir olmak isteyen bir kişinin meslek mensubu olarak odaya üye olması aşağıdaki aşamalardan hangisinde gerekir?',
        {
            'A': 'Staja giriş sınavını kazandıktan sonra, staja başlamadan önce',
            'B': 'Stajını tamamladıktan sonra, meslek sınavına girmeden önce',
            'C': 'Ruhsatını aldıktan sonra, mesleki faaliyete başlamadan önce',
            'D': 'Mesleki faaliyete başladıktan sonra, ilk beyanname döneminden önce',
            'E': 'Meslek sınavını kazandıktan sonra, ruhsat başvurusundan önce',
        },
        'C',
        '3568 md. 15: Odalara üye olmayan MESLEK MENSUPLARI mesleki faaliyette bulunamaz. Meslek mensubu sıfatı ruhsatın alınmasıyla kazanılır (md. 5); bu nedenle odaya üyelik RUHSATTAN SONRA ve mesleki FAALİYETE BAŞLAMADAN ÖNCE gerçekleşir.',
        ref='3568 sayılı Kanun md. 5, 15',
    ),
    # düzey 1
    '0051': patch(
        '3568 sayılı Kanun’a göre serbest muhasebeci mali müşavirlik stajının yapılacağı yerle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Özel kuruluşun muhasebe biriminde meslek mensubunun gözetiminde geçen sürenin stajdan sayılması için oda nezdinde staj dosyası açtırılması aranmaz',
            'B': 'Staj, bağımsız çalışan bir serbest muhasebeci mali müşavirin yanında yapılabilir',
            'C': 'Staj, bağımsız çalışan bir yeminli mali müşavirin şirketinde yapılabilir',
            'D': 'Kamu kuruluşunun muhasebe biriminde görev yapan meslek mensubunun gözetim ve denetiminde geçen süre, koşulları yerine getirilirse stajdan sayılır',
            'E': 'Muhasebe biriminde gözetim ve denetim altında staj yapan adayların sayısı, orada görev yapan meslek mensuplarının sayısını geçemez',
        },
        'A',
        '3568 md. 6: Staj, bağımsız çalışan SMMM veya YMM yanında ya da şirketlerinde yapılır. Maddenin (ı) bendine göre kamu kuruluşlarının veya bilanço esasında defter tutan özel kuruluşların muhasebe birimlerinde görev yapan SMMM veya YMM’nin gözetim ve denetiminde, bunların sayısını geçmemek üzere geçen süreler de stajdan sayılır. Bunun için adayın staja giriş sınavını kazanmış ve oda nezdinde staj dosyası AÇTIRMIŞ olması gerekir.',
        ref='3568 sayılı Kanun md. 6',
    ),
    # düzey 2
    '0052': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, aşağıdakilerden hangisi serbest muhasebeci mali müşavirlik staj süresinden sayılan hizmetlerden biri değildir?',
        {
            'A': 'Vergi yargısında görev yapan hâkimlerin bu görevlerde geçen süresi',
            'B': 'Sermaye Piyasası Kurulunda denetime yetkili çalışanların bu hizmette geçen süresi',
            'C': 'Vergi incelemesine yetkili olanların, yetkiyi almadan önce kamuda geçen süresi',
            'D': 'Bankacılık Kanunu uyarınca banka denetimine yetkili olanların bu hizmette geçen süresi',
            'E': 'İktisat dalında araştırma görevlisi olarak çalışanların bu görevde geçen süresi',
        },
        'C',
        '3568 md. 6: Vergi incelemesine yetkili olanların yalnız bu yetkiyi ALDIKTAN SONRA kamu hizmetinde geçen süreleri stajdan sayılır (a). Banka denetimine yetkili olanların (b), Sermaye Piyasası Kurulunda denetime yetkili çalışanların (c), vergi yargısı hâkimlerinin (g) ve sayılan dallardaki öğretim elemanlarının (i) süreleri de stajdan sayılır.',
        ref='3568 sayılı Kanun md. 6',
    ),
    # düzey 2
    '0053': patch(
        'Serbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği’ne göre, aşağıdakilerden hangisi staja toplamda en fazla bir yıl ara verilebilecek hâller arasında sayılmıştır?',
        {
            'A': 'Yer sarsıntısı veya su basması nedeniyle staja ara verilmesi',
            'B': 'Adayın tutuklu bulunması nedeniyle staja ara verilmesi',
            'C': 'İzin alınarak yurt dışında görülen eğitim nedeniyle staja ara verilmesi',
            'D': 'Stajın yapıldığı işyerinin kapanması nedeniyle staja ara verilmesi',
            'E': 'Stajı engelleyen ağır hastalık nedeniyle staja ara verilmesi',
        },
        'D',
        'Staj Yönetmeliği md. 8: İşyerinin KAPANMASI, askerlik sonrası staja başlama, nakil, işten çıkma veya çıkarılma gibi durumlarda staja toplamda EN FAZLA BİR YIL ara verilebilir. Ağır hastalık, tutukluluk ve afetler MÜCBİR SEBEPTİR; yurt dışı eğitim ise izne bağlıdır. Bu hâllerde bir yıllık sınır öngörülmemiştir, eksik kalan süre tamamlatılır.',
        ref='Serbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği md. 8',
    ),
    # düzey 2
    '0054': patch(
        '3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, Temel Eğitim ve Staj Merkezinin kurs ve seminerlerinde geçen sürelerin en çok ne kadarı staj süresinden sayılır?',
        {
            'A': 'Altı ay',
            'B': 'Dokuz ay',
            'C': 'Bir yıl',
            'D': 'On sekiz ay',
            'E': 'İki yıl',
        },
        'A',
        '3568 md. 6: Temel Eğitim ve Staj Merkezinin kurs ve seminerlerinde geçen ve ALTI AYI AŞMAYAN süreler staj süresinden sayılır.',
        ref='3568 sayılı Kanun md. 6',
    ),
    # düzey 3
    '0055': patch(
        'Serbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği’ne göre, aşağıdakilerden hangisi aday meslek mensubunun stajının iptal edilmesini gerektiren hâllerden biri değildir?',
        {
            'A': 'Zorunlu eğitim programına katılmaması veya eğitim sonunda başarılı olamaması',
            'B': 'Staja başlamak için aranan şartları taşımadığının sonradan anlaşılması',
            'C': 'Bir yılda üç defa mücbir sebep olmaksızın staj yerinde bulunmaması',
            'D': 'Staj başvurusunda verdiği belgelerde tahrifat yaptığının anlaşılması',
            'E': 'Yanında staj yaptığı meslek mensubunun işi bırakarak meslekten ayrılması',
        },
        'E',
        'Staj Yönetmeliği md. 24: Şartları taşımadığı sonradan anlaşılan, zorunlu eğitime katılmayan, belgelerinde TAHRİFAT yapan ve denetimde bir yılda ÜÇ DEFA mücbir sebepsiz staj yerinde bulunmayan adayın stajı iptal edilir. Yanında staj yapılan meslek mensubu meslekten ayrılır ve yenisi bulunamazsa staj iptal edilmez, DURDURULUR; durdurma, bir yıllık ara verme süresini aşamaz (md. 17).',
        ref='Serbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği md. 17, 24',
    ),
    # düzey 2
    '0056': patch(
        'Serbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği’ne göre, staj başvurusunun yapıldığı ve staja başlanan aylarla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Başvurular nisan, ağustos ve aralıkta yapılır; staja mayıs, eylül ve ocakta başlanır',
            'B': 'Başvurular mart, temmuz ve kasımda yapılır; staja mayıs, eylül ve ocakta başlanır',
            'C': 'Başvurular nisan, ağustos ve aralıkta yapılır; staja haziran, ekim ve şubatta başlanır',
            'D': 'Başvurular yılın her ayında yapılır; staja mayıs, eylül ve ocakta başlanır',
            'E': 'Başvurular mayıs, eylül ve ocakta yapılır; staja nisan, ağustos ve aralıkta başlanır',
        },
        'A',
        'Staj Yönetmeliği md. 11 ve 16: Staj BAŞVURULARI her yılın NİSAN, AĞUSTOS ve ARALIK aylarında yapılır; staja MAYIS, EYLÜL ve OCAK aylarında BAŞLANIR. Her başvuru dönemini, ertesi aydaki staja başlama dönemi izler.',
        ref='Serbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği md. 11, 16',
    ),
    # düzey 3
    '0057': patch(
        'Bir adayın stajı, oda yönetim kurulu kararıyla iptal edilmiştir. Serbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği’ne göre, adayın bu karara karşı izleyeceği yolla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Kararın tebliğinden itibaren 15 gün içinde oda disiplin kuruluna itiraz edebilir',
            'B': 'Kararın tebliğinden itibaren 15 gün içinde Birliğe itiraz edebilir',
            'C': 'Kararın tebliğinden itibaren 7 gün içinde oda yönetim kuruluna itiraz edebilir',
            'D': 'Kararın tebliğinden itibaren 30 gün içinde Birliğe itiraz edebilir',
            'E': 'Oda yönetim kurulunun kararı kesin olduğundan Birliğe itiraz edemez',
        },
        'B',
        'Staj Yönetmeliği md. 24: Stajın iptaline ilişkin kararlara, tebliğ tarihinden itibaren 15 GÜN içinde BİRLİĞE itiraz edilebilir. Birliğin 60 GÜN içinde vereceği karar kesindir.',
        ref='Serbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği md. 24',
    ),
    # düzey 2
    '0058': patch(
        'Stajını bitirdikten sonra üç yıl içinde serbest muhasebeci mali müşavirlik sınavına hiç katılmamış bir aday, sınava girmek istemektedir. Serbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği’ne göre, adayın öncelikle aşağıdakilerden hangisini başarıyla tamamlaması gerekir?',
        {
            'A': 'Temel Eğitim ve Staj Merkezinin yürüteceği üç aylık güncelleme eğitimini',
            'B': 'Birliğin yapacağı staja giriş sınavını, en az 60 puan alarak yeniden',
            'C': 'Bir meslek mensubunun yanında yapılacak bir yıllık ek staj süresini',
            'D': 'Birlik ve odaların birlikte düzenleyeceği altı aylık mesleki geliştirme eğitimini',
            'E': 'Temel Eğitim ve Staj Merkezinin yürüteceği altı aylık mesleki uyum eğitimini',
        },
        'A',
        'Staj Yönetmeliği md. 25: Stajın bitiminden itibaren ilk ÜÇ YIL içinde sınava katılmayan adayın; ÜÇ AY süreli GÜNCELLEME EĞİTİMİNİ başarıyla tamamlaması ve Sınav Yönetmeliği’ndeki bekleme süresini doldurması gerekir. Güncelleme eğitiminin geçerlilik süresi iki yıldır.',
        ref='Serbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği md. 25',
    ),
    # düzey 2
    '0059': patch(
        'Bir aday meslek mensubu, TESMER şubesinin katılım çağrısı yaptığı seminere çağrıya rağmen katılmamıştır. Serbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği’ne göre, bu durum aşağıdakilerden hangisine yol açar?',
        {
            'A': 'Aday, stajını bitirdikten sonraki ilk sınava başvurma hakkını kaybeder',
            'B': 'Adayın o döneme ait tezkiye notu, olumlu sayılma sınırının altına indirilir',
            'C': 'Adayın stajı, bir sonraki staja başlama dönemine kadar durdurulur',
            'D': 'Aday, yapılan denetimde staj yerinde bulunmamış kabul edilir',
            'E': 'Adayın stajı, seminere bir kez katılmaması nedeniyle iptal edilir',
        },
        'D',
        'Staj Yönetmeliği md. 28: Odalar veya TESMER şubelerince düzenlenen ve katılım çağrısı yapılan eğitim, toplantı ve seminerlere çağrıya rağmen katılmayan aday, yapılan denetimde YERİNDE BULUNMAMIŞ kabul edilir. Mücbir sebep olmaksızın bir yılda ÜÇ DEFA yerinde bulunmama stajın iptalini gerektirir (md. 24/d).',
        ref='Serbest Muhasebeci Mali Müşavirlik Staj Yönetmeliği md. 24, 28',
    ),
    # düzey 3
    '0060': patch(
        'I. Serbest muhasebeci mali müşavir olabilmek için en az üç yıl staj yapılması gerekir.\nII. Yeminli mali müşavir olabilmek için en az beş yıl serbest muhasebeci mali müşavirlik yapılması gerekir.\nIII. Yeminli mali müşavirlik sınavını odalar yapar.\nIV. Kamu haklarından mahrum bulunmamak, iki unvan için de aranır.\n\n3568 sayılı Serbest Muhasebeci Mali Müşavirlik ve Yeminli Mali Müşavirlik Kanunu’na göre, yukarıdaki ifadelerden hangileri yanlıştır?',
        {
            'A': 'II ve III',
            'B': 'I ve IV',
            'C': 'III ve IV',
            'D': 'I, II ve III',
            'E': 'Yalnız II',
        },
        'A',
        'II YANLIŞ: En az ON YIL serbest muhasebeci mali müşavirlik yapılması gerekir (md. 9). III YANLIŞ: Yeminli mali müşavirlik sınavını BİRLİK yapar (md. 10). I (md. 5) ve genel şartları düzenleyen md. 4’e göre IV doğrudur.',
        ref='3568 sayılı Kanun md. 4, 5, 9, 10',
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
    print(f"1 paket / {len(PATCHES)} soru (Staj ve Sinavlar yapisal kalibrasyon) iki repoda dogrulandi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
