#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Türkçe — Yazım, Noktalama ve Anlatım Bozukluğu — YAPISAL kalibrasyon (kalip kok -> kural uygulamasi).

Hukuk ailesi yapisal kalibrasyon turu. Paketin 60 sorusunun TAMAMI yeniden
yazildi. tools/sgs/yapisal_pipeline.py ile uretildi.

Gerçek SGS 1-7 profiline göre baştan yazıldı (24 yazım, 18 noktalama, 18 anlatım bozukluğu); TDK Yazım Kılavuzu kurallarına dayanır. Eski pakette şıkların yarısı cevabı ele veren açıklayıcı parantez taşıyordu; iki soru birbiriyle çelişiyordu (zarf-fiil grubundan sonra virgül bir soruda yanlış, ötekinde doğru sayılıyordu) ve bir soru bozukluk olmayan cümleyi ('bütün öğrenciler ... girdiler') bozuk gösteriyordu. Yeni pakette paragraf içi ayraç noktalama, virgülün aynı görevi (numaralı cümleler), bozukluğun benzeri ve giderilme yolu soruları da var.

IKI KAPI: §5 boy (beraberlik + oncul secicileri DAHIL) · §1 bilissel duzey
(60'lik pakette duzey 0 <=6, duzey 0+1 <=24, duzey 2 >=24, duzey 3 >=12).

Dayanak: SGS Türkçe 2021-2026 kitapçıkları — biçim kalibrasyonu; TDK Yazım Kılavuzu
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
APP_ROOT = ROOT.parent / "smmm_sgs_pratik" / "assets"
RELATIVE_PATH = "content/turkce/yazim_noktalama_anlatim.json"
STYLE_REF = 'SGS Türkçe (gerçek sınav 1-7 profili)'
ONEK = "turkce-yazim-gen-"


def patch(stem, options, answer, solution, ref='Türkçe - yazım, noktalama, anlatım bozukluğu'):
    return {
        "stem": stem, "options": options, "answer": answer, "solution": solution,
        "source": {"kind": "generated", "styleRef": STYLE_REF,
                   "legislationRef": ref},
        "validYear": 2026, "mockExamId": None,
    }


_PATCHES = {
    # düzey 3
    '0001': patch(
        'Aşağıdaki cümlelerin hangisinde sayının yazımıyla ilgili bir yanlışlık yapılmıştır?',
        {
            'A': "Mahalle derneğinin toplantısı yarın saat 9.30'da okulun konferans salonunda başlayacak.",
            'B': 'Öğretmenimiz, ödev olarak kitabın III. bölümünü dikkatle okumamızı istedi.',
            'C': "Yazarın ilk romanı 1998'de küçük bir yayınevi tarafından yayımlandı.",
            'D': 'Kardeşim, ilçede düzenlenen satranç yarışmasında 3. olarak madalya aldı.',
            'E': "Açılış törenine beklenenin aksine 25'den fazla gazeteci ve fotoğrafçı geldi.",
        },
        'E',
        "Rakamla yazılan sayılara gelen ek, sayının okunuşuna göre yazılır: yirmi beşten → 25'ten. Diğer cümlelerde sıra sayısı, yıl ve saat yazımları doğrudur.",
    ),
    # düzey 2
    '0002': patch(
        'Aşağıdaki cümlelerin hangisinde anlamca çelişen sözcüklerin bir arada kullanılmasından kaynaklanan bir anlatım bozukluğu vardır?',
        {
            'A': 'İş yerindeki toplantı erken biterse kesinlikle yarın akşam size gelebilirim.',
            'B': 'Hava güzel olursa yarın büyük olasılıkla bisikletle size gelirim.',
            'C': 'Önemli bir işim çıkmazsa cumartesi günkü toplantıya kesinlikle katılacağım.',
            'D': 'Yarın sabah hastaneye gideceğim için toplantıya gelemeyebilirim.',
            'E': 'Söz verdiğim gibi yarın sabah mutlaka erkenden gelir, size yardım ederim.',
        },
        'A',
        "'Kesinlikle' kesinlik, '-ebilir' olasılık bildirir; iki anlam bir arada kullanılamaz.",
    ),
    # düzey 3
    '0003': patch(
        '“Bu soruları çözmek için yeterli zaman ve dikkat göstermedi.” cümlesindeki anlatım bozukluğunun nedeni aşağıdakilerden hangisidir?',
        {
            'A': 'Gereksiz sözcük kullanılması',
            'B': 'Özne eksikliği',
            'C': 'Anlamca çelişen sözcüklerin kullanılması',
            'D': 'Ortak yüklemin ögelerden birine uymaması',
            'E': 'Zaman uyumsuzluğu',
        },
        'D',
        "'Dikkat göstermek' doğrudur ama 'zaman göstermek' denmez; ortak yüklem 'zaman' sözüne uymaz: 'yeterli zaman ayırmadı ve dikkat göstermedi' olmalıdır.",
    ),
    # düzey 2
    '0004': patch(
        'Aşağıdaki cümlelerin hangisinde sayının yazımıyla ilgili bir yanlışlık yapılmıştır?',
        {
            'A': 'Yarışmaya bu yıl 8’inci kez katılan ekip, ödülü yine kaptırdı.',
            'B': 'Kalan üç yüz elli lirayı da ay sonunda ödeyeceğini söyledi.',
            'C': 'Ankete katılanların yüzde 40’ı bu soruyu yanıtsız bırakmış.',
            'D': 'Öğretmen, sınıftaki öğrencileri beşer kişilik gruplara ayırdı.',
            'E': 'Kolileri taşıyan işçilere günün sonunda 2’şer şişe su dağıtıldı.',
        },
        'E',
        'Üleştirme sayıları rakamla değil yazıyla gösterilir: “ikişer şişe”. “Üç yüz elli” ayrı yazılmış, “8’inci” sıra sayısında ek kesmeyle ayrılmış, “yüzde 40’ı” ve yazıyla gösterilen “beşer” doğru yazılmıştır.',
    ),
    # düzey 2
    '0005': patch(
        '“Sen ve arkadaşların bu işi zamanında bitireceksin.”\n\nBu cümledeki anlatım bozukluğunun benzeri aşağıdaki cümlelerin hangisinde vardır?',
        {
            'A': 'Bu yıl düzenli çalışırsak sen ve ben üniversite sınavını mutlaka başaracaksınız.',
            'B': 'Ali ile Ayşe, dün akşam yeni açılan sinemaya birlikte gitti.',
            'C': 'Bahçemizdeki meyve ağaçları her yıl ilkbaharda bembeyaz çiçek açar.',
            'D': 'Toplantıya katılan herkes, konu hakkındaki görüşünü açıkça söyledi.',
            'E': 'Son sınıf öğrencileri, sınav sonuçlarını büyük bir heyecanla bekliyor.',
        },
        'A',
        "'Sen ve ben' öznesi birinci çoğul kişiyi (biz) karşılar; yüklem 'başaracağız' olmalıdır.",
    ),
    # düzey 2
    '0006': patch(
        'Aşağıdaki cümlelerin hangisinde nokta yanlış kullanılmıştır?',
        {
            'A': 'Okulumuzdaki bilgi yarışması bu yıl 15. Mayıs günü yapılacak.',
            'B': 'II. Dünya Savaşı 1945 yılında sona erdi ve dünya haritası yeniden çizildi.',
            'C': 'Kardeşim, okullar arası koşu yarışmasında 3. olunca çok sevindi.',
            'D': 'Konferansın açılış konuşmasını Prof. Dr. Ali Kaya yaptı.',
            'E': 'Öğretmen, kitabın 25. sayfasındaki soruları ödev olarak verdi.',
        },
        'A',
        'Nokta, sıra bildirmek için sayılardan sonra konur; tarih bildiren gün sayılarından sonra konmaz: 15 Mayıs. Diğerlerinde nokta kısaltma ve sıra sayısı için doğru kullanılmıştır.',
    ),
    # düzey 2
    '0007': patch(
        'Aşağıdaki cümlelerin hangisinde birleşik eylemin yazımıyla ilgili bir yanlışlık vardır?',
        {
            'A': 'Salondaki gerginliği daha kapıdan girerken hissettim.',
            'B': 'Kurul, eksik belgeyle yapılan başvuruyu reddetti.',
            'C': 'Yokluğumuzun fark edilmeyeceğini düşünerek erken çıktık.',
            'D': 'Yıllar önce terkettiği kasabaya bir gün döneceğini biliyordu.',
            'E': 'Bunca kusurunu yakından görmesine karşın küçük kardeşini yine affetti.',
        },
        'D',
        '“Terk etmek” birleşik eyleminde ses düşmesi ya da türemesi olmadığından sözcükler ayrı yazılır: “terk ettiği”. “Fark edilmek” de bu nedenle ayrıdır. “Affetmek”, “hissetmek” ve “reddetmek” eylemlerinde ünsüz türemesi olduğu için bitişik yazım doğrudur.',
    ),
    # düzey 3
    '0008': patch(
        'Aşağıdaki cümlelerin hangisinde üç nokta, sıralanan örneklerin sürdürülebileceğini göstermek için kullanılmıştır?',
        {
            'A': 'Seni o kadar özledim ki her gün fotoğraflarına bakıp duruyorum...',
            'B': 'Ali... Ali... Neredesin, bütün bahçeyi aradım seni!',
            'C': 'Bir gün sana... Neyse, bunu şimdi konuşmanın zamanı değil.',
            'D': "“...Ne mutlu Türk'üm diyene!” sözünü her törende yeniden hatırlarım.",
            'E': 'Pazardan domates, biber, patlıcan... ne bulduysak aldık.',
        },
        'E',
        'Sıralanan sebzelerden sonra konan üç nokta, örneklerin sürdürülebileceğini gösterir. Diğerlerinde duygunun sözle anlatılamaması, sözün yarıda bırakılması, alıntının başının alınmaması ve seslenmenin yinelenmesi söz konusudur.',
    ),
    # düzey 3
    '0009': patch(
        'Aşağıdaki kısaltmalardan hangisinin ek alırken yazımı yanlıştır?',
        {
            'A': "kg.'dan",
            'B': "cm'den",
            'C': "TDK'nin",
            'D': "THY'ye",
            'E': "NATO'ya",
        },
        'A',
        "Ölçü kısaltmalarından sonra nokta konmaz: kg'dan. Büyük harfli kısaltmalara gelen ekler, kısaltmanın okunuşuna göre kesmeyle ayrılır (TDK'nin, THY'ye).",
    ),
    # düzey 3
    '0010': patch(
        '“Yeni müdürü bütün çalışanlar çok sayıyor ve güveniyor.”\n\nBu cümledeki anlatım bozukluğunun benzeri aşağıdaki cümlelerin hangisinde vardır?',
        {
            'A': 'Kardeşim bu yazarın kitaplarını çok seviyor ve her fırsatta sık sık bahsediyor.',
            'B': 'Kurul, öğrencilerin hazırladığı projeyi ayrıntılı biçimde inceledi ve onayladı.',
            'C': 'Çocuk, sert mizaçlı amcasından hem korkuyor hem çekiniyordu.',
            'D': 'Kardeşim bu yazarın kitaplarını çok seviyor ve boş zamanlarında okuyor.',
            'E': 'Kardeşine her konuda güveniyor ve onu çok seviyor.',
        },
        'A',
        "'Sevmek' belirtme (-i), 'bahsetmek' ayrılma (-den) durumunda tümleç ister; ortak 'bu yazarın kitaplarını' tümleci ikinci yükleme uymaz: '...ve onlardan sık sık bahsediyor'.",
    ),
    # düzey 2
    '0011': patch(
        'Aşağıdaki cümlelerin hangisinde büyük harflerin kullanımıyla ilgili bir yanlışlık vardır?',
        {
            'A': 'Yarışma için başvurular 3 Mayıs’ta sona erecek.',
            'B': 'Bu yaylaya ilk kar genellikle aralık sonunda düşer.',
            'C': 'Yönetim, gündemi yetiştiremeyince toplantıyı önümüzdeki salı gününe erteledi.',
            'D': 'Sergi, 14 Mart 2025 Cuma günü ziyarete kapandı.',
            'E': 'Okullar bu yıl Eylül ayının ikinci haftasında açılacakmış.',
        },
        'E',
        'Belirli bir tarih bildirmeyen ay ve gün adları küçük harfle başlar: “eylül ayının”. “Önümüzdeki salı” ve “aralık sonunda” bu kurala uyar. “14 Mart 2025 Cuma” ve “3 Mayıs” belirli tarih olduğundan büyük harfle yazılır.',
    ),
    # düzey 2
    '0012': patch(
        'Aşağıdaki cümlelerin hangisinde büyük harflerin kullanımıyla ilgili bir yanlışlık vardır?',
        {
            'A': 'Toroslar’ın kuzeyinde kalan yaylalar yazın kalabalıklaşır.',
            'B': 'Van Gölü’nün çevresindeki köylerde kış uzun sürer.',
            'C': 'Güneydoğu Anadolu’da bu yıl çiftçilerin dört gözle beklediği yağış gerçekleşmedi.',
            'D': 'Ailesi yıllar önce göç edip şehrin Batısındaki bir mahalleye yerleşmiş.',
            'E': 'Rüzgâr iki gündür güneyden esiyor, hava yine de ısınmadı.',
        },
        'D',
        'Yön bildiren sözcükler, bir yer adının parçası değilse küçük harfle başlar: “şehrin batısındaki”. “Güneyden” ve “Toroslar’ın kuzeyinde” sözleri de bu nedenle küçük harflidir. “Güneydoğu Anadolu” bölge adı, “Van Gölü” yer adı olduğundan büyük harfle yazılır.',
    ),
    # düzey 2
    '0013': patch(
        'Aşağıdaki cümlelerin hangisinde altı çizili sözcüğün yazımı yanlıştır?',
        {
            'A': 'Kamyonun **egzozundan** çıkan duman sokağı kapladı.',
            'B': 'Öğrenciler, deneyi okulun **laboratuvarında** yaptı.',
            'C': 'Doğum gününde arkadaşlarının **sürpriziyle** karşılaştı.',
            'D': 'Yazarın **orjinal** el yazmaları bu müzede duruyor.',
            'E': 'Takım, dünkü **antrenmanı** yağmur altında tamamladı.',
        },
        'D',
        'Sözcüğün doğru yazımı “orijinal”dir. “Laboratuvar”, “sürpriz”, “egzoz” ve “antrenman” sözcükleri doğru yazılmıştır.',
    ),
    # düzey 2
    '0014': patch(
        'Aşağıdaki cümlelerin hangisinde büyük harflerin kullanımıyla ilgili bir yazım yanlışı vardır?',
        {
            'A': "Atatürk Caddesi'ndeki eski binalar kentsel dönüşüm kapsamında yıkılıyor.",
            'B': "Öğretmenimizin okumamızı önerdiği romanın adı Kuyucaklı Yusuf'tu.",
            'C': "Cumhuriyet Bayramı'nda okulda coşkulu bir tören yapıldı.",
            'D': 'Toplantıya üniversiteden Prof. Dr. Ayşe Yılmaz da katıldı.',
            'E': 'Geçen yaz ailecek Karadeniz bölgesini baştan sona gezdik.',
        },
        'E',
        'Coğrafi bölge adlarında her sözcük büyük harfle başlar: Karadeniz Bölgesi. Diğer cümlelerde ünvan, bayram, eser ve cadde adları kurala uygun yazılmıştır.',
    ),
    # düzey 2
    '0015': patch(
        '“Herkes bu kararı yerinde buldular.” cümlesindeki anlatım bozukluğu aşağıdakilerin hangisiyle giderilebilir?',
        {
            'A': 'Cümleye özne eklenerek',
            'B': 'Yüklem tekil yapılarak',
            'C': "'bu' sözcüğü 'şu' yapılarak",
            'D': "'yerinde' sözcüğü atılarak",
            'E': "'kararı' sözcüğünün eki atılarak",
        },
        'B',
        "'Herkes' tekil bir belgisiz zamirdir; yüklem de tekil olmalıdır: “Herkes bu kararı yerinde buldu.” Cümlenin öznesi vardır; “bu”, “yerinde” ve “kararı” sözcüklerinde ise bozukluk yoktur.",
    ),
    # düzey 3
    '0016': patch(
        'Aşağıdaki cümlelerin hangisinde anlatım bozukluğu yoktur?',
        {
            'A': 'İşlerim erken biterse mutlaka bu akşam size uğrayabilirim.',
            'B': 'Bu konuyu daha önce hiç bu açıdan düşünmemiştim.',
            'C': 'Sınavdan çıkan herkes, sonuçları kapının önünde merakla bekliyorlardı.',
            'D': 'Market fiyatları her geçen gün biraz daha pahalanıyor.',
            'E': 'Bu yaz tatilde hem iyice dinlendik hem de çok eğlenceliydi.',
        },
        'B',
        "Diğer cümlelerde çelişen anlam ('mutlaka - uğrayabilirim'), özne-yüklem uyumsuzluğu ('herkes - bekliyorlardı'), yanlış sözcük ('fiyat pahalanmaz, yükselir') ve yüklem uyumsuzluğu vardır.",
    ),
    # düzey 2
    '0017': patch(
        '“Hava çok güzeldi ama hep birlikte pikniğe gittik.”\n\nBu cümledeki anlatım bozukluğunun benzeri aşağıdaki cümlelerin hangisinde vardır?',
        {
            'A': 'Sınavdan önceki haftalarda çok çalıştı ama sınavı rahatlıkla kazandı.',
            'B': 'Sınavdan önceki haftalarda çok çalıştığı için sınavı kazandı.',
            'C': 'Hava oldukça soğuktu, yine de arkadaşlarla denize girdik.',
            'D': 'Uzun yolculuktan sonra çok yorgundu; bu yüzden erken yattı.',
            'E': 'Sabahtan beri yağmur yağıyordu ama şemsiyesini evde unutmuştu.',
        },
        'A',
        "'Ama' karşıtlık bildirir; çok çalışmak ile sınavı kazanmak arasında karşıtlık değil neden-sonuç ilişkisi vardır.",
    ),
    # düzey 2
    '0018': patch(
        'Yazar, okurlarına şunu sordu ( ) “İnsan ( ) çocukluğunda okuduğu kitapları neden unutmaz ( )” Yanıtı yine kendisi verdi ( ) İlk okumanın tadı başkadır ( )\n\nBu parçada ayraçla gösterilen yerlere sırasıyla aşağıdaki noktalama işaretlerinden hangileri getirilmelidir?',
        {
            'A': '(:) (;) (?) (.) (.)',
            'B': '(;) (,) (?) (;) (.)',
            'C': '(:) (,) (?) (:) (.)',
            'D': '(:) (,) (.) (:) (.)',
            'E': '(,) (,) (?) (:) (...)',
        },
        'C',
        'Alıntıdan önce iki nokta, yüklemden uzak düşen özneden (“insan”) sonra virgül, soru cümlesinin sonuna soru işareti konur. Verilen yanıt açıklanacağı için “verdi” sözcüğünden sonra iki nokta, tamamlanan cümlenin sonuna da nokta getirilir.',
    ),
    # düzey 3
    '0019': patch(
        'I. Ali, kitabını bana getirir misin?\nII. Evet, bu akşam size gelirim.\nIII. Çocuk, annesini görünce koşmaya başladı.\nIV. Sınıfa girdi, öğretmeni selamladı, yerine oturdu.\nV. Hayır, bu teklifi kabul edemem.\n\nVirgül, numaralanmış cümlelerin hangilerinde aynı görevde kullanılmıştır?',
        {
            'A': 'IV ve V',
            'B': 'III ve IV',
            'C': 'I ve II',
            'D': 'II ve V',
            'E': 'I ve III',
        },
        'D',
        "II ve V'te virgül, cümle başındaki cevap sözlerinden ('Evet, Hayır') sonra kullanılmıştır. I'de hitaptan sonra, III'te özneyi belirginleştirmek için, IV'te sıralı cümleleri ayırmak için kullanılmıştır.",
    ),
    # düzey 2
    '0020': patch(
        'Aşağıdaki cümlelerin hangisinde mantık yanlışından kaynaklanan bir anlatım bozukluğu vardır?',
        {
            'A': 'Sınavı bu yıl kazanamazsa bir yıl daha hazırlanmayı göze almış.',
            'B': 'Bu fide, değil dondurucu soğuğa, hafif bir serinliğe bile dayanamaz.',
            'C': 'Böyle bir ihmal, bırakın ağır yaralanmayı, küçük bir çiziğe bile yol açabilir.',
            'D': 'Yağmur bastırsa bile yürüyüşü yarıda kesmeyeceğimizi söyledik.',
            'E': 'Kardeşim, bırakın kitap okumayı, masadaki gazetelerin başlıklarına bile bakmıyor.',
        },
        'C',
        '“Bırakın … bile” kalıbında önem sırası yanlış kurulmuştur; ağır yaralanma küçük bir çizikten daha önemlidir. Doğrusu “bırakın küçük bir çiziği, ağır yaralanmaya bile yol açabilir” olmalıdır. Kitap–gazete başlığı ve soğuk–serinlik sıralamaları mantıklıdır; öteki iki cümlede de çelişki yoktur.',
    ),
    # düzey 3
    '0021': patch(
        'Aşağıdaki cümlelerin hangisinde altı çizili sözün yazımı yanlıştır?',
        {
            'A': '**Ard arda** gelen kötü haberler hepimizi sarstı.',
            'B': 'Müdür, çalışanlarla **yüz yüze** görüşmeyi yeğliyordu.',
            'C': 'Yangın alarmı çalınca salonu **apar topar** boşalttılar.',
            'D': 'Güneşli hava **birdenbire** karardı, dolu yağmaya başladı.',
            'E': 'Hırsızlar, evin bütün odalarını **darmadağın** etmişti.',
        },
        'A',
        'Sözün doğru yazımı “art arda”dır. “Apar topar” ve “yüz yüze” ikilemeleri ayrı, “darmadağın” pekiştirmeli sıfatı ve “birdenbire” zarfı bitişik yazılır; bunlarda yanlışlık yoktur.',
    ),
    # düzey 3
    '0022': patch(
        'Aşağıdaki cümlelerin hangisinde virgül, öznenin belirginleşmesini sağlamak için kullanılmıştır?',
        {
            'A': 'Genç, kadına otobüse binerken yardım etti.',
            'B': 'Evet, bu işi yarın sabah ben yapacağım.',
            'C': 'Ali, akşam yemeğe buraya gelir misin?',
            'D': 'Kırtasiyeden kitap, defter ve kalem aldı.',
            'E': 'Kapıyı yavaşça açtı, içeri sessizce girdi.',
        },
        'A',
        "Virgül konmasaydı 'genç kadın' bir sıfat tamlaması olarak anlaşılırdı. Virgül, 'genç'in özne olduğunu belirginleştirir. Diğerlerinde virgül cevap, hitap, eş görevli sözcükler ve sıralı cümleler için kullanılmıştır.",
    ),
    # düzey 2
    '0023': patch(
        'Aşağıdaki cümlelerin hangisinde altı çizili sözün yazımı yanlıştır?',
        {
            'A': 'Bahçe kapısını saran **hanımeli** bütün sokağı kokutuyordu.',
            'B': 'Kurulun **göz ardı** ettiği öneri bu yıl yeniden gündemde.',
            'C': 'Çocuklar, ıslak kumların üzerinde **yalın ayak** koşmayı severdi.',
            'D': 'Duvarları **açıkyeşile** boyatınca salon daha ferah göründü.',
            'E': 'Sınıfın en **ağırbaşlı** öğrencisi o gün hiç susmadı.',
        },
        'D',
        'Renklerin tonunu belirten “açık, koyu” gibi sözler renk adından ayrı yazılır: “açık yeşil”. “Göz ardı” ve “yalın ayak” sözlerinin ayrı, “hanımeli” ve “ağırbaşlı” sözcüklerinin bitişik yazımı doğrudur.',
    ),
    # düzey 2
    '0024': patch(
        'Aşağıdaki cümlelerin hangisinde yazım yanlışı yoktur?',
        {
            'A': 'Konuklar, “Hoş geldiniz!” sözünü duyunca hep birlikte ayağa kalktı.',
            'B': 'Kutuyu açınca ipliklerin bir birine dolandığını gördük.',
            'C': 'Şöför, yolculara molanın yirmi dakika süreceğini duyurdu.',
            'D': 'Akşam yemeğinden sonra kitap okur yada müzik dinlerdi.',
            'E': 'Aramızdaki yaş farkı çok az, oysa ki herkes onu benden çok küçük sanıyor.',
        },
        'A',
        '“Hoş geldiniz” sözü ayrı yazılır; konuklarla ilgili cümlede yanlışlık yoktur. Öteki cümlelerde “oysaki” bitişik, “ya da” ayrı, “birbirine” bitişik yazılmalıdır; “şöför” sözcüğünün doğrusu ise “şoför”dür.',
    ),
    # düzey 2
    '0025': patch(
        'Aşağıdaki cümlelerin hangisinde kesme işaretinin kullanımıyla ilgili bir yanlışlık vardır?',
        {
            'A': 'Şairin ilk kitabı 1954’te küçük bir yayınevinden çıkmıştı.',
            'B': 'Sözcüğün doğru yazımını TDK’nin sözlüğünden öğrendik.',
            'C': 'Kızılırmak’ın iki yakasını birleştiren köprü onarıma alındı.',
            'D': 'Öykülerinde Anadolu’lu kadınların yaşadıklarını yalın bir dille anlattı.',
            'E': 'Müzede Atatürk’ün yurt gezilerinde kullandığı eşyaları görme fırsatı bulduk.',
        },
        'D',
        'Özel adlara getirilen yapım ekleri kesmeyle ayrılmaz: “Anadolulu”. “1954’te” sayıya, “TDK’nin” kısaltmaya, “Kızılırmak’ın” ve “Atatürk’ün” özel ada gelen çekim ekleridir; bunlar kesmeyle ayrılır.',
    ),
    # düzey 2
    '0026': patch(
        'Aşağıdaki cümlelerin hangisinde kişi adıyla birlikte kullanılan sözün yazımı yanlıştır?',
        {
            'A': "Yaz tatilinde Bursa'daki Zehra Halamın evinde birkaç gün kaldık.",
            'B': 'Acil servise getirilen hastayı önce Dr. Elif Arslan muayene etti.',
            'C': 'Toplantının açılış konuşmasını Vali Ahmet Demir yaptı.',
            'D': "Hazırlanan raporu imzalaması için Genel Müdür Selim Kaya'ya gönderdik.",
            'E': "Nene Hatun'un adını taşıyan okul, bu yıl yeni binasına taşındı.",
        },
        'A',
        'Kişi adından sonra akrabalık bildirmek için kullanılan sözcükler küçük harfle başlar: Zehra halamın. Kişi adıyla kullanılan “Genel Müdür, Vali, Dr.” gibi ünvanlar büyük harfle yazılır. “Nene Hatun” adında ise “Nene” akrabalık bildirmez, lakabın parçasıdır; bu nedenle büyük harfle başlar.',
    ),
    # düzey 3
    '0027': patch(
        'Aşağıdaki cümlelerin hangisinde noktalı virgül yanlış kullanılmıştır?',
        {
            'A': 'Gece boyunca uyumamıştı; yine de sabahki toplantıya katıldı.',
            'B': 'Ali, Ayşe ve Can birinci sınıfta; Elif, Deniz ve Selin ikinci sınıftaydı.',
            'C': 'Bizim takımın oyuncuları dinçti; rakip takımın oyuncuları ise yorgundu.',
            'D': 'Sınava aylarca çalıştı; ancak istediği sonucu alamadı.',
            'E': 'Baharla birlikte bahçede güller; laleler ve papatyalar açmıştı.',
        },
        'E',
        "Eş görevli sözcükleri ayırmak için noktalı virgül değil virgül kullanılır: güller, laleler ve papatyalar. Diğer cümlelerde noktalı virgül; 'ancak, yine de' öncesinde, virgüllerle ayrılmış takımlar ve karşıt yargılar arasında doğru kullanılmıştır.",
    ),
    # düzey 2
    '0028': patch(
        'Aşağıdaki cümlelerin hangisinde kalın yazılmış sözcüğün yazımı yanlıştır?',
        {
            'A': 'Sınavdaki soruların **hiçbiri** beklediğimiz kadar zor değildi.',
            'B': 'Bu konuyu sana **birçok** kez söyledim ama dinlemedin.',
            'C': 'Toplantıdan önce sana **birşey** söylemek istiyorum.',
            'D': 'Yolculuk sırasında **herhangi** bir sorun olursa beni ara.',
            'E': 'Yarışmaya katılan öğrencilerin **her biri** bir ödül aldı.',
        },
        'C',
        "'Bir şey' ayrı yazılır. 'Birçok, herhangi, hiçbiri' bitişik; 'her biri' ayrı yazılır.",
    ),
    # düzey 2
    '0029': patch(
        'Bağlaç olan “de” her zaman ayrı yazılır ve kendinden önceki sözcüğün son ünlüsüne göre “da” ya da “de” biçimini alır; bulunma durumu eki olan “-de” ise bitişik yazılır.\n\nAşağıdaki cümlelerin hangisinde “de”nin yazımı bu kurala uymamaktadır?',
        {
            'A': 'Annem kitapları da defterleri de çantama özenle yerleştirdi.',
            'B': 'Dün yapılan toplantıda önemli kararlar alındı.',
            'C': 'Bu akşam sen de bize gel, birlikte yemek yiyelim.',
            'D': 'Geçen ay sende kalan kitabı yarın getirir misin?',
            'E': 'Bu konuyu bende senin gibi yeni öğrendim.',
        },
        'E',
        "Cümlede 'ben de' (dahi) anlamı vardır; bağlaç olan 'de' ayrı yazılmalıdır. 'Sende kalan kitap' sözündeki '-de' bulunma durumu ekidir ve bitişik yazılır.",
    ),
    # düzey 3
    '0030': patch(
        'Eyvah ( ) anahtarı evde unuttum ( ) Şimdi ne yapacağız ( ) Kapıcıyı mı çağırsak, çilingiri mi ( )\n\nBu parçada ayraçlarla ( ) belirtilen yerlere aşağıdaki noktalama işaretlerinden hangileri sırasıyla getirilmelidir?',
        {
            'A': '(!) (.) (?) (?)',
            'B': '(,) (.) (?) (.)',
            'C': '(,) (!) (.) (?)',
            'D': '(,) (!) (?) (?)',
            'E': '(;) (!) (?) (?)',
        },
        'D',
        'Ünlemden sonra cümle küçük harfle sürdüğü için virgül, şaşkınlık bildiren cümlenin sonunda ünlem, iki soru cümlesinin sonunda soru işareti kullanılır.',
    ),
    # düzey 2
    '0031': patch(
        'Bağlaç olan “ki” ayrı, ilgi eki olan “-ki” ise bitişik yazılır. Kalıplaşmış bazı sözlerde bağlaç olan “ki” de bitişik yazılır.\n\nAşağıdaki cümlelerin hangisinde “ki”nin yazımı bu kurallara uymamaktadır?',
        {
            'A': 'Konuşma bitince salona öyleki bir sessizlik çöktü, kimse sesini çıkaramadı.',
            'B': 'Yarınki toplantıya önemli bir işim çıktığı için katılamayacağım.',
            'C': 'Bütün sorunlarına rağmen sanki her şey yolundaymış gibi davrandı.',
            'D': 'İşlerimiz erken biterse belki akşam size uğrarız.',
            'E': 'Duydum ki geçen ay yeni bir işe başlamışsın, hayırlı olsun.',
        },
        'A',
        "'Öyle ki' yapısındaki 'ki' bağlaçtır ve ayrı yazılır. 'Sanki, belki' kalıplaşmış olduğu için bitişik; 'yarınki' sözündeki '-ki' ektir.",
    ),
    # düzey 3
    '0032': patch(
        'Dünkü toplantıda üç konu ele alındı ( ) bütçe ( ) yeni personel alımı ve şube açılışı ( ) Bütçe kabul edildi ( ) öteki iki konu gelecek haftaya bırakıldı ( )\n\nBu parçada ayraçlarla ( ) belirtilen yerlere aşağıdaki noktalama işaretlerinden hangileri sırasıyla getirilmelidir?',
        {
            'A': '(:) (;) (.) (,) (.)',
            'B': '(:) (,) (.) (,) (.)',
            'C': '(:) (,) (...) (,) (?)',
            'D': '(;) (,) (.) (,) (.)',
            'E': '(:) (,) (:) (,) (.)',
        },
        'B',
        'Ele alınan konular açıklanacağı için ilk yere iki nokta, sıralanan konular arasına virgül, tamamlanan cümlenin sonuna nokta gelir. “Bütçe kabul edildi” ile “öteki iki konu gelecek haftaya bırakıldı” sıralı cümlelerdir; aralarına virgül, sona nokta konur.',
    ),
    # düzey 2
    '0033': patch(
        'Aşağıdaki cümlelerin hangisinde altı çizili sözün yazımı yanlıştır?',
        {
            'A': 'Bahçedeki badem ağaçları **ilkbahar** gelmeden çiçek açtı.',
            'B': 'Pazarda **açıkgöz** bir satıcı, tezgâhını gölgeye kurmuştu.',
            'C': 'Pencerenin önüne **kahverengi** kadife perdeler asmışlardı.',
            'D': 'Belediye, iki üniversiteyle bir **işbirliği** anlaşması imzaladı.',
            'E': 'Kuzenlerimle birlikte **hafta sonu** için göl kıyısına küçük bir gezi planladık.',
        },
        'D',
        '“İş birliği” ayrı yazılır. “Hafta sonu” sözünün ayrı, “kahverengi”, “ilkbahar” ve “açıkgöz” sözcüklerinin bitişik yazımı doğrudur.',
    ),
    # düzey 2
    '0034': patch(
        '“Dün akşam markete gittim ve bol bol meyve alacağım.”\n\nBu cümledeki anlatım bozukluğunun benzeri aşağıdaki cümlelerin hangisinde vardır?',
        {
            'A': 'Babam her sabah erkenden yürüyüş yapar, sonra kahvaltı eder.',
            'B': 'Dün akşam yoğun trafik yüzünden eve geç döndüm.',
            'C': 'Yarın erkenden kalkıp dedemlerin köyüne doğru yola çıkacağız.',
            'D': 'Geçen yıl bu okula başladım ve burada çok mutlu olacağım.',
            'E': 'Haftaya sınavımız olduğu için şimdiden düzenli çalışıyoruz.',
        },
        'D',
        "Geçmişte gerçekleşen bir olayın sonucu gelecek zamanla verilmiştir; 'çok mutlu oldum' olmalıdır.",
    ),
    # düzey 3
    '0035': patch(
        'Aşağıdaki cümlelerin hangisinde kesme işareti doğru kullanılmıştır?',
        {
            'A': "Annem'e doğum gününde en sevdiği çiçeklerden aldım.",
            'B': "Bu romanı 2015'te bir arkadaşımın önerisiyle okumuştum.",
            'C': "Kardeşim, burs için Millî Eğitim Bakanlığı'na dilekçe verdi.",
            'D': "Yabancı arkadaşımız Türkçe'yi artık çok iyi konuşuyor.",
            'E': "Bu yıl izinlerimizi birleştirip Ekim'de tatile çıkacağız.",
        },
        'B',
        "Rakamla yazılan sayılara gelen ekler kesmeyle ayrılır: 2015'te. Dil adlarına (Türkçeyi), kurum adlarına (Bakanlığına), cins isimlere (anneme) ve belirli bir tarih bildirmeyen ay adlarına (ekimde) gelen ekler kesmeyle ayrılmaz.",
    ),
    # düzey 2
    '0036': patch(
        'Dedem, (I) **bir takım** eski eşyayı atmaya kıyamaz, (II) **her birini** ayrı bir kutuda saklardı. (III) **Hiçbiri** işe yaramasa da (IV) **birkaç** ayda bir hepsini çıkarır, (V) **pek çoğunu** tek tek silerdi.\n\nBu parçada numaralanmış sözlerden hangisinin yazımı yanlıştır?',
        {
            'A': 'I',
            'B': 'II',
            'C': 'III',
            'D': 'IV',
            'E': 'V',
        },
        'A',
        '“Kimi, bazı” anlamındaki “birtakım” bitişik yazılır. “Her biri” ve “pek çoğu” sözlerinin ayrı, “hiçbiri” ve “birkaç” sözcüklerinin bitişik yazımı doğrudur.',
    ),
    # düzey 3
    '0037': patch(
        'Kitapçıdan şunları aldım ( ) iki roman, bir sözlük ve bir harita ( ) Kasada ödeme yaparken satıcı sordu ( ) “Poşet ister misiniz ( )”\n\nBu parçada ayraçlarla ( ) belirtilen yerlere aşağıdaki noktalama işaretlerinden hangileri sırasıyla getirilmelidir?',
        {
            'A': '(:) (.) (,) (?)',
            'B': '(,) (.) (:) (!)',
            'C': '(:) (...) (:) (.)',
            'D': '(;) (.) (:) (?)',
            'E': '(:) (.) (:) (?)',
        },
        'E',
        "'Şunları' ile duyurulan sıralamadan önce iki nokta, cümle sonunda nokta, doğrudan aktarılan sözden önce iki nokta, aktarılan soru cümlesinin sonunda soru işareti kullanılır.",
    ),
    # düzey 2
    '0038': patch(
        '“Bu ürünün fiyatı geçen aya göre oldukça ucuzladı.” cümlesindeki anlatım bozukluğunun nedeni aşağıdakilerden hangisidir?',
        {
            'A': 'Ek eksikliği',
            'B': 'Gereksiz sözcük kullanılması',
            'C': 'Anlamca çelişen sözcüklerin kullanılması',
            'D': 'Sözcüğün yanlış anlamda kullanılması',
            'E': 'Özne-yüklem uyumsuzluğu',
        },
        'D',
        "Mal ucuzlar, fiyat düşer. 'Fiyatı ucuzladı' sözünde 'ucuzlamak' yanlış anlamda kullanılmıştır: 'fiyatı düştü' olmalıdır.",
    ),
    # düzey 2
    '0039': patch(
        '“Komşumuz, mahallenin en eski terzisi, dükkânını bu ay kapatıyor.”\n\nVirgül, aşağıdaki cümlelerin hangisinde bu cümledeki göreviyle kullanılmıştır?',
        {
            'A': 'Yağmur dindi, bulutlar dağıldı, çocuklar sokağa çıktı.',
            'B': 'Mardin’e, çocukluğumun geçtiği kente, yıllar sonra geri döndüm.',
            'C': 'Evet, o gün söylediklerinizin tümüne bugün de katılıyorum.',
            'D': 'Genç, yaşlı adamın elinden tutup onu karşıya geçirdi.',
            'E': 'Kitaplarını, defterlerini, kalemlerini aynı çantaya koyardı.',
        },
        'B',
        'Verilen cümlede virgüller, “komşumuz” sözünü açıklayan ara sözü ayırır; “çocukluğumun geçtiği kente” de “Mardin’e” sözünü açıklayan ara sözdür. Öteki cümlelerde virgül eş görevli sözcükleri ayırmak, sıralı cümleleri ayırmak, onaylama sözünden sonra kullanılmak ve öznenin sıfat sanılmasını önlemek için konmuştur.',
    ),
    # düzey 2
    '0040': patch(
        '“Akşam olunca kasabanın sokakları boşalır, dükkânlar kepenk indirirdi.” cümlesinde virgül hangi amaçla kullanılmıştır?',
        {
            'A': 'Ara sözü ayırmak için',
            'B': 'Cevap bildiren sözü ayırmak için',
            'C': 'Eş görevli sözcükleri ayırmak için',
            'D': 'Sıralı cümleleri ayırmak için',
            'E': 'Seslenme sözünü ayırmak için',
        },
        'D',
        "Virgül, 'sokakları boşalır' ve 'dükkânlar kepenk indirirdi' biçimindeki iki sıralı cümleyi birbirinden ayırır.",
    ),
    # düzey 3
    '0041': patch(
        '“Sınavı kazanmak için yaklaşık iki yıla yakın çalıştı.” cümlesindeki anlatım bozukluğunun benzeri aşağıdakilerin hangisinde vardır?',
        {
            'A': 'Yarınki toplantıya kesinlikle ben de katılabilirim.',
            'B': 'Çocukluk arkadaşını çok severdi ama hiç güvenmezdi.',
            'C': 'Selden sonra köyde tahminen elli hane kadar kalmıştı.',
            'D': 'Hazırlanan proje geçen hafta bitirildi ve kurula sundu.',
            'E': 'Dün akşam toplantıya hiç kimse gelmedi, evde kaldı.',
        },
        'C',
        'Verilen cümlede “yaklaşık” ile “yakın” aynı anlamı karşılar; biri gereksizdir. “Tahminen elli hane kadar” sözünde de “tahminen” ile “kadar” aynı anlamı yineler. Öteki cümlelerdeki bozukluklar; yüklemler arasındaki çatı uyumsuzluğu, “kesinlikle” ile “katılabilirim” arasındaki çelişki, “ona” tümlecinin ve “herkes” öznesinin eksikliğidir.',
    ),
    # düzey 2
    '0042': patch(
        'Aşağıdaki cümlelerin hangisinde cümle sonunda kullanılan noktalama işareti yanlıştır?',
        {
            'A': 'Bu yolun nereye çıktığını bilen var mı aranızda?',
            'B': 'Bunca işi tek başına bir günde nasıl bitireceksin?',
            'C': 'Sergiyi hafta içinde hangi gün gezeceğimizi henüz kararlaştırmadık.',
            'D': 'Ne güzel bir akşamdı, keşke hiç bitmeseydi!',
            'E': 'Bu saatte kapıyı kimin çaldığını ben de merak ediyorum?',
        },
        'E',
        '“Merak ediyorum” yüklemiyle kurulan cümle soru sormaz, bir durumu bildirir; içindeki “kimin” sözcüğü onu soru cümlesi yapmaz. Sonuna nokta konmalıdır. “Hangi gün gezeceğimizi … kararlaştırmadık” cümlesinde bu kurala uyulmuştur. “Nasıl bitireceksin” ve “bilen var mı” gerçek soru, “ne güzel” ise duygu bildirir.',
    ),
    # düzey 2
    '0043': patch(
        'Aşağıdaki cümlelerin hangisinde iki nokta yanlış kullanılmıştır?',
        {
            'A': 'Başarının tek bir sırrı vardır: düzenli ve sabırlı çalışmak.',
            'B': 'Yazarın konuşmasındaki son söz şuydu: Okumayan toplum ilerleyemez.',
            'C': 'Annemin getirdiği sepette şunlar vardı: elma, armut, ayva.',
            'D': 'Mutfaktan annem seslendi: “Yemek hazır, sofraya gelin!”',
            'E': 'Dünkü toplantıya: müdür, iki uzman ve ben katıldık.',
        },
        'E',
        "İki nokta, açıklama ya da örnek verilecek sözden sonra, aktarılan sözden önce kullanılır; özne ile yüklem arasına konmaz. 'Toplantıya: müdür ...' kullanımı cümlenin ögelerini böler.",
    ),
    # düzey 2
    '0044': patch(
        'Aşağıdaki cümlelerin hangisinde virgülün kullanımıyla ilgili bir yanlışlık vardır?',
        {
            'A': 'Kırmızı, sarı, mor çiçekler bahçeyi baştan başa süslüyordu.',
            'B': 'Hayır, bu öneriyi olduğu gibi kabul etmem mümkün değil.',
            'C': 'Otobüsten inip, hızlı adımlarla okulun kapısına yöneldi.',
            'D': 'Bugün hava açık, yarın bölgede sağanak bekleniyor.',
            'E': 'Annem, o yıllarda mahallemizin tek öğretmeniydi.',
        },
        'C',
        'Metin içinde zarf-fiil ekli sözcüklerden sonra virgül konmaz; “inip” sözcüğünden sonraki virgül yanlıştır. Öteki cümlelerde virgül sıralı cümleleri ayırmak, “hayır” sözünden sonra, eş görevli sözcükleri ayırmak ve yüklemden uzak düşen özneyi belirtmek için doğru kullanılmıştır.',
    ),
    # düzey 2
    '0045': patch(
        'Aşağıdaki cümlelerin hangisinde kalın yazılmış sözün yazımında büyük harflerle ilgili bir yanlışlık yapılmıştır?',
        {
            'A': '**Türk Dil Kurumu** güncellenen sözlüğünü yayımladı.',
            'B': 'Bu yaz **Ege Denizi** kıyısında küçük bir kasabada kaldık.',
            'C': 'Ay tutulmasında **Dünya**, Güneş ile Ay arasına girer.',
            'D': '**Ramazan Bayramı** yaklaşırken çarşılar kalabalıklaştı.',
            'E': 'Perdeyi açar açmaz **Güneş** odanın her köşesine doldu.',
        },
        'E',
        '“Güneş, dünya, ay” sözcükleri gök bilimi terimi olarak kullanıldığında büyük harfle başlar, bunun dışında küçük harfle yazılır. Odaya dolan güneş ışığından söz edildiği için “güneş” yazılmalıdır. Ay tutulmasının anlatıldığı cümlede sözcükler terimdir; bayram, kurum ve deniz adları da kurala uygundur.',
    ),
    # düzey 3
    '0046': patch(
        '“Bu konuya çok önem veriyor ve sürekli araştırıyor.”\n\nBu cümledeki anlatım bozukluğunun benzeri aşağıdaki cümlelerin hangisinde vardır?',
        {
            'A': 'Ödevini akşam bitirdi, sabah da öğretmenine teslim etti.',
            'B': 'Arkadaşlarını çok sever ve zor günlerde onlara güvenir.',
            'C': 'Annesine çok bağlıdır, işten çıkınca her gün arar.',
            'D': 'Kitaplarına özen gösterir, onları kirletmemeye çalışır.',
            'E': 'Sabah bahçeyi suladı, sonra çiçekleri budadı.',
        },
        'C',
        "'Annesine' yönelme durumundadır; 'arar' yüklemi belirtili nesne ister: '...her gün onu arar'.",
    ),
    # düzey 2
    '0047': patch(
        'Aşağıdaki cümlelerin hangisinde tırnak işareti yanlış kullanılmıştır?',
        {
            'A': 'Öğretmen ders bitmeden “Yarın sınav var.” diye hatırlattı.',
            'B': 'Bahçe kapısındaki levhada “Girilmez” yazıyordu.',
            'C': 'Annem telefonda “eve erken döneceğini” söyledi.',
            'D': 'Atatürk “Yurtta sulh, cihanda sulh.” sözüyle barışı vurgulamıştır.',
            'E': "Edebiyat dersinde Yahya Kemal'in “Sessiz Gemi” şiirini okuduk.",
        },
        'C',
        "Tırnak işareti başkasından olduğu gibi aktarılan sözler ve eser adları için kullanılır; dolaylı anlatım ('döneceğini söyledi') tırnak içine alınmaz.",
    ),
    # düzey 3
    '0048': patch(
        'Ah ( ) o eski günler ( ) Çocukluğumun geçtiği o köyü hiç unutamıyorum ( ) Annem sık sık şöyle derdi ( ) “Köyünü unutan, kendini unutur.”\n\nBu parçada ayraçlarla ( ) belirtilen yerlere aşağıdaki noktalama işaretlerinden hangileri sırasıyla getirilmelidir?',
        {
            'A': '(,) (...) (?) (:)',
            'B': '(,) (...) (.) (:)',
            'C': '(!) (...) (.) (,)',
            'D': '(,) (!) (,) (:)',
            'E': '(;) (.) (.) (:)',
        },
        'B',
        'Ünlemden sonra virgül, duygunun sözle tamamlanmadığı yerde üç nokta, cümle sonunda nokta, doğrudan aktarılacak sözden önce iki nokta kullanılır.',
    ),
    # düzey 3
    '0049': patch(
        'Aşağıdaki cümlelerin hangisinde yazım yanlışı vardır?',
        {
            'A': 'İstanbullular, vapur saatlerinin değişmesine alışamadı.',
            'B': 'Turgut Uyar’ın şiirlerini lise yıllarında okumaya başladım.',
            'C': 'Fransızcası iyi olduğu için çeviri işini ona bıraktılar.',
            'D': 'Sivaslıların bu yemeği özel günlerde yaptığını duymuştum.',
            'E': 'Kursta Türkçe’yi sonradan öğrenen iki genç bize yardım etti.',
        },
        'E',
        'Özel adlara gelen yapım ekinden sonraki çekim ekleri kesmeyle ayrılmaz: “Türkçeyi”. “Sivaslıların”, “Fransızcası” ve “İstanbullular” bu kurala uygundur. “Turgut Uyar’ın” sözünde ek doğrudan özel ada geldiği için kesmeyle ayrılmıştır.',
    ),
    # düzey 2
    '0050': patch(
        'Aşağıdaki cümlelerin hangisinde altı çizili sözün yazımı yanlıştır?',
        {
            'A': '**Ana dilinden** başka iki dili daha rahatça konuşabiliyordu.',
            'B': '**Bilirkişi**, kazanın nedenini üç sayfalık raporunda açıkladı.',
            'C': 'Başvuru için **özgeçmişini** ve iki fotoğrafını göndermesi istendi.',
            'D': 'Dedektif, gözden kaçmış bir **ipucu** bulmak için odayı yeniden gezdi.',
            'E': 'Anne kedi, **içgüdüsüyle** yavrularını sobanın yanına taşıdı.',
        },
        'C',
        '“Öz geçmiş” sözü ayrı yazılır. “Ana dili” sözünün ayrı, “bilirkişi”, “ipucu” ve “içgüdü” sözcüklerinin bitişik yazımı doğrudur.',
    ),
    # düzey 3
    '0051': patch(
        '“Yeni yol belediye tarafından yapıldı ve geçen hafta trafiğe açtı.”\n\nBu cümledeki anlatım bozukluğunun benzeri aşağıdaki cümlelerin hangisinde vardır?',
        {
            'A': 'Sınav sorunsuz biçimde yapıldı, sonuçlar ertesi gün açıklandı.',
            'B': 'Proje öğrenciler tarafından hazırlandı ve kurula sundu.',
            'C': 'Yeni çevre yolu açıldı ve şehir içindeki trafik rahatladı.',
            'D': 'Uzun mektubu akşam yazdı ve sabah postaya verdi.',
            'E': 'Toplantı geç saatlere kadar yapıldı ve önemli kararlar alındı.',
        },
        'B',
        "Edilgen 'hazırlandı' yüklemiyle aynı özneye bağlanan ikinci yüklem de edilgen olmalıdır: '...ve kurula sunuldu'.",
    ),
    # düzey 3
    '0052': patch(
        'Aşağıdaki cümlelerin hangisinde anlatım bozukluğu vardır?',
        {
            'A': 'Bu kitabı okuduktan sonra yazarın diğer eserlerini de merak ettim.',
            'B': 'Toplantıda alınan kararlar bütün çalışanları ilgilendirdi ve memnun oldu.',
            'C': 'Yeni müdür göreve başlar başlamaz çalışanlarla tanıştı.',
            'D': 'Ödevleri zamanında teslim edenler ek puan alacak.',
            'E': 'Alınan kararlar çalışanları memnun etti.',
        },
        'B',
        "'Memnun oldu' yükleminin öznesi 'kararlar' olamaz; memnun olan çalışanlardır. İkinci yüklemin öznesi eksiktir: '...ilgilendirdi ve çalışanlar memnun oldu'.",
    ),
    # düzey 2
    '0053': patch(
        'Aşağıdaki cümlelerin hangisinde altı çizili sözcüğün yazımı yanlıştır?',
        {
            'A': 'Yeni aldığın cihazı kurmadan önce **kullanma kılavuzunu** okumalısın.',
            'B': 'Mağazanın alt katında yalnız **aksesuar** satılıyordu.',
            'C': 'Kazandığı ödüllere karşın **mütevazi** tavrından ödün vermedi.',
            'D': 'Çevresinde **entelektüel** kişiliğiyle tanınan biriydi.',
            'E': 'Kurumda kimse bu konuda **inisiyatif** almaya yanaşmadı.',
        },
        'C',
        '“Alçak gönüllü” anlamındaki sözcüğün doğru yazımı “mütevazı”dır. “İnisiyatif”, “kılavuz”, “aksesuar” ve “entelektüel” sözcükleri doğru yazılmıştır.',
    ),
    # düzey 2
    '0054': patch(
        'Aşağıdaki cümlelerin hangisinde birleşik sözcüğün yazımı doğrudur?',
        {
            'A': 'Baş öğretmen bizi ders arasında odasına çağırdı.',
            'B': 'Akşamüstü kardeşimle sahildeki kafede buluştuk.',
            'C': 'Bir kaç gün izin alıp memleketine gitti.',
            'D': 'Toplantı boyunca hiç bir şey söylemedi.',
            'E': 'Hanım eli kokusu bütün bahçeyi sarmıştı.',
        },
        'B',
        "'Akşamüstü' bitişik yazılır. 'Birkaç, hiçbir, başöğretmen, hanımeli' de bitişik yazılmalıydı.",
    ),
    # düzey 2
    '0055': patch(
        'Aşağıdaki cümlelerin hangisinin sonuna soru işareti konmalıdır?',
        {
            'A': 'Sabah bulutluydu ama nasıl da güzel bir gün oldu',
            'B': 'Bu saatte kapıyı kimin çaldığını çok merak ediyorum',
            'C': 'Geçen hafta aldığın o kalın kitabı kime ödünç verdin',
            'D': 'Annesi, oğluna eve ne zaman döneceğini sordu',
            'E': 'Toplantının hangi salonda yapılacağını henüz bilmiyorum',
        },
        'C',
        'Doğrudan soru soran cümlenin sonuna soru işareti konur. Diğer cümleler soru sözcüğü içerse de dolaylı soru ya da ünlem cümlesidir.',
    ),
    # düzey 2
    '0056': patch(
        'Aşağıdaki cümlelerin hangisinde düzeltme işaretinin kullanımı yanlıştır?',
        {
            'A': 'Ameliyattan sonra hastanın hâli dün daha iyiydi.',
            'B': 'Miras yüzünden açılan bu dâva yıllardır sürüyor.',
            'C': 'Aradan aylar geçmesine rağmen hâlâ ondan haber bekliyoruz.',
            'D': 'Toplantıdan sonra kâğıtları masanın üstüne bırak.',
            'E': 'Şirket bu yıl ihracattan büyük kâr elde etti.',
        },
        'B',
        "'Dava' sözcüğünde düzeltme işareti kullanılmaz. 'Hâlâ, kâr, kâğıt, hâl' sözcüklerinde ise işaret, anlam ayrımı ya da ince okunuş için kullanılır.",
    ),
    # düzey 3
    '0057': patch(
        '“Kardeşim hem çok çalışkan hem de her gün kütüphaneye gidiyor.”\n\nBu cümledeki anlatım bozukluğunun benzeri aşağıdaki cümlelerin hangisinde vardır?',
        {
            'A': 'Kardeşim hem yetenekliydi hem de derslerine çok çalışırdı.',
            'B': 'Uzun süre hazırlandığı sınavı kazandı ve çok sevindi.',
            'C': 'Yeni gelen öğrenci hem yetenekli hem de derslerine çok çalıştı.',
            'D': 'Düğünde hem şarkı söyledi hem de saatlerce dans etti.',
            'E': 'Üniversitede hem okuyor hem de yarı zamanlı çalışıyordu.',
        },
        'C',
        "'Yetenekli' sözcüğünün yüklemi yoktur; 'çalıştı' yüklemi ona uymaz: 'hem yetenekliydi hem çok çalıştı' olmalıdır.",
    ),
    # düzey 3
    '0058': patch(
        '“Mahallemizdeki kütüphane maalesef yenilenerek yeniden hizmete açıldı.”\n\nBu cümledeki anlatım bozukluğunun benzeri aşağıdaki cümlelerin hangisinde vardır?',
        {
            'A': 'Sabahtan beri yağan yağmur sonunda öğleye doğru dindi.',
            'B': 'Durakta saatlerce bekledik ama otobüs nihayet gelmedi.',
            'C': 'Uzun bir bekleyişin ardından otobüs nihayet durağa geldi.',
            'D': 'Bütün gün tarlada çalıştı, akşam yorgun düştü.',
            'E': 'Toplantı beklenenden kısa sürdü ve herkes erken çıktı.',
        },
        'B',
        "'Nihayet' (sonunda) beklenen bir şeyin gerçekleştiğini anlatır; olumsuz yüklemle ('gelmedi') kullanılamaz. Burada 'bir türlü' gibi bir söz gerekirdi.",
    ),
    # düzey 2
    '0059': patch(
        'Aşağıdaki cümlelerin hangisinde birden çok yazım yanlışı vardır?',
        {
            'A': 'Yeni aldığı ceket, lacivert pantolonuna çokda yakışmıştı.',
            'B': 'Ne söylesek dinlemiyor, illa ki kendi bildiğini yapıyor.',
            'C': 'Arkadaşlarımın hiç biri itiraz etmedi, o gün herşey yolunda gitti.',
            'D': 'Toplanan giysileri görevliler Pazartesi günü dağıtacak.',
            'E': 'Babam, arasıra eski mahallemize uğrayıp komşularla uzun uzun sohbet eder.',
        },
        'C',
        'Arkadaşlarla ilgili cümlede iki yanlış vardır: “hiçbiri” bitişik, “her şey” ayrı yazılmalıdır. Öteki cümlelerde birer yanlış bulunur; doğruları “ara sıra”, “çok da”, “pazartesi günü” ve “illaki”dir.',
    ),
    # düzey 2
    '0060': patch(
        'Aşağıdaki cümlelerin hangisinde kesme işareti yanlış kullanılmıştır?',
        {
            'A': "Edebiyat dersinde Yunus Emre'nin şiirlerini okuduk.",
            'B': "Türk Dil Kurumu'nun yeni sözlüğü geçen hafta çıktı.",
            'C': "Oturduğumuz ev 1990'lı yıllarda yapılmış.",
            'D': "TBMM'nin yeni yasama yılı ekim ayında başladı.",
            'E': "Uzun yolculuğun ardından Ankara'ya akşam saatlerinde vardık.",
        },
        'B',
        'Kurum, kuruluş ve kurul adlarına gelen ekler kesmeyle ayrılmaz: Türk Dil Kurumunun. Kısaltmalara, sayılara, kişi ve yer adlarına gelen ekler ise kesmeyle ayrılır.',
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
    print(f"1 paket / {len(PATCHES)} soru ('Türkçe — Yazım, Noktalama ve Anlatım Bozukluğu' yapisal kalibrasyon) iki repoda dogrulandi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
