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
        '"Bu ustanın yaptığı türküler, dinleyenin yüreğine **işliyor**." cümlesinde altı çizili sözcüğün kattığı anlam aşağıdakilerden hangisidir?',
        {
            'A': 'Sıkça yinelenip durmak',
            'B': 'İnsanı derinden etkilemek',
            'C': 'Bir yüzeye oyularak çizilmek',
            'D': 'Ustalıkla süslenerek bezenmek',
            'E': 'Yavaş yavaş ilerlemek',
        },
        'B',
        '"İşlemek" sözcüğü burada gerçek anlamıyla (bir yüzeyi oymak, nakış yapmak) değil, mecaz anlamıyla kullanılmıştır: türkünün insanı içten, derinden etkilemesi. Bu yüzden doğru karşılık "insanı derinden etkilemek"tir; diğer seçenekler sözcüğün gerçek anlamına ya da ilgisiz anlamlara yöneliktir.',
    ),
    # düzey 2
    '0002': patch(
        'Aşağıdaki cümlelerin hangisinde altı çizili sözcük terim anlamıyla kullanılmıştır?',
        {
            'A': 'Geometri dersinde öğretmen, bir üçgenin iç **açıları** toplamının 180 derece olduğunu gösterdi.',
            'B': 'Sınav sonuçlarını öğrenen çocuğun **yüzü**, kapıdan girer girmez sevinçle aydınlandı.',
            'C': 'Gece yarısına kadar ders çalışınca yorgunluktan **gözleri** kapanmaya başlamıştı.',
            'D': 'Annemin bahçeye diktiği **güller**, bu yıl beklenenden çok daha erken açmıştı.',
            'E': 'Bayram tatilinde ailecek sabah erkenden **yola** çıkıp dedemlerin köyüne gittik.',
        },
        'A',
        'Terim, bir bilim ya da sanat dalına özgü anlamdır. "Açı", geometriye özgü bir kavram olarak kullanıldığından terim anlamı taşır. Diğer seçeneklerdeki sözcükler günlük, gerçek anlamlarıyla geçmiştir.',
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
        '"Damlaya damlaya göl olur." atasözüyle aşağıdakilerden hangisi anlamca aynı doğrultudadır?',
        {
            'A': 'Bir elin nesi var, iki elin sesi var.',
            'B': 'Dost kara günde belli olur.',
            'C': 'Azar azar öğrenen âlim olur.',
            'D': 'Bugünün işini yarına bırakma.',
            'E': 'Ateş düştüğü yeri yakar.',
        },
        'C',
        '"Damlaya damlaya göl olur", küçük birikimlerin zamanla büyük bir bütün oluşturduğunu anlatır. "Azar azar öğrenen âlim olur" da küçük kazanımların birikerek büyük bir sonuca ulaştığını söylediği için aynı doğrultudadır. Diğer atasözleri yardımlaşmayı, dostluğun sınanmasını, işi ertelememeyi ve acıyı en çok yaşayanın hissetmesini anlatır.',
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
        '"Sınavı kazanmış; ancak sonucu hâlâ öğrenememişti." cümlesinden kesin olarak çıkarılabilecek yargı aşağıdakilerden hangisidir?',
        {
            'A': 'Sonucu başkalarından öğrenecektir.',
            'B': 'Sonucu öğrenmek için çaba göstermemiştir.',
            'C': 'Sınav çok zor bir sınavdır.',
            'D': 'Sınav sonuçları geç açıklanmıştır.',
            'E': 'Kişi sınavda başarılı olmuştur.',
        },
        'E',
        'Cümlede kişinin sınavı kazandığı doğrudan belirtilmiştir; bu, kesin bir bilgidir. Sonucun neden öğrenilemediği, sınavın zorluğu ya da sonucun nasıl öğrenileceği cümlede yer almaz; bunlar çıkarılamaz.',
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
        'Sevilen ya da yakın bilinen birine, davranışından duyulan kırgınlığı yumuşak bir dille hissettirmeye sitem denir.\n\nAşağıdaki cümlelerin hangisinde sitem yoktur?',
        {
            'A': 'Bu güzel hediye için sana ne kadar teşekkür etsem az.',
            'B': 'Bir telefon edecek kadar da mı vaktin olmadı?',
            'C': 'Doğum günümü yine unutmuşsun, oysa ben seninkini hep hatırlarım.',
            'D': 'Bunca yıllık dostluğumuzdan sonra bunu bana nasıl yaparsın?',
            'E': 'Hastanede yatarken bir kez olsun arayıp sormadın.',
        },
        'A',
        'Sitem, kırgınlığın yakınma yoluyla dile getirilmesidir. Teşekkür bildiren cümlede kırgınlık değil minnet vardır; diğerleri karşıdakinin ilgisizliğinden yakınır.',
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
        '"Sözlerinde en küçük bir abartıya bile yer vermez, hep gördüğünü yazardı." cümlesinde yazarın hangi özelliği anlatılmaktadır?',
        {
            'A': 'Gerçekçi ve nesnel bir tutum benimsediği',
            'B': 'Okurları kolayca etkilediği',
            'C': 'Eserlerini ağır bir dille yazdığı',
            'D': 'Kendi yaşamını anlattığı',
            'E': 'Hayal gücünün çok geniş olduğu',
        },
        'A',
        'Yazarın abartıya yer vermeyip "hep gördüğünü" yazması, gerçeğe bağlı, nesnel bir tutum benimsediğini gösterir. Doğru seçenek bu gerçekçi tutumu belirtir; diğerleri cümlede yer almaz.',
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
        '"Çalışkan olduğu kadar da alçakgönüllü bir öğrenciydi." cümlesinden aşağıdakilerden hangisi çıkarılabilir?',
        {
            'A': 'Öğrenci çalışkandır ama alçakgönüllü değildir.',
            'B': 'Öğrenci çalışkan olsa da başarısızdır.',
            'C': 'Alçakgönüllülüğü çalışkanlığını gölgelemiştir.',
            'D': 'Öğrenci alçakgönüllü değil, kibirlidir.',
            'E': 'Öğrenci hem çalışkan hem alçakgönüllüdür.',
        },
        'E',
        '"Çalışkan olduğu kadar alçakgönüllü" ifadesi, öğrencide bu iki özelliğin birlikte ve dengeli biçimde bulunduğunu anlatır. Doğru çıkarım, her iki niteliğin de var olduğunu belirten seçenektir.',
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
        '"Az konuşan, çok dinleyen biriydi; bu yüzden herkes ona güvenirdi." cümlesinden aşağıdakilerden hangisi çıkarılamaz?',
        {
            'A': 'Kişi az konuşan biridir.',
            'B': 'Kişi iyi bir dinleyicidir.',
            'C': 'Güven, konuşkanlığından kaynaklanır.',
            'D': 'İnsanlar ona güven duyar.',
            'E': 'Suskunluğu güven kazanmasında etkilidir.',
        },
        'C',
        'Cümleye göre güven, kişinin az konuşup çok dinlemesinden kaynaklanır; konuşkanlığından değil. "Güven konuşkanlığından kaynaklanır" yargısı cümleyle çelişir ve çıkarılamaz.',
    ),
    # düzey 2
    '0037': patch(
        '"Ödevini bitirdikten sonra dışarı çıkabilirsin." cümlesinden aşağıdakilerden hangisi çıkarılır?',
        {
            'A': 'Dışarı çıkmak yasaktır.',
            'B': 'Ödev zaten bitirilmiştir.',
            'C': 'Ödev bitirilse de dışarı çıkılamaz.',
            'D': 'Dışarı çıkmak ödevin bitmesine bağlıdır.',
            'E': 'Dışarı çıkmak ödevden önce olmalıdır.',
        },
        'D',
        'Cümlede dışarı çıkma izni, ödevin bitirilmesi koşuluna bağlanmıştır. Doğru çıkarım, dışarı çıkmanın ödevin bitirilmesine bağlı olduğunu belirten seçenektir.',
    ),
    # düzey 2
    '0038': patch(
        '"Bu şiiri anlamak için birkaç kez okumak gerekir." cümlesinde şiirle ilgili aşağıdakilerden hangisi vurgulanır?',
        {
            'A': 'Kolayca anlaşılamayacak kadar kapalı olduğu',
            'B': 'Sözcüklerinin ezberlenmesinin son derece güç olduğu',
            'C': 'Yeni yazılmış olduğu',
            'D': 'Çok uzun olduğu',
            'E': 'Sesli okunması gerektiği',
        },
        'A',
        'Şiiri anlamak için birkaç kez okumanın gerekmesi, onun ilk okuyuşta kolayca çözülemeyen, kapalı bir anlatıma sahip olduğunu gösterir. Doğru seçenek bu kapalılığı belirtir.',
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
        '"Ağaç yaşken eğilir." atasözüyle anlatılmak istenen aşağıdakilerden hangisidir?',
        {
            'A': 'Eğitim küçük yaşta, karakter oturmadan verilmelidir.',
            'B': 'Acele edilen işten hayır gelmez.',
            'C': 'Doğa koşulları insanı zorlar.',
            'D': 'Yardımlaşmak insanı güçlü kılar.',
            'E': 'Herkes, yaptığı iyi ya da kötü her işin karşılığını mutlaka görür.',
        },
        'A',
        'Bu atasözü, insanın eğitilip yönlendirilmesinin küçük yaşta, kişilik henüz biçimlenmeden yapılması gerektiğini anlatır. Doğru yorum, erken yaşta eğitimin önemine değinen seçenektir.',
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
        '"Bu roman, savaşın insan ruhunda açtığı **derin** yaraları anlatıyor." cümlesindeki "derin" sözcüğünün anlamı aşağıdakilerden hangisidir?',
        {
            'A': 'Kolayca unutulup geçen',
            'B': 'Herkesçe bilinen, sıradan olan',
            'C': 'Dibi yüzeyden çok aşağıda olan',
            'D': 'Etkisi güçlü ve kalıcı olan',
            'E': 'Yeni ortaya çıkmış olan',
        },
        'D',
        'Burada "derin", fiziksel bir ölçüyü değil, etkisi güçlü ve kalıcı olan anlamını taşır (mecaz). "Dibi yüzeyden aşağıda olan" gerçek anlam olduğu için bağlama uymaz; diğerleri de sözcüğü karşılamaz.',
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
        '"Yıllarca bu konuda **kılı kırk yardı**." cümlesindeki altı çizili deyimin anlamı aşağıdakilerden hangisidir?',
        {
            'A': 'Kolay yoldan sonuç almak',
            'B': 'Çok ince eleyip titizlikle davranmak',
            'C': 'Sürekli sözünden dönmek',
            'D': 'Herkesle didişip durmak',
            'E': 'Bir işi özensizce, baştan savma biçimde yapıp geçmek',
        },
        'B',
        '"Kılı kırk yarmak", bir işi çok ince ayrıntısına kadar, titizlikle ele almak anlamındadır. Doğru karşılık, incelik ve titizliği belirten seçenektir.',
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
        '"Bu kitabı okursan olayları çok daha iyi anlarsın." cümlesinde aşağıdaki anlam ilişkilerinden hangisi vardır?',
        {
            'A': 'Beğeni',
            'B': 'Koşul-sonuç',
            'C': 'Amaç-sonuç',
            'D': 'Karşılaştırma',
            'E': 'Neden-sonuç',
        },
        'B',
        'Olayları daha iyi anlamanın gerçekleşmesi, kitabın okunması koşuluna bağlanmıştır ("...okursan..."). Bu, koşul-sonuç ilişkisidir; neden ya da amaç bildiren bir yapı yoktur.',
    ),
    # düzey 2
    '0053': patch(
        '"Keşke o gün ona o sözleri hiç söylemeseydim." cümlesinde aşağıdaki duygulardan hangisi ağır basar?',
        {
            'A': 'Özlem',
            'B': 'Pişmanlık',
            'C': 'Umut',
            'D': 'Derin şaşkınlık',
            'E': 'Öfke',
        },
        'B',
        '"Keşke ... söylemeseydim" kalıbı, yapılan bir davranıştan duyulan üzüntüyü, yani pişmanlığı anlatır. Cümlede özlem, şaşkınlık ya da umut sezdiren bir öğe yoktur.',
    ),
    # düzey 2
    '0054': patch(
        '"Bu sözler bir yazara değil, ancak yılların ustasına yakışır." cümlesinde aşağıdakilerden hangisi vurgulanmaktadır?',
        {
            'A': 'Ustalığın öğrenilemeyeceği',
            'B': 'Sözlerin yanlış anlaşıldığı',
            'C': 'Sözlerin sıradan olduğu',
            'D': 'Yazarlığın kolay bir uğraş olduğu',
            'E': 'Sözleri söyleyenin çok deneyimli olduğu',
        },
        'E',
        'Cümlede sözlerin ancak "yılların ustasına" yakışacağı belirtilerek, bunları söyleyenin uzun deneyime sahip, usta biri olduğu vurgulanır. Doğru seçenek, söyleyenin deneyimini öne çıkaran ifadedir.',
    ),
    # düzey 2
    '0055': patch(
        '"Ne kadar erken çıkarsak, o kadar rahat ederiz." cümlesinde anlamca aşağıdakilerden hangisi vurgulanır?',
        {
            'A': 'Rahat etmenin olanaksız olduğu',
            'B': 'İki durum arasında doğru orantı bulunduğu',
            'C': 'Erken çıkmanın gereksiz olduğu',
            'D': 'Yolculuğun çok uzun süreceği',
            'E': 'Geç çıkmanın yolculuk için daha uygun olacağı',
        },
        'B',
        '"Ne kadar ... o kadar ..." kalıbı, erken çıkma ile rahat etme arasında doğru orantılı bir ilişki kurar: biri arttıkça öteki de artar. Doğru seçenek bu orantıyı belirtir.',
    ),
    # düzey 2
    '0056': patch(
        '"Denemelerinde yalın bir dil kullanır, süslü anlatımdan kaçınır." cümlesinde yazarın hangi yönü belirtilmiştir?',
        {
            'A': 'Yapmacıksız, sade bir anlatımı benimsediği',
            'B': 'Okurları güldürmeyi amaçladığı',
            'C': 'Eserlerini çok uzun tuttuğu',
            'D': 'Şiir türünde de ürünler verdiği',
            'E': 'Konularını güncel olaylardan seçtiği',
        },
        'A',
        'Cümlede yazarın "yalın bir dil" kullandığı ve "süslü anlatımdan kaçındığı" belirtilir; bu, sade ve yapmacıksız bir anlatımı benimsediğini gösterir. Diğer seçenekler cümlede yer almayan bilgilerdir.',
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
        '"Yalnız bu konuda değil, hemen her konuda titiz davranırdı." cümlesinden aşağıdakilerden hangisi çıkarılır?',
        {
            'A': 'Titizliği pek çok alanı kapsar.',
            'B': 'Kişi titiz biri değildir.',
            'C': 'Kişi bu konuda özensizdir.',
            'D': 'Kişi tek bir konuda titizdir.',
            'E': 'Kişi titizliği sonradan kazanmıştır.',
        },
        'A',
        '"Yalnız bu konuda değil, hemen her konuda" ifadesi, kişinin titizliğinin tek bir alanla sınırlı olmayıp geniş bir alanı kapsadığını anlatır. Doğru çıkarım bu yaygınlığı belirten seçenektir.',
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
        '"Ne yaparsan yap, onu bu kararından döndüremezsin." cümlesinde aşağıdakilerden hangisi vurgulanır?',
        {
            'A': 'Kişinin kararsız olduğu',
            'B': 'Kişinin başkalarınca kolayca ikna edilebildiği',
            'C': 'Kararın henüz verilmediği',
            'D': 'Kararın yanlış olduğu',
            'E': 'Kişinin kararında son derece direndiği',
        },
        'E',
        '"Ne yaparsan yap ... döndüremezsin" ifadesi, hiçbir çabanın kişiyi kararından vazgeçiremeyeceğini, yani onun kararında kesin bir kararlılıkla direndiğini anlatır. Doğru seçenek bu direnci belirtir.',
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
