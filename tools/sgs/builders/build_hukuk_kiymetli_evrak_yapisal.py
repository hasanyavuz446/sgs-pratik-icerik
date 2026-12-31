#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiymetli Evrak — YAPISAL kalibrasyon (kalip kok -> kural uygulamasi).

Hukuk ailesi yapisal kalibrasyon turunun 11. konusu. Paketin 60 sorusunun
TAMAMI yeniden yazildi.

    olcut                gercek   once   sonra
    medyan kok              257     92     148
    olumsuz kok           %41,5     %3     %35
    ayni kok kalibi           —  28/60       —
    onculu                %14,3    %10       —

Icerik TTK kiymetli evrak genel hukumlerini OLAYA uygulatiyor: hakkin senetten
ayri ileri surulememesi (md. 645), uc devir usulu (teslim / ciro+teslim /
yazili devir beyani+teslim), def'i rejimindeki fark (nama yazilida def'iler
devam ederken emre ve hamilinede iyiniyetli hamile karsi ileri surulemez,
md. 659 ve 825), ciro turleri (tam/beyaz, temlik/tahsil/rehin), ciro zinciri,
zayi ve iptal, emtia senetleri ile kambiyo senetleri ayrimi.

⚠️ SAHIPLIK DEVRI: DORT builder bu pakette soru tutuyordu —
fix_ticaret_length_quality (5 soru, --check YOK, argv korumasi var),
build_legal_oncul_cleanup (0019), build_option_balance_cleanup (0033),
fix_bekleyen_denge (paket duzeyi). Bloklari CIKARILDI.

IKI KAPI: §5 boy (ilk tasarim 40/60 = %67 cikip uretimi DURDURDU; uc turda 72
celdirici dogru sikla PARALEL yapiya tasinarak %12) · §1 bilissel duzey
(0 = 5 <=6, 0+1 = 12 <=24, duzey 2 = 34 >=24, duzey 3 = 14 >=12).
Ayrica 14 kisa tarama koku olay cercevesine tasindi (medyan 120 -> 148).

Dayanak: TTK md. 645, 647, 651 vd., 653, 654, 658, 659, 670 vd., 671, 680,
681, 683, 684, 686, 688, 689, 757 vd., 824, 832 vd. · TBK alacagin temliki.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
APP_ROOT = ROOT.parent / "smmm_sgs_pratik" / "assets"
RELATIVE_PATH = "content/ticaret_hukuku/kiymetli_evrak.json"
STYLE_REF = "SGS Ticaret Hukuku (gercek sinav yapisina kalibre: olay + kural uygulamasi)"
ONEK = "tic-kiymetli-gen-"


def patch(stem, options, answer, solution, ref="6102 sayili Turk Ticaret Kanunu"):
    return {
        "stem": stem, "options": options, "answer": answer, "solution": solution,
        "source": {"kind": "generated", "styleRef": STYLE_REF,
                   "legislationRef": ref},
        "validYear": 2026, "mockExamId": None,
    }


