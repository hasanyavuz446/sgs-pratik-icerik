#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Türkçe — Sözcükte ve Cümlede Anlam — YAPISAL kalibrasyon (kalip kok -> kural uygulamasi).

Hukuk ailesi yapisal kalibrasyon turu. Paketin 60 sorusunun TAMAMI yeniden
yazildi. tools/sgs/yapisal_pipeline.py ile uretildi.

Önceki onarımdan (build_turkce_anlam_onarim.py) 45 sağlam soru aynen korundu; 15 soru gerçek SGS 1-7 tiplerine göre değiştirildi: deyim ve atasözünün bağlama uygunluğu (olumsuz), yakın anlamlı ikileme, olasılık/kesinlik, kaç farklı anlam, gerekçeli yargı, dolaylama, ad aktarması, sözlük anlamı verilen sözcük, neden-sonuç/amaç ayrımı, sitem ve varsayım yokluğu, öznel yargı yokluğu, parçada mecaz sözcük çifti. Zıt anlamlı/soyut sözcük gibi düşük düzeyli ve belirsiz eş sesli sorusu çıkarıldı.

IKI KAPI: §5 boy (beraberlik + oncul secicileri DAHIL) · §1 bilissel duzey
(60'lik pakette duzey 0 <=6, duzey 0+1 <=24, duzey 2 >=24, duzey 3 >=12).

Dayanak: SGS Türkçe 2021-2026 kitapçıkları — biçim kalibrasyonu
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
APP_ROOT = ROOT.parent / "smmm_sgs_pratik" / "assets"
RELATIVE_PATH = "content/turkce/sozcukte_cumlede_anlam.json"
STYLE_REF = 'SGS Türkçe (gerçek sınav 1-7 profili)'
ONEK = "turkce-anlam-gen-"


def patch(stem, options, answer, solution, ref='Türkçe - sözcükte ve cümlede anlam'):
    return {
        "stem": stem, "options": options, "answer": answer, "solution": solution,
        "source": {"kind": "generated", "styleRef": STYLE_REF,
                   "legislationRef": ref},
        "validYear": 2026, "mockExamId": None,
    }


_PATCHES = {
    # düzey 3
    '0001': patch(
        'Aşağıdaki cümlelerin hangisinde altı çizili sözle anlatılmak istenen, ayraç içinde yanlış verilmiştir?',
        {
            'A': 'Ressam, son sergisinde **kendi gölgesini aşmış**. (eski başarısını geçmek)',
            'B': 'Şair, her sözcüğü **kuyumcu terazisinde tartıyor**. (gösterişli sözler seçmek)',
            'C': 'Yeni kitabı, ilk romanının **gölgesinde kaldı**. (onun kadar ilgi görmemek)',
            'D': 'Yönetmen, filmin sonunu **seyircinin eline vermiyor**. (açıkça belirtmemek)',
            'E': 'Yazar, göçmen ailelerin yaşamına **ayna tutuyor**. (açıkça göstermek)',
        },
        'B',
        'Kuyumcu terazisi çok küçük ağırlıkları ölçer; sözcükleri onda tartmak, onları büyük bir titizlikle, ölçüp biçerek seçmektir. Bu sözde gösteriş anlamı yoktur. Öteki cümlelerde ayraç içindeki açıklamalar altı çizili sözlerin anlamına uygundur.',
    ),
    # düzey 2
    '0002': patch(
        'Aşağıdaki cümlelerin hangisinde altı çizili sözcük terim anlamıyla kullanılmamıştır?',
        {
            'A': 'Konuya bir de bu **açıdan** bakınca ustanın neden öfkelendiğini anladık.',
            'B': 'Çizilen iki **doğru** kesişmediği için öğrenciler başka bir çözüm yolu aradı.',
            'C': 'Oyunun ikinci **perdesinde** dekor değişmiş, sahneye bir han avlusu kurulmuştu.',
            'D': 'Bu sözcüğün **kökünü** bulmak için önce aldığı ekleri ayırmak gerekir.',
            'E': 'Ay, Dünya ile Güneş’in arasına girince gerçekleşen **tutulma** ilgiyle izlendi.',
        },
        'A',
        '“Bu açıdan bakmak” sözünde “açı”, “görüş, bakış yönü” anlamındadır; geometri terimi değildir. “Perde” tiyatro, “kök” dil bilgisi, “doğru” geometri, “tutulma” gök bilimi terimi olarak kullanılmıştır.',
    ),
    # düzey 3
    '0003': patch(
        '“Onun **soğuk** tavırları herkesi rahatsız ediyordu.”\n\nBu cümledeki “soğuk” sözcüğü, aşağıdaki cümlelerin hangisinde aynı anlamda kullanılmıştır?',
        {
            'A': 'Uzun koşunun ardından buzdolabındaki **soğuk** ayranı bir dikişte bitirdi.',
            'B': 'Yıllar sonra karşılaştığımız komşumuz, hâl hatır sorarken bile bize **soğuk** davrandı.',
            'C': 'Kuzeyden esen **soğuk** rüzgâr yüzünden o gün çocukları dışarı çıkarmadık.',
            'D': 'Ressam, son tablosunda mavi ve yeşil gibi **soğuk** renklere ağırlık vermiş.',
            'E': 'Sunucunun **soğuk** esprileri, salondaki konukların hiçbirini güldürmeye yetmedi.',
        },
        'B',
        'Verilen cümlede “soğuk”, sevgi ve yakınlık göstermeyen, mesafeli anlamındadır; komşunun davranışını anlatan cümlede de bu anlam vardır. “Soğuk espri” güldürmeyen, tatsız espridir; “soğuk renk” mavi ve yeşil gibi renkleri adlandırır. Ayran ve rüzgâr için kullanıldığında sözcük, ısının düşük olduğunu bildirir.',
    ),
    # düzey 2
    '0004': patch(
        'Aşağıdaki cümlelerin hangisinde altı çizili deyim, cümlenin anlamına uygun kullanılmamıştır?',
        {
            'A': 'Eski evlerinin yıkıldığını görünce **burnunun direği sızladı**, gözleri doldu.',
            'B': 'Yeni müdür, **ağzından girip burnundan çıkarak** ekibi taşınmaya razı etti.',
            'C': 'Sırrını ona rahatça açabilirsin; **ağzında bakla ıslanmaz**, kimseye anlatmaz.',
            'D': 'Küçük bir gecikmeyi günlerce konuşur, her zaman **pireyi deve yapar**.',
            'E': 'Çocuklarını ablasına bırakınca **gözü arkada kalmadı**, işine rahatça gitti.',
        },
        'C',
        '“Ağzında bakla ıslanmamak”, sır saklayamamak demektir; kimseye bir şey anlatmayan, güvenilir biri için kullanılamaz. “Gözü arkada kalmamak” geride bıraktığı için kaygı duymamak, “burnunun direği sızlamak” çok üzülmek, “pireyi deve yapmak” önemsiz bir şeyi büyütmek, “ağzından girip burnundan çıkmak” türlü sözlerle kandırıp razı etmektir.',
    ),
    # düzey 2
    '0005': patch(
        'Aşağıdaki cümlelerin hangisinde altı çizili sözcük gerçek anlamıyla kullanılmıştır?',
        {
            'A': 'Akşam gelen beklenmedik haber, bayram sofrasında hepimizin ağzının tadını **kaçırdı**.',
            'B': 'Zor koşullarda elde ettiği başarı, onu çevresindekilerin gözünde iyice **büyüttü**.',
            'C': 'Yıkanan çamaşırları iyice sıktıktan sonra balkondaki ipe tek tek **astı**.',
            'D': 'Toplantıda söz almak isteyen genç memuru, müdür sert bakışlarıyla adeta **dondurdu**.',
            'E': 'Yaşlı kadının yalnızlığını anlattığı sözler, dinleyen herkesin içini **burktu**.',
        },
        'C',
        '"Çamaşırı ipe asmak" cümlesinde "asmak" sözcüğü gerçek (temel) anlamıyla kullanılmıştır. Diğer seçeneklerdeki altı çizili sözcükler mecaz anlam taşımaktadır.',
    ),
    # düzey 3
    '0006': patch(
        'Aşağıdaki cümlelerin hangisinde deyim, anlamına uygun bir bağlamda kullanılmamıştır?',
        {
            'A': 'Yeni işinde kısa sürede kendini gösterdi ve terfi aldı.',
            'B': 'Yıllarca biriktirdiği parayı bir gecede har vurup harman savurdu.',
            'C': 'Müdürünü kapıda görünce dili tutuldu, tek kelime edemedi.',
            'D': 'Arkadaşının başarısını duyunca gözleri parladı.',
            'E': 'Sınavı kazanınca etekleri tutuştu, havalara uçtu.',
        },
        'E',
        "'Etekleri tutuşmak' çok telaşlanmak, korkuya kapılmak demektir; sevinç bildiren bir bağlamda kullanılamaz. Diğer deyimler anlamlarına uygun kullanılmıştır.",
    ),
    # düzey 2
    '0007': patch(
        'Aşağıdaki cümlelerin hangisindeki ikileme, yakın anlamlı sözcüklerle oluşturulmuştur?',
        {
            'A': 'Bütün gün tarlada çalışan işçiler, akşam yorgun argın köye döndüler.',
            'B': 'Dağ köyüne giden eğri büğrü yolda eski araba birkaç kez yan yatacak gibi oldu.',
            'C': 'Kapıyı yavaş yavaş aralayıp odada uyuyan kardeşini uyandırmamaya çalıştı.',
            'D': 'Bankadaki sıra o kadar uzundu ki aşağı yukarı iki saat bekledik.',
            'E': 'Yalanlarını ne kadar gizlemeye çalışsa da er geç her şey ortaya çıkar.',
        },
        'A',
        "'Argın' da 'yorgun' anlamındadır; ikileme yakın anlamlı sözcüklerle kurulmuştur. 'Aşağı yukarı' ve 'er geç' karşıt anlamlı, 'yavaş yavaş' aynı sözcüğün tekrarı, 'eğri büğrü' anlamlı-anlamsız sözcükle kurulmuştur.",
    ),
    # düzey 3
    '0008': patch(
        '“Öğretmen, karmaşık konuyu **açık** bir dille anlattı.”\n\nBu cümledeki “açık” sözcüğü, aşağıdaki cümlelerin hangisinde aynı anlamda kullanılmıştır?',
        {
            'A': 'Eleştirilere **açık** bir yönetici olduğundan ekibi düşüncesini çekinmeden söylüyor.',
            'B': 'Mahalledeki fırın, bayram günlerinde de sabahın erken saatlerinde **açık** olur.',
            'C': 'Lacivert ceketinin altına **açık** renk bir gömlek giymiş, kravat takmamıştı.',
            'D': 'Kılavuz o kadar **açık** yazılmıştı ki cihazı kimseden yardım almadan kurabildik.',
            'E': 'Kurumdaki **açık** kadrolar için başvurular bu ayın sonuna kadar sürecek.',
        },
        'D',
        'Verilen cümlede “açık”, kolay anlaşılır anlamındadır; yardım almadan kullanılabilen kılavuz için de aynı anlam geçerlidir. Yönetici için “hoşgörüyle karşılayan”, gömlek için “koyu olmayan”, fırın için “çalışır durumda”, kadro için “boş, görevlisi olmayan” anlamı söz konusudur.',
    ),
    # düzey 2
    '0009': patch(
        'Aşağıdaki cümlelerin hangisinde “göz” sözcüğü “görme organı” anlamında kullanılmıştır?',
        {
            'A': 'İki **göz** odadan oluşan bu küçük evde dört çocuk büyütmüşler.',
            'B': 'Köprünün orta **gözü**, geçen yılki selde büyük ölçüde zarar görmüştü.',
            'C': 'Yamaçtaki **gözden** çıkan su, köyün bütün bahçelerini sulamaya yetiyor.',
            'D': 'Kışlıkları kaldırdıktan sonra dolabın alt **gözüne** kitaplarını yerleştirdi.',
            'E': 'Karanlığa alışamayan **gözü**, koridorda bir süre hiçbir şey seçemedi.',
        },
        'E',
        'Karanlıkta bir şey seçemeyen “göz”, görme organıdır. Öteki cümlelerde sözcük; dolabın bölmesini, köprünün ayakları arasındaki açıklığı, suyun kaynağını ve evin odalarını anlatır.',
    ),
    # düzey 2
    '0010': patch(
        '"Taşıma su ile değirmen dönmez." atasözünün anlamı aşağıdakilerden hangisidir?',
        {
            'A': 'Yeterince emek harcanmadan, çalışılmadan kalıcı başarı sağlanamaz.',
            'B': 'İnsanlar birlik olup güçlerini birleştirdiğinde her işin üstesinden gelir.',
            'C': 'Herkes ancak kendi gücünün yettiği işe girişmeli, fazlasına kalkışmamalıdır.',
            'D': 'Sürekli olmayan, dışarıdan sağlanan kaynakla bir iş yürütülemez.',
            'E': 'Sabırla bekleyip doğru zamanı kollayan kişi eninde sonunda amacına ulaşır.',
        },
        'D',
        'Bu atasözü, kalıcı-kendine ait olmayan, dışarıdan taşınan kaynakla bir işin sürdürülemeyeceğini anlatır. Doğru yorum, süreksiz-dış kaynağın işi yürütemeyeceğini belirten seçenektir.',
    ),
    # düzey 3
    '0011': patch(
        '“Derginin bu sayısında da yalnızca genç öykücülere yer verilmiş.”\n\nBu cümleden aşağıdakilerin hangisi kesin olarak çıkarılabilir?',
        {
            'A': 'Bu sayıda, öyküsü ilk kez yayımlanan yazarlar çoğunluktadır.',
            'B': 'Dergi, kurulduğundan beri yalnızca genç öykücüleri yayımlamaktadır.',
            'C': 'Usta öykücüler, bu dergiye öykü göndermeyi bırakmıştır.',
            'D': 'Derginin bir sonraki sayısında da yalnızca genç öykücüler yer alacaktır.',
            'E': 'Daha önce de yalnızca genç öykücülere yer verilen bir sayı çıkmıştır.',
        },
        'E',
        '“Bu sayısında da” sözündeki “da”, aynı durumun daha önce en az bir kez yaşandığını bildirir. Bunun derginin kuruluşundan beri sürdüğü, sonraki sayıda da süreceği, usta öykücülerin tutumu ya da yazarların ilk öykülerinin yayımlandığı cümleden çıkarılamaz.',
    ),
    # düzey 2
    '0012': patch(
        'Kişinin görüşüne, duygusuna ya da beğenisine dayanan, doğruluğu kişiden kişiye değişebilen yargılara öznel yargı denir.\n\nAşağıdaki cümlelerin hangisinde böyle bir yargı yoktur?',
        {
            'A': 'Yazarın son romanı, sade diliyle her yaştan okura seslenebilen bir eser olmuş.',
            'B': 'Romanın son bölümleri, ilk bölümlerin aksine fazlasıyla aceleye getirilmiş.',
            'C': "Kitabın ilk baskısı 1998 yılında İstanbul'daki küçük bir yayınevinde yapıldı.",
            'D': 'Yazarın bugüne kadar yazdığı en akıcı ve en olgun eser kuşkusuz bu romandır.',
            'E': 'Romanın kahramanları o kadar inandırıcı çizilmiş ki onları tanıyor gibi oluyoruz.',
        },
        'C',
        'Kitabın yayımlandığı yıl ve yer, doğruluğu araştırılarak kanıtlanabilecek nesnel bir bilgidir. Diğer cümleler kişisel değerlendirme içerir.',
    ),
    # düzey 2
    '0013': patch(
        'Aşağıdaki cümlelerin hangisinde sitem söz konusudur?',
        {
            'A': 'Bunca yıldır aynı binadayız, bir kez olsun kapımı çalmadın.',
            'B': 'Bir daha odama habersiz girersen seninle bütün bağımı koparırım.',
            'C': 'O gün seni dinleseydim bugün bu sıkıntıların hiçbirini yaşamazdım.',
            'D': 'Üzüleceğini bilseydim o şakayı arkadaşlarının önünde yapmazdım.',
            'E': 'Bu sokakta akşamları araba koyacak tek bir boşluk kalmıyor.',
        },
        'A',
        'Sitem, yakın görülen birine kırgınlığı duyurmaktır; komşusunun hiç uğramadığını yüzüne söyleyen kişi sitem etmektedir. Araba koyacak yer bulamayan kişi durumdan yakınmakta, seni dinleseydim diyen pişmanlığını, şakayı yapmazdım diyen üzüntüsünü bildirmekte, habersiz girilmesini istemeyen kişi ise gözdağı vermektedir.',
    ),
    # düzey 2
    '0014': patch(
        '“Trafik yoğun olursa toplantıya biraz gecikebiliriz.” cümlesinde bir yargının gerçekleşmesi kesin değil, olası olarak bildirilmiştir.\n\nAşağıdaki cümlelerden hangisi böyle bir anlam taşımaz?',
        {
            'A': 'Arabanın kapısını kilitledim ama galiba anahtarı kontakta unuttum.',
            'B': 'Yönetim kurulu toplantısı yarın saat üçte şirketin merkez binasında başlayacak.',
            'C': 'Hava durumu öğleden sonra sağanak yağabileceğini söylüyor, şemsiyeni yanına al.',
            'D': 'Hafta sonu işlerimizi erken bitirirsek belki biz de akşam size uğrarız.',
            'E': 'Sabah yedide evden çıktığına göre bu saatte çoktan şehre varmış olmalı.',
        },
        'B',
        "'Olmalı, belki, -abilir, galiba' ifadeleri cümlelere olasılık anlamı katar. Toplantının saatini bildiren cümlede olasılık değil kesinlik vardır.",
    ),
    # düzey 2
    '0015': patch(
        '“Kitap fuarı bu yıl da ilgi gördü ancak satışlar geçen yılki düzeyine ulaşamadı.”\n\nBu cümleden aşağıdakilerden hangisi kesin olarak çıkarılabilir?',
        {
            'A': 'Kitap fiyatları geçen yıla göre artmıştır.',
            'B': 'Fuarın gelecek yıl yapılıp yapılmayacağı belli değildir.',
            'C': 'Satışların düşmesi, ziyaretçi sayısının azalmasına bağlıdır.',
            'D': 'Fuar, daha önceki yıllarda da ilgi görmüştür.',
            'E': 'Fuara geçen yıl daha çok yayınevi katılmıştır.',
        },
        'D',
        '“Bu yıl da” sözü, fuarın daha önce de ilgi gördüğünü bildirir. Cümlede satışların geçen yılki düzeye ulaşamadığı söylenir; ancak bunun nedeni, kitap fiyatları, yayınevi sayısı ya da gelecek yılki fuar hakkında bilgi verilmez.',
    ),
    # düzey 3
    '0016': patch(
        '“Genç yazar, ilk romanında **kendi sesini bulmak** yerine ustaların gölgesinde kalmış.”\n\nBu cümledeki altı çizili sözle anlatılmak istenen aşağıdakilerden hangisidir?',
        {
            'A': 'Yapıtını sesli okuyarak yeniden düzenlemek',
            'B': 'Düşüncelerini çekinmeden dile getirmek',
            'C': 'Okurların beğenisini kısa sürede kazanmak',
            'D': 'Kendine özgü bir anlatım oluşturmak',
            'E': 'Yaşadıklarını romanına konu edinmek',
        },
        'D',
        '“Ustaların gölgesinde kalmak” başkalarının etkisinden kurtulamamaktır. Bunun karşısına konan “kendi sesini bulmak” da yazarın kendine özgü bir anlatım, bir üslup oluşturması demektir. Öteki açıklamaların cümledeki karşıtlıkla ilgisi yoktur.',
    ),
    # düzey 2
    '0017': patch(
        'Bir durumu, olayı ya da özelliği olduğundan çok daha büyük veya etkili göstererek anlatıma güç katmaya abartma denir.\n\nAşağıdaki cümlelerin hangisinde abartma söz konusudur?',
        {
            'A': 'Eski evin pencereleri, sokaktan geçenleri sessizce izliyordu.',
            'B': 'Sonbahar, parkın ağaçlarına sarı bir elbise giydirmişti.',
            'C': 'Yolda öyle acıkmıştım ki bir fırın ekmeği tek başıma bitirebilirdim.',
            'D': 'Gölün yüzeyi, sabahın ilk saatlerinde ayna gibi parlıyordu.',
            'E': 'Bu kararı vermeden önce haftalarca ince eleyip sık dokudu.',
        },
        'C',
        'Bir kişinin bir fırın ekmeği bitirebileceğini söylemesi, açlığı olduğundan çok büyük gösterir; bu abartmadır. Pencerelerin izlemesi ve sonbaharın elbise giydirmesi kişileştirme, gölün aynaya benzetilmesi benzetmedir. “İnce eleyip sık dokumak” ise titiz davranmayı anlatan bir deyimdir.',
    ),
    # düzey 2
    '0018': patch(
        'Aşağıdaki cümlelerin hangisinde neden-sonuç ilişkisi vardır?',
        {
            'A': 'Haftalarca düzenli çalıştığı hâlde sınavdan beklediği puanı alamadı.',
            'B': 'Her gün düzenli çalışırsan bu sınavdan yüksek bir puan alırsın.',
            'C': 'Sınavdan yüksek bir puan almak için haftalarca düzenli çalıştı.',
            'D': 'Haftalarca düzenli çalıştığı için sınavdan yüksek bir puan aldı.',
            'E': 'Sınav bitince arkadaşlarıyla okulun arka bahçesinde buluştu.',
        },
        'D',
        '“Çalıştığı için” sözü, yüksek puanın nedenini bildirir. “Almak için” yapısında “için” edatı amaç bildirir. “Çalıştığı hâlde” karşıtlık, “çalışırsan” koşul, “bitince” ise zaman ilişkisi kurar.',
    ),
    # düzey 3
    '0019': patch(
        '“Sanatçı, bu öykülerinde söyleyeceğinin yarısını söyleyip gerisini okura bırakıyor.”\n\nBu cümlede sanatçının hangi özelliği üzerinde durulmaktadır?',
        {
            'A': 'Okuru anlamın kurulmasına ortak etmesi',
            'B': 'Düşüncelerini ayrıntılı biçimde açıklaması',
            'C': 'Öykülerini yarım bırakıp sonradan tamamlaması',
            'D': 'Olayları okurun tanıdığı çevrelerde geçirmesi',
            'E': 'Okurun beğenisine uygun konular seçmesi',
        },
        'A',
        '“Gerisini okura bırakmak”, anlatılmayan bölümün okur tarafından tamamlanmasını istemektir; böylece okur anlamın kurulmasına katılır. Cümlede konu seçimi, çevre ya da öykülerin sonradan tamamlanması anlatılmıyor; ayrıntılı açıklama ise söylenenin tersidir.',
    ),
    # düzey 2
    '0020': patch(
        '“Erken gelirsen seni de konsere götürürüz.” cümlesinde bir eylemin gerçekleşmesi başka bir eylemin gerçekleşmesine bağlanmıştır.\n\nAşağıdaki cümlelerin hangisinde böyle bir koşula bağlılık söz konusu değildir?',
        {
            'A': 'Yağmur başlayınca bahçedeki masayı toplayıp hep birlikte içeri girdik.',
            'B': 'Bu gece erken yatarsan sabah sınava çok daha dinç kalkarsın.',
            'C': 'Annenden izin alırsan hafta sonu bizimle kampa gelebilirsin.',
            'D': 'Biraz acele etmezsen son otobüse yetişemeyeceğiz, haberin olsun.',
            'E': 'Düzenli çalışırsan yıl sonundaki sınavı rahatlıkla başarırsın.',
        },
        'A',
        'Diğer cümlelerde bir durum, bir koşulun gerçekleşmesine bağlanmıştır ("-sa/-se": yatarsan, alırsan, etmezsen, çalışırsan). "Yağmur başlayınca içeri girdik" ise bir koşulu değil, gerçekleşmiş bir zaman ilişkisini anlatır; koşula bağlılık yoktur.',
    ),
    # düzey 3
    '0021': patch(
        "I. Yönetmenin son filmi, izleyiciler arasında çok **tuttu**.\nII. Çocuk, annesinin elini sıkıca **tuttu**.\nIII. Ankara'dan Konya'ya yolculuk üç saat **tuttu**.\nIV. Dün gece yağan kar **tutmadı**, sabaha eriyip gitti.\nV. Yaşlı adamın kolunu **tutup** karşıya geçirdi.\n\nNumaralanmış cümlelerde kalın yazılmış sözcük kaç farklı anlamda kullanılmıştır?",
        {
            'A': 'İki',
            'B': 'Dört',
            'C': 'Üç',
            'D': 'Bir',
            'E': 'Beş',
        },
        'B',
        'I. cümlede “beğenilmek, ilgi görmek”; II ve V. cümlelerde “elle kavramak”; III. cümlede “sürmek, zaman almak”; IV. cümlede “erimeden yerde kalmak” anlamı vardır. II ile V aynı anlamda olduğundan sözcük dört farklı anlamda kullanılmıştır.',
    ),
    # düzey 3
    '0022': patch(
        '“Yıllar sonra döndüğü kasabada **köklü** bir değişimle karşılaştı.”\n\nBu cümledeki “köklü” sözcüğünün anlamı aşağıdakilerden hangisidir?',
        {
            'A': 'Herkesçe benimsenen',
            'B': 'Eskiye dayanan, geçmişi olan',
            'C': 'Temele inen, esaslı',
            'D': 'Birdenbire ortaya çıkan',
            'E': 'Yavaş yavaş gerçekleşen',
        },
        'C',
        '“Köklü değişim”, yüzeyde kalmayan, temele inen, esaslı değişimdir. “Köklü” sözcüğü “köklü bir aile” örneğinde “eskiye dayanan, geçmişi olan” anlamına gelir; ancak bu cümlede değişimin niteliğini anlatır.',
    ),
    # düzey 2
    '0023': patch(
        '“Yeni müdür, işleri kısa sürede **yoluna koydu**.”\n\nAşağıdaki cümlelerin hangisinde altı çizili deyim, bu cümledeki deyime anlamca en yakındır?',
        {
            'A': 'Gecikmenin büyüdüğünü görünce kurul, sonunda duruma **el koydu**.',
            'B': 'Sorumluluk almaktan çekindiği için bu işte de **yan çizdi**.',
            'C': 'Yıllardır karmakarışık duran arşivi iki haftada **hâle yola koydu**.',
            'D': 'Kimsenin üstlenmediği o güç işin tek başına **altından kalktı**.',
            'E': 'Raporu zamanında yetiştirmek için bütün ekip **kolları sıvadı**.',
        },
        'C',
        '“Yoluna koymak” ve “hâle yola koymak” deyimleri, karışık ya da aksayan bir işi düzene sokmayı anlatır. “El koymak” bir işi yetkisi altına almak, “kolları sıvamak” işe girişmek, “altından kalkmak” güç bir işi başarmak, “yan çizmek” ise işten kaçınmaktır.',
    ),
    # düzey 3
    '0024': patch(
        'Yaşlı balıkçı sabah (I) **erkenden** kayığına bindi. Denizin (II) **sessizliği**, onun yorgun (III) **yüreğine** iyi geliyordu. Ağlarını attıktan sonra (IV) **kıyıya** baktı; yıllar önce kaybettiği eşinin (V) **gölgesi** hâlâ oradaydı sanki.\n\nBu parçada numaralanmış sözcüklerden hangi ikisi gerçek anlamı dışında kullanılmıştır?',
        {
            'A': 'III ve V',
            'B': 'I ve II',
            'C': 'II ve IV',
            'D': 'IV ve V',
            'E': 'I ve IV',
        },
        'A',
        "'Yorgun yüreği' sözünde yürek, organ anlamında değil 'gönül, duygular' anlamında; 'eşinin gölgesi' sözünde gölge 'hayali, anısı' anlamında kullanılmıştır. Diğer sözcükler gerçek anlamlarındadır.",
    ),
    # düzey 2
    '0025': patch(
        '“Sütten ağzı yanan yoğurdu üfleyerek yer.” atasözüyle anlatılmak istenen aşağıdakilerden hangisidir?',
        {
            'A': 'Deneyimli kişi, karşılaştığı güçlüklerin üstesinden kolayca gelir.',
            'B': 'Zarar gören kişi, uğradığı zararı başkalarına da yaşatmak ister.',
            'C': 'Zarar gören kişi, benzer durumlarda gereğinden çok temkinli davranır.',
            'D': 'Acele eden kişi, yaptığı işten beklediği sonucu alamaz.',
            'E': 'Tedbirsiz davranan kişi, er geç büyük bir zararla karşılaşır.',
        },
        'C',
        'Atasözünde, sütten ağzı yanan kişinin sıcak olmayan yoğurdu bile üflediği söylenir; bir kez zarar görenin benzer durumlarda aşırı temkinli davrandığı anlatılır. Öteki yargılar tedbirsizlik, deneyim, acelecilik ve zararı başkasına yaşatma üzerinedir; atasözünün konusu bunlar değildir.',
    ),
    # düzey 2
    '0026': patch(
        'Bir yargının, dayandığı neden ya da kanıtla birlikte bildirilmesine gerekçeli anlatım denir.\n\nAşağıdaki cümlelerin hangisinde yargı gerekçesiyle birlikte verilmiştir?',
        {
            'A': 'Belediye, kapanan dağ yolunu yarın sabah iş makineleriyle açmayı planlıyor.',
            'B': 'Kar yağışı bu hızla sürerse belediye, dağ yolunu akşam saatlerinde yeniden kapatacak.',
            'C': 'Fırtınanın ardından dağ yolunun yeniden kapanıp kapanmayacağını kimse bilmiyor.',
            'D': 'Bu dağ yolu kışın sık sık kapanır; bölgeye düşen kar, kimi günler iki metreyi bulur.',
            'E': 'Dağ yolunun yarına kadar açılması için ekipler gece boyunca çalışmayı sürdürdü.',
        },
        'D',
        'Yolun kışın sık sık kapandığı yargısı, noktalı virgülden sonra gelen “kar iki metreyi bulur” bilgisiyle gerekçelendirilmiştir. Öteki cümlelerde koşul, amaç, belirsizlik ve plan bildirilir; bir yargının gerekçesi verilmez.',
    ),
    # düzey 2
    '0027': patch(
        '“Ağır” sözcüğü aşağıdaki cümlelerin hangisinde “ölçülü, ağırbaşlı” anlamında kullanılmıştır?',
        {
            'A': 'Toplantıda söylediği **ağır** sözler, genç arkadaşımızı derinden kırdı.',
            'B': 'Ustamız **ağır** bir adamdı; bir saatlik işi ancak akşama bitirirdi.',
            'C': 'Dedem geçen yıl **ağır** bir hastalık geçirdi ama şimdi oldukça iyi.',
            'D': 'Gece yediğimiz **ağır** yemekler yüzünden sabaha kadar uyuyamadım.',
            'E': 'Genç yaşına karşın **ağır** bir insandı; gereksiz yere tek söz etmezdi.',
        },
        'E',
        'Gereksiz yere konuşmayan kişi için kullanılan “ağır”, ölçülü ve ağırbaşlı demektir. Usta için “yavaş”, sözler için “kırıcı”, yemekler için “sindirimi güç”, hastalık için “tehlikeli, ciddi” anlamı söz konusudur.',
    ),
    # düzey 3
    '0028': patch(
        'Bir varlığı ya da kavramı, kendi adını kullanmadan onu tanıtan birkaç sözcükle anlatmaya dolaylama denir.\n\nAşağıdaki cümlelerin hangisinde bu anlatım biçimine başvurulmuştur?',
        {
            'A': 'Toprak, bu ovada yaşayanlara her zaman cömert davrandı.',
            'B': 'Meydandaki çınarlar, yüzyılların tanığı gibi duruyor.',
            'C': 'Ovadaki köyler, geçimini yıllardır beyaz altından sağlıyor.',
            'D': 'Altın fiyatları, faiz kararının ardından yükselişe geçti.',
            'E': 'Beyaz eşya üretimi, geçen yıl belirgin biçimde arttı.',
        },
        'C',
        '“Beyaz altın” sözüyle pamuk, adı söylenmeden anlatılmıştır; bu dolaylamadır. “Beyaz eşya” bir ürün grubunun kendi adıdır, “altın” gerçek anlamındadır. Toprağın cömert davranması kişileştirme, çınarların tanığa benzetilmesi ise benzetmedir.',
    ),
    # düzey 3
    '0029': patch(
        '“Onun için para, mutluluğun tek **anahtarı**ydı.”\n\nBu cümledeki “anahtar” sözcüğü, aşağıdaki cümlelerin hangisinde aynı anlamda kullanılmıştır?',
        {
            'A': 'Odanın ışık **anahtarı**, kapının hemen sağındaki duvardaydı.',
            'B': 'Ona göre kalıcı başarının **anahtarı**, sabırla ve düzenli çalışmaktı.',
            'C': 'Tesisatçı, paslanmış somunu İngiliz **anahtarıyla** güçlükle gevşetti.',
            'D': 'Sınavın cevap **anahtarı**, kurumun internet sitesinde yayımlandı.',
            'E': 'Evin yedek **anahtarını** her ihtimale karşı komşuya bıraktık.',
        },
        'B',
        'Verilen cümlede “anahtar”, istenen sonuca ulaştıran yol, araç anlamındadır; “başarının anahtarı” sözünde de bu anlam vardır. “Cevap anahtarı” doğru yanıtların listesidir. Öteki cümlelerde sözcük; somun sıkmaya, elektriği açıp kapamaya ve kilidi açmaya yarayan araçları gösterir.',
    ),
    # düzey 2
    '0030': patch(
        'Aşağıdaki cümlelerin hangisinde altı çizili sözcük mecaz anlamıyla kullanılmıştır?',
        {
            'A': 'Gece yarısı **kara** bir kedi sessizce bahçenin duvarından atladı.',
            'B': 'Sabahtan beri gökyüzünde **kara** bulutlar toplanıyor, rüzgâr sertleşiyordu.',
            'C': 'Akşam gelen o **kara** haber, bayram sevincimizi bir anda yok etti.',
            'D': 'Öğretmen, sorunun çözümünü **kara** tahtaya adım adım yazarak anlattı.',
            'E': 'Soğuk havada üstüne kalın, **kara** bir palto giyip öyle çıktı.',
        },
        'C',
        '"Kara haber" tamlamasında "kara", renk anlamını değil, kötü-üzücü anlamını taşır; bu mecaz kullanımdır. Diğer seçeneklerde "kara" gerçek renk anlamıyla geçmiştir.',
    ),
    # düzey 2
    '0031': patch(
        '“Kilo vermek için her sabah sahilde yürüyüş yapıyor.” cümlesinde eylemin hangi amaçla yapıldığı belirtilmiştir.\n\nAşağıdaki cümlelerin hangisinde de yukarıdaki cümlede olduğu gibi amaç-sonuç ilişkisi vardır?',
        {
            'A': 'Gece boyunca yağan yağmur yüzünden sabah bütün sokaklar ıslaktı.',
            'B': 'Hava akşamüstü iyice soğuduğundan salondaki sobayı yaktık.',
            'C': 'Üniversite sınavını kazanmak için aylarca gece gündüz çalıştı.',
            'D': 'Düzenli çalıştığı için sınavı beklenenden çok daha rahat kazandı.',
            'E': 'Uzun yolculuktan çok yorulmuştu, bu yüzden akşam erkenden yattı.',
        },
        'C',
        '"Sınavı kazanmak için" ifadesi bir amacı, "gece gündüz çalıştı" bunun için yapılan eylemi verir; böylece amaç-sonuç ilişkisi kurulur. Diğer cümlelerde ise eylemin nedeni verilmiştir; neden-sonuç ilişkisi bulunur.',
    ),
    # düzey 2
    '0032': patch(
        'Kişiden kişiye değişmeyen, doğruluğu ya da yanlışlığı kanıtlanabilen yargılara nesnel yargı denir.\n\nAşağıdaki cümlelerin hangisi bu tür bir yargı içermektedir?',
        {
            'A': 'Annemin yaptığı bu yemek, bence ülkenin en lezzetli yemeklerinden biridir.',
            'B': 'Filmin hüzünlü müzikleri, izleyen herkesin içini derinden burkuyor.',
            'C': 'Bu şehrin en keyifli ve en renkli mevsimi kuşkusuz ilkbahardır.',
            'D': 'Konserde şarkı söyleyen genç kadının sesi hepimizi büyüledi.',
            'E': 'Şehir, üç büyük akarsuyun birleştiği geniş bir ovanın kenarına kurulmuştur.',
        },
        'E',
        'Şehrin üç akarsuyun birleştiği bir ovanın kenarına kurulmuş olması gözlemle ve belgeyle doğrulanabilen bir olgudur; bu nesnel yargıdır. Diğer seçenekler beğeni ve değerlendirme bildiren öznel yargılardır.',
    ),
    # düzey 2
    '0033': patch(
        'Bir yargının hiçbir kuşkuya ve tahmine yer bırakmadan, her durumda geçerli olacak biçimde bildirilmesi cümleye kesinlik anlamı katar.\n\nAşağıdaki cümlelerin hangisinde bu anlam vardır?',
        {
            'A': 'Gökyüzündeki bulutlara bakılırsa galiba yarın yağmur yağacak.',
            'B': 'Herkesin korktuğu bu sınav, sanıldığı kadar zor olmayabilir.',
            'C': 'İşlerimiz yetişirse belki hafta sonu size de uğrayabiliriz.',
            'D': 'Eksik belgeler tamamlanmadan başvurunuz hiçbir koşulda işleme alınmaz.',
            'E': 'Akşam altıda işten çıktığına göre bu saatte evde olmalı.',
        },
        'D',
        '“Hiçbir koşulda işleme alınmaz” sözü, tahmine ve kuşkuya yer bırakmaz; cümle kesinlik bildirir. Öteki cümlelerde “olmayabilir”, “belki”, “olmalı” ve “galiba” sözleri olasılık ya da tahmin anlamı katar.',
    ),
    # düzey 2
    '0034': patch(
        '“İyi çevirmen, öteki dile metnin sözcüklerini değil sesini taşır.”\n\nAşağıdakilerden hangisi anlamca bu cümleye en yakındır?',
        {
            'A': 'Çevirmen, karşılığını bulamadığı sözcükleri olduğu gibi bırakmalıdır.',
            'B': 'Sese dayanan metinler, başka bir dile çevrilince değerini yitirir.',
            'C': 'Çeviri bir metnin dili, asıl metnin dilinden daha akıcı olmalıdır.',
            'D': 'Çeviri yapmak isteyen kişi, iki dilin de sözcüklerini iyi bilmelidir.',
            'E': 'Başarılı çeviri, asıl metnin havasını yeni dilde de duyurabilendir.',
        },
        'E',
        'Cümlede “ses” sözüyle metnin havası, söyleyişi kastedilir; iyi çevirinin sözcük sözcük aktarmak değil bu havayı yeni dilde duyurmak olduğu söylenir. Karşılıksız sözcükler, iki dilin sözcüklerini bilme, çevrilince değer yitirme ve daha akıcı olma cümlede anlatılmaz.',
    ),
    # düzey 2
    '0035': patch(
        'Gerçekleşmemiş bir durumun, üzerinde düşünmek amacıyla gerçekleşmiş gibi kabul edilmesine varsayım denir.\n\nAşağıdaki cümlelerin hangisinde varsayım yoktur?',
        {
            'A': 'Diyelim son trene de yetişemedik, geceyi nerede geçireceğiz?',
            'B': 'Yarın erkenden yola çıkacağız, herhâlde akşama köye varırız.',
            'C': 'Tut ki bu iş planladığın gibi gitmedi, o zaman ne yapacaksın?',
            'D': 'Bir an için bütün yolların kapandığını düşünelim, ilaçlar nasıl ulaşacak?',
            'E': 'Sınavı kazandığını varsay, önce hangi bölümü seçerdin?',
        },
        'B',
        '“Tut ki”, “varsay”, “diyelim” ve “bir an için … düşünelim” sözleri, gerçekleşmemiş bir durumu gerçekleşmiş gibi kabul ettirir. Yola çıkma planını bildiren cümlede ise yalnız “herhâlde” sözüyle bir tahmin vardır; varsayım yoktur.',
    ),
    # düzey 2
    '0036': patch(
        '“Yazar, bu öykü kitabında çocukluğunun geçtiği kasabayı ilk kez konu ediniyor; üstelik önceki öykülerinde hiç yapmadığı biçimde oranın ağzını kullanıyor.”\n\nBu cümleden aşağıdakilerin hangisi çıkarılamaz?',
        {
            'A': 'Yazar, bu kitabından önce de öykü yazmıştır.',
            'B': 'Yazarın önceki öyküleri bu kasabayı konu edinmemiştir.',
            'C': 'Yazar, çocukluğundan sonra kasabada hiç yaşamamıştır.',
            'D': 'Yazar, önceki öykülerinde bu ağzı kullanmamıştır.',
            'E': 'Yazarın çocukluk yılları bir kasabada geçmiştir.',
        },
        'C',
        'Yazarın çocukluğunun kasabada geçtiği bellidir ama sonraki yıllarda orada yaşayıp yaşamadığı söylenmez. “Önceki öykülerinde” sözü daha önce de öykü yazdığını, “ilk kez konu ediniyor” sözü o öykülerde kasabayı anlatmadığını, “hiç yapmadığı biçimde” sözü de yörenin ağzını önceden kullanmadığını gösterir.',
    ),
    # düzey 2
    '0037': patch(
        'Aşağıdaki cümlelerin hangisinde bir eylemin gerçekleşmesi koşula bağlanmıştır?',
        {
            'A': 'Kalabalığa kalmamak üzere sabahın erken saatinde yola çıktılar.',
            'B': 'Günlerce anlatsa da söylediklerine kimseyi inandıramadı.',
            'C': 'Köprü onarımda olduğundan ilçeye ancak akşam ulaşabildik.',
            'D': 'Bu kitabı cuma günü getirmek üzere ödünç alabilirsin.',
            'E': 'Yağmur başlayınca satıcılar tezgâhlarını aceleyle topladılar.',
        },
        'D',
        'Kitabın ödünç alınması, cuma günü geri getirilmesi koşuluna bağlanmıştır. Erken yola çıkanların cümlesinde “üzere” amaç bildirir. “Başlayınca” zaman, “anlatsa da” karşıtlık, “olduğundan” neden bildirmektedir.',
    ),
    # düzey 2
    '0038': patch(
        'Aşağıdaki cümlelerin hangisinde bir değişimden söz edilmemektedir?',
        {
            'A': 'Göl kıyısındaki evlerde kışın kimse oturmuyor.',
            'B': 'Bu sokağın esnafı son yıllarda birbirini tanımaz oldu.',
            'C': 'Dedem artık sabah yürüyüşlerine tek başına çıkmıyor.',
            'D': 'Yazar, ilk kitaplarındaki şiirsel dilden giderek uzaklaşıyor.',
            'E': 'Kasabanın gençleri bağ bozumuna ilgi göstermez hâle geldi.',
        },
        'A',
        'Göl kıyısındaki evlerle ilgili cümle, yinelenen bir durumu bildirir; eskiden farklı olduğunu göstermez. “Tanımaz oldu”, “artık çıkmıyor”, “giderek uzaklaşıyor” ve “göstermez hâle geldi” sözleri ise önceki durumun değiştiğini anlatır.',
    ),
    # düzey 3
    '0039': patch(
        'Bir sözcüğün, benzetme amacı gütmeden, aralarındaki ilgiden yararlanılarak başka bir sözcüğün yerine kullanılmasına ad aktarması (mecazımürsel) denir.\n\nAşağıdaki cümlelerin hangisinde ad aktarması yapılmıştır?',
        {
            'A': 'Konser için satışa çıkarılan biletler günler önceden tükenmişti.',
            'B': 'Sanatçı sahneye çıktığı anda salonun ışıkları yavaşça söndü.',
            'C': 'Konserin sonunda bütün salon ayağa kalkıp sanatçıyı dakikalarca alkışladı.',
            'D': 'Konser başladığında salonda yaklaşık bin beş yüz kişi bulunuyordu.',
            'E': 'Konser salonunun duvarları yaz tatilinde açık renge boyanmıştı.',
        },
        'C',
        "Ayağa kalkıp alkışlayan salon değil, salondaki insanlardır; 'salon' sözcüğü içinde bulunanları anlatmak için kullanılmıştır. Bu, benzetme amacı gütmeden yapılan ad aktarmasıdır.",
    ),
    # düzey 2
    '0040': patch(
        '“Proje boyunca ekipten yalnızca Selin, çalışma programının dışına çıkmadı.”\n\nBu cümleden aşağıdakilerden hangisi kesin olarak çıkarılabilir?',
        {
            'A': 'Selin, ekibin en deneyimli üyesidir.',
            'B': 'Çalışma programını Selin hazırlamıştır.',
            'C': 'Proje, planlanan tarihten sonra bitmiştir.',
            'D': 'Ekipte programa uymayanlar olmuştur.',
            'E': 'Program, gerçekçi bir takvime dayanmamaktadır.',
        },
        'D',
        "“Yalnızca Selin” sözü, ekipteki öteki kişilerin programın dışına çıktığını gösterir. Selin'in deneyimi, projenin bitiş tarihi, programı kimin hazırladığı ve takvimin gerçekçiliği konusunda cümlede bilgi yoktur.",
    ),
    # düzey 3
    '0041': patch(
        '“Dağın **eteğinde** kurulmuş küçük bir köydü burası.”\n\nBu cümledeki “etek” sözcüğü, aşağıdaki cümlelerin hangisinde aynı anlamda kullanılmıştır?',
        {
            'A': 'Uzun masa örtüsünün **etekleri** neredeyse yere değiyordu.',
            'B': 'Çadırın **eteğini** taşlarla bastırıp rüzgârın içeri girmesini önledik.',
            'C': 'Çocuk, kalabalıkta kaybolmamak için annesinin **eteğine** tutundu.',
            'D': 'Höyüğün **eteğinde** yapılan kazılarda eski bir su kanalı bulundu.',
            'E': 'Annesinin doğum gününde aldığı yeni **etek** ona çok yakışmıştı.',
        },
        'D',
        'Verilen cümlede “etek”, bir yükseltinin alt bölümüdür. Höyük de toprağın yığılmasıyla oluşmuş bir tepe olduğundan aynı anlam oradadır. Çadır ve örtüde sözcük kumaşın alt kenarını, öteki iki cümlede ise giysiyi anlatır.',
    ),
    # düzey 2
    '0042': patch(
        'Aşağıdaki cümlelerin hangisinde "yüz" sözcüğü diğerlerinden farklı bir anlamda kullanılmıştır?',
        {
            'A': 'Durgun suyun **yüzünde** sonbahardan kalan sarı yapraklar süzülüyordu.',
            'B': 'Uzun süre kullanılmayan masanın **yüzü** kalın bir toz tabakasıyla kaplanmıştı.',
            'C': 'Fırtınanın ardından denizin **yüzü** bugün ayna gibi durgundu.',
            'D': 'Gece yarısı gölün **yüzü** ay ışığıyla gümüş gibi parlıyordu.',
            'E': 'Annem misafir odasındaki yastıkların **yüzünü** yenileriyle değiştirdi.',
        },
        'E',
        'Diğer cümlelerde "yüz", bir şeyin üst-dış bölümü anlamındadır (suyun yüzü, denizin yüzü gibi). Yastığın "yüzü" ise üzerine geçirilen kılıf anlamındadır; bu kılıf anlamı sözcüğü diğerlerinden ayırır.',
    ),
    # düzey 2
    '0043': patch(
        'Aşağıdaki deyimlerden hangisinin açıklaması yanlış verilmiştir?',
        {
            'A': 'Göz yummak: bir kusuru görmezden gelmek',
            'B': 'Kulak asmamak: duyduğunu kimseye söylememek',
            'C': 'Etekleri zil çalmak: çok sevinmek',
            'D': 'Kulak kabartmak: belli etmeden dinlemeye çalışmak',
            'E': 'Burun kıvırmak: küçümsemek, beğenmemek',
        },
        'B',
        '“Kulak asmamak”, söylenenlere önem vermemek, aldırmamak demektir; duyduğunu saklamakla ilgisi yoktur. Öteki deyimlerin açıklamaları doğrudur.',
    ),
    # düzey 2
    '0044': patch(
        'Aşağıdaki atasözü çiftlerinden hangisinde, atasözleri birbirine yakın anlamlı değildir?',
        {
            'A': 'İyilik eden iyilik bulur. – Merhametten maraz doğar.',
            'B': 'Üzüm üzüme baka baka kararır. – Körle yatan şaşı kalkar.',
            'C': 'Bal bal demekle ağız tatlı olmaz. – Lafla peynir gemisi yürümez.',
            'D': 'Mum dibine ışık vermez. – Terzi kendi söküğünü dikemez.',
            'E': 'Ak akçe kara gün içindir. – Sakla samanı, gelir zamanı.',
        },
        'A',
        '“İyilik eden iyilik bulur.” iyiliğin karşılıksız kalmayacağını, “Merhametten maraz doğar.” ise iyiliğin kimi zaman zarar getireceğini anlatır; bunlar yakın anlamlı değildir. Mum ile terzi, yakınına ya da kendine yararı dokunmamayı; akçe ile saman, ilerisi için biriktirmeyi; bal ile peynir gemisi, sözle iş yürümeyeceğini; üzüm ile kör, birlikte olunan kişilerden etkilenmeyi anlatır.',
    ),
    # düzey 2
    '0045': patch(
        'Aşağıdaki cümlelerin hangisinde bir deyim cümleye "çok dikkatli ve tedbirli davranmak" anlamı katmıştır?',
        {
            'A': 'Söylediklerimize kulak asmadan kendi bildiğini okumaya devam etti.',
            'B': 'Bu sorunu çözmek için günlerce kafa yordu, uzun uzun düşündü.',
            'C': 'Yıllardır tanıdığı arkadaşına güvenip bütün sırlarını açtı.',
            'D': 'Yeni işinde hata yapmamak için her adımını ölçüp biçerek atıyordu.',
            'E': 'Bu ay işinin başından aşkın olduğunu, tatile çıkamayacağını söyledi.',
        },
        'D',
        '"Adımını ölçüp biçmek", her hareketini dikkatle, tedbirli biçimde yapmayı anlatan bir deyimdir. Bu anlam yalnızca ilgili seçenekte vardır; diğer cümlelerdeki deyimler farklı anlamlar taşır.',
    ),
    # düzey 3
    '0046': patch(
        '“Genç yazarlar arasında bu içtenliği **yakalayan** pek az kişi var.”\n\nBu cümledeki “yakalamak” sözcüğü, aşağıdaki cümlelerin hangisinde aynı anlamda kullanılmıştır?',
        {
            'A': 'Düşmek üzere olan çocuğu son anda kolundan **yakaladı**.',
            'B': 'Öğretmen, yazıdaki iki küçük çelişkiyi daha ilk okuyuşta **yakaladı**.',
            'C': 'Eski ortağını binadan çıkarken **yakalayıp** borcunu hatırlattı.',
            'D': 'Orkestra, uzun provaların ardından aradığı uyumu sonunda **yakaladı**.',
            'E': 'Fırtına, balıkçıları tam kıyıya dönmeye hazırlanırken **yakaladı**.',
        },
        'D',
        'Verilen cümlede “yakalamak”, istenen bir niteliğe ulaşmak, onu elde etmek anlamındadır; aradığı uyuma ulaşan orkestra için de aynı anlam geçerlidir. Sözcük çelişki için “fark etmek”, fırtına için “ansızın bastırmak”, ortak için “gitmeden önce rastlayıp durdurmak”, çocuk için “tutmak” anlamındadır.',
    ),
    # düzey 2
    '0047': patch(
        'Aşağıdaki cümlelerin hangisinde karşıt anlamlı sözcüklerle kurulmuş bir ikileme vardır?',
        {
            'A': 'Eski püskü eşyaların hepsini hafta sonu bodrum katına taşıdık.',
            'B': 'Bu konuda az çok bilgim var, istersen raporu yazarken yardımcı olurum.',
            'C': 'Uzun yolculuktan yorgun argın dönünce yemek bile yemeden uyudu.',
            'D': 'Yaşlı adam, merdivenleri ağır ağır çıkarken iki kez durup dinlendi.',
            'E': 'Kimseye haber vermeden, bir sabah sessiz sedasız şehirden ayrılmış.',
        },
        'B',
        '“Az çok” ikilemesi karşıt anlamlı iki sözcükten kurulmuştur. “Sessiz sedasız” ve “yorgun argın” yakın anlamlı sözcüklerle, “ağır ağır” aynı sözcüğün yinelenmesiyle, “eski püskü” ise biri tek başına anlam taşımayan sözcüklerle oluşmuştur.',
    ),
    # düzey 2
    '0048': patch(
        'Aşağıdaki cümlelerin hangisinde "düşmek" sözcüğü "payına ayrılmak, isabet etmek" anlamında kullanılmıştır?',
        {
            'A': 'Babasından kalan mirastan ona yalnızca küçük bir tarla düştü.',
            'B': 'İlacını içtikten sonra çocuğun ateşi akşama doğru biraz düştü.',
            'C': 'Sonbahar rüzgârıyla ağaçlardaki yapraklar bir bir yere düştü.',
            'D': 'Kaldırımdaki buzu fark etmeyince dengesini kaybedip düştü.',
            'E': 'Hasat başlayınca sebze fiyatları geçen aya göre belirgin biçimde düştü.',
        },
        'A',
        '"Mirastan pay düşmek" kullanımında "düşmek", birine ayrılmak, isabet etmek anlamındadır. Diğerlerinde sözcük yukarıdan aşağıya inmek, azalmak ya da yere kapanmak anlamlarıyla geçmiştir.',
    ),
    # düzey 2
    '0049': patch(
        '“Görüşmeler geç saatlere kadar **sürdü**.”\n\nBu cümledeki “sürmek” sözcüğü, aşağıdaki cümlelerin hangisinde aynı anlamda kullanılmıştır?',
        {
            'A': 'Şirket, uzun süredir üzerinde çalıştığı ürünü piyasaya **sürdü**.',
            'B': 'Kaptan, yaklaşan fırtınaya karşın gemiyi limana doğru **sürdü**.',
            'C': 'Kahvaltıda kızarmış ekmeğine bolca tereyağı ve bal **sürdü**.',
            'D': 'Köylüler, yağmurun ardından tarlayı sabah erkenden **sürdü**.',
            'E': 'İki komşunun küslüğü, biri mahalleden taşınana dek **sürdü**.',
        },
        'E',
        'Görüşmelerin de küslüğün de “sürmesi”, belli bir zaman devam etmesidir. Öteki cümlelerde sözcük; satışa çıkarmak, bir taşıtı yönetmek, toprağı işlemek ve bir şeyi yüzeye yaymak anlamlarında kullanılmıştır.',
    ),
    # düzey 2
    '0050': patch(
        '“Usta şair, gençlerin dosyalarını okurken **cetvelini çekmecede bırakır**, her dizede yeni bir ses arardı.”\n\nBu cümlede altı çizili sözle anlatılmak istenen aşağıdakilerden hangisidir?',
        {
            'A': 'Gördüğü eksikleri dosya sahibine söylemekten kaçınmak',
            'B': 'Değerlendirirken kalıplaşmış ölçütlere bağlı kalmamak',
            'C': 'Gençlerin deneyimsizliğini hoşgörüyle karşılamak',
            'D': 'Dosyaları acele etmeden, birkaç kez baştan okumak',
            'E': 'Yalnızca kendi şiir anlayışına yakın olanları seçmek',
        },
        'B',
        'Cetvel bir ölçme aracıdır; onu çekmecede bırakmak, şiirleri hazır ölçülere vurmadan okumak demektir. “Yeni bir ses arardı” sözü de bunu destekler. Eksikleri gizleme, kendi anlayışına yakın olanı seçme, yeniden okuma ve hoşgörü cümlede anlatılmaz.',
    ),
    # düzey 2
    '0051': patch(
        '“Rüzgâr çok sert estiği için feribot seferleri iptal edildi.” cümlesinde yargılardan biri ötekinin nedenidir.\n\nAşağıdaki cümlelerin hangisinde böyle bir neden-sonuç ilişkisi yoktur?',
        {
            'A': 'Sınava zamanında yetişmek için sabah erkenden evden çıktı.',
            'B': 'Gece boyunca yağan yoğun yağmur yüzünden maç ertelendi.',
            'C': 'Hammadde fiyatları arttı, bu yüzden firmanın satışları düştü.',
            'D': 'Gün boyu çok yorulduğundan akşam erkenden uyuyakaldı.',
            'E': 'Yollar buz tuttuğu için valilik okulları bir gün tatil etti.',
        },
        'A',
        "'Sınava zamanında yetişmek için' erken çıkmanın amacını bildirir; cümlede amaç-sonuç ilişkisi vardır. Diğer cümlelerde eylemin nedeni verilmiştir.",
    ),
    # düzey 2
    '0052': patch(
        'Aşağıdaki cümlelerin hangisinde karşılaştırma yapılmamıştır?',
        {
            'A': 'Yeni evin odaları, eskisininkiler kadar güneş almıyor.',
            'B': 'Ustanın ne kadar sabırlı olduğunu yanında çalışınca anladım.',
            'C': 'Kardeşlerin en sakini, çocukluğundan beri ablamdı.',
            'D': 'Sahil yolu, manzarası bakımından ötekinden üstündür.',
            'E': 'Bu işi ondan iyi bilen birine bugüne kadar rastlamadım.',
        },
        'B',
        '“Ne kadar sabırlı olduğunu” sözü derece bildirir; usta başka biriyle karşılaştırılmaz. “Ondan iyi”, “kardeşlerin en sakini”, “ötekinden üstün” ve “eskisininkiler kadar” sözleri ise karşılaştırma bildirir.',
    ),
    # düzey 2
    '0053': patch(
        'I. Kervan yolu, eskiden bu köyün tam ortasından **geçerdi**.\n\nII. Dedemin adı, o yılların gazetelerinde sık sık **geçiyormuş**.\n\nIII. Bu inatçılık, ona babasından değil dedesinden **geçmiş**.\n\nIV. Sözünü ettiğiniz olay, dönemin hiçbir yayınında **geçmiyor**.\n\nV. Bu eski paralar artık hiçbir ülkede **geçmiyor**.\n\n“Geçmek” sözcüğü, numaralanmış cümlelerin hangilerinde aynı anlamda kullanılmıştır?',
        {
            'A': 'I ve III',
            'B': 'II ve IV',
            'C': 'II ve V',
            'D': 'III ve V',
            'E': 'IV ve V',
        },
        'B',
        'İkinci ve dördüncü cümlelerde “geçmek”, bir yayında yer almak, sözü edilmek anlamındadır. Birinci cümlede “yol, bir yerin içinden gitmek”, üçüncü cümlede “soya çekim yoluyla görünmek”, beşinci cümlede “kullanımda, geçerli olmak” anlamı vardır.',
    ),
    # düzey 2
    '0054': patch(
        'Aşağıdaki cümlelerin hangisinde karşıt anlamlı sözcükler bir arada kullanılmamıştır?',
        {
            'A': 'Kasabanın dar sokakları, çarşının sonunda geniş bir meydana açılırdı.',
            'B': 'Acı haberi de tatlı haberi de bize aynı sakin sesle verirdi.',
            'C': 'Eski dostlarını ararken yeni komşularını da ihmal etmezdi.',
            'D': 'Cömertliğiyle bilinen adamın cimri bir oğlu olmasına şaşırdık.',
            'E': 'Gelmeyeceğini söylediği toplantıya gelince salondakiler şaşırdı.',
        },
        'E',
        '“Gelmek” ile “gelmemek” karşıt anlamlı değildir; ikincisi birincinin olumsuzudur. Öteki cümlelerde “acı–tatlı”, “eski–yeni”, “cömert(lik)–cimri” ve “dar–geniş” karşıt anlamlı sözcükler olarak bir arada kullanılmıştır.',
    ),
    # düzey 2
    '0055': patch(
        'Aşağıdaki cümlelerin hangisinde konuşan kişi bir tahminde bulunmaktadır?',
        {
            'A': 'Tren epeyce gecikse de akşamki son vapura yetişmeyi başardık.',
            'B': 'Işıkları yanmadığına göre komşular yazlıktan henüz dönmemiş olmalı.',
            'C': 'Çorbaya limon sıkmadan önce tadına bir kez bakman gerekir.',
            'D': 'Müdürün söylediğine göre sonuçlar haftaya pazartesi açıklanacakmış.',
            'E': 'Yola çıkmadan önce kapıyı kilitleyip kilitlemediğine bakmalıydın.',
        },
        'B',
        'Işıkların yanmamasından yola çıkan kişi, “dönmemiş olmalı” diyerek kesin bilmediği bir durum için tahminde bulunur. Müdürle ilgili cümlede başkasından aktarma, çorbayla ilgili cümlede gereklilik, kapıyla ilgili cümlede eleştiri, trenle ilgili cümlede gerçekleşmiş bir olay vardır.',
    ),
    # düzey 2
    '0056': patch(
        'Aşağıdaki cümlelerin hangisinde yapıtın anlatımıyla ilgili bir değerlendirme yapılmıştır?',
        {
            'A': 'Kısa, kesik cümleler romanın gerilimini sonuna kadar ayakta tutuyor.',
            'B': 'Yazar, kahramanlarını çoğunlukla yoksul mahallelerden seçiyor.',
            'C': 'Kitaptaki olaylar, savaşın bittiği yıl küçük bir liman kentinde geçiyor.',
            'D': 'Kitap, yayımlandığı yıl iki ayrı kurumdan ödül almayı başardı.',
            'E': 'Roman, bir miras yüzünden dağılan üç kardeşin hikâyesine dayanıyor.',
        },
        'A',
        'Cümlelerin kısa ve kesik olduğu söylenip bunun gerilime etkisi belirtilmiştir; bu, anlatımla ilgili bir değerlendirmedir. Üç kardeşin hikâyesi konuyla, savaşın bittiği yıl zaman ve yerle, yoksul mahalleler kişilerle, ödüller ise kitabın gördüğü ilgiyle ilgilidir.',
    ),
    # düzey 2
    '0057': patch(
        'Aşağıdaki cümlelerin hangisinde iki eylemden birinin ötekinin hemen ardından gerçekleştiği anlatılmaktadır?',
        {
            'A': 'Haberi aldığında öteki yolcular çoktan yola çıkmıştı.',
            'B': 'Haberi almadan önce valizini kapının yanına koymuştu.',
            'C': 'Haberi almasına karşın yola çıkmakta acele etmedi.',
            'D': 'Yeni haberler aldıkça biraz daha kaygılanıyordu.',
            'E': 'Haberi alır almaz valizini toplayıp istasyona koştu.',
        },
        'E',
        '“Alır almaz” yapısı, haberi alma ile valizi toplama arasında zaman geçmediğini bildirir. “Aldığında” sözünden sonra gelen eylem daha önce bitmiştir; “almadan önce” öncelik, “almasına karşın” karşıtlık, “aldıkça” yinelenme ve artma anlamı katar.',
    ),
    # düzey 2
    '0058': patch(
        'Aşağıdaki cümlelerin hangisinde altı çizili sözcükte belirtilen eylemin gerçekleştiği kesin değildir?',
        {
            'A': 'Yola çıkmadan önce eski öğretmenine **uğramayı** aklına koymuştu.',
            'B': 'Kapıyı açık görünce içeriye **bakmaktan** kendini alamadı.',
            'C': 'Kalabalığa karşın son anda kürsünün önüne **ulaşabildi**.',
            'D': 'Ne kadar yorgun olursa olsun masasını **toplamadan** yatmadı.',
            'E': 'Merakına yenilip mektubun kimden geldiğini **sormadan** edemedi.',
        },
        'A',
        '“Aklına koymak” niyet bildirir; öğretmene uğranıp uğranmadığı belli değildir. “Sormadan edemedi” sorduğunu, “toplamadan yatmadı” masayı topladığını, “bakmaktan kendini alamadı” baktığını, “ulaşabildi” de kürsünün önüne vardığını kesin olarak bildirir.',
    ),
    # düzey 3
    '0059': patch(
        'Aşağıdaki cümlelerin hangisinde atasözü, anlamına uygun bir durumu anlatmak için kullanılmamıştır?',
        {
            'A': 'Önemsemediği küçük borç sonunda başını yaktı; ummadığın taş baş yarar.',
            'B': 'Bir kez dolandırılınca her teklife şüpheyle baktı; sütten ağzı yanan yoğurdu üfleyerek yer.',
            'C': 'Çocuğuna okuma alışkanlığını küçük yaşta kazandırdı; ağaç yaşken eğilir.',
            'D': 'Her ay az da olsa biriktirip sonunda evini aldı; damlaya damlaya göl olur.',
            'E': 'İşi tek başına yapmakta diretince günlerce uğraştı; üzüm üzüme baka baka kararır.',
        },
        'E',
        '“Üzüm üzüme baka baka kararır” atasözü, bir arada olan kişilerin birbirinden etkilendiğini anlatır; tek başına çalışmanın güçlüğüyle ilgisi yoktur. Öteki cümlelerde erken eğitim, küçümsenen şeyin verdiği zarar, yaşanan zarardan sonra temkinli olma ve azar azar birikme, atasözlerinin anlamına uygundur.',
    ),
    # düzey 2
    '0060': patch(
        'Aşağıdaki cümlelerin hangisinde düş kırıklığı söz konusudur?',
        {
            'A': 'Herkesin kötülediği otelde umduğumuzdan çok daha iyi ağırlandık.',
            'B': 'Biletler tükendiği için karşılaşmayı evde izlemeye karar verdik.',
            'C': 'Yolun uzun süreceğini biliyorduk, yanımıza kitap aldık.',
            'D': 'Yağmur yağacağını duyunca geziyi bir hafta sonraya erteledik.',
            'E': 'Günlerce övülen sergide beni etkileyen tek bir tablo bulamadım.',
        },
        'E',
        'Övgüler bir beklenti yaratmış, sergide etkileyici bir tablo bulunamayınca bu beklenti boşa çıkmıştır. Otelle ilgili cümlede de beklenenden farklı bir sonuç vardır ancak bu olumludur. Öteki cümlelerde yalnız bir durum karşısında alınan önlem ya da karar anlatılır.',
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
    print(f"1 paket / {len(PATCHES)} soru ('Türkçe — Sözcükte ve Cümlede Anlam' yapisal kalibrasyon) iki repoda dogrulandi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
