#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Türkçe — Dil Bilgisi — YAPISAL kalibrasyon (kalip kok -> kural uygulamasi).

Hukuk ailesi yapisal kalibrasyon turu. Paketin 60 sorusunun TAMAMI yeniden
yazildi. tools/sgs/yapisal_pipeline.py ile uretildi.

Gerçek SGS 1-7 profiline göre baştan yazıldı: öge dizilişi özdeşliği (devrik dahil), cümlede öge bulma, dizede/cümlede sözcük türü ('hangisine yer verilmemiştir'), fiilimsi sayma ve ayırma, parça içinde ses olayları, yapı (kök-ek), cümle türleri, çatı, tamlamalar, ek fiil ve kip, bağlaç/edat. Olumsuz kök %2 -> %30. Eski paketteki şık içi açıklayıcı parantezler (cevabı ele veren) kaldırıldı.

IKI KAPI: §5 boy (beraberlik + oncul secicileri DAHIL) · §1 bilissel duzey
(60'lik pakette duzey 0 <=6, duzey 0+1 <=24, duzey 2 >=24, duzey 3 >=12).

Dayanak: SGS Türkçe 2021-2026 kitapçıkları — biçim kalibrasyonu; TDK dil bilgisi
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
APP_ROOT = ROOT.parent / "smmm_sgs_pratik" / "assets"
RELATIVE_PATH = "content/turkce/dil_bilgisi.json"
STYLE_REF = 'SGS Türkçe (gerçek sınav 1-7 profili)'
ONEK = "turkce-dilbilgisi-gen-"


def patch(stem, options, answer, solution, ref='Türkçe - dil bilgisi'):
    return {
        "stem": stem, "options": options, "answer": answer, "solution": solution,
        "source": {"kind": "generated", "styleRef": STYLE_REF,
                   "legislationRef": ref},
        "validYear": 2026, "mockExamId": None,
    }


_PATCHES = {
    # düzey 3
    '0001': patch(
        '“Akşam olunca kuşlar dallardan aşağı süzüldü.”\n\nBu cümlede “aşağı” sözcüğü yer-yön zarfı olarak kullanılmıştır. Aşağıdaki cümlelerin hangisinde de bir yer-yön zarfı vardır?',
        {
            'A': 'Sınav günü sabahleyin erkenden kalkıp kahvaltımızı aceleyle yaptık.',
            'B': 'Zil çalar çalmaz çocuklar koşarak merdivenlerden yukarı çıktı.',
            'C': 'Sınavda çıkan bu zor soruyu günlerce çok merak ettim.',
            'D': 'Elektrikler kesilince asansörü bırakıp merdivenlerle aşağıya indik.',
            'E': 'Kütüphanede yukarıdaki rafta duran dosyayı bana uzatır mısın?',
        },
        'B',
        '“Yukarı çıktı” sözünde “yukarı”, ek almadan eylemin yönünü bildirdiği için yer-yön zarfıdır. “Aşağıya” yönelme eki aldığından ad görevindedir ve dolaylı tümleçtir; “yukarıdaki” ise “raf” adını niteleyen sıfattır. Öteki iki cümledeki zarflar zaman, durum ve miktar bildirir.',
    ),
    # düzey 2
    '0002': patch(
        'Aşağıdaki cümlelerin hangisinde ünsüz yumuşaması yoktur?',
        {
            'A': 'Eski dostunu yıllardır görmemişti, bu buluşma onu çok sevindirdi.',
            'B': 'Yorulunca yaşlı ağacın serin gölgesinde biraz dinlendik.',
            'C': 'Annesi, her sabah çocuğu okula bırakıp işe gidiyordu.',
            'D': 'Annem, yeni aldığımız perdelerin renginden pek hoşlanmadı.',
            'E': 'Okuldan çıkarken matematik kitabını sırada unutmuş.',
        },
        'A',
        "'Ağaç → ağacın, kitap → kitabını, renk → renginden, al-dık → aldığımız, çocuk → çocuğu, git → gidiyordu' ünsüz yumuşamasıdır. 'Dostunu, görmemişti, buluşma, sevindirdi' sözcüklerinde yumuşama yoktur.",
    ),
    # düzey 2
    '0003': patch(
        'Aşağıdaki cümlelerin hangisinde birleşik fiil yoktur?',
        {
            'A': 'Bu konuyu yarınki toplantıda bütün yönleriyle yeniden ele alacağız.',
            'B': 'Aylarca hazırlandığı sınavı kazandığını duyunca hepimiz çok sevindik.',
            'C': 'Öğrenci, dönem boyunca hazırladığı ödevini zamanında teslim etti.',
            'D': 'Komşumuz, eşyalarımızı taşırken bize bütün gün yardım etti.',
            'E': 'Bahçede koşarken ayağı taşa takılan çocuk birden düşüverdi.',
        },
        'B',
        "'Ele almak' deyimsel, 'teslim etmek' ve 'yardım etmek' yardımcı eylemli, 'düşüvermek' kurallı birleşik fiildir. Sınavı kazanmanın sevincini anlatan cümlede birleşik fiil yoktur.",
    ),
    # düzey 2
    '0004': patch(
        'Aşağıdaki cümlelerin hangisinde sıfat tamlaması yoktur?',
        {
            'A': 'Bazı öğrenciler, yağmur yüzünden bugün derse gelmedi.',
            'B': 'Şu masayı biraz kenara çek, buraya halıyı sereceğiz.',
            'C': 'Rüzgâr sabaha kadar esince bahçenin kapısı açık kalmış.',
            'D': 'Mahallemizdeki eski evler kentsel dönüşümle tek tek yıkılıyor.',
            'E': 'Tatile çıkmadan önce kitapçıdan üç kitap aldım.',
        },
        'C',
        "'Eski evler, üç kitap, şu masa, bazı öğrenciler' sıfat tamlamasıdır. 'Bahçenin kapısı' belirtili isim tamlamasıdır; 'açık' ise yüklemin parçasıdır.",
    ),
    # düzey 3
    '0005': patch(
        'Aşağıdaki cümlelerin hangisinde zincirleme isim tamlaması vardır?',
        {
            'A': 'Bu güzel elbiseyi annem, bayram için gece geç saatlere kadar dikti.',
            'B': 'Okul müdürü, teneffüste kavga eden öğrencileri odasına çağırdı.',
            'C': 'Dün geceki fırtınada evimizin bahçe kapısı yerinden kırılmış.',
            'D': 'Kış günleri bu küçük kasabada akşamlar çok uzun geçer.',
            'E': 'Komşunun sarı kedisi üç gündür ortalarda görünmüyor.',
        },
        'C',
        "'Evimizin bahçe kapısı' sözünde tamlanan ('bahçe kapısı') kendisi bir isim tamlamasıdır; zincirleme isim tamlamasıdır.",
    ),
    # düzey 2
    '0006': patch(
        '“Bizim bahçemiz küçük, komşununki ise oldukça geniş.”\n\nBu cümledeki “-ki” eki, aşağıdaki cümlelerin hangisinde aynı görevde kullanılmıştır?',
        {
            'A': 'Masadaki dosyaları akşama kadar arşive kaldırmamız gerekiyor.',
            'B': 'Bu yılki bütçe, önceki yıllara göre oldukça sınırlı tutuldu.',
            'C': 'Karşı kıyıdaki ışıklar, sisin içinde güçlükle seçiliyordu.',
            'D': 'Dünkü toplantıya bölüm müdürlerinin hiçbiri katılmadı.',
            'E': "Senin önerin de güzel ama Elif'inki bana daha uygulanabilir geldi.",
        },
        'E',
        "“Komşununki” sözünde “-ki”, “bahçe” adının yerini tutar; ilgi zamiridir. “Elif'inki” sözünde de “öneri” adının yerine geçmiştir. “Dünkü, masadaki, yılki, kıyıdaki” sözlerinde ise ek, ardından gelen adı niteleyen sıfatlar türetmiştir.",
    ),
    # düzey 2
    '0007': patch(
        'Aşağıdaki cümlelerin hangisinde zarf-fiil yoktur?',
        {
            'A': 'Yaz tatilinde okunacak kitapları öğretmenimizle birlikte seçtik.',
            'B': 'Yaşlı adam, sevdiği bir şarkıyı söyleyerek parkta yürüyordu.',
            'C': 'Yemeğini aceleyle yiyip hemen otobüs durağına koştu.',
            'D': 'Toplantı salonunun kapısını çalmadan içeri girdi.',
            'E': 'Sınav günü yaklaştıkça öğrencilerin heyecanı arttı.',
        },
        'A',
        "'Çalmadan, yiyip, yaklaştıkça, söyleyerek' zarf-fiildir. 'Okunacak' ise sıfat-fiildir; bu cümlede zarf-fiil yoktur.",
    ),
    # düzey 3
    '0008': patch(
        'Ah, bu yollar ne kadar uzun\nSeni bekledim sabaha kadar\nGönlüm yorgun, umutlu\n\nYukarıdaki dizelerde aşağıdaki sözcük türlerinden hangisine yer verilmemiştir?',
        {
            'A': 'Ünlem',
            'B': 'Zarf',
            'C': 'Zamir',
            'D': 'Bağlaç',
            'E': 'Edat',
        },
        'D',
        "'Ah' ünlem, 'seni' zamir, 'sabaha kadar' öbeğindeki 'kadar' edat, 'ne kadar' (uzun) zarftır. Dizelerde bağlaç yoktur.",
    ),
    # düzey 2
    '0009': patch(
        'Kitapları rafa dizerken **eski bir fotoğraf** buldum.\n\nBu cümlede kalın yazılmış söz cümlenin hangi ögesidir?',
        {
            'A': 'Belirtili nesne',
            'B': 'Özne',
            'C': 'Dolaylı tümleç',
            'D': 'Zarf tümleci',
            'E': 'Belirtisiz nesne',
        },
        'E',
        "'Ne buldum?' sorusuna belirtme durumu eki almadan cevap veren 'eski bir fotoğraf' belirtisiz nesnedir.",
    ),
    # düzey 2
    '0010': patch(
        'Aşağıdaki cümlelerin hangisinde ünsüz benzeşmesi (sertleşmesi) yoktur?',
        {
            'A': 'Sokakta oynayan çocukların sesi üçüncü kattaki odama geliyordu.',
            'B': 'Dolaptan çıkardığı eski mektupları okuyup yeniden yerine koydu.',
            'C': 'Balıkçılar sabaha karşı kıyıya döndüğünde hava henüz karanlıktı.',
            'D': 'Yaşlı adam, bahçedeki gülleri budarken eski günlerden söz ederdi.',
            'E': 'Genç kadın, bir süre bekledikten sonra sessizce yerinden kalktı.',
        },
        'D',
        '“Bahçedeki, günlerden, ederdi” sözcüklerinde ekler yumuşak ünsüzle başlar; bu cümlede sertleşme yoktur. “Balıkçılar, karanlıktı”, “dolaptan”, “sokakta, kattaki”, “bekledikten, kalktı” sözcüklerinde ise c ve d ile başlayan ekler sert ünsüzden sonra ç ve t olmuştur.',
    ),
    # düzey 2
    '0011': patch(
        'Aşağıdaki cümlelerin hangisinde altı çizili söz, ötekilerden farklı bir ögedir?',
        {
            'A': 'Yeni gelenler, **kütüphanedeki rafların düzenini** ilk gün öğrenir.',
            'B': 'Toplantının sonunda **üyelerin imzaladığı tutanak** dosyaya kaldırıldı.',
            'C': 'Çocuklar, **dedelerinin anlattığı masalları** can kulağıyla dinlerdi.',
            'D': '**Bahçedeki ceviz ağacının dallarını** geçen hafta budamışlar.',
            'E': 'Köylüler, **sel sularının yıktığı köprüyü** kendi olanaklarıyla onardı.',
        },
        'B',
        '“Kaldırıldı” yüklemi edilgendir; “kaldırılan ne?” sorusuna yanıt veren “üyelerin imzaladığı tutanak” sözde öznedir. “Masalları”, “köprüyü”, “dallarını” ve “düzenini” sözcükleriyle biten öbekler ise belirtme durumu eki almış belirtili nesnelerdir.',
    ),
    # düzey 2
    '0012': patch(
        'Aşağıdaki dizelerin hangisinde ünlü daralmasına uğramış bir sözcük vardır?',
        {
            'A': 'Yürüyor bulutlar denize doğru',
            'B': 'Esiyor dağlardan serin bir rüzgâr',
            'C': 'Büyüyor içimde eski bir özlem',
            'D': 'Susuyor kuşlar, kararıyor gök',
            'E': 'Bekliyor kıyıda yorgun bir gemi',
        },
        'E',
        '“Bekle-” eylemine “-yor” eki gelince sondaki “e” ünlüsü daralıp “i” olur: bekliyor. “Yürü-” ve “büyü-” eylemleri dar ünlüyle bittiğinden, “es-, sus-, karar-” eylemleri ise ünsüzle bittiğinden bunlarda daralma yoktur.',
    ),
    # düzey 2
    '0013': patch(
        'Aşağıdaki cümlelerin hangisinde isim-fiil vardır?',
        {
            'A': 'Durağa koşarak son otobüse son anda yetişti.',
            'B': 'Akşam gelen misafirleri annemle birlikte kapıda karşıladık.',
            'C': 'Her sabah sahilde yürümek ona iyi geliyordu.',
            'D': 'Gece yanan ışıkları tek tek söndürüp odasına çekildi.',
            'E': 'Ders bitince bütün öğrenciler bahçeye çıktı.',
        },
        'C',
        "'Yürümek' -mek ekiyle kurulmuş isim-fiildir. 'Koşarak, bitince' zarf-fiil; 'yanan, gelen' sıfat-fiildir.",
    ),
    # düzey 2
    '0014': patch(
        'Aşağıdaki cümlelerden hangisi yapı bakımından birleşik cümledir?',
        {
            'A': 'Hava yarın da güzel olursa ailece pikniğe gideriz.',
            'B': 'Kapıyı yavaşça açtı ve içeri sessizce girdi.',
            'C': 'Çocuklar akşama kadar bahçede top oynuyordu.',
            'D': 'Hem bir fabrikada çalışıyor hem akşamları okula gidiyordu.',
            'E': 'Akşam oldu, sokaklar yavaş yavaş boşaldı.',
        },
        'A',
        "'Hava güzel olursa' koşul bildiren yan cümledir; temel cümleye bağlıdır ve cümle şartlı birleşik cümledir. Diğerleri sıralı, bağlı ya da basit cümlelerdir.",
    ),
    # düzey 2
    '0015': patch(
        'Aşağıdaki cümlelerden hangisi yükleminin türü bakımından ötekilerden farklıdır?',
        {
            'A': 'Annemin elindeki kitap, dedemden kalan çok eski bir baskıydı.',
            'B': 'Babam, işe yetişmek için her sabah erkenden kalkar.',
            'C': 'Kardeşim, kalabalık sınıfının en çalışkan öğrencisidir.',
            'D': 'Konferansın yapıldığı salon oldukça kalabalıktı.',
            'E': 'Bu yıl yağmurlar düzenli yağdığı için ürün çok bereketliydi.',
        },
        'B',
        "'Kalkar' çekimli bir fiildir; cümle fiil cümlesidir. Diğer cümlelerin yüklemleri ek fiil almış isim soylu sözcüklerdir (isim cümlesi).",
    ),
    # düzey 3
    '0016': patch(
        'Aşağıdaki cümlelerin hangisinde isimden fiil yapan bir ek almış sözcük vardır?',
        {
            'A': 'Sevgi, insanlar arasındaki her şeyin ilacıdır.',
            'B': 'Gözlükçü, babamın kırık gözlüğüne yeni camlar taktı.',
            'C': 'Yazar, imza gününe gelen okurlarına teşekkür etti.',
            'D': 'Gündüz çok sıcak olan hava akşama doğru serinledi.',
            'E': 'Çocuklar okul bahçesinde neşeyle koşuşuyor.',
        },
        'D',
        "'Serin' isim kök + '-le' isimden fiil yapım eki → serinle-. 'Sevgi, yazar, okur' fiilden isim; 'gözlükçü' isimden isim; 'koşuş-' fiilden fiil yapım eki almıştır.",
    ),
    # düzey 2
    '0017': patch(
        '“Mahalledeki eski konak, geçen yıl aslına uygun biçimde onarıldı.”\n\nAşağıdaki cümlelerin hangisinde özne, yukarıdaki cümlede olduğu gibi eylemi yapan değil eylemden etkilenendir?',
        {
            'A': 'Çocuklar okul çıkışında bahçede saatlerce top oynuyor.',
            'B': 'Annem, misafirler için bize lezzetli bir kek yaptı.',
            'C': 'Kuşlar bahar sabahlarında penceremizin önünde öter.',
            'D': 'Şehrin iki yakasını birleştiren yeni yol yarın açılacak.',
            'E': 'Öğretmen, ödev sorularını tahtaya tek tek yazdı.',
        },
        'D',
        "Edilgen çatılı 'açılacak' yükleminde yolu açan belli değildir; 'yeni yol' eylemden etkilenen sözde öznedir. Diğer cümlelerde özne eylemi yapan gerçek öznedir.",
    ),
    # düzey 2
    '0018': patch(
        '“Ne güzeldi çocukluğumuzun o uzun yaz akşamları!”\n\nAşağıdaki cümlelerden hangisi, yükleminin türü ve yeri bakımından bu cümleyle özdeştir?',
        {
            'A': 'Çocukluğumun en güzel günleri bu eski evde geçti.',
            'B': 'Göl kıyısı bu mevsimde her zamankinden daha sessizdir.',
            'C': 'Bambaşka bir dünyaydı dedemin küçük marangoz atölyesi.',
            'D': 'Bir türlü unutamadım o kasabanın taş döşeli sokaklarını.',
            'E': 'Yavaş yavaş dağılıyordu meydanı dolduran kalabalık.',
        },
        'C',
        'Verilen cümlenin yüklemi (“ne güzeldi”) isim soyludur ve sonda değildir; yani devrik bir isim cümlesidir. “Bambaşka bir dünyaydı” yüklemi de aynı özelliktedir. “Unutamadım” ve “dağılıyordu” devrik eylem cümlelerinin, “geçti” kurallı eylem cümlesinin, “daha sessizdir” kurallı isim cümlesinin yüklemidir.',
    ),
    # düzey 2
    '0019': patch(
        'Yıllardır aynı mahallede oturan yaşlı adam, sonunda evini satmaya karar verdi.\n\nBu cümlenin öznesi aşağıdakilerden hangisidir?',
        {
            'A': 'sonunda evini',
            'B': 'evini satmaya',
            'C': 'yaşlı adam',
            'D': 'Yıllardır aynı mahallede oturan yaşlı adam',
            'E': 'aynı mahallede oturan',
        },
        'D',
        "Yükleme 'Karar veren kim?' sorusu sorulduğunda alınan cevap, sıfat-fiil öbeğiyle birlikte 'Yıllardır aynı mahallede oturan yaşlı adam'dır. Öge, öbeğin bütünüdür.",
    ),
    # düzey 3
    '0020': patch(
        'Sabah erkenden kalkıp hazırlanan çocuklar, okula gitmek için sabırsızlanıyordu.\n\nBu cümlede kaç fiilimsi vardır?',
        {
            'A': 'Üç',
            'B': 'Dört',
            'C': 'Bir',
            'D': 'İki',
            'E': 'Beş',
        },
        'A',
        "'Kalkıp' zarf-fiil, 'hazırlanan' sıfat-fiil, 'gitmek' isim-fiildir; 'sabırsızlanıyordu' çekimli fiildir. Cümlede üç fiilimsi vardır.",
    ),
    # düzey 2
    '0021': patch(
        '“Söylenenleri dinledi ama **ağzını** açıp tek söz söylemedi.”\n\nBu cümledeki altı çizili sözcükte görülen ses olayı, aşağıdakilerin hangisinde altı çizili sözcükte de vardır?',
        {
            'A': '**Omzunda** ağır bir çanta taşıyan gence yol verdik.',
            'B': 'Dedem, her akşam aynı saatte haberleri **dinliyor**.',
            'C': 'Çocuk, **kanadı** kırılan serçeyi avuçlarının arasına aldı.',
            'D': 'İlk damlalar düşünce **sokakta** toprak kokusu yayıldı.',
            'E': 'Bu haksızlığı içinde **hissedenler** bile susmayı yeğledi.',
        },
        'A',
        '“Ağız” sözcüğü ünlüyle başlayan ek alınca “ağzını”, “omuz” sözcüğü de “omzunda” olmuş, ikinci hecedeki dar ünlü düşmüştür. “Kanadı”nda ünsüz yumuşaması (kanat), “hissedenler”de ünsüz türemesi (his), “dinliyor”da ünlü daralması (dinle-), “sokakta”da ünsüz benzeşmesi vardır.',
    ),
    # düzey 2
    '0022': patch(
        'Aşağıdaki cümlelerin hangisinde yüklem işteş çatılıdır?',
        {
            'A': 'Çocuklar okuldan sonra bahçede saklambaç oynadı.',
            'B': 'Seyirciler, maç bitince sevinçle sahaya koşuştu.',
            'C': 'Toplantı salonunun kapısı, görevli tarafından erkenden açıldı.',
            'D': 'Annem, düğüne gitmeden önce saçlarını özenle taradı.',
            'E': 'Öğretmen, ödevleri sınıf başkanına kontrol ettirdi.',
        },
        'B',
        '“Koşuşmak” eylemi, işin birden çok kişi tarafından topluca yapıldığını bildirir; işteş çatılıdır. “Oynadı” ve “taradı” etken, “görevli tarafından açıldı” edilgen, “kontrol ettirdi” ettirgen çatılıdır.',
    ),
    # düzey 2
    '0023': patch(
        'Aşağıdaki cümlelerin hangisinde belirtili isim tamlaması vardır?',
        {
            'A': 'Rüzgârda sallanan bahçe kapısı bütün gece açık kalmış.',
            'B': 'Sonbaharda dökülen sarı yapraklar yolları kapladı.',
            'C': 'Eski evin kapısının kolu yerinden çıkmıştı.',
            'D': 'Yağmurdan sonra paslanan demir kapı gıcırdamaya başladı.',
            'E': 'Okul servisi bu sabah trafik yüzünden geç kaldı.',
        },
        'C',
        "Tamlayanı ilgi eki (-ın), tamlananı iyelik eki alan 'kapının kolu' belirtili isim tamlamasıdır. 'Bahçe kapısı, okul servisi' belirtisiz; 'sarı yapraklar' sıfat; 'demir kapı' takısız tamlamadır.",
    ),
    # düzey 2
    '0024': patch(
        'Aşağıdaki cümlelerin hangisinde belirtili nesne yoktur?',
        {
            'A': 'Yağmur dinince çocuklar bahçedeki salıncağı yeniden kurdu.',
            'B': 'Köyün en yaşlısı, selin geldiği geceyi bugün bile anlatır.',
            'C': 'Törenin sonunda genç sanatçıya sedef kakmalı bir saz armağan ettiler.',
            'D': 'Yaşlı usta, önüne konan parçayı uzun uzun inceledi.',
            'E': 'Kimse, işin bu kadar kısa sürede biteceğini beklemiyordu.',
        },
        'C',
        '“Sedef kakmalı bir saz” sözü belirtme durumu eki almadığı için belirtisiz nesnedir. “Bahçedeki salıncağı”, “önüne konan parçayı”, “işin bu kadar kısa sürede biteceğini” ve “selin geldiği geceyi” ise -ı/-i ekiyle belirtili nesne olmuştur.',
    ),
    # düzey 3
    '0025': patch(
        "'Eski mahallenin dar sokakları' söz öbeğiyle ilgili aşağıdakilerden hangisi doğrudur?",
        {
            'A': 'Tamlayanı ve tamlananı sıfat tamlaması olan belirtili isim tamlamasıdır.',
            'B': 'Tamlananı belirtisiz isim tamlaması olan zincirleme isim tamlamasıdır.',
            'C': 'Tamlayanı ve tamlananı sıfat tamlaması olan, ilgi eki almamış belirtisiz isim tamlamasıdır.',
            'D': 'İki ayrı sıfat tamlamasından oluşan zincirleme bir sıfat tamlamasıdır.',
            'E': 'Tamlayanı ilgi eki almamış takısız isim tamlamasıdır.',
        },
        'A',
        "'Eski mahalle' ilgi eki (-nin), 'dar sokak' iyelik eki (-ları) almıştır; ikisi de sıfat tamlaması olan bu öbek belirtili isim tamlamasıdır.",
    ),
    # düzey 3
    '0026': patch(
        'Ertesi sabah büyük bir heyecanla okula koştuk.\n\nAşağıdaki cümlelerden hangisi öge dizilişi bakımından yukarıdaki cümleyle özdeştir?',
        {
            'A': 'Yolcular, gece yarısı sessizce gemiden indi.',
            'B': 'Okula bu sabah her zamankinden daha erken geldim.',
            'C': 'Toplantının ardından hızlı adımlarla bahçedeki konuklara yöneldi.',
            'D': 'Geçen yaz dedem bana eski bir cep saati verdi.',
            'E': 'Akşamları bütün aile dedemin geniş salonunda toplanırdı.',
        },
        'C',
        'Verilen cümle zarf tümleci (ertesi sabah) - zarf tümleci (büyük bir heyecanla) - dolaylı tümleç (okula) - yüklem biçiminde dizilmiştir; özne gizlidir. “Toplantının ardından - hızlı adımlarla - bahçedeki konuklara - yöneldi” cümlesi de aynı dizilişte ve gizli öznelidir. “Bütün aile”, “dedem” ve “yolcular” açık öznedir; “Okula” ile başlayan cümlede ise dolaylı tümleç başa gelmiştir.',
    ),
    # düzey 3
    '0027': patch(
        'Toplantı saati bütün çalışanlara e-postayla bildirildi.\n\nBu cümlenin yüklemiyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'İşteş çatılıdır; eylem karşılıklı yapılmıştır.',
            'B': 'Dönüşlü çatılıdır; eylemi yapan ve etkilenen aynıdır.',
            'C': 'Ettirgen çatılıdır; eylem başkasına yaptırılmıştır.',
            'D': 'Edilgen çatılıdır; cümlede sözde özne vardır.',
            'E': 'Etken çatılıdır; cümlede gizli özne vardır.',
        },
        'D',
        "'Bildir-il-' edilgenlik eki almıştır; bildiren belli değildir. 'Toplantı saati' eylemden etkilenen sözde öznedir.",
    ),
    # düzey 2
    '0028': patch(
        'Aşağıdaki cümlelerin hangisinde altı çizili sözcükte birden çok ses olayı vardır?',
        {
            'A': 'Masanın üstündeki **kitabı** alıp pencerenin önüne oturdu.',
            'B': 'Yazar, geçen ay yayımlanan son romanında çocukluğunun geçtiği **şehri** anlatmış.',
            'C': 'En yakın arkadaşının o gün söylediklerini hiç **affetmedi**.',
            'D': 'Rüzgâr, ağaçların son yapraklarını da yere **döktü**.',
            'E': 'Kalabalıkta **kaybolan** çocuk, görevlilerin yardımıyla ailesine kavuştu.',
        },
        'E',
        '“Kaybolan” sözcüğünde (kayıp + olmak) hem ünlü düşmüş hem de p, b’ye dönüşerek yumuşamıştır. “Şehri”nde yalnız ünlü düşmesi (şehir), “affetmedi”de yalnız ünsüz türemesi (af), “döktü”de yalnız ünsüz benzeşmesi, “kitabı”nda yalnız ünsüz yumuşaması vardır.',
    ),
    # düzey 2
    '0029': patch(
        'Aşağıdaki cümlelerden hangisi yalnızca özne ve yüklemden oluşmuştur?',
        {
            'A': 'Haftalardır beklenen yağmur, dün gece yarısı başladı.',
            'B': 'Kasabaya yeni atanan genç öğretmen, öğrencilerini çok sevdi.',
            'C': 'Köyün en yaşlı çınarının altındaki taş çeşme kurudu.',
            'D': 'Bahçedeki yaşlı kiraz ağacı, bu yıl erkenden çiçek açtı.',
            'E': 'Fırtınada hasar gören balıkçı tekneleri limana çekildi.',
        },
        'C',
        '“Köyün en yaşlı çınarının altındaki taş çeşme” söz öbeği tek bir ögedir, öznedir; “kurudu” yüklemdir. Öteki cümlelerde özne ve yüklemin yanında nesne (öğrencilerini), dolaylı tümleç (limana) ya da zarf tümleci (dün gece yarısı, bu yıl, erkenden) bulunur.',
    ),
    # düzey 3
    '0030': patch(
        'Yıllar sonra gördüğü arkadaşına sarılınca gözleri doldu.\n\nBu cümlede aşağıdaki fiilimsi türlerinden hangileri vardır?',
        {
            'A': 'İsim-fiil ve sıfat-fiil',
            'B': 'Sıfat-fiil ve zarf-fiil',
            'C': 'İsim-fiil ve zarf-fiil',
            'D': 'Sıfat-fiil, isim-fiil ve zarf-fiil',
            'E': 'Yalnız zarf-fiil',
        },
        'B',
        "'Gördüğü' (arkadaşını niteleyen) sıfat-fiil, 'sarılınca' zaman bildiren zarf-fiildir. Cümlede isim-fiil yoktur.",
    ),
    # düzey 2
    '0031': patch(
        'Aşağıdaki cümlelerin hangisinde zarf tümleci kullanılmamıştır?',
        {
            'A': 'Uzaktan uzağa tren sesleri duyulurdu geceleri bu evde.',
            'B': 'Komşumuz, emekli olunca doğup büyüdüğü köye yerleşti.',
            'C': 'Sahildeki çay bahçesinin yeni sahibi bize taze simit ikram etti.',
            'D': 'Kardeşim, sınavda kendisine sorulan bütün soruları hiç duraksamadan yanıtladı.',
            'E': 'Müzeyi gezenler, fotoğraf çekmek için avluda toplandı.',
        },
        'C',
        'İkram edenlerle ilgili cümle özne (sahildeki çay bahçesinin yeni sahibi), dolaylı tümleç (bize), nesne (taze simit) ve yüklemden (ikram etti) oluşur. “Hiç duraksamadan” durum, “geceleri” ve “emekli olunca” zaman, “fotoğraf çekmek için” amaç bildiren zarf tümleçleridir.',
    ),
    # düzey 2
    '0032': patch(
        'Aşağıdaki cümlelerin hangisinde edat kullanılmamıştır?',
        {
            'A': 'Senin için elimden gelen her şeyi yaparım, merak etme.',
            'B': 'Gece boyunca yağan yağmurdan dolayı maç ertelendi.',
            'C': 'Bu konuyu yarın sabah sınıfta arkadaşlarına ayrıntılı biçimde anlatırsın.',
            'D': 'Akşama kadar onu durakta sabırla bekledik.',
            'E': 'Sen de tıpkı kardeşim gibi konuşuyorsun.',
        },
        'C',
        '“Senin için”, “yağmurdan dolayı”, “akşama kadar” ve “kardeşim gibi” sözlerinde “için, dolayı, kadar, gibi” edattır. Konunun arkadaşlara anlatılacağını bildiren cümlede ise edat yoktur; “arkadaşlarına” sözcüğü yönelme eki almış bir addır.',
    ),
    # düzey 3
    '0033': patch(
        '“Kasabanın en eski yapısı bu taş köprüydü.”\n\nBu cümlede ek fiil hangi görevle kullanılmışsa aşağıdaki cümlelerin hangisinde de aynı görevle kullanılmıştır?',
        {
            'A': 'Sabahki toplantıya müdür de geç kalacakmış.',
            'B': 'Dedem eskiden her gece yatmadan önce kitap okurdu.',
            'C': 'Sen geldiğinde ödevini bitirmiş miydi?',
            'D': 'Sabahtan beri durmadan yağmur yağıyordu.',
            'E': 'Evin en güzel ve en aydınlık odası burasıydı.',
        },
        'E',
        "'Burası' zamirine gelen '-ydı' ek fiili isim soylu sözcüğü yüklem yapmıştır. Diğerlerinde ek fiil, çekimli fiile gelerek birleşik zaman kurmuştur.",
    ),
    # düzey 3
    '0034': patch(
        'Kışın köye gittiğimizde dedemin evinin kapısını çaldık. Ağzımızdan çıkan buhar havada asılı kalıyordu. Kapıyı açan babaannem bizi görünce sevincinden ağlıyordu.\n\nBu parçada aşağıdaki ses olaylarından hangisinin örneği yoktur?',
        {
            'A': 'Ünlü daralması',
            'B': 'Ünsüz yumuşaması',
            'C': 'Ünlü düşmesi',
            'D': 'Ünsüz türemesi',
            'E': 'Ünsüz benzeşmesi',
        },
        'D',
        "'Ağzımızdan' (ağız) ünlü düşmesi; 'gittiğimizde, sevincinden' ünsüz yumuşaması; 'ağlıyordu' (ağla-yor) ünlü daralması; 'gittiğimizde' (-dik → -tik) ünsüz benzeşmesidir. Ünsüz türemesine (hak → hakkı gibi) örnek yoktur.",
    ),
    # düzey 3
    '0035': patch(
        'Gördüm onu dün akşam pazarda.\n\nAşağıdaki cümlelerden hangisi öge dizilişi bakımından yukarıdaki cümleyle özdeştir?',
        {
            'A': 'Onu pazarda dün akşam gördüm.',
            'B': 'Gördüm dün akşam onu pazarda.',
            'C': 'Seni saatlerce kapıda bekledik.',
            'D': 'Okudum kitabı bir solukta.',
            'E': 'Bekledik seni saatlerce kapıda.',
        },
        'E',
        "Devrik cümlenin dizilişi yüklem - belirtili nesne - zarf tümleci - dolaylı tümleçtir. 'Bekledik - seni - saatlerce - kapıda' aynı sıradadır.",
    ),
    # düzey 2
    '0036': patch(
        'Toplantıdan sonra müdür, yeni çalışanları tek tek karşıladı.\n\nBu cümlede aşağıdaki ögelerden hangisi yoktur?',
        {
            'A': 'Zarf tümleci',
            'B': 'Dolaylı tümleç',
            'C': 'Özne',
            'D': 'Belirtili nesne',
            'E': 'Yüklem',
        },
        'B',
        "Cümlenin ögeleri: 'Toplantıdan sonra' (edat öbeği; zarf tümleci), 'müdür' (özne), 'yeni çalışanları' (belirtili nesne), 'tek tek' (zarf tümleci), 'karşıladı' (yüklem). Dolaylı tümleç yoktur.",
    ),
    # düzey 3
    '0037': patch(
        'Komşumuzun oğlu geçen yıl üniversiteden mezun oldu.\n\nAşağıdaki cümlelerden hangisi öge dizilişi bakımından yukarıdaki cümleyle özdeştir?',
        {
            'A': 'Bu sabah yeni öğretmenimiz sınıfa geldi.',
            'B': 'Çocuklar bahçede akşama kadar oynadı.',
            'C': 'Yeni öğretmenimiz bu sabah sınıfa geldi.',
            'D': 'Annem pazardan taze sebzeler aldı.',
            'E': 'Geçen yıl kardeşim üniversiteyi kazandı.',
        },
        'C',
        "Verilen cümle özne (komşumuzun oğlu) - zarf tümleci (geçen yıl) - dolaylı tümleç (üniversiteden) - yüklem (mezun oldu) sırasındadır. Aynı dizilişte olan cümle 'yeni öğretmenimiz - bu sabah - sınıfa - geldi'dir.",
    ),
    # düzey 2
    '0038': patch(
        'Aşağıdaki cümlelerin hangisinde zamir yoktur?',
        {
            'A': 'Yoğun haftanın sonunda kendini çok yorgun hissediyordu.',
            'B': 'Bunu sakın kimseye söyleme, aramızda kalsın.',
            'C': 'Davetlilerin kimi geldi, kimi son anda gelmedi.',
            'D': 'Uzun yolculuktan sonra yorgun yolcular yavaşça trenden indi.',
            'E': 'Arkadaşlarının hepsi sınıfta seni sabırla bekliyordu.',
        },
        'D',
        "'Bunu, kimseye, hepsi, seni, kendini, kimi' zamirdir. 'Uzun yolculuktan sonra yorgun yolcular yavaşça trenden indi.' cümlesinde zamir yoktur.",
    ),
    # düzey 2
    '0039': patch(
        'Aşağıdaki cümlelerin hangisinde özne, cümlede yer almamış, yüklemdeki kişiden anlaşılmaktadır?',
        {
            'A': 'Bütün kışı bu küçük odada, eski defterleri karıştırarak geçirdi.',
            'B': 'Gece yarısı karşı kıyıdaki evlerden boğuk bir köpek havlaması duyuldu.',
            'C': 'Masanın üstünde yarım bırakılmış bir mektup vardı.',
            'D': 'Günlerdir aklımdan çıkmıyor onun o son bakışı.',
            'E': 'O yolun sonunda bizi neyin beklediği bilinmiyordu.',
        },
        'A',
        '“Geçirdi” yükleminin öznesi (o) cümlede söylenmemiştir; gizli özne vardır. Öteki cümlelerde özne yer alır: “boğuk bir köpek havlaması”, “yarım bırakılmış bir mektup”, “onun o son bakışı” ve “o yolun sonunda bizi neyin beklediği”.',
    ),
    # düzey 3
    '0040': patch(
        '“Yaşlı adam, merdivenleri oldukça yavaş çıkıyordu.”\n\nBu cümlede bir zarf, başka bir zarfı nitelemektedir. Aşağıdaki cümlelerin hangisinde de bu niteleme ilişkisi vardır?',
        {
            'A': 'Konserde genç sanatçı çok güzel bir şarkı söyledi.',
            'B': 'Taşındığımız evin salonu oldukça büyük ve aydınlık.',
            'C': 'Bitiş çizgisine yaklaşırken yarışmacı çok hızlı koşuyordu.',
            'D': 'Haftaya kardeşimle birlikte köye gideceğiz.',
            'E': 'Kırmızı, hızlı bir araba önümüzden geçip gitti.',
        },
        'C',
        "'Çok', 'koşuyordu' eylemini niteleyen 'hızlı' zarfının derecesini belirtir; zarf zarfı nitelemiştir. 'Çok güzel' ve 'oldukça büyük'te zarf sıfatı niteler.",
    ),
    # düzey 3
    '0041': patch(
        'Aşağıdaki cümlelerin hangisi anlamca olumlu, yapıca olumsuzdur?',
        {
            'A': 'Sınav sonuçları bu hafta da açıklanmadı.',
            'B': 'Yarın hasta olduğum için okula gitmeyeceğim.',
            'C': 'Toplantıya davet edilenlerden kimse katılmadı.',
            'D': 'Mahallede bu filmi izlemeyen kalmadı.',
            'E': 'Önerdiğin kitabı henüz okumadım.',
        },
        'D',
        "'Kalmadı' yüklemi olumsuz eklidir ama cümle 'herkes izledi' anlamı taşır; yapıca olumsuz, anlamca olumludur. Diğer cümleler hem yapı hem anlam bakımından olumsuzdur.",
    ),
    # düzey 2
    '0042': patch(
        'Aşağıdaki cümlelerin hangisinde dolaylı tümleç yoktur?',
        {
            'A': 'Babam sabahları erkenden işe gider.',
            'B': 'Kitabı okuduktan sonra masanın üstüne bıraktı.',
            'C': 'Bu kötü haberi uzun süre herkesten sakladı.',
            'D': 'Sınav haftası boyunca gece gündüz durmadan çalıştı.',
            'E': 'Yarın akşam yemekten sonra size uğrarız.',
        },
        'D',
        "'İşe, masanın üstüne, size, herkesten' sözleri yönelme ve ayrılma durumunda dolaylı tümleçtir. 'Sınav haftası boyunca gece gündüz durmadan çalıştı.' cümlesinde yalnız zarf tümleçleri ve yüklem bulunur.",
    ),
    # düzey 2
    '0043': patch(
        'Aşağıdaki cümlelerin hangisinde ünlü düşmesine uğramış bir sözcük vardır?',
        {
            'A': 'Yarın erkenden yola çıkacağız, hazırlıklarını bitir.',
            'B': 'Sınav başlayınca sınıfta herkes sessizce bekliyordu.',
            'C': 'Kitapları renklerine göre rafa özenle dizdi.',
            'D': 'Bahçedeki elma ağaçları bu yıl erken çiçek açtı.',
            'E': 'Komşumuzun oğlu bu yıl tıp fakültesine başladı.',
        },
        'E',
        "'Oğul' sözcüğü ünlüyle başlayan ek alınca ikinci hecedeki dar ünlüyü yitirir: oğul + u → oğlu. Diğer cümlelerde ünlü düşmesi yoktur.",
    ),
    # düzey 3
    '0044': patch(
        'Kısa bir süre sonra yorgun yolcular otobüsten indi.\n\nAşağıdaki cümlelerden hangisi öge dizilişi bakımından yukarıdaki cümleyle özdeştir?',
        {
            'A': 'Öğrenciler ders bitince kantine koştu.',
            'B': 'Akşamüstü küçük çocuklar parktan döndü.',
            'C': 'Yolcular sabah erkenden istasyona geldi.',
            'D': 'Yarın sabah toplantıyı müdür açacak.',
            'E': 'Uzun yıllar boyunca o evde yalnız yaşadı.',
        },
        'B',
        "Verilen cümle zarf tümleci (kısa bir süre sonra) - özne (yorgun yolcular) - dolaylı tümleç (otobüsten) - yüklem sırasındadır. 'Akşamüstü - küçük çocuklar - parktan - döndü' aynı dizilişe sahiptir.",
    ),
    # düzey 2
    '0045': patch(
        'Aşağıdaki cümlelerden hangisi ögelerine yanlış ayrılmıştır?',
        {
            'A': 'Dedem / babasından kalan eski radyosunu / her akşam / aynı rafa / koyardı.',
            'B': 'Çocukların / yıllarca oynadığı arsaya / büyük bir okul / yapılıyor.',
            'C': 'Toplantıya katılanlar / yeni öneriyi / oy birliğiyle / kabul etti.',
            'D': 'Kar yağdığı için / köye giden minibüs / yarı yoldan / döndü.',
            'E': 'Uzun süren kuraklık / bölgedeki çiftçileri / derinden / etkiledi.',
        },
        'B',
        '“Çocukların yıllarca oynadığı arsaya” sözü tek bir öbektir ve bütünüyle dolaylı tümleçtir; “çocukların” sözcüğü ondan ayrılamaz. Öteki cümlelerde tamlamalar, fiilimsi öbekleri ve birleşik eylem bölünmeden ögelere ayrılmıştır.',
    ),
    # düzey 2
    '0046': patch(
        '“Bir akşam eski dostum ansızın kapımı çaldı.”\n\nAşağıdaki cümlelerin hangisinde “bir” sözcüğü yukarıdaki cümledeki göreviyle kullanılmıştır?',
        {
            'A': 'Bir gün mutlaka bu kasabaya yeniden döneceğim.',
            'B': 'Bu konuda hepimiz biriz, uzun uzun tartışmaya gerek yok.',
            'C': 'Final maçını sadece bir puan farkla kaybettik.',
            'D': 'Sepette bir elma ile iki armut kalmıştı.',
            'E': 'Olup biteni bir sen anladın, ötekiler bana hak vermedi.',
        },
        'A',
        '“Bir akşam” ve “bir gün” sözlerinde “bir”, sayı bildirmeden adı belirsiz biçimde belirtir; belgisiz sıfattır. “Bir puan” ve “bir elma” sözlerinde sayı sıfatıdır. “Hepimiz biriz” sözünde yüklemdir ve “aynı görüşte” anlamına gelir; “bir sen anladın” sözünde ise “yalnız” anlamında zarftır.',
    ),
    # düzey 3
    '0047': patch(
        'Dün akşam komşumuz bize bahçesinden topladığı elmaları getirdi.\n\nAşağıdaki cümlelerden hangisi öge dizilişi bakımından yukarıdaki cümleyle özdeştir?',
        {
            'A': 'Geçen hafta müdür bize projeyi anlattı.',
            'B': 'Öğrenciler sınavdan sonra bahçede uzun süre dinlendi.',
            'C': 'Sabah erkenden annem kahvaltıyı hazırladı.',
            'D': 'Kardeşim her sabah okula bisikletiyle gider.',
            'E': 'Bu kitabı bana yıllar önce dedem hediye etmişti.',
        },
        'A',
        "Verilen cümlenin dizilişi zarf tümleci (dün akşam) - özne (komşumuz) - dolaylı tümleç (bize) - belirtili nesne (bahçesinden topladığı elmaları) - yüklemdir. Aynı diziliş 'geçen hafta - müdür - bize - projeyi - anlattı' cümlesindedir.",
    ),
    # düzey 2
    '0048': patch(
        'Aşağıdaki cümlelerin hangisinde birleşik zamanlı bir fiil vardır?',
        {
            'A': 'Kalın romanı bir günde okuyup bitirdi.',
            'B': 'Biz istasyona geldiğimizde tren çoktan kalkmıştı.',
            'C': 'Yarın sabah erkenden köye doğru yola çıkacağız.',
            'D': 'Dedem her akşam yemekten sonra yürüyüşe çıkar.',
            'E': 'Kardeşim şu anda odasında ders çalışıyor.',
        },
        'B',
        "'Kalk-mış-tı' fiilinde duyulan geçmiş zamana ek fiilin hikâyesi eklenmiştir; birleşik zamanlı fiildir. Diğer yüklemler basit zamanlıdır.",
    ),
    # düzey 2
    '0049': patch(
        'Aşağıdaki cümlelerin hangisinin yüklemi geçişsizdir?',
        {
            'A': 'Annem, askerdeki ağabeyime uzun bir mektup yazdı.',
            'B': 'Bahçıvan, sabah erkenden bütün çiçekleri suladı.',
            'C': 'Öğrenciler sınavdaki bütün soruları zamanında çözdü.',
            'D': 'Kardeşim biriktirdiği parayla yeni bir bisiklet aldı.',
            'E': 'Misafirler, yağmur başlamadan erkenden gitti.',
        },
        'E',
        "'Gitmek' nesne almayan geçişsiz bir fiildir. 'Sulamak, almak, yazmak, çözmek' nesne alabilen geçişli fiillerdir.",
    ),
    # düzey 2
    '0050': patch(
        '“Yollar buz tuttu, bu yüzden okullar bir gün tatil edildi.”\n\nBu cümlede bağlaç iki yargı arasında hangi ilişkiyi kurmuşsa aşağıdaki cümlelerin hangisinde de bağlaç aynı ilişkiyi kurmuştur?',
        {
            'A': 'Aylarca çok çalıştı ama sınavı yine de kazanamadı.',
            'B': 'Hafta sonu pikniğe sen de bizimle gel.',
            'C': 'Ya bugün öğleden sonra gel ya yarın sabah.',
            'D': 'Hem bir iş yerinde çalışıyor hem de akşamları okula gidiyordu.',
            'E': 'Gün boyu çok yorulmuştu, dolayısıyla erkenden yattı.',
        },
        'E',
        "'Dolayısıyla', yorgunluğu erken yatmanın nedeni olarak bağlar. Diğer bağlaçlar birliktelik, seçenek, karşıtlık ve katılma ilişkisi kurar.",
    ),
    # düzey 2
    '0051': patch(
        '“Projeyi zamanında bitirmek için çok uğraştık ancak bazı eksikler kaldı.”\n\nAşağıdaki cümlelerin hangisinde “ancak” sözcüğü yukarıdaki cümledeki göreviyle kullanılmıştır?',
        {
            'A': 'Toplantıya gelmek istedim ancak son anda işim çıktı.',
            'B': 'Bu kadar kısa sürede ancak bu kadarını yapabilirim.',
            'C': 'Yolculardan ancak bir hafta sonra haber alabildik.',
            'D': 'Yoğun trafik yüzünden eve ancak gece yarısı varabildik.',
            'E': 'Bu karmaşık sorunu ancak sen çözebilirsin.',
        },
        'A',
        "'Fakat' anlamında iki cümleyi karşıtlık ilişkisiyle bağlayan 'ancak' bağlaçtır. Diğerlerinde 'yalnızca, güçlükle, ancak o zaman' anlamlarında zarftır.",
    ),
    # düzey 2
    '0052': patch(
        'Aşağıdaki cümlelerin hangisinde altı çizili sözcükte, ayraç içinde verilen ses olayı yoktur?',
        {
            'A': 'Bu sözleri neden söylediğini kimse **anlamıyor**. (ünlü daralması)',
            'B': 'Kapıyı **açtığında** karşısında ablasını buldu. (ünlü düşmesi)',
            'C': 'Her sabah aynı yoldan işine **gidiyor**. (ünsüz yumuşaması)',
            'D': 'Kurul, başvurumuzu gerekçesiz **reddetti**. (ünsüz türemesi)',
            'E': 'Çocuğun **burnu** soğuktan kıpkırmızı olmuştu. (ünlü düşmesi)',
        },
        'B',
        '“Açtığında” sözcüğünde ünsüz benzeşmesi (aç-dık > açtık) ve ünsüz yumuşaması (açtık > açtığı) vardır, ünlü düşmesi yoktur. “Burnu” (burun), “gidiyor” (git-), “anlamıyor” (anlama-) ve “reddetti” (ret) sözcüklerinde ayraç içindeki ses olayları görülür.',
    ),
    # düzey 2
    '0053': patch(
        'Aşağıdaki cümlelerin hangisinde ünlü düşmesine uğramış bir sözcük yoktur?',
        {
            'A': 'Göğsündeki madalyayı her bayram sabahı özenle parlatır, sonra yeniden takardı.',
            'B': 'Saatler süren yolculuk boyunca aklımdan hep aynı soru geçip durdu.',
            'C': 'Karnı doyan kedi, sobanın yanındaki mindere kıvrıldı.',
            'D': 'Haberi hemen vermek yerine akşama kadar sabretti.',
            'E': 'Ağacın gövdesine kazınmış yazılar, yıllar geçtikçe okunmaz olmuştu.',
        },
        'E',
        '“Göğsündeki” (göğüs), “aklımdan” (akıl), “karnı” (karın) ve “sabretti” (sabır + etmek) sözcüklerinde ikinci hecedeki dar ünlü düşmüştür. Ağaçla ilgili cümlede “ağacın” sözcüğünde ünsüz yumuşaması vardır ama ünlü düşmesi yoktur.',
    ),
    # düzey 2
    '0054': patch(
        'Aşağıdaki cümlelerin hangisinin yüklemi edilgen çatılıdır?',
        {
            'A': 'Annem bayram öncesi halıları bize yıkattı.',
            'B': 'Yeni kütüphane geçen ay törenle açıldı.',
            'C': 'Çocuk aynanın karşısında uzun uzun taranıyordu.',
            'D': 'İki eski dost yıllar sonra istasyonda kucaklaştı.',
            'E': 'Kardeşim akşam yemeğini çabucak bitirdi.',
        },
        'B',
        "'Açıldı' yükleminde eylemi yapan belli değildir; özne eylemden etkilenendir (edilgen). 'Taranıyordu' dönüşlü, 'kucaklaştı' işteş, 'yıkattı' ettirgen, 'bitirdi' etkendir.",
    ),
    # düzey 3
    '0055': patch(
        "'Çalışkanlık' sözcüğünün yapısıyla ilgili aşağıdakilerden hangisi doğrudur?",
        {
            'A': 'İsim kök üzerine bir yapım eki almıştır.',
            'B': 'İsim kök üzerine iki yapım eki almıştır.',
            'C': 'Fiil kök üzerine bir yapım ve bir çekim eki almıştır.',
            'D': 'Fiil kök üzerine iki yapım eki almıştır.',
            'E': 'İki sözcüğün birleşmesiyle oluşmuş birleşik bir sözcüktür.',
        },
        'D',
        'çalış- (fiil kök) + -kan (fiilden isim yapım eki) + -lık (isimden isim yapım eki): fiil kök üzerine iki yapım eki gelmiştir.',
    ),
    # düzey 2
    '0056': patch(
        '“Bahçenin köşesinde irili ufaklı taşlar birikmişti.”\n\nBu cümledeki ikileme hangi yolla oluşturulmuşsa aşağıdaki cümlelerin hangisinde de ikileme aynı yolla oluşturulmuştur?',
        {
            'A': 'Bütün gün çalışan işçiler akşam yorgun argın eve döndü.',
            'B': 'Akşam serinliğinde yavaş yavaş eve doğru yürüdük.',
            'C': 'Bütün gün ufak tefek işlerle uğraştı.',
            'D': 'Köye giden eğri büğrü yolda araba sarsıldı.',
            'E': 'Toplantı başladığında aşağı yukarı herkes oradaydı.',
        },
        'E',
        "'Aşağı' ve 'yukarı' karşıt anlamlı sözcüklerdir. Diğerlerinde aynı sözcüğün tekrarı ya da biri anlamsız/yakın anlamlı sözcüklerle kurulmuş ikilemeler vardır.",
    ),
    # düzey 3
    '0057': patch(
        'Kardeşim, aldığı ilk maaşla annesine güzel bir hediye aldı.\n\nBu cümlenin ögeleri sırasıyla aşağıdakilerin hangisinde doğru verilmiştir?',
        {
            'A': 'Özne - dolaylı tümleç - dolaylı tümleç - nesne - yüklem',
            'B': 'Özne - zarf tümleci - nesne - dolaylı tümleç - yüklem',
            'C': 'Özne - nesne - dolaylı tümleç - zarf tümleci - yüklem',
            'D': 'Özne - zarf tümleci - dolaylı tümleç - zarf tümleci - yüklem',
            'E': 'Özne - zarf tümleci - dolaylı tümleç - nesne - yüklem',
        },
        'E',
        "'Kardeşim' özne, 'aldığı ilk maaşla' araç bildiren zarf tümleci, 'annesine' dolaylı tümleç, 'güzel bir hediye' belirtisiz nesne, 'aldı' yüklemdir.",
    ),
    # düzey 2
    '0058': patch(
        '“Öğrenciler sınav sorularını **dikkatli** okudu.”\n\nBu cümlede kalın yazılmış sözcük hangi görevle kullanılmışsa aşağıdaki cümlelerin hangisinde de kalın yazılmış sözcük aynı görevle kullanılmıştır?',
        {
            'A': 'Bu **güzeli** herkes çok sevdi.',
            'B': 'Dün **güzel** bir gün geçirdik.',
            'C': 'Hava bugün gerçekten çok **güzel**.',
            'D': 'Çocuk **güzel** konuşuyordu.',
            'E': 'Onun **güzelliği** dillere destandı.',
        },
        'D',
        "'Güzel konuşmak' sözünde 'güzel', eylemi nasıl sorusuyla niteler; zarftır. Diğerlerinde sıfat, adlaşmış sıfat, yüklem ve isim (güzellik) olarak kullanılmıştır.",
    ),
    # düzey 2
    '0059': patch(
        'Aşağıdaki cümlelerin hangisinde sıfat-fiil yoktur?',
        {
            'A': 'Eve gelince seni hemen arayacağım, bekle.',
            'B': 'Bilinmeyen bir numaradan gece yarısı aradılar.',
            'C': 'Gülen gözleriyle bize bakıp selam verdi.',
            'D': 'Kapıyı açan küçük çocuk bizi hemen tanıdı.',
            'E': 'Tatilde okunacak kitapları bir listeye yazdı.',
        },
        'A',
        "'Okunacak, gülen, açan, bilinmeyen' adları niteleyen sıfat-fiillerdir. 'Gelince' ise zarf-fiildir; bu cümlede sıfat-fiil yoktur.",
    ),
    # düzey 3
    '0060': patch(
        '“Bu yarışmada **kazananlar** ödüllerini cuma günü alacak.”\n\nBu cümledeki kalın yazılmış sözcük, adlaşmış bir sıfat-fiildir. Aşağıdaki cümlelerin hangisinde kalın yazılmış sözcük aynı özelliktedir?',
        {
            'A': 'Düzenli **çalışan**, bu tür sınavlarda bir adım öne geçer.',
            'B': 'Sınavdan önceki bütün hafta kütüphanede **çalıştı**.',
            'C': 'Düzenli **çalışmak**, insanı başarıya biraz daha yaklaştırır.',
            'D': 'Düzenli **çalışan** adaylar, sınavda bir adım öne geçer.',
            'E': 'Sınava aylar boyunca düzenli **çalışarak** hazırlandı.',
        },
        'A',
        '“Kazananlar” sözü “kazanan kişiler” anlamında adın yerini tutar. “Düzenli çalışan … öne geçer” cümlesinde de “çalışan”, “çalışan kişi” yerine kullanılmış ve özne olmuştur. “Çalışan adaylar” sözünde sıfat-fiil bir adı niteler; “çalışmak” isim-fiil, “çalışarak” zarf-fiil, “çalıştı” çekimli eylemdir.',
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
    print(f"1 paket / {len(PATCHES)} soru ('Türkçe — Dil Bilgisi' yapisal kalibrasyon) iki repoda dogrulandi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