_PATCHES = {
    # düzey 3
    '0001': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, kıymetli evrakın içerdiği hakla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Senetten ayrı ileri sürülebilir, ancak başkasına devredilemez',
            'B': 'Senetten ayrı ileri sürülemez ve devredilemez',
            'C': 'Senedin zayi olmasıyla birlikte kendiliğinden sona erer',
            'D': 'Alacaklının yazılı beyanıyla senetten ayrılarak devredilebilir',
            'E': 'Senetten ayrı devredilebilir, ancak ileri sürülemez',
        },
        'B',
        'TTK md. 645: kıymetli evrakın içerdiği hak, senetten AYRI olarak İLERİ SÜRÜLEMEDİĞİ gibi başkalarına da DEVREDİLEMEZ. Devir için her hâlde senedin zilyetliğinin devri gerekir (md. 647/1). Senet zayi olursa hak sona ermez; iptal kararı üzerine hak sahibi hakkını senetsiz ileri sürebilir (md. 652/1).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 645, 647, 652',
    ),
    # düzey 3
    '0002': patch(
        'Üç senet devredilmek istenmektedir: (A) hamiline yazılı bir senet, (B) emre yazılı bir senet, (C) nama yazılı bir senet. Buna göre devir usulleri sırasıyla aşağıdakilerden hangisidir?',
        {
            'A': 'Teslim – ciro ve teslim – yazılı devir beyanı ve teslim',
            'B': 'Teslim – yazılı devir beyanı – ciro ve teslim',
            'C': 'Yazılı devir beyanı – teslim – ciro ve teslim',
            'D': 'Ciro ve teslim – teslim – yazılı devir beyanı ile teslim',
            'E': 'Üçünde de yalnızca teslim yeterlidir',
        },
        'A',
        'TTK md. 647, 654 ve 681: HAMİLİNE yazılı senet zilyetliğin devri (TESLİM) ile, EMRE yazılı senet CİRO VE TESLİM ile, NAMA yazılı senet ise YAZILI DEVİR BEYANI (alacağın temliki) ve senedin teslimi ile devredilir.',
    ),
    # düzey 2
    '0003': patch(
        'Öteki unsurları tam olan üç çekte sırasıyla şu kayıtlar bulunmaktadır:\n\nI. “Can Er’e veya emrine ödeyiniz.”\nII. “Can Er’e ödeyiniz, emre yazılı değildir.”\nIII. “Can Er’e veya hamiline ödeyiniz.”\n\n6102 sayılı Türk Ticaret Kanunu’na göre, bu çeklerin türü sırasıyla aşağıdakilerden hangisidir?',
        {
            'A': 'Nama – emre – hamiline',
            'B': 'Nama – nama – hamiline',
            'C': 'Emre – nama – hamiline',
            'D': 'Emre – hamiline – nama',
            'E': 'Emre – nama – emre',
        },
        'C',
        'TTK md. 785: “emre yazılı” kaydıyla veya bu kayıt OLMADAN belirli bir kişiye düzenlenen çek EMRE yazılıdır. “EMRE YAZILI DEĞİLDİR” kaydı çeki NAMA yazılı hâle getirir; böyle bir çek ancak alacağın temliki yoluyla devredilir (md. 788/2). Belirli bir kişinin adına “VEYA HAMİLİNE” ibaresi eklenen çek HAMİLİNE yazılı sayılır (md. 785/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 654, 785, 788',
    ),
    # düzey 3
    '0004': patch(
        'Bir poliçede lehtarın adı yazılıdır; ancak “emrine” ya da “emre yazılı” ibaresi bulunmamaktadır. 6102 sayılı Türk Ticaret Kanunu’na göre, bu poliçeyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Hamiline yazılı sayılır, yalnız teslimle devredilir',
            'B': 'Muhatap kabul edinceye kadar ciro edilemez',
            'C': 'Zorunlu unsuru eksik olduğundan geçerli bir poliçe sayılmaz',
            'D': 'Ciro ve zilyetliğin geçirilmesi yoluyla devredilebilir',
            'E': 'Nama yazılı sayılır, yazılı devir beyanıyla devredilir',
        },
        'D',
        'TTK md. 681/1: her poliçe, AÇIKÇA EMRE YAZILI OLMASA DA ciro ve zilyetliğin geçirilmesi yoluyla devredilebilir; poliçe kanunen emre yazılı senettir. Alacağın temliki yoluyla devir, ancak düzenleyen “emre yazılı DEĞİLDİR” veya aynı anlamda bir kayıt koymuşsa gerekir (md. 681/2). Ciro için muhatabın kabulü aranmaz.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 681',
    ),
    # düzey 2
    '0005': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, çekten caymayla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Cayılmamışsa banka, süre geçtikten sonra çeki ödeyemez',
            'B': 'İbraz süresi içinde de muhatap bankayı bağlar',
            'C': 'Çek ciro edilmişse hiçbir zaman hüküm ifade etmez',
            'D': 'Hüküm ifade etmesi için hamilin onayı gerekir',
            'E': 'Ancak ibraz süresi geçtikten sonra hüküm ifade eder',
        },
        'E',
        'TTK md. 799: çekten cayma ancak İBRAZ SÜRESİ GEÇTİKTEN SONRA hüküm ifade eder; hamilin onayı aranmaz. Cayılmamışsa muhatap, ibraz süresinin geçmesinden sonra da çeki ÖDEYEBİLİR.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 799',
    ),
    # düzey 3
    '0006': patch(
        'Bir bononun düzenleyeni, bonoyu ciroyla ve iyiniyetle devralan hamile karşı savunma yapmaktadır. 6102 sayılı Türk Ticaret Kanunu’na göre, düzenleyen aşağıdaki def’ilerden hangisini bu hamile karşı ileri sürebilir?',
        {
            'A': 'Bonodaki imzasının sahte olduğu',
            'B': 'Lehtarla vadenin uzatılması için anlaştığı',
            'C': 'Lehtarın teslim ettiği malın ayıplı olduğu',
            'D': 'Lehtardan olan alacağıyla borcu takas ettiği',
            'E': 'Lehtara borcun bir kısmını elden ödediği',
        },
        'A',
        'TTK md. 825/1: borçlu, senedin GEÇERSİZLİĞİNE ilişkin, senet METNİNDEN anlaşılan ve alacaklıya karşı ŞAHSEN sahip olduğu def’ileri ileri sürebilir. İmzası sahte olan kişi senetle borç altına girmemiştir; bu def’i herkese karşı ileri sürülebilir. Lehtarla ilişkiye dayanan ayıp, kısmi ödeme, vade anlaşması ve takas KİŞİSEL def’idir; hamil bile bile borçlunun zararına hareket etmedikçe ona karşı ileri sürülemez (md. 687, 778, 825/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 687, 778, 825',
    ),
    # düzey 3
    '0007': patch(
        "Nama yazılı bir senedi alacağın temliki yoluyla devralan bir kişi, borçlunun önceki alacaklıya karşı sahip olduğu def'ilerden etkilenmeyeceğini düşünmektedir. Buna göre aşağıdakilerden hangisi doğrudur?",
        {
            'A': "Def'i ileri sürme imkânı nama yazılı senetlerde de emre yazılı senetlerdeki ölçüde sınırlandırılmıştır",
            'B': "Borçlunun def'i ileri sürebilmesi için devre onay vermemiş olması gerekir",
            'C': "Def'iler ancak senet üzerinde yazılıysa ileri sürülebilir",
            'D': "Borçlu, devri öğrendiği sırada devredene karşı sahip olduğu def'ileri devralana karşı da ileri sürebilir",
            'E': "Borçlu hiçbir def'iyi yeni alacaklıya karşı ileri süremez",
        },
        'D',
        "TBK md. 188: alacağın devrinde borçlu, DEVRİ ÖĞRENDİĞİ SIRADA devredene karşı sahip olduğu savunmaları devralana karşı da ileri sürebilir; bunun için devre onay verip vermediği önemli değildir. Emre ve hamiline yazılı senetlerdeki def'i SINIRLAMASI nama yazılı senette yoktur (TTK md. 659, 687, 825).",
        ref='6098 sayılı Türk Borçlar Kanunu md. 188; 6102 sayılı Türk Ticaret Kanunu md. 647, 659, 687, 825',
    ),
    # düzey 3
    '0008': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, poliçede beyaz ciroyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Hamiline yapılan ciro, beyaz ciro hükmündedir',
            'B': 'Poliçenin ön yüzüne atılan imzayla yapılabilir',
            'C': 'Hamil, poliçeyi ciro etmeden başkasına verebilir',
            'D': 'Hamil, ciroyu kendi adına doldurabilir',
            'E': 'Cirantanın yalnız imzasından ibaret olabilir',
        },
        'B',
        'TTK md. 683/2: beyaz cironun poliçenin ARKASINA veya ALONJ üzerine yazılması gerekir; poliçenin YÜZÜNE atılan imza, muhatabın ve düzenleyenin imzaları dışında, AVAL sayılır (md. 701/3). Beyaz ciro cirantanın yalnız imzasından ibaret olabilir. Hamil ciroyu doldurabilir, poliçeyi yeniden ciro edebilir veya ciro etmeden başkasına verebilir (md. 684/2). Hamiline ciro beyaz ciro hükmündedir (md. 682/3).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 682, 683, 684, 701',
    ),
    # düzey 3
    '0009': patch(
        "Bir senedin cirosunda 'bedeli tahsil içindir' kaydı bulunmaktadır. Bir diğerinde ise 'bedeli teminattır' kaydı yer almaktadır. Buna göre aşağıdakilerden hangisi doğrudur?",
        {
            'A': 'Her ikisi de temlik cirosu olup mülkiyeti devreder',
            'B': 'Birincisi rehin cirosu, ikincisi tahsil cirosudur',
            'C': 'Ciro kayıtlarının türü, lehine ciro yapılan kişinin sonradan yaptığı beyana göre belirlenir',
            'D': 'Her ikisi de geçersiz olup senedi hükümsüz kılar',
            'E': 'Birincisi tahsil cirosu, ikincisi rehin cirosudur; ikisi de mülkiyeti devretmez',
        },
        'E',
        'TTK md. 688: “bedeli tahsil içindir”, “vekâleten” gibi kayıtlar TAHSİL CİROSUNU gösterir; hamil senetten doğan hakları kullanabilir ancak mülkiyeti kazanmaz. md. 689: “bedeli teminattır”, “bedeli rehindir” gibi kayıtlar ise REHİN CİROSUNU gösterir; hamil senet üzerinde rehin hakkı kazanır.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 688, 689',
    ),
    # düzey 2
    '0010': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, kıymetli evrakın zayi olmasıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Senedin iptaline, hak sahibinin istemi üzerine yetkili noter karar verir',
            'B': 'İptal istemi, ancak senedin borçlusu tarafından ileri sürülebilir',
            'C': 'İptal kararı alan hak sahibi, yeni bir senet düzenlenmesini isteyebilir',
            'D': 'İptal kararı alan hak sahibi, hakkını senetsiz olarak ileri süremez',
            'E': 'Senet üzerinde hiç hak sahibi olmamış kişi de iptal isteyebilir',
        },
        'C',
        'TTK md. 652/1: iptal kararı üzerine hak sahibi, hakkını senetsiz ileri sürebilir VEYA YENİ BİR SENET düzenlenmesini isteyebilir. İptale MAHKEME karar verir; bunu, zıya anında veya zıyaın ortaya çıktığı anda senet üzerinde HAK SAHİBİ olan kişi isteyebilir (md. 651).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 651, 652',
    ),
    # düzey 2
    '0011': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, kimin lehine düzenlendiği gösterilmemiş olan bir çek için aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Zorunlu unsuru eksik olduğundan geçersizdir',
            'B': 'Nama yazılı çek hükmündedir',
            'C': 'Yalnız havale hükmündedir',
            'D': 'Emre yazılı çek hükmündedir',
            'E': 'Hamiline yazılı çek hükmündedir',
        },
        'E',
        'TTK md. 785/3: kimin lehine düzenlendiği GÖSTERİLMEMİŞ olan çek HAMİLİNE YAZILI çek hükmündedir. Lehtar, bonodan (md. 776/1-e) farklı olarak çekin zorunlu unsurları arasında değildir (md. 780). Havale hükmü, muhatabı banka olmayan çek içindir (md. 782/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 780, 782, 785',
    ),
    # düzey 2
    '0012': patch(
        'Nama yazılı senedin tedavül kabiliyeti tartışılmaktadır. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': "Nama yazılı senette de ileri sürülebilecek def'iler, emre ve hamiline yazılı senetlerdeki gibi kanunla sınırlandırılmıştır",
            'B': "Nama yazılı senet alacağın temliki yoluyla devredilir; borçlunun def'ileri devam ettiği için tedavül kabiliyeti düşüktür",
            'C': 'Nama yazılı senet teslimle devredilir',
            'D': "Nama yazılı senet ciro ile devredilir ve def'iler sınırlıdır",
            'E': 'Nama yazılı senet, taraflar anlaşsa dahi devredilemez',
        },
        'B',
        "TTK md. 647: nama yazılı senedin devri için senedin zilyetliğinin devri yanında YAZILI DEVİR BEYANI gerekir. Borçlu, DEVRİ ÖĞRENDİĞİ SIRADA devredene karşı sahip olduğu savunmaları devralana karşı da ileri sürebilir (TBK md. 188). Bu nedenle nama yazılı senedin tedavül kabiliyeti, def'ilerin sınırlandığı emre ve hamiline yazılı senetlere göre DÜŞÜKTÜR.",
        ref='6102 sayılı Türk Ticaret Kanunu md. 647, 654; 6098 sayılı Türk Borçlar Kanunu md. 188',
    ),
    # düzey 2
    '0013': patch(
        'Belirli bir kişinin adına düzenlenen ve kanunen emre yazılı senetlerden olmayan bir kıymetli evraka “emrine” kaydı konulmuştur. 6102 sayılı Türk Ticaret Kanunu’na göre, bu senetle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Emre yazılıdır, ciro ve zilyetliğin devriyle devredilir',
            'B': 'Nama yazılıdır, yazılı devir beyanı ve teslimle devredilir',
            'C': 'Hamiline yazılıdır, yalnız zilyetliğin devriyle devredilir',
            'D': 'Emre yazılıdır, ancak borçlunun onayıyla devredilir',
            'E': 'Nama yazılıdır, emre kaydı yazılmamış sayılır',
        },
        'A',
        'TTK md. 654: nama yazılı senet, belli bir kişinin adına yazılı olup onun EMRİNE KAYDINI İÇERMEYEN ve kanunen emre yazılı sayılmayan senettir. Emre kaydı konulan senet EMRE YAZILIDIR (md. 824/1). Devri için zilyetliğin geçirilmesinden başka CİRO gerekir (md. 647/2); borçlunun onayı kural olarak aranmaz.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 647, 654, 824',
    ),
    # düzey 2
    '0014': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi poliçe, bono ve çekin ortak özelliğidir?',
        {
            'A': 'Kabule arz edilebilmeleri',
            'B': 'Hamiline düzenlenebilmeleri',
            'C': 'Muhatabın adını içermeleri',
            'D': 'Belirli bedel içermeleri',
            'E': 'Vade içerebilmeleri',
        },
        'D',
        'Poliçe ve çek belirli bir bedelin ödenmesi için kayıtsız şartsız HAVALEYİ (TTK md. 671, 780), bono ise belirli bir bedeli ödeme VAADİNİ (md. 776) içerir; BELİRLİ BEDEL üçünde de zorunludur. Bonoda muhatap yoktur. Çek görüldüğünde ödenir, vade kaydı yazılmamış sayılır (md. 795). Kabul poliçeye özgüdür; çekte yasaktır (md. 784). Üçü içinde yalnız çek hamiline düzenlenebilir (md. 785).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 671, 776, 780, 784, 785, 795',
    ),
    # düzey 2
    '0015': patch(
        'Umumi mağaza izni bulunmayan bir depo işletmesi, teslim aldığı buğday karşılığında “makbuz senedi” adıyla bir belge vermiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, bu belgeyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Şekil şartlarını taşıyorsa geçerli bir makbuz senedidir ve ciroyla devredilir',
            'B': 'Emre yazılı düzenlenmişse kambiyo senedi hükmündedir ve protesto edilebilir',
            'C': 'Kıymetli evrak değildir; teslim alma makbuzu veya ispat belgesi hükmündedir',
            'D': 'Buğdayın değeri belgede gösterilmişse varant yerine geçer ve rehnedilebilir',
            'E': 'Varantla birlikte verilmişse kıymetli evrak sayılır ve malı temsil eder',
        },
        'C',
        'TTK md. 833/2: şekil şartlarına uygun olsa bile İZİN ALMAMIŞ kurumlar tarafından verilen senetler KIYMETLİ EVRAK OLMAYIP teslim alma makbuzu veya ispat belgesi hükmündedir. Umumi mağazalar Ticaret Bakanlığının izniyle kurulur (md. 832/2). Makbuz senedi ve varant kambiyo senedi değildir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 832, 833',
    ),
    # düzey 3
    '0016': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, çekin cirosuyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Çek bedelinin bir kısmı için yapılan ciro geçerlidir',
            'B': 'Muhatabın yaptığı ciro batıldır',
            'C': 'Muhatap lehine yapılan ciro kural olarak makbuz hükmündedir',
            'D': 'Ciro, kayıtsız ve şartsız olmalıdır',
            'E': 'Hamiline yazılı ciro, beyaz ciro hükmündedir',
        },
        'A',
        'TTK md. 789: ciro kayıtsız ve şartsız olmalıdır; KISMİ CİRO ve muhatabın cirosu BATILDIR. Hamiline yazılı ciro beyaz ciro hükmündedir. Muhatap lehindeki ciro makbuz hükmündedir; istisnası, birden çok şubesi olan muhatabın başka şubesi üzerine yazılan çektir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 789',
    ),
    # düzey 3
    '0017': patch(
        "Bir emre yazılı senedi beyaz ciro ile devralan hamil, senedi bir başkasına devretmek istemektedir.\n\nTTK'ya göre bu durumla ilgili aşağıdakilerden hangisi yanlıştır?",
        {
            'A': 'Hamil beyaz cirodaki boşluğu kendi adıyla doldurabilir',
            'B': 'Hamil senedi yeniden ciro ederek devredebilir',
            'C': 'Beyaz ciro senedi hamiline yazılı senede dönüştürür',
            'D': 'Hamil senedi ciro etmeden teslimle devredebilir',
            'E': 'Senet emre yazılı niteliğini korur',
        },
        'C',
        'TTK md. 684: beyaz ciro ile senedi devralan hamil, boşluğu kendi ya da bir başkasının adıyla doldurabilir, senedi yeniden beyaz veya tam ciroyla devredebilir ya da doldurmaksızın ve ciro etmeksizin teslimle başkasına verebilir. Senet hamiline yazılı hâle gelmez; emre yazılı niteliğini korur.',
    ),
    # düzey 2
    '0018': patch(
        'Bir ciro, senedin devrini değil yalnızca tahsil yetkisini vermeyi amaçlamaktadır. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': "Tahsil cirosunda 'bedeli tahsil içindir' gibi kayıtlar kullanılır",
            'B': 'Tahsil cirosuyla senedin mülkiyeti ciro edilene geçer',
            'C': 'Tahsil cirosunda hamil senetten doğan hakları kullanabilir',
            'D': 'Tahsil cirosu mülkiyeti devretmez',
            'E': "Tahsil cirosunda borçlu, ciro edene karşı sahip olduğu def'ileri ileri sürebilir",
        },
        'B',
        "TTK md. 688: “bedeli tahsil içindir”, “vekâleten” gibi kayıtlar taşıyan ciro TAHSİL CİROSUDUR; hamil senetten doğan bütün hakları kullanabilir ancak MÜLKİYET GEÇMEZ. Senetten sorumlu olanlar hamile karşı, ancak cirantaya karşı ileri sürebilecekleri def'ileri ileri sürebilir.",
        ref='6102 sayılı Türk Ticaret Kanunu md. 688',
    ),
    # düzey 2
    '0019': patch(
        'Kıymetli evrak ile ilgili aşağıdaki ifadelerden hangileri doğrudur? I. Kıymetli evrakta yer alan hak senetten ayrı olarak ileri sürülemez. II. Hamiline yazılı senet teslimle devredilir. III. Nama yazılı senet ciro ile devredilir.',
        {
            'A': 'I ve II',
            'B': 'I, II ve III',
            'C': 'Yalnız I',
            'D': 'II ve III',
            'E': 'I ve III',
        },
        'A',
        'I doğrudur (TTK md. 645). II doğrudur (md. 658). III YANLIŞTIR: nama yazılı senet CİRO ile değil, yazılı devir beyanı (alacağın temliki) ve teslimle devredilir; ciro EMRE yazılı senetlere özgüdür.',
    ),
    # düzey 2
    '0020': patch(
        'Bir poliçede bedel, rakamla “45.000 TL”, yazıyla “elli bin Türk lirası” olarak gösterilmiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Bedel 45.000 TL’dir; rakamla gösterilen bedel üstün tutulur',
            'B': 'Bedel belirli olmadığından senet poliçe sayılmaz',
            'C': 'Bedel 45.000 TL’dir; en az olan bedel geçerli sayılır',
            'D': 'Bedel 50.000 TL’dir; yazıyla gösterilen bedel üstün tutulur',
            'E': 'Bedel 47.500 TL’dir; iki tutarın ortalaması esas alınır',
        },
        'D',
        'TTK md. 676/1: bedel hem yazı hem rakamla gösterilir ve arada fark bulunursa YAZIYLA gösterilen bedel üstün tutulur; bedel 50.000 TL’dir. EN AZ OLAN bedelin geçerli sayılması, bedelin yalnız yazıyla veya yalnız rakamla birden çok kez gösterildiği hâl içindir (md. 676/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 676',
    ),
    # düzey 2
    '0021': patch(
        'Hamiline yazılı bir çekin hamili, çekin arkasını imzalayarak çeki başkasına teslim etmiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'İmzalayan sorumlu olmaz; çek hamiline yazılı kalır',
            'B': 'İmzalayan sorumlu olmaz; çek nama yazılı hâle gelir',
            'C': 'Hamiline yazılı çek ciro edilemediğinden çek geçersiz olur',
            'D': 'İmzalayan sorumlu olur; çek emre yazılı hâle gelir',
            'E': 'İmzalayan ciranta gibi sorumlu olur; çek hamiline yazılı kalır',
        },
        'E',
        'TTK md. 791: hamiline yazılı çek üzerine yapılan ciro, cirantayı BAŞVURMA HAKKI hükümlerine göre SORUMLU kılar; ancak senedin niteliğini değiştirip onu emre yazılı çek hâline GETİRMEZ. Hamiline yazılı çek teslimle devredilir, bu ciro çeki geçersiz kılmaz.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 791',
    ),
    # düzey 2
    '0022': patch(
        "Bir borçlu, elindeki def'ileri hangi hamillere karşı ileri sürebileceğini belirlemektedir. Buna göre aşağıdakilerden hangisi yanlıştır?",
        {
            'A': "Borçlu hamile karşı doğrudan sahip olduğu def'ileri ileri sürebilir",
            'B': "Senedi devralırken bilerek borçlunun zararına hareket eden hamile karşı kişisel def'iler ileri sürülebilir",
            'C': "Borçlu, önceki hamillerle arasındaki kişisel def'ileri iyiniyetli hamile karşı da ileri sürebilir",
            'D': "Borçlu senetten anlaşılan def'ileri her hamile karşı ileri sürebilir",
            'E': "Borçlu senedin geçersizliğine ilişkin def'ileri ileri sürebilir",
        },
        'C',
        "TTK md. 659 ve 825: kişisel ilişkilere dayanan def'iler, hamil senedi devralırken bilerek borçlunun zararına hareket etmiş olmadıkça İLERİ SÜRÜLEMEZ. İYİNİYETLİ hamil bu def'ilerden etkilenmez; kıymetli evrakın tedavül güvenliği bu kuralla sağlanır.",
    ),
    # düzey 2
    '0023': patch(
        'Bir hamil, senedini temlik, tahsil ve rehin cirolarından biriyle devretmeyi değerlendirmekte; her birinin mülkiyet üzerindeki etkisini karşılaştırmaktadır. Buna göre ciro türleri bakımından aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Rehin cirosu senedin mülkiyetini ciro edilene geçirir',
            'B': 'Rehin cirosu senedi teminat olarak verir',
            'C': 'Beyaz ciro, lehtar gösterilmeksizin yalnızca cirantanın imzasıyla yapılabilir',
            'D': 'Tahsil cirosu mülkiyeti devretmez',
            'E': 'Temlik cirosu senedin mülkiyetini devreder',
        },
        'A',
        "TTK md. 689: 'bedeli teminattır', 'bedeli rehindir' kayıtlarını taşıyan REHİN CİROSU senedi teminat olarak verir; MÜLKİYETİ DEVRETMEZ. Mülkiyeti devreden ciro TEMLİK cirosudur.",
    ),
    # düzey 2
    '0024': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, bir poliçenin zayi olması hâlinde izlenecek yolla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Poliçenin getirilmesine ilişkin ilan üç defa yapılır',
            'B': 'Eline geçiren bilinse de mahkeme doğrudan iptal kararı verir',
            'C': 'Hak sahibi, muhatabın ödemeden menedilmesini mahkemeden isteyebilir',
            'D': 'Poliçeyi getirme süresi kural olarak en az üç ay, en çok bir yıldır',
            'E': 'Verilen sürede mahkemeye sunulmayan poliçenin iptaline karar verilir',
        },
        'B',
        'TTK md. 758: poliçeyi eline geçiren kişi BİLİNİYORSA mahkeme, dilekçe sahibine İADE DAVASI açması için süre verir; iptal yolu, eline geçirenin bilinmediği hâl içindir. Muhatabın ödemeden menedilmesi istenebilir (md. 757/1). Getirme süresi en az üç ay, en çok bir yıldır (md. 761/1); ilan üç defa yapılır (md. 762/1). Süresinde sunulmayan poliçe iptal edilir (md. 764/1).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 757, 758, 761, 762, 764',
    ),
    # düzey 2
    '0025': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, makbuz senedi ve varantla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Birbirinden ayrı olarak da devredilebilirler',
            'B': 'Umumi mağazaya tevdi edilen mallar karşılığında verilirler',
            'C': 'Emre yazılı olmasalar da ciro yoluyla devredilebilirler',
            'D': 'Varant, makbuz senedine bağlı olmadan düzenlenir',
            'E': 'Birlikte devredilirken beyaz ciro yapılabilir',
        },
        'D',
        'TTK md. 835: varant, makbuz senedindeki kayıtları aynen içerir ve MAKBUZ SENEDİNE BAĞLI olması gerekir. Umumi mağazaya tevdi edilen mal ve hububat karşılığında verilirler (md. 832, 834). Emre yazılı olmasalar bile AYRI AYRI veya BİRLİKTE teslim ve ciro yoluyla devredilebilirler (md. 838/1); birlikte devirde beyaz ciro mümkündür (md. 838/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 832, 834, 835, 838',
    ),
    # düzey 2
    '0026': patch(
        'Nama, emre ve hamiline yazılı senetlerin karşılaştırılması bakımından aşağıdakilerden hangisi yanlıştır?',
        {
            'A': "Nama yazılı senette def'iler emre yazılı senetteki gibi sınırlandırılmıştır",
            'B': 'Emre yazılı senet ciro ve teslimle devredilir',
            'C': 'Hamiline yazılı senet teslimle devredilir',
            'D': "Emre ve hamiline yazılı senetlerde ileri sürülebilecek def'iler kanunla sınırlandırılmıştır",
            'E': 'Nama yazılı senet alacağın temliki yoluyla devredilir',
        },
        'A',
        "Nama yazılı senet, yazılı devir beyanı ve teslimle devredilir (TTK md. 647); borçlu, DEVRİ ÖĞRENDİĞİ SIRADA devredene karşı sahip olduğu savunmaları devralana karşı da ileri sürebilir (TBK md. 188). Def'i SINIRLAMASI hamiline (TTK md. 659) ve emre yazılı (md. 825) senetlere özgüdür.",
        ref='6102 sayılı Türk Ticaret Kanunu md. 647, 659, 825; 6098 sayılı Türk Borçlar Kanunu md. 188',
    ),
    # düzey 2
    '0027': patch(
        'Bir senet, kanunda öngörülen zorunlu unsurlardan birini taşımamakta; hamil bu eksikliği kendisi tamamlamak istemektedir. Buna göre kıymetli evrakta şekil şartları bakımından aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Kıymetli evrakta şekil şartları kurucu nitelik taşır',
            'B': 'Şekil şartları kanunda ayrı ayrı düzenlenmiştir',
            'C': 'Kanunda öngörülen zorunlu unsurlarını taşımayan senet, o tür kıymetli evrak olarak sayılmaz',
            'D': 'Zorunlu unsuru eksik senet, koşulları varsa adi senet olarak hüküm doğurabilir',
            'E': 'Zorunlu unsurları eksik olan senet, hamil tarafından sonradan serbestçe tamamlanabilir',
        },
        'E',
        'Kıymetli evrakta şekil şartları KURUCUDUR ve kanunla belirlenmiştir; eksik unsurlar hamil tarafından SERBESTÇE tamamlanamaz. Açık senet ve anlaşmaya aykırı doldurma ayrı hükümlere tabidir (TTK md. 680).',
    ),
    # düzey 2
    '0028': patch(
        'Bir hamil, hakkında iptal kararı bulunmayan bir senedi ibraz etmeksizin borçludan ödeme talep etmektedir. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Borçlu senet ibraz edilmeksizin de ödeme yapmakla yükümlüdür',
            'B': 'Senedin ibrazı yalnızca kambiyo senetlerinde aranır',
            'C': 'İbraz koşulu yalnızca nama yazılı senetlerde geçerlidir',
            'D': 'Kıymetli evrakta hak senede bağlı olduğundan borçlu, senet ibraz edilmeden ödeme yapmakla yükümlü değildir',
            'E': 'Borçlu, ödemeyi yaparken senedin kendisine geri verilmesini isteme hakkından tümüyle yoksundur',
        },
        'D',
        'TTK md. 645-646: kıymetli evrakta hak senetten ayrı ileri sürülemez ve borçlu ancak SENEDİN TESLİMİ karşılığında ödemeyle yükümlüdür. Bu nedenle senet İBRAZ EDİLMEDEN ödeme yapmak zorunda değildir. Kural bütün kıymetli evrak türleri için geçerlidir; istisnası, senedin mahkemece İPTALİNE karar verilmesidir (md. 652).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 645, 646, 652',
    ),
    # düzey 0
    '0029': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, çekte aşağıdakilerden hangisi aval veremez?',
        {
            'A': 'Çeki düzenleyenin ortağı',
            'B': 'Çekte imzası bulunan kişi',
            'C': 'Muhatap banka',
            'D': 'Çeki ciro etmiş kişi',
            'E': 'Çekle ilgisi olmayan üçüncü kişi',
        },
        'C',
        'TTK md. 794/2: çekte aval, MUHATAP HARİÇ olmak üzere üçüncü bir kişi veya çek üzerinde imzası bulunan bir kişi tarafından verilebilir. Aval, bedelin tamamı veya bir kısmı için olabilir (md. 794/1).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 794',
    ),
    # düzey 0
    '0030': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, pay senedi dışındaki hamiline yazılı bir senedin mülkiyetinin devri için aşağıdakilerden hangisi gerekli ve yeterlidir?',
        {
            'A': 'Yazılı devir beyanı',
            'B': 'Ciro ve zilyetliğin devri',
            'C': 'Zilyetliğin devri',
            'D': 'Borçluya bildirim',
            'E': 'Ciro ve borçluya bildirim',
        },
        'C',
        'TTK md. 647/1: kıymetli evrakın devri için her hâlde senet üzerindeki ZİLYETLİĞİN DEVRİ şarttır. Bundan başka emre yazılı senetlerde CİRO, nama yazılı senetlerde kural olarak YAZILI DEVİR BEYANI gerekir (md. 647/2); hamiline yazılı senette kural olarak ek bir işlem aranmaz. Hamiline yazılı PAY SENEDİNDE ise devrin şirkete ve üçüncü kişilere karşı hüküm ifade etmesi için Merkezi Kayıt Kuruluşuna bildirim de gerekir (md. 489/1). Hamili kim ise o kişi hak sahibi sayılır (md. 658/1).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 489, 647, 658',
    ),
    # düzey 0
    '0031': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, emre yazılı bir senedin mülkiyetinin devri için kural olarak aşağıdakilerden hangisi gerekir?',
        {
            'A': 'Yalnız zilyetliğin devri',
            'B': 'Yalnız cirantanın imzası',
            'C': 'Ciro ve borçluya bildirim',
            'D': 'Ciro ve zilyetliğin devri',
            'E': 'Alacağın devri sözleşmesi ve bildirim',
        },
        'D',
        'TTK md. 647: mülkiyetin geçmesi için her hâlde ZİLYETLİĞİN DEVRİ şarttır; emre yazılı senetlerde ayrıca CİRO gerekir. Kural olarak yalnız ciro veya yalnız teslim yetmez; beyaz ciroyla devralınmış senet ise yeniden ciro edilmeden teslimle devredilebilir (md. 684/2-c). Nama yazılı senetlerde kural olarak ciro yerine yazılı devir beyanı aranır. Borçluya bildirim, devrin şartı değildir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 647, 684',
    ),
    # düzey 0
    '0032': patch(
        'Bir hamil, elindeki nama yazılı senedi üçüncü bir kişiye devretmek istemekte ve izleyeceği usulü belirlemeye çalışmaktadır. Buna göre nama yazılı kıymetli evrakın devri hangi işlemlerle gerçekleşir?',
        {
            'A': 'Ticaret siciline tescil',
            'B': 'Yazılı devir beyanı ve teslim',
            'C': 'Yalnızca teslim',
            'D': 'Teslim olmaksızın yalnızca yazılı devir beyanı',
            'E': 'Ciro ve teslim',
        },
        'B',
        'TTK md. 647 ve 654: nama yazılı senet, alacağın temliki hükümlerine göre YAZILI DEVİR BEYANI ve senedin TESLİMİ ile devredilir.',
    ),
    # düzey 0
    '0033': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdaki senetlerden hangisi muhatabın kabulüne arz edilebilir?',
        {
            'A': 'Makbuz senedi',
            'B': 'Bono',
            'C': 'Çek',
            'D': 'Varant',
            'E': 'Poliçe',
        },
        'E',
        'TTK md. 691: POLİÇE, vadeye kadar muhatabın kabulüne arz olunabilir; muhatap kabul ile asıl borçlu olur. Bonoda muhatap yoktur, düzenleyen baştan asıl borçludur (md. 776, 779). Çekte kabul işlemi yapılamaz (md. 784). Makbuz senedi ve varant kambiyo senedi değildir; bunlarda kabule arz öngörülmemiştir (md. 832 vd.).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 691, 776, 779, 784, 832',
    ),
    # düzey 1
    '0034': patch(
        'Bir cironun yalnızca cirantanın imzasından oluşması hâlinde bu ciro aşağıdakilerden hangisidir?',
        {
            'A': 'Beyaz ciro',
            'B': 'Geçersiz ciro',
            'C': 'Rehin cirosu',
            'D': 'Tahsil cirosu',
            'E': 'Tam ciro',
        },
        'A',
        'TTK md. 683: ciro, lehine ciro yapılan gösterilerek (tam ciro) ya da yalnız cirantanın imzasıyla (BEYAZ CİRO) yapılabilir; beyaz ciro geçerlidir.',
    ),
    # düzey 1
    '0035': patch(
        'Bir çekin ön yüzüne birbirine paralel iki çizgi çekilmiş, çizgilerin arasına hiçbir şey yazılmamıştır. 6102 sayılı Türk Ticaret Kanunu’na göre, muhatap banka bu çeki kime ödeyebilir?',
        {
            'A': 'Çeki ibraz eden her hamile nakden',
            'B': 'Ancak ticaret unvanı çekte gösterilen bankaya',
            'C': 'Ancak bir bankaya veya kendi müşterisine',
            'D': 'Yalnız çekte adı yazılı ilk lehtara',
            'E': 'Yalnız çeki düzenleyen kişiye',
        },
        'C',
        'TTK md. 803-804: çizgilerin arası boşsa veya “banka” yazılıysa çek GENEL olarak çizilmiştir; muhatap onu ancak BİR BANKAYA veya KENDİ MÜŞTERİSİNE ödeyebilir. Çizgiler arasına belirli bir bankanın unvanı yazılırsa çek özel çizilmiştir ve ancak o bankaya, o banka muhatapsa müşterisine ödenir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 803, 804',
    ),
    # düzey 1
    '0036': patch(
        'Bir poliçe “bedeli rehindir” kaydıyla ciro edilmiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, bu poliçenin hamilinin yapacağı ciro aşağıdakilerden hangisinin hükmündedir?',
        {
            'A': 'Beyaz ciro',
            'B': 'Rehin cirosu',
            'C': 'Temlik cirosu',
            'D': 'Tahsil cirosu',
            'E': 'Kısmi ciro',
        },
        'D',
        'TTK md. 689/1: “bedeli teminattır” veya “bedeli rehindir” kaydını taşıyan ciro REHİN cirosudur. Hamil poliçeden doğan bütün hakları kullanabilir; ancak KENDİSİNİN yapacağı ciro yalnız TAHSİL CİROSU hükmündedir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 689',
    ),
    # düzey 1
    '0037': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, çek hamilinin cirantalarla düzenleyene karşı başvurma hakları ne zaman zamanaşımına uğrar?',
        {
            'A': 'İbraz süresinin bitiminden itibaren üç yıl geçince',
            'B': 'İbraz süresinin bitiminden itibaren altı ay geçince',
            'C': 'Karşılıksızdır işleminden itibaren beş yıl geçince',
            'D': 'İbraz süresinin bitiminden itibaren bir yıl geçince',
            'E': 'Çekin düzenlenme tarihinden itibaren üç yıl geçince',
        },
        'A',
        'TTK md. 814/1: hamilin cirantalarla düzenleyene ve diğer çek borçlularına karşı başvurma hakları, İBRAZ SÜRESİNİN BİTİMİNDEN itibaren ÜÇ YIL geçmekle zamanaşımına uğrar. Altı aylık eski süre 2012’de üç yıla çıkarılmıştır (6273 sayılı Kanun).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 814',
    ),
    # düzey 1
    '0038': patch(
        'Bir bononun arkasına “Mallar teslim edilirse Ayşe Ak’a ödeyiniz.” yazılıp imzalanmış ve bono Ayşe Ak’a teslim edilmiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Şart nedeniyle bono geçersiz hâle gelir',
            'B': 'Şart yazılmamış sayılır, ciro geçerlidir',
            'C': 'Ciro, mallar teslim edilince hüküm doğurur',
            'D': 'Şart geçerlidir ve cirantanın sorumluluğunu kaldırır',
            'E': 'Şart nedeniyle ciro batıldır',
        },
        'B',
        'TTK md. 682/1: ciro kayıtsız ve şartsız olmalıdır; cironun bağlı tutulduğu her ŞART YAZILMAMIŞ SAYILIR. Bu nedenle ciro geçerlidir ve bono etkilenmez; hüküm bonoya md. 778/1-a yoluyla uygulanır. Batıl olan, KISMİ cirodur (md. 682/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 682, 778',
    ),
    # düzey 1
    '0039': patch(
        'Emtiayı temsil eden ve umumi mağazalarca düzenlenen kıymetli evrak aşağıdakilerden hangisidir?',
        {
            'A': 'Ortaklık hakkı veren hisse senedi ile tahvil',
            'B': 'Makbuz senedi ve varant',
            'C': 'Poliçe ve bono',
            'D': 'Çek ve bono',
            'E': 'Konşimento ve poliçe',
        },
        'B',
        'TTK md. 832 vd.: umumi mağazalarca düzenlenen MAKBUZ SENEDİ ve VARANT, tevdi edilen emtiayı temsil eden kıymetli evraktır.',
    ),
    # düzey 1
    '0040': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, poliçeden sorumlu olanlar, aşağıdaki cirolardan hangisinde hamile karşı ancak cirantaya karşı ileri sürebilecekleri def’ileri ileri sürebilir?',
        {
            'A': 'Rehin cirosu',
            'B': 'Hamiline ciro',
            'C': 'Beyaz ciro',
            'D': 'Tam ciro',
            'E': 'Tahsil cirosu',
        },
        'E',
        'TTK md. 688/2: TAHSİL cirosunda hamil, ciranta adına hareket eder; bu nedenle poliçeden sorumlu olanlar hamile karşı ancak CİRANTAYA karşı sahip oldukları def’ileri ileri sürebilir. REHİN cirosunda ise ciranta ile olan ilişkiye dayanan def’iler, hamil bile bile borçlunun zararına hareket etmedikçe ileri sürülemez (md. 689/2). Devir amaçlı cirolarda da kural budur (md. 687/1).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 687, 688, 689',
    ),
    # düzey 2
    '0041': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, poliçenin cirosuyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Poliçe bedelinin bir kısmı için yapılan ciro batıldır',
            'B': 'Poliçe, kabul etmiş olan muhataba ciro edilemez',
            'C': 'Ciro, poliçeye bağlı bir alonj üzerine yazılabilir',
            'D': 'Poliçe, düzenleyene de ciro edilebilir',
            'E': 'Ciroda lehine ciro yapılanın gösterilmesi gerekmez',
        },
        'B',
        'TTK md. 681/3: ciro, poliçeyi KABUL ETMİŞ OLSUN VEYA OLMASIN MUHATABA, düzenleyene veya poliçeyle borç altına girenlerden herhangi birine yapılabilir; bu kişiler poliçeyi yeniden ciro edebilir. Kısmi ciro batıldır (md. 682/2). Ciro poliçeye veya alonja yazılıp imzalanır; lehine ciro yapılanın gösterilmesi gerekmez (md. 683).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 681, 682, 683',
    ),
    # düzey 2
    '0042': patch(
        'Bir çekin ön yüzüne düzenleyen tarafından “hesaba geçirilecektir” kaydı yazılmıştır. 6102 sayılı Türk Ticaret Kanunu’na göre, bu çekle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Muhatap, çek bedelini kural olarak nakden değil, ancak kayden ödeyebilir',
            'B': 'Kayıt, çekin zamanında ibraz edilmesi zorunluluğunu kaldırır',
            'C': 'Kaydı yalnız düzenleyen koyabilir, hamil böyle bir kayıt koyamaz',
            'D': 'Kayıt çizilirse çek bedeli hamile nakden ödenebilir',
            'E': 'Kayıt yazılmamış sayılır, çek bedeli nakden ödenebilir',
        },
        'A',
        'TTK md. 805: düzenleyen veya HAMİL, çekin ön yüzüne “hesaba geçirilecektir” kaydını yazarak çekin NAKDEN ödenmesini önleyebilir. Muhatap çeki ancak hesaba alacak kaydı, takas veya hesap nakli suretiyle KAYDEN ödeyebilir. Kaydın ÇİZİLMESİ GEÇERSİZDİR. Muhatap iflas etmiş, ödemelerini tatil etmiş veya hakkındaki takip semeresiz kalmışsa hamil nakden ödeme isteyebilir (md. 806).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 805, 806',
    ),
    # düzey 2
    '0043': patch(
        'Bir poliçe, ödenmeme protestosu düzenlendikten sonra ciro edilmiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, bu ciroyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Vadeden önce yapılan cironun hükümlerini doğurur',
            'B': 'Rehin cirosu hükümlerini doğurur',
            'C': 'Tahsil cirosu hükümlerini doğurur',
            'D': 'Batıldır ve hiçbir hüküm doğurmaz',
            'E': 'Yalnız alacağın temliki hükümlerini doğurur',
        },
        'E',
        'TTK md. 690/1: vadeden sonra yapılan ciro, vadeden önceki ciro gibidir. Ancak ÖDENMEME PROTESTOSUNDAN veya protesto için öngörülen sürenin geçmesinden SONRA yapılan ciro yalnız ALACAĞIN TEMLİKİ hükümlerini doğurur.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 690',
    ),
    # düzey 2
    '0044': patch(
        'Bir kıymetli evrakta borçlunun ödeme yaparken senedi geri isteme hakkı tartışılmaktadır. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Ödeme karşılığında senedin geri verilmesi yalnızca kambiyo senetlerinde istenebilir',
            'B': 'Senedin geri verilmesi yalnızca alacaklının takdirindedir',
            'C': 'Borçlu, ödeme karşılığında senedin kendisine geri verilmesini isteyebilir',
            'D': 'Borçlu ödeme yaptıktan sonra senedi geri isteyemez',
            'E': 'Borçlu senedi ibraz edilmeden de ödeme yapmakla yükümlüdür',
        },
        'C',
        'TTK md. 646/1: kıymetli evrakın borçlusu ancak SENEDİN TESLİMİ karşılığında ödemeyle yükümlüdür; bu nedenle ödeme yaparken senedin kendisine verilmesini isteyebilir. Aksi hâlde senet dolaşımda kalır ve borçlu yeniden ödeme istemiyle karşılaşabilir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 646',
    ),
    # düzey 2
    '0045': patch(
        'Bir poliçeyi ciro eden kişi, cirosuna poliçenin yeniden ciro edilmesini yasaklayan bir kayıt koymuştur. 6102 sayılı Türk Ticaret Kanunu’na göre, bu kaydın sonucuyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Kayıt yazılmamış sayılır, cirantanın sorumluluğu değişmez',
            'B': 'Poliçe, bu kayıt nedeniyle nama yazılı senede dönüşür',
            'C': 'Poliçe, bu kayıttan sonra ciro ve teslimle devredilemez',
            'D': 'Ciranta, poliçeyi sonradan ciroyla devralanlara karşı sorumlu olmaz',
            'E': 'Ciranta, poliçeyi kendi ciro ettiği kişiye karşı da sorumlu olmaz',
        },
        'D',
        'TTK md. 685/2: ciranta poliçenin yeniden ciro edilmesini YASAKLAYABİLİR; bu hâlde senet SONRADAN ciro edilen kişilere karşı sorumlu olmaz, kendi ciro ettiği kişiye karşı sorumluluğu sürer. Kayıt senedin devrini engellemez; “emre yazılı değildir” kaydı ise düzenleyence konur (md. 681/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 681, 685',
    ),
    # düzey 3
    '0046': patch(
        "Kıymetli evrak ile ilgili aşağıdaki ifadelerden hangileri yanlıştır? I. Kıymetli evrakta hak senetten ayrı ileri sürülemez. II. Nama yazılı senet ciro ile devredilir. III. Emre yazılı senette kişisel def'iler iyiniyetli hamile karşı ileri sürülemez. IV. Tahsil cirosu senedin mülkiyetini devreder.",
        {
            'A': 'I ve III',
            'B': 'II ve IV',
            'C': 'I, II ve IV',
            'D': 'Yalnız II',
            'E': 'II ve III',
        },
        'B',
        'II YANLIŞ: nama yazılı senet ciro ile değil, yazılı devir beyanı ve teslimle devredilir (TTK md. 647). IV YANLIŞ: tahsil cirosu mülkiyeti DEVRETMEZ, yalnızca tahsil yetkisi verir (md. 688). I (md. 645) ve III (md. 659 ve 825) doğrudur.',
    ),
    # düzey 3
    '0047': patch(
        'Ciro ve devir ile ilgili aşağıdaki ifadelerden hangileri doğrudur? I. Beyaz ciro yalnızca cirantanın imzasıyla yapılır. II. Ciro senede bağlı alonj üzerine de yazılabilir. III. Rehin cirosu senedin mülkiyetini devreder.',
        {
            'A': 'II ve III',
            'B': 'Yalnız I',
            'C': 'I, II ve III',
            'D': 'I ve III',
            'E': 'I ve II',
        },
        'E',
        'I doğrudur (TTK md. 683). II doğrudur (md. 683). III YANLIŞTIR: md. 689 uyarınca rehin cirosu senedi teminat olarak verir; MÜLKİYETİ DEVRETMEZ.',
    ),
    # düzey 3
    '0048': patch(
        "Def'iler ile ilgili aşağıdaki ifadelerden hangileri yanlıştır? I. Borçlu senetten anlaşılan def'ileri her hamile karşı ileri sürebilir. II. Kişisel def'iler iyiniyetli hamile karşı ileri sürülebilir. III. Nama yazılı senette borçlu devir anındaki def'ilerini yeni alacaklıya karşı ileri sürebilir. IV. Def'i rejimi senedin türüne göre değişmez.",
        {
            'A': 'Yalnız II',
            'B': 'I ve III',
            'C': 'II ve IV',
            'D': 'I, II ve IV',
            'E': 'II ve III',
        },
        'C',
        "II YANLIŞ: TTK md. 659 ve 825 uyarınca kişisel def'iler iyiniyetli hamile karşı ileri SÜRÜLEMEZ. IV YANLIŞ: def'i rejimi türe göre değişir; nama yazılı senette def'iler devam ederken emre ve hamiline yazılı senetlerde sınırlıdır. I ve III doğrudur.",
    ),
    # düzey 2
    '0049': patch(
        'Bir bonoda düzenlenme yeri gösterilmemiştir ve düzenleyenin adının yanında da herhangi bir yer yazılı değildir. Senet bu hâliyle ödeme için ibraz edilmiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Bono sayılır; lehtarın yerleşim yeri esas alınır',
            'B': 'Bono sayılır; eksiklik protestoyla giderilir',
            'C': 'Bono sayılır; ödeme yeri düzenlenme yeri kabul edilir',
            'D': 'Bono sayılmaz; zorunlu unsurlarından biri eksiktir',
            'E': 'Bono sayılmaz; görüldüğünde ödenecek poliçe olur',
        },
        'D',
        'TTK md. 776/1-f: düzenlenme yeri bononun zorunlu unsurudur. Yer gösterilmemişse bono, DÜZENLEYENİN ADININ YANINDA yazılı yerde düzenlenmiş sayılır (md. 777/4). Orada da yer yoksa eksiklik TAMAMLANAMAZ ve senet BONO SAYILMAZ (md. 777/1). Kanun bu eksikliğin ödeme yeriyle veya lehtarın yerleşim yeriyle giderilmesini öngörmez.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 776, 777',
    ),
    # düzey 2
    '0050': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, vadesi gelen bir kıymetli evrakın borçlusu, hile veya ağır kusuru yoksa kime ödeme yaparak borcundan kurtulur?',
        {
            'A': 'Yalnız mahkemenin belirleyeceği kişiye',
            'B': 'Senetteki borç ilişkisini bilen herhangi bir kişiye',
            'C': 'Yalnız senedin ilk lehtarına',
            'D': 'Senedin niteliğine göre alacaklı olduğu anlaşılan kişiye',
            'E': 'Senedi göstermese de alacaklı olduğunu bildiren kişiye',
        },
        'D',
        'TTK md. 646/2: hile veya ağır kusuru bulunmadıkça borçlu, vade geldiğinde SENEDİN NİTELİĞİNE GÖRE alacaklı olduğu anlaşılan kişiye ödemekle borcundan kurtulur. Borçlu ancak senedin teslimi karşılığında ödemeyle yükümlüdür (md. 646/1).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 646',
    ),
    # düzey 2
    '0051': patch(
        'Kıymetli evrak ile adi borç senedi karşılaştırılmaktadır. 6102 sayılı Türk Ticaret Kanunu ve 6098 sayılı Türk Borçlar Kanunu’na göre, aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Kıymetli evrakın devri için zilyetliğin devri şarttır',
            'B': 'Kıymetli evrakın zıyaında mahkemeden iptal istenebilir',
            'C': 'Adi senede bağlı alacak, senet teslim edilmeden geçmez',
            'D': 'Adi senede bağlı alacağın devri yazılı şekilde yapılır',
            'E': 'Kıymetli evrak borçlusu, senedin teslimi karşılığında öder',
        },
        'C',
        'Adi senette alacak, YAZILI devir sözleşmesiyle geçer (TBK md. 184); senedin teslimi devrin geçerlilik şartı DEĞİLDİR, devredenin sonradan yerine getireceği bir yükümlülüktür (TBK md. 190). Kıymetli evrakta ise hak senetten ayrı devredilemez (TTK md. 645), devir için zilyetliğin devri şarttır (md. 647/1), borçlu ancak senedin teslimi karşılığında öder (md. 646/1) ve zıya hâlinde iptal istenebilir (md. 651).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 645, 646, 647, 651; 6098 sayılı Türk Borçlar Kanunu md. 184, 190',
    ),
    # düzey 2
    '0052': patch(
        "Emre yazılı senette ciro zincirinin önemi tartışılmaktadır.\n\nTTK'ya göre bu konuyla ilgili aşağıdakilerden hangisi yanlıştır?",
        {
            'A': 'Hamil hakkını kesintisiz ciro zinciriyle ispat eder',
            'B': 'Son ciro beyaz ciro olsa da zincir kesintisiz sayılabilir',
            'C': 'Zincirdeki kopukluk senedi geçersiz kılmaz',
            'D': 'Zincirdeki kopukluk hamilin yetkisini etkiler',
            'E': 'Senedi elinde bulundurmak tek başına yetkili hamil olmaya yeter',
        },
        'E',
        'TTK md. 686: senedi elinde bulunduran kişi, birbirine bağlanan ve son ciro beyaz ciro olsa bile aralıksız devam eden ciro zinciri ile hakkını ispatlarsa yetkili hamil sayılır. Zincirdeki kopukluk senedi geçersiz kılmaz, hamilin yetkisini etkiler; zilyetlik tek başına yetmez.',
    ),
    # düzey 2
    '0053': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi hamiline yazılı olarak düzenlenebilir?',
        {
            'A': 'Türkiye’de ödenecek çek',
            'B': 'Vadesi belirli bono',
            'C': 'Limited şirket esas sermaye pay senedi',
            'D': 'Muhatapça kabul edilen poliçe',
            'E': 'Bedeli tamamen ödenmemiş anonim şirket payının senedi',
        },
        'A',
        'TTK md. 785: ÇEK emre, nama veya HAMİLİNE yazılı düzenlenebilir. Poliçe (md. 671) ve bonoda (md. 776) lehtarın adı zorunlu unsurdur. Limited şirket pay senedi ispat aracı şeklinde veya nama yazılıdır (md. 593/2). Bedeli tamamen ödenmemiş anonim şirket payı için hamiline yazılı senet çıkarılamaz (md. 484/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 484, 593, 671, 776, 785',
    ),
    # düzey 2
    '0054': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, bir poliçeyi tahsil cirosuyla devralan hamille ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Poliçeyi rehin cirosuyla bir başkasına verebilir',
            'B': 'Poliçeyi ancak tahsil cirosuyla ciro edebilir',
            'C': 'Tahsil yetkisini, cirantanın ölümüyle kaybeder',
            'D': 'Poliçeden doğan hakları kendi başına kullanamaz',
            'E': 'Poliçeyi temlik cirosuyla bir başkasına devredebilir',
        },
        'B',
        'TTK md. 688/1: tahsil cirosunda hamil, poliçeden doğan BÜTÜN HAKLARI kullanabilir; ancak poliçeyi yalnız TAHSİL CİROSU ile tekrar ciro edebilir. Bu nedenle temlik veya rehin cirosu yapamaz. Yetki, ciro edenin ölümüyle veya fiil ehliyetini kaybetmesiyle SONA ERMEZ (md. 688/3).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 688',
    ),
    # düzey 2
    '0055': patch(
        'Bir bononun ön yüzünde, düzenleyenin imzasından başka bir kişinin yalnız imzası bulunmaktadır. 6102 sayılı Türk Ticaret Kanunu’na göre, bu imzayla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Senedi devreden beyaz ciro sayılır',
            'B': 'Lehtar için verilmiş aval sayılır',
            'C': 'Bononun kabul edildiğini gösterir',
            'D': 'Düzenleyen için verilmiş aval sayılır',
            'E': 'Kimin için verildiği yazılmadığından hükümsüzdür',
        },
        'D',
        'TTK md. 701/3: senedin YÜZÜNE atılan, muhatap ve düzenleyenin imzası dışındaki her imza AVAL şerhi sayılır; bonoda muhatap yoktur. Kimin için verildiği belirtilmemişse bonoda DÜZENLEYEN için verilmiş sayılır (md. 701/4, 778/3-4). Beyaz ciro arkaya veya alonja yazılır (md. 683/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 683, 701, 778',
    ),
    # düzey 3
    '0056': patch(
        'Kıymetli evrak türleri ve devir usulleri ile ilgili aşağıdaki ifadelerden hangileri doğrudur? I. Poliçe, bono ve çek kambiyo senetleridir. II. Makbuz senedi ve varant emtiayı temsil eder. III. Hamiline yazılı senet ciro ile devredilir.',
        {
            'A': 'I, II ve III',
            'B': 'I ve II',
            'C': 'I ve III',
            'D': 'II ve III',
            'E': 'Yalnız I',
        },
        'B',
        'I doğrudur (TTK md. 671, 776, 780). II doğrudur (md. 832 vd.). III YANLIŞTIR: devir için senet üzerindeki zilyetliğin devri şarttır; ciro yalnız EMRE yazılı senetlerde ayrıca aranır (md. 647). Hamiline yazılı senet TESLİMLE devredilir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 647, 671, 776, 780, 832',
    ),
    # düzey 2
    '0057': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, hamiline yazılı senetlerle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Borçlu, senedin metninden anlaşılan def’ileri ileri sürebilir',
            'B': 'Senedin hamili kim ise o kişi hak sahibi sayılır',
            'C': 'Senet, zilyetliğin devriyle bir başkasına devredilebilir',
            'D': 'Mahkemece ödemeden menedilen borçlunun yapacağı ödeme geçerli olmaz',
            'E': 'Rıza dışında tedavüle çıkarılma, def’i olarak ileri sürülebilir',
        },
        'E',
        'TTK md. 659/3: senedin, borçlunun RIZASI OLMAKSIZIN TEDAVÜLE ÇIKARILDIĞI yolunda bir def’i İLERİ SÜRÜLEMEZ. Borçlu senedin geçersizliğine ilişkin, senet metninden anlaşılan ve alacaklıya karşı şahsen sahip olduğu def’ileri ileri sürebilir (md. 659/1). Hamili kim ise o hak sahibi sayılır; mahkemece ödemeden menedilen borçlunun ödemesi geçerli olmaz (md. 658).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 647, 658, 659',
    ),
    # düzey 2
    '0058': patch(
        'Zayi olan senedi için mahkemeden iptal kararı alan bir hamil, bundan sonra hakkını nasıl ileri süreceğini araştırmaktadır. Buna göre iptal kararının sonuçları bakımından aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'İptal kararını alan kişi, hakkını senet olmaksızın ileri sürebilir',
            'B': 'İptal kararı borçluyu ödemeden kurtarır',
            'C': 'İptal kararı yalnızca kambiyo senetleri için verilebilir',
            'D': 'İptal kararı yalnızca zayi olan senedin yeniden düzenlenmesini sağlar',
            'E': 'İptal kararı hakkın da sona ermesine yol açar',
        },
        'A',
        'TTK md. 651 vd.: mahkemece verilen iptal kararı senedi hükümsüz kılar; iptal kararını alan kişi hakkını SENET OLMAKSIZIN ileri sürebilir. Hak sona ermez, borçlu da ödemeden kurtulmaz.',
    ),
    # düzey 2
    '0059': patch(
        'Bir bononun bedeli, ciranta (A) imza attıktan sonra 10.000 TL’den 100.000 TL’ye çevrilmiştir. Ciranta (B) ise bonoyu bu değişiklikten sonra imzalamıştır. 6102 sayılı Türk Ticaret Kanunu’na göre, cirantaların sorumluluğuyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': '(A) 100.000 TL’den, (B) 10.000 TL’den sorumludur',
            'B': '(A) da (B) de 100.000 TL’den sorumludur',
            'C': '(A) 10.000 TL’den, (B) 100.000 TL’den sorumludur',
            'D': '(A) da (B) de senetten sorumlu tutulamaz',
            'E': '(A) da (B) de 10.000 TL’den sorumludur',
        },
        'C',
        'TTK md. 748/1: metin değiştirilirse değişiklikten SONRA imza koyanlar DEĞİŞMİŞ metne, ÖNCE imza koyanlar ESKİ metne göre sorumlu olur. Hüküm bonoya da uygulanır (md. 778/1-g). Bu nedenle (A) 10.000 TL, (B) 100.000 TL üzerinden sorumludur.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 748, 778',
    ),
    # düzey 3
    '0060': patch(
        "Kıymetli evrak ile ilgili aşağıdaki ifadelerden hangileri yanlıştır? I. Kıymetli evrakta hak senede bağlıdır. II. Şekil şartları kurucu değil yalnızca ispata yarar. III. Zayi olan senedin iptaline mahkemece karar verilir. IV. Nama yazılı senette def'iler emre yazılı senetteki gibi sınırlıdır.",
        {
            'A': 'I ve III',
            'B': 'I, II ve IV',
            'C': 'Yalnız II',
            'D': 'II ve IV',
            'E': 'II ve III',
        },
        'D',
        "II YANLIŞ: kıymetli evrakta şekil şartları KURUCUDUR. IV YANLIŞ: nama yazılı senette borçlu devir anındaki def'ilerini yeni alacaklıya karşı ileri sürebilir; def'i sınırlaması emre ve hamiline yazılı senetlere özgüdür. I (md. 645) ve III (md. 651 vd.) doğrudur.",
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
    print(f"1 paket / {len(PATCHES)} soru (Kiymetli Evrak yapisal kalibrasyon) iki repoda dogrulandi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
