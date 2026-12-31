#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Anonim Sirket — YAPISAL kalibrasyon (kalip kok -> kural uygulamasi).

Hukuk ailesi yapisal kalibrasyon turu. Paketin 60 sorusunun TAMAMI yeniden
yazildi. tools/sgs/yapisal_pipeline.py ile uretildi.

Agustos yapisal kalibrasyonundaki olay tabanli 60 soru korunarak onarildi: genisletilmis ELEME_ISARETI olcutune gore 47 mutlak ifadeli sik ayni dogruluk degerini koruyacak bicimde yeniden yazildi; gerekce tasiyan 15 dogru sik kisaltildi. Kor ogrenci %38 -> %24.

IKI KAPI: §5 boy (beraberlik + oncul secicileri DAHIL) · §1 bilissel duzey
(60'lik pakette duzey 0 <=6, duzey 0+1 <=24, duzey 2 >=24, duzey 3 >=12).

Dayanak: 6102 sayili Turk Ticaret Kanunu (anonim sirket hukumleri)
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
APP_ROOT = ROOT.parent / "smmm_sgs_pratik" / "assets"
RELATIVE_PATH = "content/ticaret_hukuku/anonim_sirket.json"
STYLE_REF = 'SGS Ticaret Hukuku (gercek sinav yapisina kalibre: olay + kural uygulamasi)'
ONEK = "as-gen-"


def patch(stem, options, answer, solution, ref='6102 sayili Turk Ticaret Kanunu'):
    return {
        "stem": stem, "options": options, "answer": answer, "solution": solution,
        "source": {"kind": "generated", "styleRef": STYLE_REF,
                   "legislationRef": ref},
        "validYear": 2026, "mockExamId": None,
    }


_PATCHES = {
    # düzey 3
    '0001': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, anonim şirkete konulan ayni sermayeye değer biçilmesiyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Rapor, ayni sermaye karşılığında verilecek pay miktarını da gösterir',
            'B': 'Bilirkişileri asliye ticaret mahkemesi atar',
            'C': 'Rapora kurucular ve menfaat sahipleri itiraz edebilir',
            'D': 'Değerleme raporunu yönetim kurulunun seçtiği bilirkişiler düzenler',
            'E': 'Mahkemenin onayladığı bilirkişi kararı kesindir',
        },
        'D',
        'TTK md. 343: ayni sermayeye, şirket merkezinin bulunacağı yerdeki ASLİYE TİCARET MAHKEMESİNCE atanan bilirkişiler değer biçer. Raporda her varlık karşılığında tahsis edilecek pay miktarı da açıklanır. Kurucular ve menfaat sahipleri itiraz edebilir; mahkemenin onayladığı bilirkişi kararı KESİNDİR.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 343',
    ),
    # düzey 2
    '0002': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, halka açık olmayan bir anonim şirkette payların çıkarılmasıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'İtibarî değerinin üzerinde bedelle pay çıkarılamaz',
            'B': 'Payın itibarî değeri en az bir Türk lirasıdır',
            'C': 'İtibarî değerinin altında bedelle pay çıkarılamaz',
            'D': 'Payların itibarî değeri kural olarak birbirinden farklı olmalıdır',
            'E': 'Çıkarma primleri tescilden sonraki yirmi dört ay içinde ödenebilir',
        },
        'C',
        'TTK md. 347: itibarî değerinden AŞAĞI bedelle pay çıkarılamaz; daha yüksek bedelle çıkarma, esas sözleşme hükmü veya genel kurul kararıyla mümkündür. Çıkarma primlerinin TAMAMI tescilden önce ödenir (md. 344). Payın itibarî değeri en az bir KURUŞTUR (md. 476); farklı itibarî değer zorunluluğu yoktur.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 344, 347, 476',
    ),
    # düzey 3
    '0003': patch(
        'Bir anonim şirketin esas sözleşmesinde, borsaya kote edilmemiş nama yazılı payların devri şirketin onayına bağlanmıştır. 6102 sayılı Türk Ticaret Kanunu’na göre, bu payların satış yoluyla devrinde onay istemiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Şirket, esas sözleşmede öngörülmüş önemli bir sebebi ileri sürerek onayı reddedebilir',
            'B': 'Nama yazılı payların devri, esas sözleşmede hüküm bulunsa dahi sınırlandırılamaz',
            'C': 'Onay şartı hamiline yazılı paylar için konulabilir, nama yazılılar için konulamaz',
            'D': 'Onay verilmese de paylara bağlı bütün haklar devralana geçer',
            'E': 'Şirket, sebep göstermeden ve payları almayı önermeden onayı reddedebilir',
        },
        'A',
        'TTK md. 493/1: şirket, esas sözleşmede öngörülmüş ÖNEMLİ BİR SEBEBİ ileri sürerek ya da devredene paylarını başvurma anındaki GERÇEK DEĞERİYLE almayı önererek onay istemini reddedebilir. Bu yüzden sebep göstermeden ve payları almayı önermeden ret mümkün değildir; miras, mal rejimi ve cebrî icrada onay ancak payları almayı önererek reddedilebilir (md. 493/4). Onay verilmediği sürece mülkiyet ve paylara bağlı haklar kural olarak DEVREDENDE kalır (md. 494/1); sayılan bu hâllerde ise mülkiyet ve malvarlığı hakları derhâl geçer (md. 494/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 492, 493, 494',
    ),
    # düzey 3
    '0004': patch(
        'Bir anonim şirkette yönetim kurulu; esas sözleşmeyi değiştirme, finansal tabloları onaylama ve şirketin üst düzey yönetimini belirleme yetkilerinin kendisinde olduğunu ileri sürmektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Esas sözleşme değişikliği yönetim kuruluna; finansal tabloların onayı ile üst düzey yönetim ise genel kurula aittir',
            'B': 'Yetki dağılımı esas sözleşmeyle dilendiği gibi belirlenir',
            'C': 'Üç yetki de yönetim kuruluna aittir',
            'D': 'Esas sözleşme değişikliği genel kurulda, üst düzey yönetim yönetim kurulundadır',
            'E': 'Üç yetki de genel kurula aittir',
        },
        'D',
        'TTK md. 408: esas sözleşmenin değiştirilmesi ve finansal tabloların onaylanması GENEL KURULUN devredilemez yetkilerindendir. md. 375: şirketin üst düzey yönetimi ve teşkilat yapısının belirlenmesi YÖNETİM KURULUNUN devredilemez görevlerindendir. Devredilemez yetkiler esas sözleşmeyle değiştirilemez.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 3
    '0005': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, anonim şirkette yönetim kurulu üyelerinin şirketle işlem yapma ve rekabet yasağıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Üye, genel kurulun izniyle şirketle işlem yapabilir',
            'B': 'Rekabet yasağına aykırı davranan üyeden tazminat istenebilir',
            'C': 'İzinsiz işlemin batıl olduğunu üye de ileri sürebilir',
            'D': 'Pay sahibi olmayan üye, şirkete nakit borçlanamaz',
            'E': 'Üye, izin almadan başkası adına da şirketle işlem yapamaz',
        },
        'C',
        'TTK md. 395/1: üye, genel kuruldan izin almadan şirketle kendisi veya başkası adına işlem yapamaz; aksi hâlde işlemin batıl olduğunu ŞİRKET ileri sürebilir, DİĞER TARAF böyle bir iddiada BULUNAMAZ. Pay sahibi olmayan üye şirkete nakit borçlanamaz (md. 395/2). md. 396: izinsiz rekabette şirket tazminat isteyebilir veya işlemi şirket adına yapılmış sayabilir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 395, 396',
    ),
    # düzey 3
    '0006': patch(
        "Bir anonim şirkette genel kurul, kâr elde edilmiş olmasına rağmen kanuni yedek akçeleri ayırmadan kâr dağıtımına karar vermiştir.\n\nTTK'ya göre bu durumla ilgili aşağıdakilerden hangisi yanlıştır?",
        {
            'A': 'Yıllık kârın yüzde beşi, ödenmiş sermayenin yüzde yirmisine ulaşıncaya kadar genel kanuni yedek akçeye ayrılır',
            'B': 'Kanuni yedek akçeler ayrılmadıkça dağıtılacak kâr payı belirlenemez',
            'C': 'Esas sözleşmede öngörülen yedek akçeler de kâr payından önce ayrılmalıdır',
            'D': 'Kâr payı ancak net dönem kârından ve serbest yedek akçelerden dağıtılabilir',
            'E': 'Yıllık kârdan ayrılan yüzde beşlik yedek akçe, kâr payı dağıtıldıktan sonra kalan tutardan hesaplanır',
        },
        'E',
        'TTK md. 519/1: YILLIK KÂRIN yüzde beşi, ödenmiş sermayenin yüzde yirmisine ulaşıncaya kadar genel kanuni yedek akçeye ayrılır; hesap dağıtımdan kalan tutar üzerinden yapılmaz. Kanuni ve esas sözleşmede öngörülen yedek akçeler AYRILMADIKÇA kâr payı belirlenemez (md. 523/1). Kâr payı ancak net dönem kârından ve serbest yedek akçelerden dağıtılabilir (md. 509/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 509, 519, 523',
    ),
    # düzey 2
    '0007': patch(
        'Bir anonim şirkette pay sahibinin bilgi alma hakkı incelenmektedir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Finansal tablolar ve raporlar genel kuruldan önce incelemeye sunulur',
            'B': 'Bilgi verilmesi şirket sırlarını tehlikeye düşürecek nitelikteyse talep reddedilebilir',
            'C': 'Bilgi alma hakkı esas sözleşmeyle veya genel kurul kararıyla kaldırılabilir',
            'D': 'Bilgi alma talebi reddedilirse mahkemeye başvurulabilir',
            'E': 'Pay sahibi genel kurulda yönetim kurulundan bilgi isteyebilir',
        },
        'C',
        'TTK md. 437: bilgi alma ve inceleme hakkı, esas sözleşmeyle veya şirket organlarından birinin kararıyla KALDIRILAMAZ ve SINIRLANDIRILAMAZ. Yalnızca şirket sırlarının veya korunması gereken menfaatlerin tehlikeye girmesi hâlinde bilgi verilmesi reddedilebilir; red hâlinde mahkemeye başvurulur.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 3
    '0008': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, halka açık olmayan bir anonim şirketin haklı sebeple feshiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Mahkeme, fesih yerine duruma uygun başka bir çözüme hükmedemez',
            'B': 'Çıkarılan davacıya payının itibarî değeri ödenir, gerçek değeri aranmaz',
            'C': 'Davayı, sermayenin en az onda birini temsil eden pay sahipleri açabilir',
            'D': 'Dava, davacı pay sahibinin yerleşim yerindeki mahkemede açılır',
            'E': 'Davayı, sermayedeki payına bakılmaksızın her pay sahibi açabilir',
        },
        'C',
        'TTK md. 531: haklı sebeplerin varlığında, sermayenin en az ONDA BİRİNİ (halka açık şirketlerde yirmide birini) temsil eden payların sahipleri, ŞİRKET MERKEZİNİN bulunduğu yerdeki asliye ticaret mahkemesinden feshi isteyebilir. Mahkeme fesih yerine, payların karar tarihine en yakın tarihteki GERÇEK DEĞERİNİN ödenmesiyle davacıların çıkarılmasına veya başka uygun bir çözüme karar verebilir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 531',
    ),
    # düzey 2
    '0009': patch(
        'Bir anonim şirkette sermaye olarak konulabilecek değerler incelenmektedir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Nakit sermaye konulabilir',
            'B': 'Ortağın şirkete vereceği kişisel emek ve hizmet edimi sermaye olarak konulabilir',
            'C': 'Üzerinde sınırlı ayni hak bulunmayan taşınmazlar da ayni sermaye olarak konulabilir',
            'D': 'Vadesi gelmemiş alacaklar sermaye olarak konulamaz',
            'E': 'Fikri mülkiyet hakları ayni sermaye olabilir',
        },
        'B',
        'TTK md. 342: hizmet edimleri, KİŞİSEL EMEK, ticari itibar ve vadesi gelmemiş alacaklar sermaye olarak konulamaz.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0010': patch(
        'Anonim şirkette pay sahibinin hakları incelenmektedir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Genel kurula katılma ve oy kullanma hakkı yönetsel haklardandır',
            'B': 'Tasfiye payı hakkı tasfiye sonunda doğar',
            'C': 'Bilgi alma hakkı genel kurul kararıyla sınırlandırılabilir',
            'D': 'Kâr payı hakkı pay sahibinin mali haklarındandır',
            'E': 'Rüçhan hakkı sermaye artırımında gündeme gelir',
        },
        'C',
        'TTK md. 437: bilgi alma ve inceleme hakkı esas sözleşmeyle veya ŞİRKET ORGANLARINDAN BİRİNİN KARARIYLA kaldırılamaz ve sınırlandırılamaz.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0011': patch(
        'Anonim şirkette sermaye kaybı ve borca batıklık incelenmektedir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Sermaye ile kanuni yedeklerin yarısı karşılıksızsa genel kurul hemen toplanır',
            'B': 'Bildirim yönetim kurulunun devredilemez görevidir',
            'C': 'Sermaye kaybı hâlinde şirket başka bir işleme gerek olmadan sona erer',
            'D': 'Borca batıklık hâlinde durum mahkemeye bildirilir',
            'E': 'Yönetim kurulu iyileştirici önlemleri genel kurula sunar',
        },
        'C',
        'TTK md. 376: sermaye ile kanuni yedek akçeler toplamının yarısı karşılıksız kalırsa genel kurul hemen toplantıya çağrılır ve iyileştirici önlemler sunulur; şirket başka bir işleme gerek olmadan SONA ERMEZ. ÜÇTE İKİSİ karşılıksız kaldığında ise genel kurul sermayenin üçte biriyle yetinmeye veya tamamlanmasına KARAR VERMEZSE şirket kendiliğinden sona erer. Borca batıklık bildirimi md. 375/1-g ve 376/3’tedir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 375, 376',
    ),
    # düzey 2
    '0012': patch(
        'Anonim şirkette sermaye artırımı incelenmektedir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Esas sermaye sisteminde artırıma genel kurul karar verir',
            'B': 'Rüçhan hakkı haklı sebeple ve nitelikli çoğunlukla sınırlandırılabilir',
            'C': 'Kayıtlı sermaye sisteminde, esas sözleşmedeki tavan içinde yönetim kurulu artırım kararı verebilir',
            'D': 'Pay sahiplerinin rüçhan hakkı, haklı sebep aranmaksızın yönetim kurulu kararıyla kaldırılabilir',
            'E': 'Pay sahiplerinin rüçhan hakkı vardır',
        },
        'D',
        'TTK md. 461/2: rüçhan hakkı ancak HAKLI SEBEPLER bulunduğunda sınırlandırılabilir veya kaldırılabilir. Kararı esas sermayenin en az yüzde altmışının olumlu oyuyla genel kurul alır; kayıtlı sermaye sisteminde esas sözleşmeyle YETKİLENDİRİLMİŞ yönetim kurulu da yine haklı sebeple karar verebilir (md. 460/4). Haklı sebep aranmadan kaldırma mümkün değildir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 456, 460, 461',
    ),
    # düzey 0
    '0013': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, anonim şirkette oyda imtiyazla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Oyda imtiyaz, esas sözleşme değişikliğine ilişkin kararda da kullanılır',
            'B': 'Eşit itibarî değerdeki paylara farklı sayıda oy hakkı verilerek tanınır',
            'C': 'Oyda imtiyaz, ibra kararında kullanılamaz',
            'D': 'Bir paya kural olarak en çok on beş oy hakkı tanınabilir',
            'E': 'Oyda imtiyaz, esas sözleşme değiştirilerek de tanınabilir',
        },
        'A',
        'TTK md. 479: oyda imtiyaz, eşit itibarî değerdeki paylara farklı sayıda oy verilerek tanınır; bir paya en çok ON BEŞ oy tanınabilir (kurumlaşma ve haklı sebep istisnası mahkeme kararıyla). ESAS SÖZLEŞME DEĞİŞİKLİĞİ ile ibra ve sorumluluk davası kararlarında KULLANILAMAZ. İmtiyaz ilk esas sözleşmeyle veya değişiklikle tanınır (md. 478).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 478, 479',
    ),
    # düzey 0
    '0014': patch(
        'Anonim şirket hangi anda tüzel kişilik kazanır?',
        {
            'A': 'Ticaret siciline tescil ile',
            'B': 'Vergi dairesine kayıtla',
            'C': 'Esas sözleşmenin noterde onaylanmasıyla',
            'D': 'İlk genel kurulun toplanmasıyla',
            'E': 'Sermayenin tamamının ödenmesiyle',
        },
        'A',
        'TTK md. 355: anonim şirket, ticaret siciline TESCİL ile tüzel kişilik kazanır.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 1
    '0015': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, anonim şirkette paylara tanınan imtiyazla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Kanunda öngörülmemiş yeni bir pay sahipliği hakkı olabilir',
            'B': 'İmtiyaz, tasfiye payı bakımından tanınabilir',
            'C': 'İmtiyaz, ilk esas sözleşmeyle tanınabilir',
            'D': 'Esas sözleşme sonradan değiştirilerek imtiyaz tanınamaz',
            'E': 'İmtiyaz, rüçhan hakkı bakımından tanınabilir',
        },
        'D',
        'TTK md. 478/1: bazı paylara ilk esas sözleşmeyle veya esas sözleşme DEĞİŞTİRİLEREK imtiyaz tanınabilir. İmtiyaz kâr payı, tasfiye payı, rüçhan ve oy hakkı gibi haklarda tanınan üstün bir hak ya da kanunda öngörülmemiş yeni bir pay sahipliği hakkıdır (md. 478/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 478',
    ),
    # düzey 1
    '0016': patch(
        'Bir anonim şirkette esas sözleşmede öngörülen sermaye tavanı içinde yönetim kurulunun sermaye artırımına karar verebildiği sistem aşağıdakilerden hangisidir?',
        {
            'A': 'Şarta bağlı sermaye sistemi',
            'B': 'Nominal sermaye sistemi',
            'C': 'Değişken sermaye sistemi',
            'D': 'Kayıtlı sermaye sistemi',
            'E': 'Esas sermaye sistemi',
        },
        'D',
        'TTK md. 332 ve 460: KAYITLI SERMAYE SİSTEMİNDE esas sözleşmeyle belirlenen tavan içinde kalmak kaydıyla yönetim kurulu sermaye artırımına karar verebilir.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0017': patch(
        'Sermaye ve kâr ile ilgili aşağıdaki ifadelerden hangileri doğrudur? I. Kişisel emek sermaye olarak konulamaz. II. Kanuni yedek akçeler ayrılmadıkça kâr payı dağıtılamaz. III. Kâr payı sermayeden de dağıtılabilir.',
        {
            'A': 'I ve III',
            'B': 'Yalnız I',
            'C': 'I ve II',
            'D': 'II ve III',
            'E': 'I, II ve III',
        },
        'C',
        'I doğrudur (TTK md. 342). II doğrudur (md. 519, 523). III YANLIŞTIR: md. 509 uyarınca kâr payı ancak net dönem kârından ve serbest yedek akçelerden dağıtılabilir.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0018': patch(
        'Anonim şirkette sorumlulukla ilgili aşağıdaki ifadeler verilmiştir.\n\nI. Yönetim kurulu üyeleri, kusurlarıyla verdikleri zarardan şirket alacaklılarına karşı da sorumludur.\nII. Tazminat istemi, zararın ve sorumlunun öğrenilmesinden itibaren kural olarak iki yılda zamanaşımına uğrar.\nIII. Yönetim kurulu üyeleri, şirketin bütün borçlarından ortak sıfatıyla müteselsilen sorumludur.\n\n6102 sayılı Türk Ticaret Kanunu’na göre, bu ifadelerden hangileri doğrudur?',
        {
            'A': 'I ve II',
            'B': 'II ve III',
            'C': 'I, II ve III',
            'D': 'I ve III',
            'E': 'Yalnız I',
        },
        'A',
        'I doğrudur: kurucular, yönetim kurulu üyeleri, yöneticiler ve tasfiye memurları, yükümlülüklerini KUSURLARIYLA ihlal ederse şirkete, pay sahiplerine ve şirket ALACAKLILARINA karşı verdikleri zarardan sorumludur (TTK md. 553/1). II doğrudur: öğrenmeden itibaren İKİ, her hâlde fiilden itibaren beş yıl; fiil cezayı gerektiriyor ve daha uzun dava zamanaşımına tabi ise o süre uygulanır (md. 560). III YANLIŞTIR: şirket, borçlarından yalnız MALVARLIĞIYLA sorumludur (md. 329/1); üyelik böyle bir genel sorumluluk doğurmaz.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 329, 553, 560',
    ),
    # düzey 2
    '0019': patch(
        'Halka açık olmayan bir anonim şirketin genel kuruluyla ilgili aşağıdaki ifadeler verilmiştir.\n\nI. Çağrısız toplanan genel kurulda gündeme oybirliğiyle madde eklenebilir.\nII. Çağrı, ilan ve toplantı günleri hariç, toplantıdan en az iki hafta önce yapılır.\nIII. Süresi dolmuş olan yönetim kurulu, genel kurulu toplantıya çağıramaz.\n\n6102 sayılı Türk Ticaret Kanunu’na göre, bu ifadelerden hangileri doğrudur?',
        {
            'A': 'Yalnız I',
            'B': 'II ve III',
            'C': 'I ve III',
            'D': 'I ve II',
            'E': 'I, II ve III',
        },
        'D',
        'I doğrudur (TTK md. 416/2). II doğrudur (md. 414/1). III YANLIŞTIR: genel kurul, SÜRESİ DOLMUŞ OLSA BİLE yönetim kurulu tarafından toplantıya çağrılabilir (md. 410/1).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 410, 414, 416',
    ),
    # düzey 3
    '0020': patch(
        'Anonim şirket ile ilgili aşağıdaki ifadelerden hangileri yanlıştır? I. Anonim şirket ticaret siciline tescille tüzel kişilik kazanır. II. Sermaye ile kanuni yedek akçeler toplamının yarısının karşılıksız kalması hâlinde şirket kendiliğinden sona erer. III. Kâr payı ancak net dönem kârından ve serbest yedek akçelerden dağıtılır. IV. Bilgi alma hakkı esas sözleşmeyle kaldırılabilir.',
        {
            'A': 'II ve III',
            'B': 'II ve IV',
            'C': 'I, II ve IV',
            'D': 'I ve III',
            'E': 'Yalnız II',
        },
        'B',
        'II YANLIŞ: TTK md. 376/1 uyarınca YARISI karşılıksız kalırsa yönetim kurulu genel kurulu hemen toplantıya çağırır ve iyileştirici önlemleri sunar; şirket sona ermez. Kendiliğinden sona erme, ÜÇTE İKİSİ karşılıksız kaldığı hâlde genel kurulun gerekli kararı almamasında söz konusudur (md. 376/2). IV YANLIŞ: bilgi alma ve inceleme hakkı esas sözleşmeyle kaldırılamaz (md. 437/6). I (md. 355) ve III (md. 509/2) doğrudur.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 355, 376, 437, 509',
    ),
    # düzey 3
    '0021': patch(
        'Bir anonim şirkette kurucular, nakden taahhüt edilen payların tamamını tescilden sonraki beş yıl içinde ödemeyi kararlaştırmıştır. 6102 sayılı Türk Ticaret Kanunu’na göre, bu kuruluşla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Esas sermaye iki yüz elli bin Türk lirasından az olamaz',
            'B': 'Nakden taahhüt edilen payların tamamı, tescilden sonraki beş yıl içinde ödenebilir',
            'C': 'Payların çıkarma primlerinin tamamı tescilden önce ödenir',
            'D': 'Şirket, sermaye olarak konulan taşınırlar üzerinde tüzel kişilik kazandığı andan itibaren tasarruf edebilir',
            'E': 'Nakden taahhüt edilen payların itibarî değerinin en az yüzde yirmi beşi tescilden önce ödenir',
        },
        'B',
        'TTK md. 344: nakden taahhüt edilen payların itibarî değerinin en az YÜZDE YİRMİ BEŞİ tescilden önce, gerisi tescili izleyen YİRMİ DÖRT AY içinde ödenir; çıkarma primlerinin tamamı tescilden önce ödenir. En az esas sermaye 250.000 TL’dir (md. 332; 7887 sayılı Cumhurbaşkanı Kararı). Taşınırlarda tasarruf md. 128/4’te düzenlenmiştir; taşınmazda tasarruf için tapu tescili gerekir (md. 128/5).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 128, 332, 344',
    ),
    # düzey 2
    '0022': patch(
        'Anonim şirket ile ilgili aşağıdaki ifadelerden hangileri doğrudur? I. Sermayesi belirli ve paylara bölünmüştür. II. Borçlarından yalnızca malvarlığıyla sorumludur. III. Pay sahipleri şirket borçlarından kişisel olarak sorumludur.',
        {
            'A': 'I ve III',
            'B': 'I, II ve III',
            'C': 'Yalnız I',
            'D': 'II ve III',
            'E': 'I ve II',
        },
        'E',
        'I ve II doğrudur (TTK md. 329). III YANLIŞTIR: pay sahipleri yalnızca taahhüt ettikleri sermaye payları ile ve şirkete karşı sorumludur.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 3
    '0023': patch(
        'Esas sermaye sistemindeki bir anonim şirket sermayesini artırmaktadır. 6102 sayılı Türk Ticaret Kanunu’na göre, pay sahiplerinin rüçhan hakkıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Haklı sebep varsa hak, öngörülen nisapla sınırlandırılabilir',
            'B': 'Yeni paylar, mevcut payların sermayeye oranına göre alınır',
            'C': 'Halka arz, hakkın kaldırılması için haklı sebep sayılır',
            'D': 'Rüçhan hakkı, pay sahibi tarafından devredilebilir',
            'E': 'Hakkın kullanılması için en az beş gün süre verilir',
        },
        'E',
        'TTK md. 461/3: yönetim kurulu, yeni pay alma hakkının kullanılması için pay sahiplerine EN AZ ON BEŞ GÜN süre verir. Her pay sahibi yeni payları mevcut paylarının sermayeye oranına göre alabilir (md. 461/1). Genel kurul hakkı ancak HAKLI SEBEPLE ve esas sermayenin en az yüzde altmışının olumlu oyuyla sınırlandırabilir veya kaldırabilir; halka arz haklı sebeptir (md. 461/2). Hak devredilebilir (md. 461/4).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 461',
    ),
    # düzey 3
    '0024': patch(
        'Halka açık olmayan bir anonim şirkette sermayenin %12’sine sahip pay sahipleri, usulüne uygun biçimde genel kurulun toplantıya çağrılmasını istemiş, yönetim kurulu bu istemi reddetmiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, bu pay sahipleriyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Ret kararına karşı ancak Ticaret Bakanlığına itiraz edebilirler',
            'B': 'Mahkemeye başvurmadan önce ret kararının iptalini dava etmelidirler',
            'C': 'Oranları yüzde yirmiyi bulmadığından mahkemeye başvuramazlar',
            'D': 'Asliye ticaret mahkemesinden genel kurulun çağrılmasını isteyebilirler',
            'E': 'Mahkemenin çağrı konusunda vereceği karara karşı istinafa başvurabilirler',
        },
        'D',
        'TTK md. 411/1: halka açık olmayan şirkette sermayenin en az ONDA BİRİNİ oluşturan pay sahipleri genel kurulun toplantıya çağrılmasını isteyebilir. md. 412: istem reddedilir veya YEDİ İŞ GÜNÜ içinde olumlu cevap verilmezse, aynı pay sahiplerinin başvurusu üzerine çağrıya şirket merkezindeki ASLİYE TİCARET MAHKEMESİ karar verebilir; mahkemenin kararı KESİNDİR.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 411, 412',
    ),
    # düzey 2
    '0025': patch(
        'Bir anonim şirkette yönetim kurulunun görev ve yetkileri belirlenmektedir. Buna göre aşağıdakilerden hangisi yönetim kurulunun devredilemez görevlerinden biri değildir?',
        {
            'A': 'Muhasebe, finansal denetim ve finansal planlama düzeninin kurulması',
            'B': 'Şube müdürleri dışındaki müdürlerin atanması ve görevden alınması',
            'C': 'Yıllık finansal tabloların onaylanması ve kâr payının belirlenmesi',
            'D': 'Şirketin üst düzey yönetimi ve yönetim talimatlarının verilmesi',
            'E': 'Borca batıklık durumunun mahkemeye bildirilmesi',
        },
        'C',
        'TTK md. 375: üst düzey yönetim, muhasebe ve finans denetimi düzeninin kurulması, ŞUBE MÜDÜRLERİ HARİÇ müdürlerin atanıp görevden alınması ve borca batıklık bildirimi yönetim kurulunun devredilemez görevlerindendir. FİNANSAL TABLOLARA ve KÂR PAYLARININ belirlenmesine ilişkin kararlar GENEL KURULUN devredilemez yetkisindedir (md. 408/2-d).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 375, 408',
    ),
    # düzey 3
    '0026': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, kanundaki istisnalar dışında anonim şirket, kendi paylarını ivazlı olarak en çok esas veya çıkarılmış sermayesinin ne kadarına kadar iktisap edebilir?',
        {
            'A': 'Yirmide birine',
            'B': 'Onda birine',
            'C': 'Beşte birine',
            'D': 'Dörtte birine',
            'E': 'Üçte birine',
        },
        'B',
        'TTK md. 379/1: şirket kendi paylarını, esas veya çıkarılmış sermayesinin ONDA BİRİNİ aşan miktarda ivazlı olarak iktisap edemez. Bu sınır içindeki iktisap için genel kurulun yönetim kurulunu en çok beş yıl için YETKİLENDİRMESİ gerekir (md. 379/2); istisnalar md. 381-382’dedir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 379, 381, 382',
    ),
    # düzey 3
    '0027': patch(
        'Bir anonim şirkette sermaye, tamamı iç kaynaklardan karşılanarak artırılmıştır. 6102 sayılı Türk Ticaret Kanunu’na göre, bu artırımla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Bedelsiz paylar üzerindeki hak, genel kurul kararıyla kaldırılabilir',
            'B': 'Bedelsiz paylar, yalnız artırıma olumlu oy veren pay sahiplerine verilir',
            'C': 'Bedelsiz payları önce üçüncü kişiler, kalanını mevcut pay sahipleri alır',
            'D': 'Mevcut pay sahipleri, tescille bedelsiz payları payları oranında kendiliğinden kazanır',
            'E': 'Pay sahiplerinin bedelsiz pay alabilmesi için yeni sermaye taahhüt etmesi gerekir',
        },
        'D',
        'TTK md. 462/3: iç kaynaklardan artırımda TESCİL ile o anda mevcut pay sahipleri, paylarının sermayeye oranına göre bedelsiz payları KENDİLİĞİNDEN iktisap eder. Bu hak kaldırılamaz, sınırlandırılamaz ve bu haktan vazgeçilemez.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 462',
    ),
    # düzey 2
    '0028': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, tasfiye hâlindeki bir anonim şirketle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Kalan varlık, alacaklılara yapılan ilk çağrıdan bir ay sonra dağıtılabilir',
            'B': 'Ayrıca tasfiye memuru atanmadıysa tasfiyeyi yönetim kurulu yapar',
            'C': 'Şirket organlarının yetkileri, tasfiye amacıyla sınırlı hâle gelir',
            'D': 'Tasfiye memurları, pay sahibi olmayan üçüncü kişilerden de seçilebilir',
            'E': 'Şirket, ticaret unvanını “tasfiye hâlinde” ibaresini ekleyerek kullanır',
        },
        'A',
        'TTK md. 543/2: alacaklılara ÜÇÜNCÜ KEZ yapılan çağrıdan itibaren ÜÇ AY geçmedikçe kalan varlık dağıtılamaz; alacaklılar için tehlike yoksa mahkeme daha önce dağıtmaya izin verebilir. Tasfiye hâlindeki şirket tüzel kişiliğini tasfiye sonuna kadar korur, organların yetkileri tasfiye amacıyla sınırlanır (md. 533/2). Tasfiye memurları üçüncü kişilerden olabilir; ayrıca atanmamışsa tasfiyeyi yönetim kurulu yapar (md. 536/1).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 533, 536, 543',
    ),
    # düzey 2
    '0029': patch(
        'Anonim şirkette organların yetki dağılımı incelenmektedir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Genel kurul, devredilemez yetkilerini esas sözleşmeyle yönetim kuruluna bırakabilir',
            'B': 'Esas sözleşme değişikliği genel kurulun devredilemez yetkisidir',
            'C': 'Yönetim kurulu üyelerinin seçimi genel kurula aittir',
            'D': 'Şirketin üst düzey yönetimi, yönetim kurulunun devredilemez görevlerinden biridir',
            'E': 'Borca batıklık bildirimi yönetim kuruluna aittir',
        },
        'A',
        'TTK md. 408: genel kurulun devredilemez görev ve yetkileri kanunla belirlenmiştir ve esas sözleşmeyle başka bir organa BIRAKILAMAZ.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0030': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, anonim şirkette pay sahibinin şirkete borçlanmasıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Borçlanabilmesi için mahkemeden izin alması gerekir',
            'B': 'Şirketin geçmiş yıl zararları borçlanmaya engel oluşturmaz',
            'C': 'Vadesi gelen sermaye borcunu ödemedikçe şirkete borçlanamaz',
            'D': 'Yalnız sermayenin en az onda birine sahip olanlar borçlanabilir',
            'E': 'Pay sahipleri hiçbir durumda şirkete borçlanamaz',
        },
        'C',
        'TTK md. 358: pay sahipleri, VADESİ GELMİŞ sermaye borçlarını ödemedikçe ve şirketin serbest yedek akçelerle birlikte KÂRI geçmiş yıl zararlarını karşılayacak düzeyde olmadıkça şirkete borçlanamaz. İki koşul da sağlanırsa borçlanma mümkündür; pay oranı veya mahkeme izni aranmaz.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 358',
    ),
    # düzey 2
    '0031': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, anonim şirkette kâr payı ve yedek akçelerle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Kâr payı, serbest yedek akçelerden de dağıtılabilir',
            'B': 'Kanuni yedek akçeler ayrılmadıkça dağıtılacak kâr payı belirlenemez',
            'C': 'Kâr payının belirlenmesi, genel kurulun devredilemez yetkileri arasındadır',
            'D': 'Pay sahiplerine, sermaye için kural olarak faiz ödenemez',
            'E': 'Yıllık kârın yüzde beşi, ödenmiş sermayenin yarısına ulaşıncaya kadar ayrılır',
        },
        'E',
        'TTK md. 519/1: yıllık kârın yüzde beşi, ödenmiş sermayenin YÜZDE YİRMİSİNE ulaşıncaya kadar genel kanuni yedek akçeye ayrılır. Sermaye için kural olarak faiz ödenemez; kâr payı ancak net dönem kârından ve serbest yedek akçelerden dağıtılabilir (md. 509). Esas sözleşmede öngörülebilen hazırlık dönemi faizi bunun istisnasıdır (md. 510). Kanuni ve esas sözleşmede öngörülen yedek akçeler ayrılmadıkça dağıtılacak kâr payı belirlenemez (md. 523/1). Kâr payını genel kurul belirler (md. 408/2-d).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 408, 509, 510, 519, 523',
    ),
    # düzey 2
    '0032': patch(
        'Kurulmakta olan bir anonim şirkette kurucu, pay taahhüdünü şirketin tescilinden önce üçüncü bir kişiye devretmiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Devralan, sicil müdürlüğüne bildirimle kurucu olur',
            'B': 'Devir, tescilden önce yapıldığından şirkete karşı geçersizdir',
            'C': 'Devir, şirketin kuruluşunu geçersiz kılar',
            'D': 'Devir, yönetim kurulu onaylarsa şirkete karşı geçerlidir',
            'E': 'Devir, noterce onaylanmışsa şirketi bağlar',
        },
        'B',
        'TTK md. 352: pay taahhüdünün şirketin TESCİLİNDEN ÖNCE devri ŞİRKETE KARŞI GEÇERSİZDİR. Kanun noter onayı, bildirim veya yönetim kurulu onayıyla bunun giderileceğini öngörmez; devir şirketin kuruluşunu da geçersiz kılmaz.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 352',
    ),
    # düzey 0
    '0033': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, kamu tüzel kişilerinin temsilcilerine ilişkin hükümler saklı kalmak üzere, anonim şirketin yönetim kurulu üyeleri en çok ne kadar süreyle görev yapmak üzere seçilir?',
        {
            'A': 'Bir yıl',
            'B': 'Üç yıl',
            'C': 'Dört yıl',
            'D': 'Beş yıl',
            'E': 'On yıl',
        },
        'B',
        'TTK md. 362/1: yönetim kurulu üyeleri en çok ÜÇ YIL süreyle görev yapmak üzere seçilir. Esas sözleşmede aksine hüküm yoksa aynı kişi YENİDEN seçilebilir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 362',
    ),
    # düzey 0
    '0034': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, esas sözleşmesinde özel hüküm bulunmayan bir anonim şirketin yönetim kurulu toplantılarıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Katılamayan üye, başka bir üyeyi vekil tayin edebilir',
            'B': 'Kurul, üye tam sayısının çoğunluğuyla toplanır',
            'C': 'Hiçbir üye toplantı istemezse karar yazılı onayla da alınabilir',
            'D': 'Oylar eşit çıkarsa konu gelecek toplantıya bırakılır',
            'E': 'Kararlar toplantıda hazır bulunanların çoğunluğuyla alınır',
        },
        'A',
        'TTK md. 390: yönetim kurulu üye tam sayısının çoğunluğuyla toplanır, hazır bulunanların çoğunluğuyla karar alır. Hiçbir üye toplantı istemezse, bütün üyelere yapılan yazılı öneriye üye tam sayısının çoğunluğunun YAZILI ONAYIYLA da karar alınabilir. Üyeler birbirini TEMSİLEN OY VEREMEZ ve toplantıya VEKİL aracılığıyla katılamaz. Oylar eşitse konu gelecek toplantıya bırakılır; ikinci toplantıda da eşitse öneri reddedilmiş sayılır.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 390',
    ),
    # düzey 1
    '0035': patch(
        'Bir anonim şirkette pay sahibi, sermaye koyma borcunu süresinde yerine getirmemiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Pay sahibine ihtarda bulunulmadan da ıskat kararı alınabilir',
            'B': 'Esas sözleşmede öngörülmüşse sözleşme cezası istenebilir',
            'C': 'Pay sahibini haklarından yoksun bırakmaya yönetim kurulu yetkilidir',
            'D': 'Payı elinden alınan kişi, açık kalan tutardan şirkete karşı sorumludur',
            'E': 'Temerrüt faizi istenebilmesi için ayrıca ihtar gerekmez',
        },
        'A',
        'TTK md. 483: ıskat ve sözleşme cezası için yönetim kurulunun pay sahibine İHTARDA bulunması ve BİR AY içinde ödeme yapılmasını istemesi gerekir. Temerrüt FAİZİ içinse ihtar gerekmez (md. 482/1). Iskata yönetim kurulu yetkilidir (md. 482/2); sözleşme cezası esas sözleşmeyle öngörülebilir (md. 482/3). Pay sahibi, yeni pay sahibinin ödemelerinden açık kalan tutar için şirkete karşı sorumludur (md. 483/3).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 482, 483',
    ),
    # düzey 1
    '0036': patch(
        'Yönetim kurulu üç üyeden oluşan bir anonim şirketin esas sözleşmesinde temsile ilişkin hüküm yoktur ve temsil yetkisi devredilmemiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, temsil yetkisiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Tek imza ile kullanılmak üzere kurul başkanına aittir',
            'B': 'Tek imza ile kullanılmak üzere her üyeye ayrı ayrı aittir',
            'C': 'Üç üyenin imzası birlikte aranmak üzere kurula aittir',
            'D': 'Çift imza ile kullanılmak üzere yönetim kuruluna aittir',
            'E': 'Tek imza ile kullanılmak üzere atanacak müdüre aittir',
        },
        'D',
        'TTK md. 370/1: esas sözleşmede aksi öngörülmemiş veya yönetim kurulu tek kişiden oluşmuyorsa temsil yetkisi ÇİFT İMZA ile kullanılmak üzere YÖNETİM KURULUNA aittir. Kurul bu yetkiyi murahhas üyeye veya müdür olarak üçüncü kişilere devredebilir; en az bir üyenin temsil yetkisi bulunmalıdır (md. 370/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 370',
    ),
    # düzey 1
    '0037': patch(
        'Bir anonim şirkette genel kurul, pay sahiplerinin özel denetim istemini reddetmiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, gerekli orana sahip pay sahipleri ne kadar süre içinde mahkemeden özel denetçi atanmasını isteyebilir?',
        {
            'A': 'On beş gün',
            'B': 'Otuz gün',
            'C': 'Üç ay',
            'D': 'Altı ay',
            'E': 'Bir yıl',
        },
        'C',
        'TTK md. 439/1: genel kurul özel denetim istemini REDDEDERSE, sermayenin en az onda birini (halka açık şirketlerde yirmide birini) oluşturan veya paylarının itibarî değeri toplamı en az bir milyon TL olan pay sahipleri ÜÇ AY içinde asliye ticaret mahkemesine başvurabilir. Genel kurul istemi ONAYLARSA süre otuz gündür (md. 438/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 438, 439',
    ),
    # düzey 3
    '0038': patch(
        'Anonim şirket organları ile ilgili aşağıdaki ifadelerden hangileri yanlıştır? I. Zorunlu organlar genel kurul ve yönetim kuruludur. II. Yönetim kurulu üyesinin pay sahibi olması şarttır. III. Esas sözleşme değişikliği genel kurulun devredilemez yetkisidir. IV. Genel kurul devredilemez yetkilerini yönetim kuruluna bırakabilir.',
        {
            'A': 'I, II ve IV',
            'B': 'Yalnız II',
            'C': 'I ve III',
            'D': 'II ve III',
            'E': 'II ve IV',
        },
        'E',
        "II YANLIŞ: TTK md. 359 uyarınca üyenin pay sahibi olması şart değildir. IV YANLIŞ: md. 408'deki devredilemez yetkiler esas sözleşmeyle dahi devredilemez. I ve III doğrudur.",
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0039': patch(
        'Anonim şirkette payların devriyle ilgili aşağıdaki ifadeler verilmiştir.\n\nI. Hamiline yazılı pay senedinin devri, Merkezi Kayıt Kuruluşuna bildirimle şirkete karşı hüküm ifade eder.\nII. Nama yazılı payların devri esas sözleşmeyle sınırlandırılabilir.\nIII. Bedeli tamamen ödenmemiş nama yazılı pay, şirketin onayı olmadan satılabilir.\n\n6102 sayılı Türk Ticaret Kanunu’na göre, bu ifadelerden hangileri doğrudur?',
        {
            'A': 'I ve II',
            'B': 'II ve III',
            'C': 'I ve III',
            'D': 'I, II ve III',
            'E': 'Yalnız I',
        },
        'A',
        'I doğrudur: hamiline yazılı pay senedinin devri, zilyetliğin geçirilmesi ve devralanın MERKEZİ KAYIT KURULUŞUNA bildirimiyle şirkete ve üçüncü kişilere karşı hüküm ifade eder (TTK md. 489/1). II doğrudur: nama yazılı paylar, esas sözleşmede aksi öngörülmedikçe serbestçe devredilir (md. 490/1); devir esas sözleşmeyle şirketin onayına bağlanabilir (md. 492/1). III YANLIŞTIR: bedeli tamamen ödenmemiş nama yazılı payın satışı ŞİRKETİN ONAYINA bağlıdır (md. 491/1).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 489, 490, 491, 492',
    ),
    # düzey 2
    '0040': patch(
        'Bir pay sahibinin anonim şirket genel kurulunda yaptığı bilgi alma istemi haksız olarak reddedilmiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, bu pay sahibiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Sermayenin onda birine sahip değilse mahkemeye başvuramaz',
            'B': 'Mahkemeye başvurmadan önce yönetim kuruluna yazılı itirazda bulunmalıdır',
            'C': 'Mahkemenin kararına karşı istinaf yoluna başvurabilir',
            'D': 'Reddi izleyen on gün içinde asliye ticaret mahkemesine başvurabilir',
            'E': 'Reddi izleyen üç ay içinde Ticaret Bakanlığına başvurabilir',
        },
        'D',
        'TTK md. 437/5: bilgi alma istemi haksız olarak reddedilen pay sahibi, reddi izleyen ON GÜN içinde şirket merkezindeki ASLİYE TİCARET MAHKEMESİNE başvurabilir; mahkemenin kararı KESİNDİR. Hak her pay sahibine tanınmıştır, sermaye oranı aranmaz. Bilgi, ancak şirket sırlarının açıklanacağı veya korunması gereken diğer menfaatlerin tehlikeye girebileceği gerekçesiyle reddedilebilir (md. 437/3).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 437',
    ),
    # düzey 3
    '0041': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, halka açık olmayan bir anonim şirkette kayıtlı sermaye sistemiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Yönetim kuruluna artırım yetkisi en çok beş yıl için tanınabilir',
            'B': 'Kayıtlı sermaye tavanı, yönetim kurulu kararıyla yükseltilebilir',
            'C': 'Başlangıç sermayesinin alt sınırı, esas sermayeninkinden düşüktür',
            'D': 'Yönetim kurulu, bu sistemde rüçhan hakkını sebep göstermeden kaldırabilir',
            'E': 'Bu sisteme, ancak şirketin kuruluşu sırasında geçilebilir',
        },
        'A',
        'TTK md. 460/1: esas sözleşmede belirlenen tavana kadar sermaye artırma yetkisi yönetim kuruluna EN ÇOK BEŞ YIL için tanınabilir; yetki ilk veya DEĞİŞTİRİLMİŞ esas sözleşmeyle verilebilir. Tavan esas sözleşmede yer aldığından değişikliğine genel kurul karar verir (md. 408). Başlangıç sermayesi en az 500.000 TL, esas sermaye en az 250.000 TL’dir (md. 332; 7887 sayılı Karar). Rüçhan hakkı ancak haklı sebeple kaldırılabilir (md. 461/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 332, 408, 460, 461',
    ),
    # düzey 3
    '0042': patch(
        'Bir kişi, hamiline yazılı pay senetlerini teslim alarak satın almış; ancak Merkezi Kayıt Kuruluşuna bildirimde bulunmamıştır. 6102 sayılı Türk Ticaret Kanunu’na göre, bu kişiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Haklarını, şirket devre onay verdiğinde kullanabilir',
            'B': 'Bildirim yapılıncaya kadar paya bağlı haklarını kullanamaz',
            'C': 'Haklarını, senedi teslim aldığı tarihten itibaren ileri sürebilir',
            'D': 'Kâr payını isteyebilir, ancak oy hakkını kullanamaz',
            'E': 'Senedin zilyedi olduğundan genel kurulda oy kullanabilir',
        },
        'B',
        'TTK md. 489/1: hamiline yazılı pay senedinin devri, şirket ve üçüncü kişiler hakkında ancak zilyetliğin geçirilmesi suretiyle payı devralanın MERKEZİ KAYIT KURULUŞUNA yapacağı bildirimle hüküm ifade eder. Bildirim yapılıncaya kadar Kanundan doğan paya bağlı haklar KULLANILAMAZ; hakların ileri sürülmesinde BİLDİRİM TARİHİ esas alınır (md. 489/2). Şirketin onayı aranmaz.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 489',
    ),
    # düzey 2
    '0043': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi anonim şirkette yönetim kurulu üyeliğini kendiliğinden sona erdirmez?',
        {
            'A': 'Üyenin iflasına karar verilmesi',
            'B': 'Üyenin şirketteki paylarını devretmesi',
            'C': 'Üyenin ehliyetinin kısıtlanması',
            'D': 'Üyenin esas sözleşmede öngörülen nitelikleri kaybetmesi',
            'E': 'Üyenin aranan kanuni şartları kaybetmesi',
        },
        'B',
        'TTK md. 363/2: üyenin İFLASI, ehliyetinin KISITLANMASI, kanuni şartları veya esas sözleşmede öngörülen NİTELİKLERİ kaybetmesi üyeliği kendiliğinden sona erdirir. Kanun üyenin pay sahibi olmasını aramaz (md. 359); payların devri tek başına üyeliği sona erdirmez.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 359, 363',
    ),
    # düzey 3
    '0044': patch(
        'Toplantıya katılmayan bir pay sahibi, çağrının usulüne göre yapılmadığını ve bunun genel kurul kararının alınmasında etkili olduğunu ileri sürmektedir. 6102 sayılı Türk Ticaret Kanunu’na göre, bu pay sahibiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'İptal davasını ancak yönetim kurulu aracılığıyla açabilir',
            'B': 'İptal davası açabilmek için sermayenin onda birine sahip olmalıdır',
            'C': 'İptal davasını, karar tarihinden itibaren bir yıl içinde açabilir',
            'D': 'Olumsuz oy kullanmadığından iptal davası açamaz',
            'E': 'Muhalefeti tutanağa geçmemiş olsa da iptal davası açabilir',
        },
        'E',
        'TTK md. 446/1-b: çağrının usulüne göre yapılmadığını ve bu aykırılığın kararın alınmasında ETKİLİ olduğunu ileri süren pay sahibi, toplantıda hazır bulunsun veya BULUNMASIN, olumsuz oy kullanmış olsun ya da OLMASIN iptal davası açabilir. Sermaye oranı aranmaz. Dava, karar tarihinden itibaren ÜÇ AY içinde açılır (md. 445).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 445, 446',
    ),
    # düzey 3
    '0045': patch(
        'Bir anonim şirketin son yıllık bilançosunda, sermaye ile kanuni yedek akçeler toplamının üçte ikisinin zarar sebebiyle karşılıksız kaldığı anlaşılmıştır. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Şirket, bilançonun genel kurulca onaylandığı tarihte başka karar gerekmeden sona erer',
            'B': 'Yönetim kurulunun genel kurula iyileştirici önlemler sunması yeterlidir, başka karar aranmaz',
            'C': 'Genel kurul, sermayenin kalan üçte biriyle yetinmeye karar verebilir',
            'D': 'Asliye ticaret mahkemesi, sermayenin kalan üçte bire indirilmesine kendiliğinden karar verir',
            'E': 'Yönetim kurulu, genel kurulu toplantıya çağırmadan şirketin iflasını mahkemeden ister',
        },
        'C',
        'TTK md. 376/2: ÜÇTE İKİ kayıpta derhâl toplantıya çağrılan genel kurul, sermayenin ÜÇTE BİRİ İLE YETİNME veya sermayenin TAMAMLANMASI kararı vermezse şirket kendiliğinden sona erer. Genel kurula iyileştirici önlemlerin sunulması, kaybın yarıya ulaştığı hâl için öngörülmüştür (md. 376/1). İflas istemi borca batıklıkla ilgilidir (md. 376/3).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 376',
    ),
    # düzey 2
    '0046': patch(
        'Bir anonim şirkette seçimle gelen yönetim kurulu üyelerinden biri istifa etmiş ve üyeliği boşalmıştır. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Yeni üyeyi asliye ticaret mahkemesi atar',
            'B': 'Yönetim kurulu geçici olarak bir üye seçip ilk genel kurulun onayına sunar',
            'C': 'Yeni üye, denetçinin önerisiyle Bakanlıkça atanır',
            'D': 'Boşalan üyelik, olağan seçim dönemine kadar doldurulamaz',
            'E': 'Yönetim kurulunun seçtiği üye, genel kurul onayı olmadan süreyi tamamlar',
        },
        'B',
        'TTK md. 363/1: üyelik boşalırsa YÖNETİM KURULU, kanuni şartları taşıyan birini GEÇİCİ olarak seçip ilk genel kurulun ONAYINA sunar. Seçilen üye o toplantıya kadar görev yapar, onaylanırsa selefinin süresini tamamlar.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 363',
    ),
    # düzey 3
    '0047': patch(
        "Bir anonim şirkette azınlık pay sahipleri, şirketin belirli olaylarının aydınlatılması için özel denetçi atanmasını istemektedir. Genel kurul talebi reddetmiştir.\n\nTTK'ya göre özel denetimle ilgili aşağıdakilerden hangisi yanlıştır?",
        {
            'A': 'Pay sahibi özel denetim isteminde bulunabilir',
            'B': 'İstem önce genel kurula yöneltilir',
            'C': 'Özel denetçiyi yönetim kurulu atar',
            'D': 'Genel kurul reddederse azınlık mahkemeye başvurabilir',
            'E': 'Özel denetçi mahkemece atanabilir',
        },
        'C',
        'TTK md. 438-439: her pay sahibi, belirli olayların özel bir denetimle açıklığa kavuşturulmasını genel kuruldan isteyebilir. Talep reddedilirse, sermayenin kanunda öngörülen oranını temsil eden pay sahipleri mahkemeden özel denetçi atanmasını isteyebilir; yönetim kurulunun atama yetkisi yoktur.',
    ),
    # düzey 2
    '0048': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, kanunda veya esas sözleşmede daha ağır bir nisap öngörülmeyen hâllerde anonim şirket genel kurulu ilk toplantıda sermayenin en az ne kadarını karşılayan pay sahipleriyle toplanır?',
        {
            'A': 'Dörtte birini',
            'B': 'Üçte birini',
            'C': 'Yarısını',
            'D': 'Üçte ikisini',
            'E': 'Dörtte üçünü',
        },
        'A',
        'TTK md. 418/1: genel kurul, daha ağır nisap öngörülmemişse sermayenin en az DÖRTTE BİRİNİ karşılayan payların sahipleri veya temsilcileriyle toplanır; bu nisap toplantı süresince korunur. İlk toplantıda nisaba ulaşılamazsa ikinci toplantıda nisap ARANMAZ.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 418',
    ),
    # düzey 2
    '0049': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, borsaya kote edilmemiş nama yazılı payların devriyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Şirket, payı gerçek değeriyle almayı önererek onayı reddedebilir',
            'B': 'Nama yazılı pay senedi, ciro ve zilyetliğin geçirilmesiyle devredilebilir',
            'C': 'Aksi öngörülmedikçe paylar, sınırlandırma olmaksızın devredilebilir',
            'D': 'Bedeli tamamen ödenmemiş payın satışı, şirketin onayına bağlıdır',
            'E': 'Esas sözleşme, Kanun’daki devredilebilirlik şartlarını ağırlaştırabilir',
        },
        'E',
        'TTK md. 493/7: esas sözleşme devredilebilirlik şartlarını AĞIRLAŞTIRAMAZ. Nama yazılı paylar kural olarak sınırlandırmaya bağlı olmadan devredilebilir; devir, ciro edilmiş senedin zilyetliğinin geçirilmesiyle yapılabilir (md. 490). Bedeli tamamen ödenmemiş payın hukuki işlemle devri şirketin onayına bağlıdır (md. 491/1). Devir onaya bağlanmışsa şirket, önemli bir sebep göstererek veya payları gerçek değeriyle almayı önererek onayı reddedebilir (md. 493/1).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 490, 491, 493',
    ),
    # düzey 2
    '0050': patch(
        'Anonim şirkette yönetim kurulu üyeliği incelenmektedir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Üyeler genel kurulca seçilir',
            'B': 'Tüzel kişi adına bir gerçek kişi tescil ve ilan edilir',
            'C': 'Yönetim kurulu bir veya daha fazla kişiden oluşur',
            'D': 'Tüzel kişiler yönetim kuruluna üye seçilebilir',
            'E': 'Yönetim kurulu üyesinin pay sahibi olması zorunludur',
        },
        'E',
        'TTK md. 359: yönetim kurulu üyelerinin PAY SAHİBİ OLMASI ŞART DEĞİLDİR; tüzel kişiler de üye seçilebilir.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0051': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, payları borsada işlem görmeyen bir anonim şirkette aşağıdaki esas sözleşme değişikliklerinden hangisi, sermayenin tümünü oluşturan pay sahiplerinin oybirliğini gerektirir?',
        {
            'A': 'Şirketin ticaret unvanının değiştirilmesi',
            'B': 'Nama yazılı payların devrinin sınırlandırılması',
            'C': 'İşletme konusunun tamamen değiştirilmesi',
            'D': 'Şirket merkezinin yurt dışına taşınması',
            'E': 'İmtiyazlı pay oluşturulması',
        },
        'D',
        'TTK md. 421/2: merkezin YURT DIŞINA TAŞINMASI ile bilanço zararlarını kapatmak için yükümlülük koyan kararlar sermayenin TÜMÜNÜN oybirliğini gerektirir. İşletme konusunun tamamen değiştirilmesi, imtiyazlı pay oluşturulması ve nama yazılı pay devrinin sınırlandırılması yüzde yetmiş beş (md. 421/3), unvan değişikliği genel nisaba (md. 421/1) tabidir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 421',
    ),
    # düzey 2
    '0052': patch(
        'Halka açık olmayan bir anonim şirketin genel kurulunda, sermayenin onda birine sahip pay sahipleri ilk kez finansal tabloların müzakeresinin ertelenmesini istemiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'İstem, sermayenin beşte birine sahip olunmadığı için reddedilir',
            'B': 'Görüşme, yalnız yönetim kurulunun onayıyla üç ay sonraya bırakılabilir',
            'C': 'Görüşme, toplantı başkanının kararıyla bir ay sonraya bırakılır',
            'D': 'Görüşme, ancak genel kurul çoğunlukla karar verirse bir ay sonraya bırakılır',
            'E': 'Görüşme, asliye ticaret mahkemesi karar verirse bir ay sonraya bırakılır',
        },
        'C',
        'TTK md. 420/1: sermayenin ONDA BİRİNE (halka açık şirkette yirmide birine) sahip pay sahiplerinin istemiyle finansal tabloların müzakeresi, genel kurulun karar almasına GEREK OLMAKSIZIN toplantı BAŞKANININ kararıyla BİR AY sonraya bırakılır. İkinci erteleme ek koşula bağlıdır (md. 420/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 420',
    ),
    # düzey 0
    '0053': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, anonim şirketin kanunen gerekli organları aşağıdakilerden hangisinde birlikte ve doğru verilmiştir?',
        {
            'A': 'Yönetim kurulu ve denetim komitesi',
            'B': 'Genel kurul, yönetim kurulu ve denetçi',
            'C': 'Genel kurul ve müdürler kurulu',
            'D': 'Yönetim kurulu ve tasfiye memurları',
            'E': 'Genel kurul ve yönetim kurulu',
        },
        'E',
        'Anonim şirketin zorunlu organları YÖNETİM KURULU (TTK md. 359) ve GENEL KURULDUR (md. 407). DENETÇİ 6102 sayılı TTK’da organ olarak düzenlenmemiştir; bağımsız denetim md. 397 ve devamındaki ayrı kurallara tabidir. Müdürler kurulu limited şirkete ilişkindir (md. 624).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 359, 397, 407',
    ),
    # düzey 0
    '0054': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, tasfiye hâlinde olmayan bir anonim şirkette borca batıklık durumunun mahkemeye bildirilmesi görevi hangi organa aittir?',
        {
            'A': 'Denetçi',
            'B': 'Genel kurul',
            'C': 'Pay sahipleri',
            'D': 'Yönetim kurulu',
            'E': 'Tasfiye memurları',
        },
        'D',
        'TTK md. 375/1-g ve 376/3: borca batıklık durumunun mahkemeye bildirilmesi YÖNETİM KURULUNUN devredilemez görevlerindendir. Tasfiye hâlinde ise borçların mevcuttan fazla olduğu anlaşılırsa bildirimi TASFİYE MEMURLARI yapar (md. 542/1-c).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 375, 376, 542',
    ),
    # düzey 1
    '0055': patch(
        'Bir anonim şirkette genel kurul toplantısına çağrı yapılmamış ancak tüm pay sahipleri hazır bulunmuştur. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Çağrısız toplantı ancak mahkeme izniyle yapılabilir',
            'B': 'Çağrısız toplantı tek pay sahipli şirketlere özgüdür',
            'C': 'Çağrısız toplantıda bilgilendirme yapılabilir, bağlayıcı karar alınamaz',
            'D': 'Çağrı usulüne uyulmadan genel kurul toplanamaz ve karar alamaz',
            'E': 'Pay sahiplerinin tamamı hazırsa ve itiraz olmazsa çağrısız genel kurul yapılabilir',
        },
        'E',
        'TTK md. 416: bütün payların sahipleri veya temsilcileri, aralarından biri itirazda bulunmadığı takdirde genel kurula ÇAĞRI USULÜNE UYULMAKSIZIN katılabilir ve gündeme dâhil konularda karar alabilir (çağrısız genel kurul).',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 1
    '0056': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, halka açık bir anonim şirkette, esas sözleşmede daha düşük bir oran öngörülmemişse, genel kurulun toplantıya çağrılmasını isteyebilecek pay sahipleri sermayenin en az ne kadarını oluşturmalıdır?',
        {
            'A': 'Dörtte birini',
            'B': 'Yirmide birini',
            'C': 'Üçte birini',
            'D': 'Beşte birini',
            'E': 'Onda birini',
        },
        'B',
        'TTK md. 411/1: genel kurulun toplantıya çağrılmasını, sermayenin en az onda birini, HALKA AÇIK şirketlerde ise YİRMİDE BİRİNİ oluşturan pay sahipleri isteyebilir. Esas sözleşmeyle bu hak daha az paya sahip olanlara da tanınabilir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 411',
    ),
    # düzey 1
    '0057': patch(
        'Bir anonim şirkette pay sahibinin genel kurul kararına karşı iptal davası açma süresi aşağıdakilerden hangisidir?',
        {
            'A': 'Süre öngörülmemiştir',
            'B': 'Karar tarihinden itibaren altı ay',
            'C': 'Karar tarihinden itibaren bir yıl',
            'D': 'Karar tarihinden itibaren bir ay',
            'E': 'Karar tarihinden itibaren üç ay',
        },
        'E',
        'TTK md. 445: iptal davası, karar tarihinden itibaren ÜÇ AY içinde açılır.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 3
    '0058': patch(
        'Halka açık olmayan bir anonim şirkette azlık haklarıyla ilgili aşağıdaki ifadeler verilmiştir.\n\nI. Azlık, istediği konunun genel kurul gündemine konulmasını isteyebilir.\nII. Çağrı istemi noter aracılığıyla yapılır.\nIII. Azlık için aranan oran, sermayenin en az yirmide biridir.\nIV. Azlık, finansal tabloların görüşülmesinin ertelenmesini isteyemez.\n\n6102 sayılı Türk Ticaret Kanunu’na göre, bu ifadelerden hangileri yanlıştır?',
        {
            'A': 'I ve II',
            'B': 'Yalnız III',
            'C': 'I, III ve IV',
            'D': 'III ve IV',
            'E': 'II ve III',
        },
        'D',
        'III YANLIŞTIR: halka açık olmayan şirkette oran en az ONDA BİRDİR; yirmide bir halka açık şirketler için geçerlidir (TTK md. 411/1). IV YANLIŞTIR: finansal tabloların görüşülmesi, sermayenin onda birine sahip pay sahiplerinin istemi üzerine bir ay sonraya bırakılır (md. 420/1). I (md. 411/1) ve II (md. 411/3) doğrudur.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 411, 420',
    ),
    # düzey 2
    '0059': patch(
        'Anonim şirkette sermaye artırımı ve azaltımı ile ilgili aşağıdaki ifadeler verilmiştir.\n\nI. Kayıtlı sermaye sisteminde yönetim kurulu, esas sözleşmedeki tavan içinde artırım kararı alabilir.\nII. Zararları kapatma amacı taşımayan sermaye azaltımında alacaklılara çağrı yapılır.\nIII. Rüçhan hakkı, haklı bir sebep bulunmasa da genel kurul kararıyla kaldırılabilir.\n\n6102 sayılı Türk Ticaret Kanunu’na göre, bu ifadelerden hangileri doğrudur?',
        {
            'A': 'I ve II',
            'B': 'Yalnız I',
            'C': 'II ve III',
            'D': 'I ve III',
            'E': 'I, II ve III',
        },
        'A',
        'I doğrudur (TTK md. 460/1). II doğrudur (md. 474); yalnız zararlardan doğan bilanço açığını kapatmak için yapılan azaltımda çağrıdan vazgeçilebilir. III YANLIŞTIR: rüçhan hakkı ancak HAKLI SEBEP varsa sınırlandırılabilir veya kaldırılabilir. Kararı esas sermayenin en az yüzde altmışının olumlu oyuyla genel kurul, kayıtlı sermayede ise esas sözleşmeyle yetkilendirilmiş yönetim kurulu alır (md. 460/4, 461/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 460, 461, 474',
    ),
    # düzey 2
    '0060': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi anonim şirket genel kurul kararının iptali için dava açabilecekler arasında sayılmamıştır?',
        {
            'A': 'Yönetim kurulu',
            'B': 'Usulsüz çağrının kararın alınmasında etkili olduğunu ileri süren pay sahibi',
            'C': 'Şirketten alacaklı olan üçüncü kişi',
            'D': 'Karara olumsuz oy verip muhalefetini tutanağa geçirten pay sahibi',
            'E': 'Kararın yerine getirilmesi kişisel sorumluluğuna yol açacak yönetim kurulu üyesi',
        },
        'C',
        'TTK md. 446: iptal davasını muhalefetini TUTANAĞA GEÇİRTEN pay sahibi, çağrı ve benzeri aykırılıkların kararda etkili olduğunu ileri süren pay sahibi, YÖNETİM KURULU ve karar yerine getirilirse kişisel sorumluluğu doğacak yönetim kurulu üyesi açabilir. ALACAKLILAR sayılmamıştır.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 446',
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
    print(f"1 paket / {len(PATCHES)} soru ('Anonim Sirket' yapisal kalibrasyon) iki repoda dogrulandi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
