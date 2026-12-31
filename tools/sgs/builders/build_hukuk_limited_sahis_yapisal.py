#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Limited ve Sahis Sirketleri — YAPISAL kalibrasyon (kalip kok -> kural uygulamasi).

Hukuk ailesi yapisal kalibrasyon turu. Paketin 60 sorusunun TAMAMI yeniden
yazildi. tools/sgs/yapisal_pipeline.py ile uretildi.

    olcut                gercek   once   sonra
    medyan kok              257     91     244
    olumsuz kok           %41,5     %0     %43
    onculu                %14,3    %10     %12
    kor ogrenci            <=%30    %22       —
    boy (uzun/kisa)           —  20/18    14/6

Mevcut paketin 60 kokunun neredeyse tamami '... bakimindan asagidakilerden
hangisi dogrudur?' kalibiydi; tanim ezberi oluyordu. Konu uc sirket turunu
birlikte olcuyor: limited (md. 573-644), kollektif (md. 211-303), adi ve
sermayesi paylara bolunmus komandit (md. 304-328, 564-572), ayrica adi
sirket (TBK md. 620 vd.). Ayirt edici noktalar: sorumlulugun niteligi
(sinirli <-> sinirsiz <-> ikinci derecede), ortak olabilecek kisiler,
yonetim ve temsil, rekabet yasagi, pay devri ve gecis, cikma-cikarma,
kamu borclarindan sorumluluk (6183 sayili Kanun md. 35).

UC BOY TURU gerekti: (1) ilk tasarim en-uzun 13/60 ile gecti ama olumsuz
kok %5'te kaldi; (2) 23 soru 'hangisi yanlistir' kalibina cevrilince dogru
sik (yanlis ifade) sistematik olarak EN KISA kaldi ve audit FATAL verdi
(%38, 'en kisayi sec'); (3) 16 dogru sik gercek icerikle genisletilince bu
kez en-uzun 28/60'a firladi. Cozum: dogru sik kisaltilmadan her soruda BIR
celdiriciye gercek icerik eklendi. Onculu sorularda 'I ve II' her secici
kumesinin en kisasi oldugundan dogru secici Yalniz III / II ve III /
I ve III arasinda dagitildi.

IKI KAPI: §5 boy (beraberlik + oncul secicileri DAHIL) · §1 bilissel duzey
(60'lik pakette duzey 0 <=6, duzey 0+1 <=24, duzey 2 >=24, duzey 3 >=12).

Dayanak: TTK md. 127, 133, 180-181, 211-303, 304-328, 355, 482-483, 553, 564-572, 573-644 · 6183 sayili Kanun md. 35 · TBK md. 620-645.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
APP_ROOT = ROOT.parent / "smmm_sgs_pratik" / "assets"
RELATIVE_PATH = "content/ticaret_hukuku/limited_sahis_sirketleri.json"
STYLE_REF = "SGS Hukuk (gercek sinav yapisina kalibre: olay + kural uygulamasi)"
ONEK = "ltd-gen-"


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
        'İki ortakla kurulacak bir limited şirkette ortaklardan biri sermaye olarak şirkete vereceği pazarlama hizmetini, diğeri ise üzerinde sınırlı ayni hak, haciz veya tedbir bulunmayan bir taşınmazını koymak istemektedir. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Üzerinde sınırlı ayni hak, haciz veya tedbir bulunmayan taşınmaz ayni sermaye olarak konulabilir',
            'B': 'Ortak sayısı sonradan bire düşerse müdürler bu durumu tescil ve ilan ettirir',
            'C': 'Limited şirket tek ortakla da kurulabilir',
            'D': 'Kişisel emek ve ticari itibar limited şirkete sermaye olarak konulabilir',
            'E': 'Ayni sermayeye biçilen değer, mahkemece atanan bilirkişi raporuyla belirlenir',
        },
        'D',
        'TTK md. 581: HİZMET EDİMLERİ, KİŞİSEL EMEK ve TİCARİ İTİBAR limited şirkete sermaye olarak konulamaz; üzerinde sınırlı ayni hak, haciz veya tedbir bulunmayan taşınmaz konulabilir. Şirket bir veya daha çok kişiyle kurulabilir (md. 573). Ortak sayısı bire düşerse müdürler durumu tescil ve ilan ettirir (md. 574/2). Ayni sermayeye mahkemece atanan bilirkişiler değer biçer (md. 343, 578).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 343, 573, 574, 578, 581',
    ),
    # düzey 2
    '0002': patch(
        'Bir limited şirketin ortak sayısı, ardı ardına yapılan pay devirleri sonucunda kanunun izin verdiği üst sınırı aşmıştır. Müdür, durumun şirket üzerindeki etkisini değerlendirmektedir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Limited şirkette ortak sayısı bakımından kanunda bir üst sınır öngörülmüştür',
            'B': 'Sınırın aşılması hâlinde durumun kanuna uygun hâle getirilmesi gerekir',
            'C': 'Şirket, ortak sayısını sınıra çekmek yerine tür değiştirme yoluna da gidebilir',
            'D': 'Ortak sayısının üst sınırı aşması şirketin infisahı sonucunu kendiliğinden doğurur',
            'E': 'Ortak sayısının bire düşmesi şirketi sona erdirmez, bu durum tescil ve ilan edilir',
        },
        'D',
        'TTK md. 574 uyarınca ortak sayısı elliyi aşamaz; sınırın aşılması durumun kanuna uygun hâle getirilmesini gerektirir, kendiliğinden infisah sonucu doğurmaz.',
    ),
    # düzey 3
    '0003': patch(
        'Bir limited şirket vergi borcunu ödeyememiş, borç şirketin malvarlığından kısmen tahsil edilememiştir. Vergi dairesi kalan tutar için ortaklara başvurmuştur. Ortaklardan biri, sorumluluğunun yalnızca taahhüt ettiği sermaye payıyla sınırlı olduğunu ileri sürmektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Ortak, tahsil edilemeyen kamu alacağından sermaye payı oranında doğrudan sorumludur',
            'B': 'Kamu alacağı yalnızca şirket tüzel kişiliğinden istenebilir, takip başka kişiye yöneltilemez',
            'C': 'Ortağın özel hukuktan doğan sorumluluk sınırı kamu alacakları bakımından da geçerlidir',
            'D': 'Ortak, kamu alacağının tamamından diğer ortaklarla birlikte müteselsilen sorumludur',
            'E': 'Kamu alacağından yalnızca kanuni temsilci sorumlu olur, ortaklara hiç başvurulamaz',
        },
        'A',
        "6183 sayılı Kanun md. 35 uyarınca limited şirket ortakları, şirketten tamamen veya kısmen tahsil edilemeyen kamu alacağından sermaye hisseleri oranında doğrudan doğruya sorumludur. Bu, TTK md. 602'deki sınırlı sorumluluk kuralının kamu alacakları bakımından istisnasıdır.",
    ),
    # düzey 2
    '0004': patch(
        'Bir limited şirketin şirket sözleşmesinde ortakların, esas sermaye payı dışında belirli koşullarda şirkete ödeme yapmakla ve belirli bir malı teslim etmekle yükümlü olduğu öngörülmüştür. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Ek ödeme yükümlülüğü şirket sözleşmesiyle öngörülebilen bir yükümlülüktür',
            'B': 'Bu yükümlülükleri öngören sözleşme değişikliği tüm ortakların onayını gerektirir',
            'C': 'Bu yükümlülükler ancak şirketin iflasına karar verilmesinden sonra istenebilir',
            'D': 'Yan edim yükümlülüğü de şirket sözleşmesiyle ortaklara yüklenebilir',
            'E': 'Ek ödeme yükümlülüğü esas sermaye payına bağlı olarak belirlenir ve paya bağlı kalır',
        },
        'C',
        'TTK md. 603, 606 ve 607 uyarınca ek ödeme ve yan edim yükümlülükleri şirket sözleşmesiyle öngörülür; muaccel olmaları iflasa bağlı değildir, sermaye kaybı ve benzeri hâllerde de istenir.',
    ),
    # düzey 2
    '0005': patch(
        'Bir limited şirkette ortak, sermaye koyma borcunu süresinde yerine getirmemiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Temerrüt faizi, ancak ortağa ihtar çekildikten sonra istenebilir',
            'B': 'Şirket, uğradığı zararın tazminini de isteyebilir',
            'C': 'Sözleşme cezası, şirket sözleşmesinde öngörülmüşse istenebilir',
            'D': 'Ortak, ihtara rağmen ödemezse payından yoksun bırakılabilir',
            'E': 'Iskat ihtarında ortağa ödeme için bir aylık süre verilir',
        },
        'A',
        'TTK md. 585: sermaye borcunu ifa etmemenin sonuçlarında anonim şirket hükümleri limited şirkete kıyasen uygulanır. Süresinde ödemeyen ortak İHTARA GEREK OLMAKSIZIN temerrüt faizi öder (md. 482/1). Iskat ve sözleşme cezası içinse bir ay süre veren ihtar gerekir (md. 483/1); şirketin tazminat hakkı saklıdır (md. 482/4).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 482, 483, 585',
    ),
    # düzey 2
    '0006': patch(
        'Bir limited şirketin kuruluş işlemleri tamamlanmış, şirket sözleşmesi imzalanmış ancak ticaret siciline tescil henüz yapılmamışken şirket adına üçüncü kişiyle sözleşme imzalanmıştır. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Şirket, sözleşmenin imzalandığı anda tüzel kişilik kazanmış sayılır',
            'B': 'Limited şirket ticaret siciline tescille tüzel kişilik kazanır',
            'C': 'Tescilden önce şirket adına işlem yapanlar birden çoksa müteselsilen sorumlu olur',
            'D': 'Tescilden önce şirket adına işlem yapanlar bu işlemlerden kişisel olarak sorumlu olur',
            'E': 'Kurulacak şirket adına yapıldığı açıkça bildirilen işlem süresinde kabul edilirse yalnız şirket sorumlu olur',
        },
        'A',
        'TTK md. 588: limited şirket TİCARET SİCİLİNE TESCİL ile tüzel kişilik kazanır. Tescilden önce şirket adına işlem yapanlar şahsen ve müteselsilen sorumludur (md. 588/3). İşlemin kurulacak şirket adına yapıldığı açıkça bildirilmiş ve şirket tescili izleyen ÜÇ AY içinde kabul etmişse yalnız şirket sorumlu olur (md. 588/4).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 588',
    ),
    # düzey 3
    '0007': patch(
        'Bir limited şirket ortağı, esas sermaye payını şirket dışından bir kişiye devretmek üzere yazılı sözleşme yapmış, imzaları notere onaylatmıştır. Şirket sözleşmesinde devir konusunda özel bir hüküm yoktur. Genel kurul devri onaylamamıştır. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Devir, pay defterine kaydedildiği anda genel kurul kararına gerek kalmadan tamamlanır',
            'B': 'Genel kurulun onayı yalnızca ortaklar arası devirlerde arandığından devir geçerli sayılır',
            'C': 'Devir sözleşmesi yazılı yapılıp imzalar noterce onaylandığından devir, genel kurulun onayı aranmaksızın geçerli olur',
            'D': 'Şirket sözleşmesinde aksi öngörülmediğinden devir genel kurulun onayına bağlıdır ve onay verilmediğinden hüküm doğurmaz',
            'E': 'Genel kurul devri ancak haklı bir sebep göstererek reddedebileceğinden ret kararı geçersizdir',
        },
        'D',
        'TTK md. 595 uyarınca esas sermaye payının devri yazılı şekle ve imzaların noterce onaylanmasına bağlıdır; şirket sözleşmesinde aksi öngörülmedikçe devir genel kurulun onayıyla geçerli olur ve genel kurul sebep göstermeksizin onayı reddedebilir.',
    ),
    # düzey 2
    '0008': patch(
        'Bir limited şirket ortağı esas sermaye payını devretmiş, devrin onaylanması için şirkete başvurmuş, genel kurul başvuru üzerine hiçbir karar almamıştır. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Onaydan sonra devir, ortaklar listesine ve pay defterine işlenerek tescil ettirilir',
            'B': 'Genel kurulun karar almaması devri kesin olarak hükümsüz kılar',
            'C': 'Devrin geçerliliği kural olarak genel kurulun onayına bağlıdır',
            'D': 'Başvurudan itibaren üç ay içinde reddedilmeyen devre onay verilmiş sayılır',
            'E': 'Devir sözleşmesinin yazılı yapılması ve imzaların noterce onaylanması gerekir',
        },
        'B',
        'TTK md. 595 uyarınca genel kurul başvurudan itibaren üç ay içinde reddetmezse onay verilmiş sayılır; sessiz kalma ret değil zımnî onay sonucu doğurur.',
    ),
    # düzey 3
    '0009': patch(
        'Bir limited şirket ortağının ölümü üzerine esas sermaye payı mirasçılarına geçmiştir. Şirket, mirasçıları ortak olarak kabul etmek istememektedir. Şirket sözleşmesinde konuya ilişkin özel bir hüküm yoktur. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Mirasçıların ortak sıfatı kazanması ancak genel kurulun oybirliğiyle onayına bağlıdır',
            'B': 'Şirket, gerçek değeri önermeksizin ve süreye bağlı olmaksızın geçişi reddedebilir',
            'C': 'Şirketin ret hakkı yalnızca icra yoluyla yapılan devirlerde kullanılabilir, mirasta kullanılamaz',
            'D': 'Şirket, payları gerçek değeri üzerinden devralmayı önererek geçişi, iktisabı öğrenmesinden itibaren üç ay içinde reddedebilir',
            'E': 'Miras yoluyla geçişte şirkete tanınmış bir ret hakkı bulunmadığından mirasçılar payı edinmekle kendiliğinden ortak sıfatı kazanır',
        },
        'D',
        'TTK md. 596 uyarınca miras, eşler arasındaki mal rejimi ve icra yoluyla geçişlerde haklar ve borçlar genel kurulun onayı aranmaksızın iktisap edene geçer; ancak şirket, payları gerçek değeri üzerinden devralmayı önermek koşuluyla, iktisabı öğrenmesinden itibaren üç ay içinde geçişi onaylamayı reddedebilir.',
    ),
    # düzey 2
    '0010': patch(
        'Bir limited şirketin kurucu ortağı, bedeli tamamen ödenmemiş esas sermaye payını usulüne uygun biçimde devretmiş ve devralan pay defterine kaydedilmiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Devreden, şirket sonradan iflas etse de ödenmemiş bedelden sorumlu tutulamaz',
            'B': 'Bu konuda anonim şirkete ilişkin hükümler kıyasen uygulanır',
            'C': 'Devralan, kalan pay bedelini şirkete ödemekle yükümlü olur',
            'D': 'Devralan, kalan bedeli ödemezse paydan doğan haklarından yoksun bırakılabilir',
            'E': 'Bedelin tamamen ödenmemiş olması, payın devrine tek başına engel değildir',
        },
        'A',
        'TTK md. 585: bedeli tamamen ödenmemiş payların devrinde anonim şirket hükümleri kıyasen uygulanır. Pay defterine kaydedilen DEVRALAN kalan bedeli ödemekle yükümlüdür (md. 501/1). Kuruluşta taahhütte bulunan DEVREDENDEN ise, kuruluştan itibaren İKİ YIL içinde şirket iflas etmiş VE devralan haklarından yoksun bırakılmışsa ödenmemiş bedel istenebilir (md. 501/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 482, 501, 585',
    ),
    # düzey 2
    '0011': patch(
        'Bir limited şirketin şirket sözleşmesinde, esas sermaye payının devrinin tümüyle yasaklandığı yazılıdır. Bir ortak bu hükmün geçersiz olduğunu, kanunun devri yalnızca onaya bağladığını ileri sürmektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Esas sermaye payının devri kanunen serbest bırakıldığından sözleşmeye konulan yasaklama hükmü kesin olarak geçersiz sayılır',
            'B': 'Şirket sözleşmesiyle pay devri yasaklanabilir; bu hâlde ortağa haklı sebeple çıkma yolu açık kalır',
            'C': 'Devir ancak genel kurulun onayına bağlanabilir, tümüyle yasaklanması mümkün değildir',
            'D': 'Yasaklama hükmü yalnızca ortaklar arası devirler bakımından sonuç doğurabilir',
            'E': 'Yasaklama hükmü geçerli olmakla birlikte ortağın çıkma hakkını da ortadan kaldırır',
        },
        'B',
        'TTK md. 577 ve 595 uyarınca şirket sözleşmesiyle esas sermaye payının devri yasaklanabilir; bu durumda ortağa haklı sebeple çıkma yolu açık kalır.',
    ),
    # düzey 3
    '0012': patch(
        'Bir limited şirket genel kurulunda şirket merkezinin başka bir ile taşınması, şirket sözleşmesinin değiştirilmesi ve şirket işletme konusunun genişletilmesi görüşülecektir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Şirket sözleşmesinin değiştirilmesi kural olarak genel kurulun yetkisindedir',
            'B': 'Şirket merkezinin değiştirilmesi kanunda sayılan önemli kararlar arasında yer alır',
            'C': 'Ağırlaştırılmış yeter sayı gerektiren kararlarda sermayenin salt çoğunluğu da aranır',
            'D': 'İşletme konusunun değiştirilmesi ağırlaştırılmış yeter sayıya tabi bir karardır',
            'E': 'Şirket merkezinin değiştirilmesi temsil edilen oyların salt çoğunluğuyla kararlaştırılır',
        },
        'E',
        'TTK md. 621/1 uyarınca işletme konusunun değiştirilmesi (a) ve şirket merkezinin değiştirilmesi (f), temsil edilen oyların en az üçte ikisinin ve oy hakkı bulunan esas sermayenin tamamının salt çoğunluğunun bir arada bulunmasını gerektiren önemli kararlardandır; salt çoğunluk yeterli değildir.',
    ),
    # düzey 2
    '0013': patch(
        'Bir limited şirket ortağı, oy hakkının ortak sayısına göre eşit dağıtılması gerektiğini, kendisinin payı küçük olsa da diğer ortaklarla aynı sayıda oy kullanması gerektiğini ileri sürmektedir. Şirket sözleşmesinde konuya ilişkin özel hüküm yoktur. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Oy hakkının hesabında ödenmiş sermaye değil taahhüt edilen toplam sermaye esas alınır',
            'B': 'Limited şirkette ortaklık kişisel unsura dayandığından her ortak, pay tutarına bakılmaksızın eşit sayıda oy hakkına sahiptir',
            'C': 'Oy hakkı yalnızca genel kurulun her toplantı için ayrıca alacağı kararla belirlenebilir',
            'D': 'Oy hakkı, ortağın şirkette geçirdiği süre esas alınarak müdürler tarafından belirlenir',
            'E': 'Şirket sözleşmesinde özel hüküm bulunmadığından oy hakkı esas sermaye paylarının itibarî değerine göre hesaplanır',
        },
        'E',
        'TTK md. 618 uyarınca ortakların oy hakkı esas sermaye paylarının itibarî değerine göre hesaplanır; şirket sözleşmesiyle oyda imtiyaz öngörülmesi ayrık bir düzenlemedir.',
    ),
    # düzey 3
    '0014': patch(
        'Bir limited şirkette müdür aynı zamanda ortaktır. Genel kurul gündeminde müdürlerin ibrası ile şirketin bir üçüncü kişiye karşı açacağı davanın görüşülmesi bulunmaktadır. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Müdür sıfatı taşıyan ortak, kendi ibrası oylamasında oyunu serbestçe kullanabilir',
            'B': 'Ortakların oy hakkı kural olarak esas sermaye paylarının itibarî değerine göre hesaplanır',
            'C': 'Bir ortağın rekabet yasağına aykırı faaliyetini onaylayan kararda ilgili ortak oy kullanamaz',
            'D': 'Müdür, şirketin üçüncü kişiye açacağı davanın görüşüldüğü maddede ortak sıfatıyla oy kullanabilir',
            'E': 'Şirket yönetiminde görevli ortaklar müdürlerin ibrası oylamasında oy kullanamaz',
        },
        'A',
        'TTK md. 619/1: herhangi bir şekilde şirket yönetimine katılmış bulunanlar, müdürlerin İBRASINA ilişkin kararlarda oy kullanamaz. Ortak ayrıca kendi payının şirketçe iktisabında ve bağlılık yükümüne ya da rekabet yasağına aykırı faaliyetinin onaylanmasında oy kullanamaz (md. 619/2-3); üçüncü kişiye dava açılması bu hâllerden değildir. Oy hakkı kural olarak payların itibarî değerine göre hesaplanır (md. 618).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 618, 619',
    ),
    # düzey 2
    '0015': patch(
        'Bir limited şirkette tüm ortaklar hazır bulunmuş ve itiraz edilmeksizin toplantı yapılmasına karar verilmiştir. Çağrı usulüne uyulmamıştır. Ortaklardan biri sonradan kararların geçersiz olduğunu ileri sürmektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Tüm ortaklar hazır bulunup itiraz edilmediğinden çağrı usulüne uyulmaksızın toplanılıp karar alınabilir',
            'B': 'Çağrı usulüne uyulmadığı için toplantıda alınan kararlar kesin olarak hükümsüz sayılır',
            'C': 'Çağrısız toplantıda karar alınabilmesi için ayrıca müdürlerin yazılı onayı gerekir',
            'D': 'Çağrısız toplantıda yalnızca gündem belirlenebilir, esasa ilişkin karar alınamaz',
            'E': 'Çağrısız yapılan toplantıda alınan kararların geçerliliği, usulüne uygun çağrılacak yeni bir toplantıda onaylanmasına bağlıdır',
        },
        'A',
        'TTK md. 617 yollamasıyla md. 416 uyarınca tüm ortakların hazır bulunduğu ve itiraz edilmediği toplantılarda çağrı usulüne uyulmaksızın karar alınabilir.',
    ),
    # düzey 3
    '0016': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, limited şirkette müdürlerle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Ortak, haklı sebeple müdürün yetkisinin kaldırılmasını mahkemeden isteyebilir',
            'B': 'Müdürlerin tümü üçüncü kişilerden atanıp ortaklar yönetimin dışında bırakılabilir',
            'C': 'Diğer ortakların tümü yazılı izin verirse müdür, şirketle rekabet edebilir',
            'D': 'Ortak olmayan bir kişiye müdürlük görevi verilebilir',
            'E': 'Tüzel kişi müdür, görevi yerine getirecek bir gerçek kişiyi belirler',
        },
        'B',
        'TTK md. 623/1: yönetim ve temsil üçüncü kişilere verilebilir; ancak EN AZINDAN BİR ORTAĞIN şirketi yönetim hakkının ve temsil yetkisinin bulunması GEREKİR. Müdür tüzel kişiyse görevi yerine getirecek gerçek kişiyi belirler (md. 623/2). Müdürün rekabeti, sözleşmede aksi yoksa diğer tüm ortakların yazılı iznine bağlıdır (md. 626/2). Her ortak haklı sebeple yetkinin kaldırılmasını mahkemeden isteyebilir (md. 630/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 623, 626, 630',
    ),
    # düzey 2
    '0017': patch(
        'Bir limited şirkette müdür, ortakların onayını almaksızın şirketin işletme konusuna giren bir işi kendi hesabına yapmıştır. Müdür, kendisinin ortak olmadığını, bu nedenle rekabet yasağının kendisine uygulanamayacağını savunmaktadır. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Rekabet yasağı ortaklık sıfatına bağlı olduğundan, dışarıdan atanan müdür şirketle rekabet eden işi serbestçe yapabilir',
            'B': 'Müdürün rekabet yasağına aykırılığı yalnızca görevden alma sebebi sayılır, başka sonuç doğurmaz',
            'C': 'Rekabet yasağı müdürler bakımından ancak görevin sona ermesinden sonra işlerlik kazanır',
            'D': 'Rekabet yasağının doğması için şirket sözleşmesinde açık hüküm bulunması gerekir',
            'E': 'Rekabet yasağı müdür sıfatına bağlı olduğundan, ortak olmayan müdür de ortakların onayı olmadıkça bu işi yapamaz',
        },
        'E',
        'TTK md. 626 uyarınca müdürler, ortakların onayı olmaksızın şirketle rekabet eden faaliyette bulunamaz; yasak müdür sıfatına bağlıdır, ortaklıktan bağımsızdır.',
    ),
    # düzey 2
    '0018': patch(
        'Bir limited şirkette müdürün şirkete ağır zarar veren işlemleri belirlenmiş, ortaklardan biri genel kurulu beklemeksizin harekete geçmek istemektedir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Müdürün kusurlu davranışı ayrıca sorumluluk davasına da konu edilebilir',
            'B': 'Genel kurul, müdürü görevden alma yetkisini her zaman kullanabilir',
            'C': 'Müdürün yönetim hakkı yalnızca genel kurul kararıyla kaldırılabilir',
            'D': 'Her ortak, haklı sebeplerin varlığında mahkemeye başvurabilir',
            'E': 'Mahkeme yönetim hakkını ve temsil yetkisini kaldırabileceği gibi sınırlandırabilir',
        },
        'C',
        'TTK md. 630 uyarınca her ortak haklı sebeplerin varlığında yöneticinin yönetim hakkının ve temsil yetkisinin kaldırılmasını mahkemeden isteyebilir.',
    ),
    # düzey 3
    '0019': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, borca batık bir limited şirkette durumun mahkemeye bildirilmesiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Bildirim, ancak bir alacaklının istemi üzerine yapılır',
            'B': 'Bildirim, müdürlerin devredemeyeceği görevlerdendir',
            'C': 'Bildirim, şirketi denetleyen denetçinin görevidir',
            'D': 'Bildirim, sermayenin onda birine sahip ortaklarca yapılır',
            'E': 'Bildirim yetkisi, yalnız genel kurula tanınmıştır',
        },
        'B',
        'TTK md. 625/1-h: şirketin borca batık olması hâlinde durumun mahkemeye bildirilmesi, MÜDÜRLERİN devredemeyeceği ve vazgeçemeyeceği görevlerdendir. md. 633: esas sermayenin kaybı ve borca batıklıkta anonim şirket hükümleri kıyasen uygulanır; bu nedenle md. 376/3’teki ara bilanço ve bildirim yükümü müdürlere düşer. Alacaklı istemi aranmaz.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 376, 625, 633',
    ),
    # düzey 2
    '0020': patch(
        'Bir limited şirketin müdürü, kanundan doğan bir yükümlülüğü kusuruyla ihlal etmiş ve şirket alacaklısı bundan zarar görmüştür. Müdür, yalnızca şirkete karşı sorumlu olduğunu ileri sürmektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Alacaklılar müdüre ancak şirketin iflasına karar verilmesinden sonra dava açabilir',
            'B': 'Müdür, yükümlülüğünü kusuruyla ihlal ettiğinden şirkete, ortaklara ve şirket alacaklılarına karşı sorumlu olur',
            'C': 'Müdürün sorumluluğu yalnızca şirket tüzel kişiliğine karşı doğar ve üçüncü kişiye yayılmaz',
            'D': 'Müdürün üçüncü kişilere karşı sorumluluğu ağır kusur ölçütüne bağlandığından, ancak kasten hareket ettiği hâllerde doğar',
            'E': 'Müdür, kusuru bulunsa dahi ancak genel kurul ibradan kaçınırsa sorumlu tutulabilir',
        },
        'B',
        'TTK md. 644 yollamasıyla md. 553 uyarınca müdürler, kanundan ve şirket sözleşmesinden doğan yükümlülüklerini kusurlarıyla ihlal ederlerse şirkete, pay sahiplerine ve şirket alacaklılarına karşı verdikleri zarardan sorumlu olur.',
    ),
    # düzey 2
    '0021': patch(
        'Bir limited şirket ortağı, şirketin ticari defterlerini incelemek ve müdürlerden bilgi almak istemiş; müdürler talebi ortağın pay oranının düşüklüğü gerekçesiyle reddetmiştir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Bilgi alma hakkı yalnızca sermayenin onda birini temsil eden ortaklara tanınmıştır',
            'B': 'Bilgi alma talebi haksız yere reddedilirse ortak genel kurula, oradan mahkemeye başvurabilir',
            'C': 'Ortağın pay oranı bilgi alma ve inceleme hakkının kullanılmasını etkilemez',
            'D': 'Bilgilerin şirketin zararına kullanılması tehlikesi varsa müdürler incelemeyi gerekli ölçüde engelleyebilir',
            'E': 'Her ortak, şirketin işleri ve hesapları hakkında bilgi verilmesini isteyebilir',
        },
        'A',
        'TTK md. 614: bilgi alma ve inceleme hakkı HER ORTAĞA tanınmıştır; sermaye payına bağlı bir eşik öngörülmemiştir. Müdürler, bilgilerin ŞİRKETİN ZARARINA kullanılması tehlikesi varsa bilgi alınmasını ve incelemeyi gerekli ölçüde engelleyebilir; ortağın başvurusu üzerine genel kurul karar verir, genel kurul haksız yere engellerse ortak mahkemeye başvurabilir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 614',
    ),
    # düzey 3
    '0022': patch(
        'Bir limited şirketin sözleşmesinde çıkma hakkı düzenlenmemiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, şirketten ayrılmak isteyen ortakla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Çıkma davası açabilmek için önce genel kurulun onayını almalıdır',
            'B': 'Haklı sebep varsa mahkemeden çıkmasına karar verilmesini isteyebilir',
            'C': 'Sözleşmede hüküm bulunmadığından ancak payını devrederek ayrılabilir',
            'D': 'Çıkma davası açabilmek için sermayenin onda birine sahip olmalıdır',
            'E': 'Haklı sebep bulunsa bile çıkmayı değil, yalnız şirketin feshini isteyebilir',
        },
        'B',
        'TTK md. 638/2: HER ORTAK, haklı sebeplerin varlığında şirketten çıkmasına karar verilmesi için dava açabilir. Bunun için sözleşmede hüküm, belirli bir sermaye oranı veya genel kurul onayı ARANMAZ. Sözleşme ayrıca çıkma hakkı tanıyabilir ve bunu şartlara bağlayabilir (md. 638/1). Haklı sebeple fesih davası ise ayrı bir yoldur (md. 636/3).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 636, 638',
    ),
    # düzey 2
    '0023': patch(
        'Beş ortaklı bir limited şirketin genel kurulu, bir ortağın şirketten çıkarılmasına karar vermiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Çıkarılan ortağın ayrılma akçesi isteme hakkı vardır',
            'B': 'Dava açma süresi, genel kurul kararının tarihinden başlar',
            'C': 'Çıkarma sebebi, şirket sözleşmesinde öngörülmüş olmalıdır',
            'D': 'Çıkarılan ortak, kararın iptali için üç ay içinde dava açabilir',
            'E': 'Karar, önemli kararlar için aranan ağırlaştırılmış nisapla alınır',
        },
        'B',
        'TTK md. 640: genel kurul ancak şirket sözleşmesinde ÖNGÖRÜLEN sebeplerle ortağı çıkarabilir; ortak, kararın NOTER ARACILIĞIYLA KENDİSİNE BİLDİRİLMESİNDEN itibaren üç ay içinde iptal davası açabilir. Karar, md. 621/1-h’deki nisapla (temsil edilen oyların en az üçte ikisi ve oy hakkı bulunan esas sermayenin tamamının salt çoğunluğu) alınır. Ayrılan ortak ayrılma akçesi isteyebilir (md. 641).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 621, 640, 641',
    ),
    # düzey 3
    '0024': patch(
        'Bir limited şirkette ortaklardan biri, kişisel alacaklıları tarafından takip edilmekte ve alacaklılar payının paraya çevrilmesini istemektedir. Diğer ortaklar, limited şirkette payın haczedilemeyeceğini savunmaktadır. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Esas sermaye payı kişiye sıkı biçimde bağlı olduğundan haciz konusu yapılamaz',
            'B': 'Esas sermaye payının haczi mümkün olmakla birlikte paranın elde edilmesi için satış ancak şirketin tasfiyesinden sonra yapılabilir',
            'C': 'Ortağın alacaklıları yalnızca kâr payına başvurabilir, esas sermaye payına el atamaz',
            'D': 'Payın haczi için önce genel kurulun bu yönde onay vermiş olması gerekir',
            'E': 'Esas sermaye payı haczedilip icra yoluyla paraya çevrilebilir; şirketin gerçek değeri önererek reddetme hakkı saklıdır',
        },
        'E',
        'TTK md. 596 uyarınca limited şirkette ortağın esas sermaye payı haczedilip paraya çevrilebilir; icra yoluyla geçişte şirketin gerçek değeri önererek reddetme hakkı saklıdır.',
    ),
    # düzey 2
    '0025': patch(
        'Bir limited şirkette azınlıkta kalan ortaklar, şirketin sürdürülemez hâle geldiğini ileri sürerek sona erdirilmesini istemektedir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Çıkarmaya karar verilmesi hâlinde ortağa payının gerçek değeri ödenir',
            'B': 'Fesih davası yalnızca sermayenin çoğunluğunu temsil eden ortaklarca açılabilir',
            'C': 'Mahkeme fesih yerine davacı ortağın şirketten çıkarılmasına karar verebilir',
            'D': 'Haklı sebeplerin varlığında her ortak şirketin feshini mahkemeden isteyebilir',
            'E': 'Mahkeme duruma uygun düşen ve kabul edilebilir başka bir çözüme de hükmedebilir',
        },
        'B',
        'TTK md. 636/3 uyarınca haklı sebeplerin varlığında her ortak fesih davası açabilir; davacı için pay oranı eşiği öngörülmemiştir.',
    ),
    # düzey 3
    '0026': patch(
        'Bir limited şirket ortağı haklı sebebe dayanarak fesih davası açmıştır. Mahkeme, şirketin faaliyetinin sürdürülebilir olduğunu, sorunun tek bir ortağın konumundan kaynaklandığını saptamıştır. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Mahkeme davayı ancak reddedebilir; ortağın çıkarılmasına yalnızca genel kurul karar verir',
            'B': 'Mahkeme yalnızca şirketin yönetim yapısını değiştirmeye yönelik tedbir kararı verebilir',
            'C': 'Fesih davasında hâkim, tarafların üzerinde anlaşması hâlinde başka çözüme hükmedebilir',
            'D': 'Mahkeme, davacı ortağın payının gerçek değeri ödenerek çıkarılmasına karar verebilir',
            'E': 'Haklı sebep saptandığında mahkemenin fesihten başka bir karar verme olanağı bulunmaz',
        },
        'D',
        'TTK md. 636/3 uyarınca mahkeme, fesih yerine davacı ortağın payının gerçek değerinin ödenmesine ve ortağın şirketten çıkarılmasına ya da duruma uygun düşen başka bir çözüme karar verebilir.',
    ),
    # düzey 2
    '0027': patch(
        'Bir limited şirkette şirket sözleşmesi değiştirilerek ortakların yükümlülükleri artırılmış, bir ortak bu değişikliğe olumsuz oy vermiştir. Ortak, değişikliğin kendisine uygulanamayacağını ileri sürmektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Değişikliğin geçerliliği, ortağın itirazını üç ay içinde mahkemeye taşımamasına bağlıdır',
            'B': 'Olumsuz oy veren ortak, değişikliğe katılmamakla birlikte şirketten çıkmış sayılır',
            'C': 'Yükümlülük artıran değişiklikler yalnızca temsil edilen oyların üçte ikisiyle alınabilir',
            'D': 'Sözleşme değişikliği çoğunlukla alındığından olumsuz oy veren ortağı da bağlar',
            'E': 'Ortakların yükümlülüklerini artıran değişiklik tüm ortakların onayını gerektirir',
        },
        'E',
        'TTK md. 607 uyarınca ortakların ek ödeme ve yan edim yükümlülüklerini öngören ya da artıran sözleşme değişiklikleri için tüm ortakların onayı gerekir.',
    ),
    # düzey 2
    '0028': patch(
        'Bir limited şirketin son yıllık bilançosunda, sermaye ile kanuni yedek akçeler toplamının yarısının zarar sebebiyle karşılıksız kaldığı anlaşılmıştır. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Müdürler, uygun gördükleri iyileştirici önlemleri genel kurula sunar',
            'B': 'Borca batıklık şüphesi de varsa müdürler ara bilanço çıkartır',
            'C': 'Müdürler, genel kurulu hemen toplantıya çağırır',
            'D': 'Bu durumda anonim şirketlere ilişkin hükümler kıyasen uygulanır',
            'E': 'Genel kurul, sermayenin tamamlanmasına karar vermezse şirket sona erer',
        },
        'E',
        'TTK md. 633 uyarınca sermaye kaybında md. 376 kıyasen uygulanır. YARI kayıpta müdürler genel kurulu hemen toplantıya çağırır ve iyileştirici önlemleri sunar (md. 376/1). Sermayenin üçte biriyle yetinme veya tamamlama kararı alınmazsa şirketin sona ermesi, ÜÇTE İKİ kayıp için öngörülmüştür (md. 376/2). Borca batıklık şüphesinde ara bilanço çıkartılır (md. 376/3).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 376, 633',
    ),
    # düzey 3
    '0029': patch(
        'Üç kişi, bir ticari işletmeyi ortak bir unvan altında işletmek üzere şirket kurmak istemektedir. Ortaklardan biri bir anonim şirket tüzel kişiliğidir; taraflar hiçbir ortağın sorumluluğunu sınırlamamıştır. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Kollektif şirkete yalnızca gerçek kişiler ortak olabileceğinden tüzel kişi ortak olamaz',
            'B': 'Tüzel kişinin ortak olabilmesi ancak sorumluluğunun sözleşmeyle sınırlanmasına bağlıdır',
            'C': 'Tüzel kişinin ortaklığı geçerli olmakla birlikte şirketi adi şirkete dönüştürür',
            'D': 'Tüzel kişi ortak olabilir, ancak yönetim hakkını yalnızca gerçek kişi ortaklar kullanır',
            'E': 'Tüzel kişiler de kollektif şirkete ortak olabileceğinden kuruluşta bir engel bulunmaz',
        },
        'A',
        'TTK md. 211 uyarınca kollektif şirket, ticari işletmeyi bir ticaret unvanı altında işletmek amacıyla gerçek kişiler arasında kurulur ve ortakların sorumluluğu sınırlandırılmamıştır.',
    ),
    # düzey 3
    '0030': patch(
        'Bir kollektif şirketin alacaklısı, alacağını doğrudan ortaklardan birinin kişisel malvarlığından tahsil etmek üzere takip başlatmıştır. Şirket sona ermemiş ve şirkete karşı hiçbir takip yapılmamıştır. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Ortaklar, şirketin borçlarından dolayı alacaklılara karşı müteselsilen sorumludur',
            'B': 'Ortakların sorumluluğu sınırsız olduğundan alacaklı doğrudan ortağa başvurabilir',
            'C': 'Ortakların sorumluluğunu sınırlayan sözleşme şartları üçüncü kişiler hakkında geçerli olmaz',
            'D': 'Şirket hakkında aciz vesikası alınması hâlinde ortağa doğrudan başvurulabilir',
            'E': 'Kollektif şirket ortaklarının sorumluluğu sınırsızdır',
        },
        'B',
        'TTK md. 236-237: ortaklar şirket borçlarından MÜTESELSİLEN ve bütün malvarlığıyla sorumludur; sorumluluğu sınırlayan sözleşme şartları üçüncü kişilere karşı geçersizdir. Ancak birinci derecede ŞİRKET sorumludur: şirkete karşı takip SEMERESİZ kalmadıkça veya şirket SONA ERMEDİKÇE, tek başına ya da şirketle birlikte ORTAK takip edilemez. Aciz vesikası, takibin semeresiz kaldığını gösterir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 236, 237',
    ),
    # düzey 2
    '0031': patch(
        'Bir kollektif şirket ortağı, diğer ortaklardan izin almaksızın şirketin yaptığı işler türünden bir işi kendi hesabına yapmış, ayrıca aynı türden iş yapan başka bir kollektif şirkete ortak olmuştur. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Ortağın önceki bir şirketteki sınırsız sorumlu ortaklığını bilip ayrılmasını kararlaştırmayan ortaklar, bu durumu kabul etmiş sayılır',
            'B': 'Şirket, ortağın kendi adına yaptığı işlemleri şirket hesabına yapılmış sayabilir',
            'C': 'Şirket, rekabet yasağını ihlal eden ortaktan doğan zararın giderilmesini isteyebilir',
            'D': 'Ortak, diğer ortakların izni aranmaksızın kendi hesabına aynı türden iş yapabilir',
            'E': 'Ortaklar, tazminat ya da işlemi üstlenme haklarına ek olarak şirketin feshini de isteyebilir',
        },
        'D',
        'TTK md. 230: ortak, diğer ortakların İZNİ olmaksızın şirketin yaptığı ticari işler türünden bir işi kendi veya başkası hesabına yapamaz, aynı tür işle uğraşan bir şirkete sorumluluğu sınırlandırılmamış ortak olarak giremez. Aykırılıkta şirket tazminat isteyebilir veya ortağın kendi adına yaptığı işleri şirket adına yapılmış sayabilir; ortakların FESİH isteme hakkı da saklıdır (md. 231).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 230, 231',
    ),
    # düzey 2
    '0032': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, kollektif şirketin yönetimiyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Yönetim, ortakların çoğunluğunun kararıyla bir ortağa verilebilir',
            'B': 'Aksi öngörülmemişse her ortağın tek başına yönetim hakkı vardır',
            'C': 'Sözleşmeyle atanan yönetici ortak, diğer ortaklarca görevden alınabilir',
            'D': 'Yönetimde ağır ihmal, yönetim hakkının geri alınması için haklı sebeptir',
            'E': 'Haklı sebep varsa mahkeme, ortağın yönetim hakkını geri alabilir',
        },
        'C',
        'TTK md. 219/1: yönetim ŞİRKET SÖZLEŞMESİYLE bir ortağa verilmişse diğer ortaklar onun yetkisini sınırlayamaz ve onu görevden ALAMAZ; haklı sebep varsa bir ortağın istemiyle MAHKEME yönetim hakkını sınırlayabilir veya geri alabilir. Basiretsizlik, ağır ihmal ve iktidarsızlık haklı sebeptir. Kural olarak her ortak ayrı ayrı yönetim hakkına sahiptir; yönetim çoğunluk kararıyla da bırakılabilir (md. 218/1).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 218, 219',
    ),
    # düzey 3
    '0033': patch(
        'Bir kollektif şirket ortağının kişisel alacaklısı, alacağını tahsil edemeyince ortağın şirketteki hakkına başvurmak istemiştir. Alacaklı, doğrudan şirketin malvarlığına haciz koydurmayı talep etmektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Kişisel alacaklının ortağın şirketteki hakkına başvurma yolu kapalı olup alacağını ancak şirketin feshini dava ederek tahsil edebilir',
            'B': 'Kişisel alacaklı, diğer ortakların onayıyla ortağın yerine şirkete ortak olabilir',
            'C': 'Kişisel alacaklının ortağın şirketteki hiçbir hakkına başvurma olanağı bulunmaz',
            'D': 'Kişisel alacaklı ortağa düşen kâr payına ve tasfiye payına başvurabilir, şirket malvarlığına haciz koyduramaz',
            'E': 'Ortağın kişisel alacaklısı şirketin malvarlığına doğrudan haciz koydurabilir',
        },
        'D',
        'TTK md. 133 uyarınca ortağın kişisel alacaklısı, borçlu ortağa ait kâr payından ve tasfiye sonunda ona düşecek paydan alacağını alabilir; şirket malvarlığına başvuramaz.',
    ),
    # düzey 2
    '0034': patch(
        'İki kişi kollektif şirket kurmak üzere sözleşmeyi yazılı olarak düzenlemiş, ancak imzaları onaylatmamış ve şirketi ticaret siciline tescil ettirmemiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Bu ilişki hükümsüz sayılır, ortaklar arasında da hiçbir hak ve borç doğurmaz',
            'B': 'İmzaların noterce onaylanması veya sözleşmenin sicil müdürü ya da yardımcısı huzurunda imzalanması gerekir',
            'C': 'Tescilden önce şirket adına işlere başlanmışsa ortaklar üçüncü kişilere karşı müteselsilen sorumludur',
            'D': 'Bu ilişkiye Türk Borçlar Kanunu’nun adi şirkete ilişkin hükümleri uygulanır',
            'E': 'Kollektif şirket ticaret siciline tescille tüzel kişilik kazanır',
        },
        'A',
        'TTK md. 214: sözleşmesi kanuni şekilde yapılmamış kollektif şirket ADİ ŞİRKET hükmündedir; ilişki hükümsüz sayılmaz, Türk Borçlar Kanunu’nun adi şirket hükümleri uygulanır. Şekil şartı md. 212’dedir. Tescil yapılmadan işlere başlanmışsa ortaklar üçüncü kişilere karşı MÜTESELSİLEN sorumludur (md. 216). Şirket tescille tüzel kişilik kazanır (md. 232).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 212, 214, 216, 232',
    ),
    # düzey 3
    '0035': patch(
        'Bir kollektif şirkete sonradan katılan ortak, katılmasından önce doğmuş şirket borçlarından sorumlu olmadığını ileri sürmektedir. Şirketten ayrılan bir başka ortak ise ayrılmasından sonra doğan borçlardan sorumlu tutulmak istememektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Ayrılan ortağın sorumluluğu ayrılma anında bütün borçlar bakımından kendiliğinden sona erer',
            'B': 'Katılan ortak önceki borçlardan yalnızca sermaye payı oranında sorumlu tutulabilir',
            'C': 'Katılan ve ayrılan ortakların sorumluluğu ancak alacaklının yazılı onayıyla belirlenir',
            'D': 'Sonradan katılan ortak girmesinden önce doğmuş borçlardan da sorumlu olur; ayrılan ortağın sorumluluğu ise bir süre daha sürer',
            'E': 'Sonradan katılan ortağın sorumluluğu katılma anından başladığından, bu tarihten önce doğmuş şirket borçlarından sorumlu tutulamaz',
        },
        'D',
        'TTK md. 236/2 uyarınca şirkete sonradan giren ortak, girmesinden önce doğmuş borçlardan da diğer ortaklarla birlikte sorumludur; ayrılan ortağın sorumluluğu ise md. 264 uyarınca ayrılmanın ilanından itibaren üç yıllık zamanaşımı süresince devam eder.',
    ),
    # düzey 2
    '0036': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, kollektif şirkette iflasın sonuçlarıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Ortaklardan birinin iflası, şirket için sona erme sebebidir',
            'B': 'Şirketin iflası, ortakların da iflasını gerektirir',
            'C': 'Müflis ortak çıkarılarak şirketin devam etmesi sağlanabilir',
            'D': 'Ortaklar, koydukları sermaye için şirketin iflas masasına giremez',
            'E': 'Çıkarılan müflis ortağın payı, iflas masasına ödenir',
        },
        'B',
        'TTK md. 240/1: şirketin iflası ortakların iflasını GEREKTİRMEZ; depo kararına uyulmazsa ortakların iflası ayrıca istenebilir. Ortaklardan birinin iflası sona erme sebebidir (md. 243/1-e); ancak müflis ortak çıkarılarak şirket diğer ortaklar arasında devam edebilir ve müflisin payı masaya ödenir (md. 254). Ortaklar koydukları sermaye için şirketin masasına giremez (md. 241).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 240, 241, 243, 254',
    ),
    # düzey 3
    '0037': patch(
        'Süreli kurulmuş bir kollektif şirkette ortaklardan biri, şirketin hesaplarında şirkete ihanet etmiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Süre dolmadan, haklı sebebe dayanılarak şirketin feshi istenemez',
            'B': 'İhanet eden ortak, bu sebebe dayanarak şirketin feshini dava edemez',
            'C': 'Fesih davasını, ancak ortakların çoğunluğu birlikte açabilir',
            'D': 'Şirket, ihanetin öğrenildiği tarihte kendiliğinden sona erer',
            'E': 'İhanet eden ortak, şirketten çıkarılamaz; yalnız fesih istenebilir',
        },
        'B',
        'TTK md. 245/1-a: bir ortağın şirketin yönetiminde veya hesaplarının çıkarılmasında şirkete İHANET etmesi haklı sebeptir. Kendisinde fesih sebebi doğan ortağın DAVA HAKKI YOKTUR (md. 245/2). Haklı sebeple fesih her zaman mahkemeden istenebilir; süre dolması veya çoğunluk aranmaz (md. 243; TBK md. 639/1-7). Diğer ortaklar o ortağın çıkarılmasına da karar verebilir (md. 255).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 243, 245, 255; 6098 sayılı Türk Borçlar Kanunu md. 639',
    ),
    # düzey 2
    '0038': patch(
        'Bir kollektif şirkette ortaklardan biri sermaye olarak kişisel emeğini koymayı taahhüt etmiştir. Diğer ortaklar bu taahhüdün geçersiz olduğunu ileri sürmektedir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Kişisel emeğini sermaye olarak koyan ortak da kâr payına hak kazanır',
            'B': 'Kollektif şirkete kişisel emek sermaye olarak konulabilir',
            'C': 'Ticari itibar da kollektif şirkete sermaye olarak konulabilir',
            'D': 'Kişisel emek ve ticari itibar hiçbir şirket türüne sermaye olarak konulamaz',
            'E': 'Sermaye şirketlerine kişisel emek ve ticari itibar sermaye olarak konulamaz',
        },
        'D',
        'TTK md. 127: kişisel emek ve ticari itibar, kanunda aksine hüküm olmadıkça ticaret şirketlerine sermaye olarak konulabilir; KOLLEKTİF şirkette bu yönde bir yasak yoktur. Yasak SERMAYE ŞİRKETLERİ (anonim md. 342, limited md. 581, sermayesi paylara bölünmüş komandit md. 569) ile komandit şirketin KOMANDİTER ortağı (md. 307/2) için geçerlidir. Emeğini koyan ortak da kârdan pay isteyebilir (md. 228).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 124, 127, 228, 307, 342, 569, 581',
    ),
    # düzey 2
    '0039': patch(
        'Bir kollektif şirkette ortaklardan biri, şirketin ticari defterlerini incelemek ve şirketin işleri hakkında bilgi almak istemiştir. Yönetici ortak, incelemenin yalnızca yıl sonunda yapılabileceğini söylemektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Denetim hakkı yalnızca yönetim yetkisi verilmiş ortaklara tanınmış bir yetkidir',
            'B': 'Denetim hakkı ancak ortakların çoğunluğunun bu yönde karar almasıyla kullanılabilir',
            'C': 'Yönetim hakkı bulunmayan ortak da şirketin işlerini şahsen denetleyip defter ve belgeleri inceleyebilir',
            'D': 'Ortağın şahsen denetim yetkisi bulunmayıp denetim yalnızca mahkemece atanacak bir bilirkişi aracılığıyla gerçekleştirilebilir',
            'E': 'Ortağın denetim hakkını kullanabilmesi yıl sonu hesaplarının kapanmasına bağlıdır',
        },
        'C',
        'TTK md. 225 uyarınca yönetim hakkını haiz olmayan ortak da şirketin işlerini şahsen denetleyebilir, defter ve belgeleri inceleyebilir.',
    ),
    # düzey 3
    '0040': patch(
        'Bir adi komandit şirkette komandite ortak olarak bir limited şirket tüzel kişiliği, komanditer ortak olarak ise bir gerçek kişi gösterilmiştir. Komanditer ortak sermaye olarak kişisel emeğini koymayı taahhüt etmiştir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Her iki ortağın da tüzel kişi olması mümkün olup sermaye türünde bir sınırlama yoktur',
            'B': 'Komandite ortak tüzel kişi olabilir, ancak komanditer ortağın gerçek kişi olması gerekir',
            'C': 'Komandite ortak gerçek kişi olmalı, komanditer ortak emeğini sermaye olarak koyamaz',
            'D': 'Komandite ortağın tüzel kişi olması ve komanditerin emeğini koyması kanunen serbesttir',
            'E': 'Komanditer ortak emeğini koyabilir, ancak komandite ortağın nakit sermaye koyması gerekir',
        },
        'C',
        'TTK md. 304 ve 307 uyarınca komandite ortakların gerçek kişi olması gerekir; komanditer ortak ise gerçek veya tüzel kişi olabilir, ancak kişisel emek ve ticari itibarını sermaye olarak koyamaz.',
    ),
    # düzey 3
    '0041': patch(
        'Sözleşmesinde özel hüküm bulunmayan bir komandit şirkette komanditer ortakla ilgili, 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'İş yılı sonunda bilançoyu bir uzmana inceletebilir',
            'B': 'Şirkete ticari mümessil olarak atanabilir',
            'C': 'Yöneticilerin yetkileri içindeki işlemlerine itiraz edemez',
            'D': 'Şirket sözleşmesinin değiştirilmesinde oy hakkı yoktur',
            'E': 'Ortak sıfatıyla şirketi temsil edemez',
        },
        'D',
        'TTK md. 309: her ortağın bir oy hakkı vardır; komanditer yönetime katılamaz ve yöneticilerin yetkileri içindeki işlere itiraz edemez, ancak ŞİRKET SÖZLEŞMESİNİN DEĞİŞTİRİLMESİ, birleşme ve ortak alınması gibi temel işlemlerde OY HAKKINA SAHİPTİR. İş yılı sonu incelemesini uzmana yaptırabilir (md. 310/2). Ortak sıfatıyla temsil yetkisi yoktur; sözleşmede aksi yoksa ticari mümessil atanabilir (md. 318/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 309, 310, 318',
    ),
    # düzey 3
    '0042': patch(
        'Bir adi komandit şirketin ticaret unvanına, komanditer ortağın adının konulmasına bu ortak izin vermiştir. Şirket borçlarını ödeyemeyince alacaklılar bu ortağa da başvurmuştur. Ortak sorumluluğunun sermaye payıyla sınırlı olduğunu ileri sürmektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Unvanda ad bulunması sorumluluğu genişletmekle birlikte yalnızca kamu alacakları için sonuç doğurur',
            'B': 'Komanditer ortak bu durumda dahi yalnızca koyduğu sermaye tutarıyla sorumlu tutulur',
            'C': 'Adının unvanda yer almasına izin veren komanditer ortak komandite gibi sorumlu olur',
            'D': 'Komanditer ortağın sorumluluğu kanunen sınırlı olduğundan unvandaki adın etkisi bulunmaz',
            'E': 'Unvanda ad bulunması yalnızca ticaret sicili bakımından bir düzeltme sebebi sayılır',
        },
        'C',
        'TTK md. 320 uyarınca adının şirket unvanında yer almasına izin veren komanditer ortak, üçüncü kişilere karşı komandite ortak gibi sorumlu olur.',
    ),
    # düzey 2
    '0043': patch(
        'Bir adi komandit şirkette komanditer ortak, şirketin işletme konusuna giren bir işi kendi hesabına yapmaya başlamıştır. Komandite ortaklar bunun rekabet yasağına aykırı olduğunu ileri sürmektedir. Şirket sözleşmesinde konuya ilişkin hüküm yoktur. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Komanditer ortağın rekabet yasağına aykırılığı yalnızca kâr payından yoksun bırakılmasını gerektirir',
            'B': 'Rekabet yasağı komandite ve komanditer ayrımı gözetilmeksizin bütün ortakları kapsadığından bu davranış yasağa aykırıdır',
            'C': 'Şirket sözleşmesinde aksi öngörülmediğinden komanditer ortak rekabet yasağına tabi olmayıp bu işi yapabilir',
            'D': 'Rekabet yasağı komanditer ortak bakımından ancak şirket sona erdikten sonra uygulanır',
            'E': 'Komanditer ortak rekabet yasağına tabi olup aykırılık şirketin feshini gerektiren bir sebeptir',
        },
        'C',
        'TTK md. 311 uyarınca kollektif ortaklara ilişkin rekabet yasağı (md. 230) komanditerler hakkında uygulanmaz; şirket sözleşmesinde aksi öngörülmedikçe komanditer bu işi yapabilir. Ancak rakip bir işletme açarsa şirketin belge ve defterlerini inceleme hakkını kaybeder.',
    ),
    # düzey 2
    '0044': patch(
        'Sermayesi paylara bölünmüş bir komandit şirkette hem komandite hem komanditer ortaklar bulunmaktadır. 6102 sayılı Türk Ticaret Kanunu’na göre, bu şirketle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Şirketin sermayesi paylara bölünmüş olup pay senedi çıkarılabilir',
            'B': 'Şirkete kural olarak limited şirkete ilişkin hükümler uygulanır',
            'C': 'Komandite ortakların sorumluluğu sınırsız, komanditerlerinki sermaye payıyla sınırlıdır',
            'D': 'Şirkete kural olarak anonim şirkete ilişkin hükümler uygulanır',
            'E': 'Komanditelerin yönetim ve temsil yetkilerine komandit şirket hükümleri uygulanır',
        },
        'B',
        'TTK md. 564-565: komanditelerin birbirleriyle, komanditerlerle ve üçüncü kişilerle ilişkileri, özellikle yönetim ve temsil yetkileri KOMANDİT ŞİRKET hükümlerine tabidir. Bunun dışında, aksine hüküm bulunmadıkça ANONİM ŞİRKET hükümleri uygulanır; limited şirket hükümleri uygulanmaz. Komanditeler kollektif şirket ortağı, diğerleri anonim şirket pay sahibi gibi sorumludur.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 564, 565',
    ),
    # düzey 3
    '0045': patch(
        'Bir komandit şirkette komanditer ortak (K), 400.000 TL sermaye taahhüt etmiş ve 250.000 TL’sini ödemiştir. Şirket aleyhine 500.000 TL için yapılan icra takibi semeresiz kalmıştır. 6102 sayılı Türk Ticaret Kanunu’na göre, alacaklı (K)’den en çok kaç TL isteyebilir?',
        {
            'A': '50.000',
            'B': '100.000',
            'C': '150.000',
            'D': '250.000',
            'E': '400.000',
        },
        'C',
        'TTK md. 322/1: komanditer, taahhüt ettiği sermaye borcunun HENÜZ ÖDEMEDİĞİ TUTARINA KADAR şirket alacaklılarına karşı sorumludur: 400.000 − 250.000 = 150.000 TL. Alacaklılar, şirket sona ermedikçe veya şirkete karşı yapılan takip SEMERESİZ kalmadıkça komanditere başvuramaz; olayda bu koşul gerçekleşmiştir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 319, 322',
    ),
    # düzey 2
    '0046': patch(
        'Sözleşmesinde özel hüküm bulunmayan bir komandit şirketle ilgili, 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Komanditer ortağın ölümü, şirketi sona erdirir',
            'B': 'Komandite ortakların gerçek kişi olması gerekir',
            'C': 'Komandite ortağın iflası, sona erme sebebidir',
            'D': 'Komanditer ortağın kısıtlanması, şirketi sona erdirmez',
            'E': 'Komandite ortağın ölümünde mirasçılarla devam kararı alınabilir',
        },
        'A',
        'TTK md. 328: sözleşmede aksine hüküm yoksa KOMANDİTERİN ölümü veya kısıtlanması şirketi SONA ERDİRMEZ. Diğer hâllerde kollektif şirket hükümleri uygulanır: komandite ortağın iflası sona erme sebebidir (md. 243/1-e); ölümünde mirasçılar ile diğer ortaklar oybirliğiyle devam kararı alabilir (md. 253/1). Komandite ortaklar gerçek kişi olmalıdır (md. 304/3).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 243, 253, 304, 328',
    ),
    # düzey 2
    '0047': patch(
        'Bir adi komandit şirkette komanditer ortak, komandite ortakların yönetimde ağır kusur işlediğini ileri sürerek şirketin ticari defterlerinin incelenmesini istemektedir. Komandite ortaklar bu talebi reddetmiştir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'İnceleme talebi ancak komandite ortakların çoğunluğunun onayıyla kabul edilebilir',
            'B': 'Komanditer ortak yönetim yetkisi taşımadığından defterleri inceleme yönünde herhangi bir talep hakkına da sahip değildir',
            'C': 'Komanditer ortak yıl sonu tablolarını inceleyebilir; haklı sebep varsa mahkeme defterlerin incelenmesine izin verebilir',
            'D': 'Komanditer ortak inceleme hakkını yalnızca yıl sonu bilançosunun onayı sırasında kullanır',
            'E': 'Komanditer ortak defterleri her zaman ve izne bağlı olmaksızın serbestçe inceleyebilir',
        },
        'C',
        'TTK md. 310 uyarınca komanditer ortak yıl sonunda bilanço ve gelir tablosunu inceleyebilir; haklı sebeplerin varlığında mahkeme, defterlerin ve belgelerin incelenmesine izin verebilir.',
    ),
    # düzey 3
    '0048': patch(
        'Bir adi komandit şirkette ticari vekil olarak atanmamış olan komanditer ortak, bu yönde herhangi bir sıfat bildirmeksizin şirket adına iyiniyetli bir üçüncü kişiyle sözleşme imzalamıştır. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Komanditer ortak temsil yetkisini kullanamayacağından işlem yalnızca kendisini bağlar',
            'B': 'İşlem yetkisiz yapıldığından geçersiz sayılır ve üçüncü kişi hiçbir ortağa başvuramaz',
            'C': 'İşlemden doğan sorumluluk yalnızca şirketi yöneten komandite ortaklara yüklenir',
            'D': 'Komanditerin sorumluluğu bu işlemde de taahhüt ettiği sermaye tutarıyla sınırlı kalır',
            'E': 'Komanditer ortak, bu işlem nedeniyle iyiniyetli üçüncü kişiye karşı komandite gibi sorumlu olur',
        },
        'E',
        'TTK md. 318/2 uyarınca komanditer ortak sıfatıyla şirketi temsile yetkili değildir. md. 321/1 uyarınca ticari mümessil, ticari vekil veya seyyar tacir memuru olarak hareket ettiğini açıkça bildirmeksizin şirket adına işlem yapan komanditer, bu işlemler nedeniyle iyiniyetli üçüncü kişilere karşı komandite ortak gibi sorumlu olur.',
    ),
    # düzey 3
    '0049': patch(
        'Ortaklık sözleşmesinde özel hüküm bulunmayan bir adi ortaklıkla ilgili, 6098 sayılı Türk Borçlar Kanunu’na göre, aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Ortaklık malları, elbirliği hâlinde bütün ortaklara aittir',
            'B': 'Ortaklık kararları, bütün ortakların oybirliğiyle alınır',
            'C': 'Yönetim yetkisi olmayan ortak da defterleri inceleyebilir',
            'D': 'Bütün ortaklar, ortaklığı yönetme hakkına sahiptir',
            'E': 'Kazanç payları, katılım paylarının değeriyle orantılıdır',
        },
        'E',
        'TBK md. 623: aksi kararlaştırılmamışsa her ortağın kazanç ve zarardaki payı, katılım payının değerine ve niteliğine BAKILMAKSIZIN EŞİTTİR. Kararlar oybirliğiyle alınır (md. 624); yönetim başkasına bırakılmadıkça bütün ortaklar yönetme hakkına sahiptir (md. 625). Her ortak defter ve kayıtları inceleyebilir (md. 631). Ortaklık malları elbirliği hâlinde bütün ortaklara aittir (md. 638).',
        ref='6098 sayılı Türk Borçlar Kanunu md. 623, 624, 625, 631, 638',
    ),
    # düzey 3
    '0050': patch(
        'Bir adi şirket ortağı, şirketin borcundan dolayı alacaklının kendisine başvuramayacağını, önce diğer ortağın takip edilmesi gerektiğini ileri sürmektedir. Sözleşmede sorumluluğa ilişkin özel bir düzenleme yoktur. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Aksi kararlaştırılmadığından ortaklar üçüncü kişilere karşı müteselsilen sorumlu olup alacaklı dilediğine başvurabilir',
            'B': 'Ortakların sorumluluğu payları oranında bölünmüş olup birinden tamamı istenemez',
            'C': 'Ortaklardan hangisinin sorumlu olacağı her olayda mahkemece ayrıca belirlenir',
            'D': 'Adi şirkette de ikinci derecede sorumluluk kuralı geçerli olduğundan, ortağa başvurulmadan önce şirket malvarlığının tüketilmesi gerekir',
            'E': 'Ortağın sorumluluğu koyduğu sermaye tutarıyla sınırlı olup aşan kısım istenemez',
        },
        'A',
        'TBK md. 638/3 uyarınca ortaklar, üçüncü kişilere karşı birlikte üstlendikleri borçlardan aksi kararlaştırılmadıkça müteselsilen sorumludur; ikinci derecede sorumluluk kuralı adi şirkette uygulanmaz.',
    ),
    # düzey 2
    '0051': patch(
        'Bir yatırımcı, kuracağı işletmede sorumluluğunun koyduğu sermaye ile sınırlı kalmasını, ancak şirketin yönetiminde de söz sahibi olmasını istemektedir. Ayrıca ortak sayısının az kalmasını ve payların kolayca el değiştirmemesini arzu etmektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Adi şirket, tüzel kişiliği bulunması yönüyle bu beklentileri karşılayan bir yapıdır',
            'B': 'Anonim şirkette pay devri kural olarak şirketin onayına bağlı olduğundan payların el değiştirmesi güçleşir ve tür daha uygundur',
            'C': 'Adi komandit şirkette komanditer sıfatı hem sınırlı sorumluluk hem de yönetim yetkisi verir',
            'D': 'Kollektif şirket, sorumluluğu sermaye ile sınırlı tutması yönüyle bu beklentiye uygundur',
            'E': 'Limited şirkette sorumluluk sermaye payıyla sınırlıdır, ortak müdür olarak yönetime katılabilir ve devir onaya bağlıdır',
        },
        'E',
        'Limited şirkette ortakların sorumluluğu sermaye payıyla sınırlıdır, ortaklar müdür olarak yönetime katılabilir ve pay devri kural olarak genel kurulun onayına bağlıdır.',
    ),
    # düzey 2
    '0052': patch(
        'Limited şirket ile kollektif şirket arasındaki ayrımlar hakkında aşağıdaki ifadeler ileri sürülmüştür: I. Kollektif şirkete yalnızca gerçek kişiler ortak olabilir. II. Limited şirket ortağı şirket borçlarından kişisel malvarlığıyla sınırsız sorumludur. III. Kollektif şirket ortağının sorumluluğu ikinci derecededir. Buna göre bu ifadelerden hangileri doğrudur?',
        {
            'A': 'I, II ve III',
            'B': 'I ve II',
            'C': 'I ve III',
            'D': 'II ve III',
            'E': 'Yalnız II',
        },
        'C',
        'TTK md. 211 uyarınca kollektif şirkete yalnızca gerçek kişiler ortak olabilir ve md. 237 uyarınca ortakların sorumluluğu ikinci derecededir. Limited şirket ortağı ise md. 602 uyarınca şirket borçlarından sorumlu değildir; II yanlıştır.',
    ),
    # düzey 2
    '0053': patch(
        'Adi komandit şirkete ilişkin olarak aşağıdaki ifadeler ileri sürülmüştür: I. Komanditer ortak şirketin yönetim işlerini görebilir. II. Komandite ortakların gerçek kişi olması gerekir. III. Komanditer ortak, ticaret unvanında adının bulunmasına izin verirse sorumluluğu genişler. Buna göre bu ifadelerden hangileri doğrudur?',
        {
            'A': 'Yalnız I',
            'B': 'I ve II',
            'C': 'Yalnız III',
            'D': 'II ve III',
            'E': 'I, II ve III',
        },
        'D',
        'TTK md. 304/3 ve 320 uyarınca II ve III doğrudur; md. 309 uyarınca şirketin yönetimi komandite ortaklara ait olduğundan I yanlıştır.',
    ),
    # düzey 3
    '0054': patch(
        'Limited şirkette esas sermaye payının devrine ilişkin olarak aşağıdaki ifadeler ileri sürülmüştür: I. Devir sözleşmesinin adi yazılı yapılması geçerlilik için yeterlidir. II. Şirket sözleşmesinde aksi öngörülmedikçe devir genel kurulun onayına bağlıdır. III. Genel kurul, sebep göstermeksizin onayı reddedebilir. Buna göre bu ifadelerden hangileri doğrudur?',
        {
            'A': 'I ve II',
            'B': 'I, II ve III',
            'C': 'II ve III',
            'D': 'Yalnız I',
            'E': 'Yalnız III',
        },
        'C',
        'TTK md. 595/1 uyarınca devir sözleşmesi yazılı yapılır ve imzalar noterce onanır; adi yazılı şekil yeterli olmadığından I yanlıştır. md. 595/2-3 uyarınca şirket sözleşmesinde aksi öngörülmedikçe devir genel kurulun onayına bağlıdır ve genel kurul sebep göstermeksizin onayı reddedebilir; II ve III doğrudur.',
    ),
    # düzey 3
    '0055': patch(
        'Limited şirket müdürlerine ilişkin olarak aşağıdaki ifadeler ileri sürülmüştür: I. Müdürlerin tamamı şirket dışından atanabilir. II. Tüzel kişi müdür olarak atanabilir. III. Müdür, ortakların onayı olmadıkça şirketle rekabet edemez. Buna göre bu ifadelerden hangileri doğrudur?',
        {
            'A': 'II ve III',
            'B': 'I ve II',
            'C': 'Yalnız I',
            'D': 'Yalnız II',
            'E': 'I, II ve III',
        },
        'A',
        'TTK md. 623 ve 626 uyarınca tüzel kişi müdür olabilir ve müdür rekabet yasağına tabidir; ancak en azından bir ortağın yönetim hakkı ve temsil yetkisi bulunması gerektiğinden I yanlıştır.',
    ),
    # düzey 2
    '0056': patch(
        'Kollektif şirket ortağının sorumluluğuna ilişkin olarak aşağıdaki ifadeler ileri sürülmüştür: I. Ortağın sorumluluğu şirkete koyduğu sermaye ile sınırlıdır. II. Ortakların sorumluluğu müteselsildir. III. Şirkete sonradan giren ortak, girmesinden önce doğmuş borçlardan da sorumludur. Buna göre bu ifadelerden hangileri doğrudur?',
        {
            'A': 'I, II ve III',
            'B': 'II ve III',
            'C': 'I ve II',
            'D': 'Yalnız I',
            'E': 'I ve III',
        },
        'B',
        'TTK md. 236 uyarınca II ve III doğrudur; ortakların sorumluluğu sınırsız olduğundan I yanlıştır.',
    ),
    # düzey 3
    '0057': patch(
        'Limited şirkette ortaklıktan ayrılmaya ilişkin olarak aşağıdaki ifadeler ileri sürülmüştür: I. Ortak, ancak şirket sözleşmesinde öngörülmüşse şirketten ayrılabilir. II. Şirket sözleşmesinde öngörülen sebeple genel kurul kararıyla ortak çıkarılabilir. III. Çıkarılan ortak karara karşı üç ay içinde iptal davası açabilir. Buna göre bu ifadelerden hangileri doğrudur?',
        {
            'A': 'I, II ve III',
            'B': 'Yalnız II',
            'C': 'II ve III',
            'D': 'I ve II',
            'E': 'Yalnız I',
        },
        'C',
        'TTK md. 638 ve 640 uyarınca II ve III doğrudur; ortak haklı sebeplerin varlığında sözleşmede hüküm bulunmasa da çıkma davası açabileceğinden I yanlıştır.',
    ),
    # düzey 2
    '0058': patch(
        'Ticaret şirketlerine sermaye konulmasıyla ilgili aşağıdaki ifadeler verilmiştir.\n\nI. Kollektif şirkete kişisel emek sermaye olarak konulabilir.\nII. Komanditer ortak, ticari itibarını sermaye olarak koyabilir.\nIII. Limited şirkete vadesi gelmemiş alacak sermaye olarak konulamaz.\n\n6102 sayılı Türk Ticaret Kanunu’na göre, bu ifadelerden hangileri doğrudur?',
        {
            'A': 'Yalnız II',
            'B': 'I, II ve III',
            'C': 'I ve III',
            'D': 'I ve II',
            'E': 'II ve III',
        },
        'C',
        'I doğrudur: kanunda aksine hüküm olmadıkça ticaret şirketlerine kişisel emek konulabilir (TTK md. 127/1-e) ve kollektif şirket için bir yasak yoktur. II YANLIŞTIR: komanditer, kişisel emeğini ve TİCARİ İTİBARINI sermaye olarak KOYAMAZ (md. 307/2). III doğrudur: limited şirkete hizmet edimi, kişisel emek, ticari itibar ve vadesi gelmemiş alacak konulamaz (md. 581/1).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 127, 307, 581',
    ),
    # düzey 2
    '0059': patch(
        'Bir limited şirket, genel kurul kararıyla tür değiştirerek anonim şirkete dönüşmek istemektedir. Ortaklardan biri işlemin sonuçlarını değerlendirmektedir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Şirketin hak ve borçları, yeni türdeki şirkette aynen devam eder',
            'B': 'Tür değiştirmede şirketin tüzel kişiliği devam eder',
            'C': 'Limited şirketin anonim şirkete dönüşmesi kanunen mümkündür',
            'D': 'Tür değiştiren şirket tasfiye edilir ve yerine yeni bir şirket kurulur',
            'E': 'Ortakların şirketteki payları ve hakları tür değiştirmede korunur',
        },
        'D',
        'TTK md. 180: yeni türe dönüştürülen şirket ESKİSİNİN DEVAMIDIR; tüzel kişilik sürer, tasfiye yapılmaz, hak ve borçlar aynı şirkette devam eder. Sermaye şirketi başka türde bir sermaye şirketine dönüşebilir (md. 181). Tür değiştirmede ortakların şirket payları ve hakları korunur (md. 183).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 180, 181, 183',
    ),
    # düzey 3
    '0060': patch(
        'Bir limited şirket, kâr elde etmiş olmasına karşın genel kurul kararıyla kâr payı dağıtmamış, tutarın tamamını yedek akçeye ayırmıştır. Bir ortak kâr payı hakkının ihlal edildiğini ileri sürmektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Kâr payı dağıtılmamasına karar verilmesi ancak şirketin feshini istemeye olanak verir',
            'B': 'Kâr payı dağıtımı genel kurulun serbest takdirinde olup karara karşı dava açılamaz',
            'C': 'Ortak, dağıtılmayan kâr payını doğrudan icra takibiyle şirketten talep edebilir',
            'D': 'Ortağın tek yolu payını devretmek olup kâr payına ilişkin bir talep hakkı doğmaz',
            'E': 'Ortak, kâr payı hakkını ihlal eden genel kurul kararının iptalini dava edebilir',
        },
        'E',
        'TTK md. 622 yollamasıyla md. 445 uyarınca kanuna, şirket sözleşmesine veya dürüstlük kuralına aykırı genel kurul kararlarına karşı üç ay içinde iptal davası açılabilir.',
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
    print(f"1 paket / {len(PATCHES)} soru ('Limited ve Sahis Sirketleri' yapisal kalibrasyon) iki repoda dogrulandi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
