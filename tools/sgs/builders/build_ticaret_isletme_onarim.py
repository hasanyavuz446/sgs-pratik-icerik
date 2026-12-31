#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ticari Isletme ve Tacir — YAPISAL kalibrasyon (kalip kok -> kural uygulamasi).

Hukuk ailesi yapisal kalibrasyon turu. Paketin 60 sorusunun TAMAMI yeniden
yazildi. tools/sgs/yapisal_pipeline.py ile uretildi.

Agustos yapisal kalibrasyonundaki olay tabanli 60 soru korunarak onarildi: genisletilmis ELEME_ISARETI olcutune gore 64 mutlak ifadeli sik (yalnizca/hicbir/serbestce/her zaman...) ayni dogruluk degerini koruyacak bicimde yeniden yazildi; gerekce tasiyan 14 dogru sik kisaltildi (gercek sinav medyan sik ~33 karakter). Kor ogrenci %48 -> %22.

IKI KAPI: §5 boy (beraberlik + oncul secicileri DAHIL) · §1 bilissel duzey
(60'lik pakette duzey 0 <=6, duzey 0+1 <=24, duzey 2 >=24, duzey 3 >=12).

Dayanak: 6102 sayili Turk Ticaret Kanunu (md. 1-90 ilgili hukumler)
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
APP_ROOT = ROOT.parent / "smmm_sgs_pratik" / "assets"
RELATIVE_PATH = "content/ticaret_hukuku/ticari_isletme_tacir.json"
STYLE_REF = 'SGS Ticaret Hukuku (gercek sinav yapisina kalibre: olay + kural uygulamasi)'
ONEK = "tic-isletme-gen-"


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
        '6102 sayılı Türk Ticaret Kanunu’na göre, bir kişinin esnaf sayılması için aşağıdakilerden hangisi aranmaz?',
        {
            'A': 'Sanat veya ticaretle uğraşılması',
            'B': 'Faaliyetin sabit bir iş yerinde yürütülmesi',
            'C': 'Bedenî çalışmanın sermayeden ağır basması',
            'D': 'Ekonomik bir faaliyette bulunulması',
            'E': 'Gelirin öngörülen sınırı aşmaması',
        },
        'B',
        'TTK md. 15: ekonomik faaliyeti sermayesinden fazla BEDENÎ ÇALIŞMASINA dayanan, geliri Cumhurbaşkanı kararıyla belirlenen sınırı aşmayan ve sanat veya ticaretle uğraşan kişi esnaftır. Kişinin GEZİCİ olması ya da bir dükkânda veya sokağın belirli bir yerinde SABİT bulunması sonucu değiştirmez.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 11, 15',
    ),
    # düzey 2
    '0002': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, ticari işletmenin bir bütün hâlinde devriyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Ticaret unvanı, sözleşmede açıkça belirtilmedikçe devre dâhil sayılmaz',
            'B': 'Malvarlığı unsurları için ayrı ayrı tasarruf işlemi yapılması gerekmez',
            'C': 'Aksi öngörülmemişse kiracılık hakkı da devrin kapsamında kabul edilir',
            'D': 'Taraflar, bazı malvarlığı unsurlarını sözleşmeyle devirden ayrı tutabilir',
            'E': 'Devir sözleşmesi yazılı yapılır, ticaret siciline tescil ve ilan edilir',
        },
        'A',
        'TTK md. 11/3: aksi öngörülmemişse devir sözleşmesinin duran malvarlığını, işletme değerini, kiracılık hakkını, TİCARET UNVANINI, diğer fikrî mülkiyet haklarını ve sürekli olarak işletmeye özgülenen unsurları içerdiği kabul edilir. Unvanın ayrıca belirtilmesi gerekmez. Unsurlar için ayrı ayrı tasarruf işlemi yapılmaz; sözleşme yazılı yapılır, tescil ve ilan edilir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 11',
    ),
    # düzey 3
    '0003': patch(
        '6098 sayılı Türk Borçlar Kanunu’na göre, ticari temsilci aşağıdaki işlemlerden hangisini açıkça yetkili kılınmadıkça yapamaz?',
        {
            'A': 'İşletme sahibi adına bono düzenlemek',
            'B': 'İşletmede çalıştırılacak kişilerle sözleşme yapmak',
            'C': 'İşletme sahibinin taşınmazı üzerinde ipotek kurmak',
            'D': 'İşletme için ticari mal satın almak',
            'E': 'İşletmenin alacaklarını tahsil etmek',
        },
        'C',
        'TBK md. 548: ticari temsilci, işletme sahibi adına kambiyo taahhüdünde bulunmaya ve işletmenin amacına giren her türlü işlemi yapmaya yetkilidir. Ancak AÇIKÇA yetkili kılınmadıkça TAŞINMAZLARI devredemez veya bir hak ile sınırlandıramaz; ipotek kurmak da bu yasağa girer.',
        ref='6098 sayılı Türk Borçlar Kanunu md. 548',
    ),
    # düzey 3
    '0004': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi ticari iş sayılmaz?',
        {
            'A': 'Bir tacirin, işletmesinin ihtiyacı için bankadan kredi alması',
            'B': 'Tacir olmayan üç kişinin limited şirket sözleşmesi yapması',
            'C': 'Bir tacirin, işletmesinin deposu için taşınmaz kiralaması',
            'D': 'Bir öğretmenin, komşusundan kendisi için bisiklet satın alması',
            'E': 'Tacir olmayan iki kişi arasında bono düzenlenip verilmesi',
        },
        'D',
        'TTK md. 3: bu Kanunda düzenlenen hususlarla bir ticari işletmeyi ilgilendiren bütün işlem ve fiiller ticari iştir. Bono (md. 776) ve limited şirket (md. 573) bu Kanunda düzenlendiğinden tarafların tacir olması ARANMAZ. İşletme için alınan kredi ve kiralanan depo ticari işletmeyi ilgilendirir. Kişisel ihtiyaç için yapılan satışta iki ölçüt de yoktur.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 3',
    ),
    # düzey 2
    '0005': patch(
        'Tek başına ticaret yapan gerçek kişi tacir, ticaret unvanına ek yapmak istemektedir. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi yanlıştır?',
        {
            'A': '“Türkiye” kelimesi ancak Cumhurbaşkanı kararıyla konabilir',
            'B': 'İşletmenin özelliklerini belirten bir ek yapılabilir',
            'C': 'Hayalî adlardan oluşan bir ek yapılabilir',
            'D': 'Ek, yanında bulunduğu ad ve soyadın yerine geçemez',
            'E': 'Bir şirketin var olduğu izlenimini veren ek, unvana konabilir',
        },
        'E',
        'TTK md. 46: gerçeğe ve kamu düzenine aykırı olmamak ve yanlış görüş uyandırmamak şartıyla unvana, işletmenin özelliklerini belirten ya da hayalî adlardan oluşan ekler yapılabilir. Tek başına ticaret yapan gerçek kişi, bir ŞİRKETİN VAR OLDUĞU izlenimini uyandıracak ek YAPAMAZ (md. 46/2). “Türk”, “Türkiye”, “Cumhuriyet” ve “Millî” kelimeleri Cumhurbaşkanı kararıyla konabilir. Gerçek kişi tacirin unvanı her durumda kısaltılmadan yazılan ad ve soyadını içerir (md. 41).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 41, 46',
    ),
    # düzey 3
    '0006': patch(
        'İki tacir arasında telefonla bir sözleşme kurulmuş; taraflardan biri sözleşmenin özetini içeren bir teyit mektubu göndermiştir. Karşı taraf mektubu aldıktan 12 gün sonra itiraz etmiştir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Sekiz gün içinde itiraz edilmediğinden teyit mektubu içeriği kabul edilmiş sayılır',
            'B': 'Faturaya itiraz süresi bir ay olarak öngörüldüğünden yapılan itiraz süresinde sayılır',
            'C': 'Teyit mektubu ancak karşı tarafça imzalanırsa bağlayıcı olur',
            'D': 'Teyit mektubu hukuki sonuç doğurmaz',
            'E': 'Teyit mektubuna itiraz için süre öngörülmemiştir',
        },
        'A',
        'TTK md. 21/3: telefonla, telgrafla, herhangi bir iletişim veya bilişim aracıyla ya da diğer bir teknik araçla veya sözlü olarak kurulan sözleşmelerle yapılan açıklamaların içeriğini doğrulayan bir yazıyı alan kişi, aldığı tarihten itibaren SEKİZ GÜN içinde itirazda bulunmamışsa, söz konusu teyit mektubunun içeriğini kabul etmiş sayılır.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0007': patch(
        'Bir tacir, ticari işletmesini teslim etmeksizin teminat olarak göstermek istemektedir.\n\nTicari işletme rehniyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'İşletme zilyetlik devredilmeden rehnedilebilir',
            'B': 'Rehin, rehin siciline tescille kurulur',
            'C': 'Rehin işletmenin faaliyetini sürdürmesine imkân verir',
            'D': 'Rehin ancak zilyetliğin alacaklıya devriyle kurulur',
            'E': 'İşletme bir bütün olarak rehne konu olabilir',
        },
        'D',
        '6750 sayılı Kanun md. 4/1: rehin hakkı, rehin sözleşmesinin SİCİLE TESCİL edilmesiyle kurulur; zilyetliğin alacaklıya devri gerekmez. Ticari işletme rehne konu olabilir (md. 5/1-l) ve tamamı rehnedildiğinde işletmenin faaliyetine tahsis edilmiş varlıklar da rehnedilmiş sayılır (md. 5/2). Böylece işletme faaliyetini sürdürürken kredi sağlanabilir.',
        ref='6750 sayılı Ticari İşlemlerde Taşınır Rehni Kanunu md. 4, 5',
    ),
    # düzey 2
    '0008': patch(
        'Merkezi Ankara’da bulunan bir tacir, İzmir’de şube açmıştır. 6102 sayılı Türk Ticaret Kanunu’na göre, bu şubeyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'İzmir sicil müdürlüğü, merkez kayıtlarını ayrıca inceler',
            'B': 'Şube, İzmir’deki ticaret siciline de tescil ve ilan edilir',
            'C': 'Şube, merkezden farklı bir ticaret unvanı seçerek tescil edilir',
            'D': 'Şube unvanında şube olduğunun belirtilmesi isteğe bağlıdır',
            'E': 'Şube, yalnız Ankara’daki sicilde merkezin kaydına işlenir',
        },
        'B',
        'TTK md. 40/3: merkezi Türkiye’de bulunan ticari işletmelerin şubeleri de BULUNDUKLARI YERİN ticaret siciline tescil ve ilan olunur; merkez siciline geçirilen kayıtlar bakımından şubenin bulunduğu yer sicil müdürlüğünün ayrı bir inceleme zorunluluğu yoktur. md. 48: şube, merkezinin ticaret unvanını şube olduğunu BELİRTEREK kullanmak zorundadır.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 40, 48',
    ),
    # düzey 3
    '0009': patch(
        '6098 sayılı Türk Borçlar Kanunu’na göre, açıkça özel bir yetki verilmemiş ticari vekil aşağıdakilerden hangisini yapabilir?',
        {
            'A': 'İşletme adına kambiyo taahhüdünde bulunmak',
            'B': 'İşletme sahibi adına dava açmak',
            'C': 'İşletme adına ödünç para almak',
            'D': 'İşletme sahibine karşı açılmış davayı takip etmek',
            'E': 'İşletmenin alışılmış satış sözleşmelerini yapmak',
        },
        'E',
        'TBK md. 551: ticari vekilin yetkisi işletmenin ALIŞILMIŞ bütün işlemlerini kapsar. Açıkça yetkili kılınmadıkça ÖDÜNÇ para alamaz, KAMBİYO TAAHHÜDÜNDE bulunamaz, DAVA açamaz ve açılmış davayı takip edemez.',
        ref='6098 sayılı Türk Borçlar Kanunu md. 551',
    ),
    # düzey 2
    '0010': patch(
        'Bir belediye, bir ticaret şirketi ve amacına ulaşmak için ticari işletme işleten bir dernek karşılaştırılmaktadır. Buna göre tacir sıfatı bakımından aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Ticaret şirketleri tacirdir',
            'B': 'Kamu yararına çalışmayan dernekler, amacına varmak için ticari işletme işletirse tacirdir',
            'C': 'Belediyeler ve il özel idareleri işlettikleri ticari işletmeler nedeniyle tacir sayılır',
            'D': 'Bir ticari işletmeyi kısmen de olsa kendi adına işleten gerçek kişi tacirdir',
            'E': 'Kamu tüzel kişilerinin işlettiği ticari işletmelere ticari hükümler uygulanır',
        },
        'C',
        'TTK md. 16/2: Devlet, il özel idaresi, BELEDİYE ve köy ile diğer kamu tüzel kişileri, bir ticari işletmeyi doğrudan işletseler bile kendileri TACİR SAYILMAZ. Bununla birlikte ticari işletmeyi ilgilendiren işlem ve fiiller ticari iştir (md. 3) ve ticari hükümlere tabidir. Ticaret şirketleri ile amacına varmak için ticari işletme işleten dernekler tacirdir (md. 16/1); KAMU YARARINA ÇALIŞAN dernekler bunun dışındadır (md. 16/2). Gerçek kişi tacir md. 12’dedir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 3, 12, 16',
    ),
    # düzey 2
    '0011': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, fatura ve teyit mektubuyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Müşteri, ödediği bedelin faturada gösterilmesini isteyebilir',
            'B': 'Faturaya itiraz süresi, faturanın alındığı tarihten itibaren işler',
            'C': 'Sözlü kurulan bir sözleşmenin içeriği teyit mektubuyla doğrulanabilir',
            'D': 'Süresinde itiraz edilmeyen faturanın içeriği kabul edilmiş sayılır',
            'E': 'Teyit mektubuna itiraz süresi, sözleşmenin kurulduğu tarihte başlar',
        },
        'E',
        'TTK md. 21: müşteri fatura verilmesini, bedel ödenmişse bunun da faturada gösterilmesini isteyebilir. Faturaya da teyit mektubuna da ALINDIĞI tarihten itibaren SEKİZ GÜN içinde itiraz edilir. Teyit mektubu telefonla, telgrafla, bir iletişim aracıyla ya da sözlü olarak kurulan sözleşmelerin içeriğini doğrular; süresinde itiraz edilmezse sözleşmeye uygun olduğu kabul edilmiş sayılır.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 21',
    ),
    # düzey 2
    '0012': patch(
        'Ticari işletme ve tacir ile ilgili aşağıdaki ifadelerden hangileri doğrudur? I. Ticari işletme bir bütün hâlinde devredilebilir. II. Bir ticari işletmeyi kısmen de olsa kendi adına işleten gerçek kişi tacirdir. III. Belediyeler işlettikleri ticari işletmeler nedeniyle tacir sayılır.',
        {
            'A': 'II ve III',
            'B': 'I ve II',
            'C': 'I, II ve III',
            'D': 'Yalnız I',
            'E': 'I ve III',
        },
        'B',
        'I doğrudur (TTK md. 11/3). II doğrudur (md. 12/1). III YANLIŞTIR: md. 16/2 uyarınca belediye ve diğer kamu tüzel kişileri, bir ticari işletme işletseler bile kendileri TACİR SAYILMAZ.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 11, 12, 16',
    ),
    # düzey 3
    '0013': patch(
        'Ticari işletme ve tacir ile ilgili aşağıdaki ifadelerden hangileri yanlıştır? I. Esnaf, ticari işletme işleten kişidir. II. Küçüğe ait işletmede tacir sıfatı küçüğe aittir. III. Ticari işletme rehni zilyetliğin devrini gerektirir. IV. Cari hesap sözleşmesi yazılı yapılmadıkça geçerli olmaz.',
        {
            'A': 'I ve III',
            'B': 'I, III ve IV',
            'C': 'Yalnız I',
            'D': 'II ve IV',
            'E': 'I ve II',
        },
        'A',
        'I YANLIŞ: TTK md. 15 uyarınca esnafın faaliyeti sermayesinden çok bedeni çalışmasına dayanır ve geliri sınırı aşmaz; ticari işletme işletmez. III YANLIŞ: ticari işletme rehni zilyetlik devredilmeksizin sicile tescille kurulur. II (md. 13) ve IV (md. 89/2) doğrudur.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 0
    '0014': patch(
        '6098 sayılı Türk Borçlar Kanunu’na göre, ticari temsilcinin yetkisinin sona ermesiyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'İşletme sahibi, yetkiyi her zaman geri alabilir',
            'B': 'Yetkinin verildiği tescil edilmemiş olsa bile sona erdiği tescil edilir',
            'C': 'Sona erme tescil ve ilan edilmedikçe yetki, iyiniyetli üçüncü kişiler için geçerli kalır',
            'D': 'İşletme sahibinin ölümüyle yetki kendiliğinden sona erer',
            'E': 'İşletme sahibinin fiil ehliyetini kaybetmesi yetkiyi sona erdirmez',
        },
        'D',
        'TBK md. 554: işletme sahibi yetkiyi HER ZAMAN geri alabilir; işletme sahibinin ÖLÜMÜ veya fiil ehliyetini kaybetmesi yetkiyi SONA ERDİRMEZ. Yetkinin verildiği tescil edilmemiş olsa bile sona erdiği tescil edilir; tescil ve ilana kadar yetki iyiniyetli üçüncü kişiler için geçerliliğini korur (md. 550).',
        ref='6098 sayılı Türk Borçlar Kanunu md. 550, 554',
    ),
    # düzey 0
    '0015': patch(
        'Faturayı alan kişinin içeriğine itiraz edebileceği süre aşağıdakilerden hangisidir?',
        {
            'A': 'Üç gün',
            'B': 'Üç ay',
            'C': 'Sekiz gün',
            'D': 'On beş gün',
            'E': 'Bir ay',
        },
        'C',
        'TTK md. 21/2: faturayı alan kişi, aldığı tarihten itibaren SEKİZ GÜN içinde içeriği hakkında itirazda bulunmamışsa faturanın içeriğini kabul etmiş sayılır.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 1
    '0016': patch(
        'Bir tacirin ticari işletmesine ilişkin borçlarından dolayı iflasa tabi olup olmadığı sorulmaktadır. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Tacir, ticari olsun olmasın her türlü borcu için iflasa tabidir',
            'B': 'İflasa tabi olmak ticaret siciline kayıtlı tacirlere özgüdür',
            'C': 'İflasa tabiiyet tüzel kişi tacirler için söz konusudur',
            'D': 'Tacir ticari borçları için iflasa tabidir, diğer borçları için değildir',
            'E': 'Tacir borçları için iflasa tabi değildir',
        },
        'A',
        'TTK md. 18/1: tacir, her türlü borcu için İFLASA TABİDİR. Borcun ticari olup olmaması ya da tacirin gerçek veya tüzel kişi olması sonucu değiştirmez.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 1
    '0017': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, ticari örf ve âdetle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Bir ticaret dalına özgü olanı, genel olana üstün tutulur',
            'B': 'Örf ve âdet niteliği taşımayan teamül, irade beyanının yorumunda dikkate alınır',
            'C': 'Tacir olmayanlara, bunu bilip bilmediklerine bakılmaksızın uygulanır',
            'D': 'İlgililer farklı bölgelerdeyse kural olarak ifa yerindeki uygulanır',
            'E': 'Ticari hüküm bulunmayan ticari işte genel hükümlerden önce uygulanır',
        },
        'C',
        'TTK md. 2/3: ticari örf ve âdet, tacir OLMAYANLAR hakkında ancak bilmeleri veya bilmelerinin gerekmesi hâlinde uygulanır. Bir bölgeye veya ticaret dalına özgü örf ve âdet genel olana üstündür; ilgililer aynı bölgede değilse kural olarak ifa yerindeki uygulanır (md. 2/2). Teamül irade açıklamalarının yorumunda dikkate alınır (md. 2/1). Ticari hüküm yoksa önce ticari örf ve âdete, bu da yoksa genel hükümlere gidilir (md. 1/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 1, 2',
    ),
    # düzey 2
    '0018': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, küçüğe ait ticari işletmeyi onun adına işleten yasal temsilciyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Tacir sayılır; ancak ceza hükümleri yönünden sorumlu tutulmaz',
            'B': 'Tacir sayılmaz; ancak ceza hükümleri yönünden tacir gibi sorumlu olur',
            'C': 'Tacir sayılmaz; ceza hükümleri yönünden de sorumluluğu doğmaz',
            'D': 'Küçükle birlikte tacir sayılır ve her ikisi de iflasa tabi olur',
            'E': 'İşletmeyi ticaret siciline tescil ettirdiği tarihten itibaren tacir sayılır',
        },
        'B',
        'TTK md. 13: küçük ve kısıtlılara ait ticari işletmeyi bunların adına işleten yasal temsilci tacir SAYILMAZ; tacir sıfatı temsil edilene aittir. Ancak yasal temsilci, CEZA hükümlerinin uygulanması yönünden tacir gibi sorumlu olur.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 13',
    ),
    # düzey 2
    '0019': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, acentenin yetkileriyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Aracılık ettiği sözleşmelerle ilgili ihtarları müvekkili adına kabul edemez',
            'B': 'Aracılık ettiği sözleşmelerden doğan uyuşmazlıkta müvekkili adına dava açamaz',
            'C': 'Bizzat teslim etmediği malların bedelini, izin almadan kabul edebilir',
            'D': 'Müvekkilinin izni olmadan alacağın miktarını indirebilir',
            'E': 'Müvekkili adına sözleşme yapabilmesi için özel ve yazılı yetki gerekir',
        },
        'E',
        'TTK md. 107: acente, ÖZEL ve YAZILI bir yetki almadan müvekkili adına SÖZLEŞME yapamaz. İzinsiz olarak teslim etmediği malın bedelini kabul edemez ve alacağın miktarını indiremez (md. 106). Aracılık ettiği sözleşmelerle ilgili ihtar ve ihbarları kabul edebilir, uyuşmazlıklarda müvekkili adına dava açabilir (md. 105).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 105, 106, 107',
    ),
    # düzey 2
    '0020': patch(
        'Fatura, teyit mektubu ve ticari örf ile ilgili aşağıdaki ifadelerden hangileri doğrudur? I. Faturaya sekiz gün içinde itiraz edilmezse içeriği kabul edilmiş sayılır. II. Teyit mektubuna sekiz gün içinde itiraz edilmezse içeriği kabul edilmiş sayılır. III. Ticari hükümlerle düzenlenmemiş konularda önce genel hükümlere başvurulur.',
        {
            'A': 'I ve II',
            'B': 'I, II ve III',
            'C': 'Yalnız I',
            'D': 'I ve III',
            'E': 'II ve III',
        },
        'A',
        'I ve II doğrudur (TTK md. 21). III YANLIŞTIR: md. 1 ve 2 uyarınca önce TİCARİ ÖRF VE ÂDETE, bulunmazsa genel hükümlere başvurulur.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0021': patch(
        'Bir kişi, ticari işletmesini kurup açtığını gazete ilanıyla duyurmuş ve ticaret siciline kaydettirmiş; ancak henüz fiilen faaliyete başlamamıştır. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Tacir sıfatı için ilk faturanın düzenlenmesi gerekir',
            'B': 'Kişi ancak fiilen faaliyete başladığında tacir sayılır',
            'C': 'Tacir sıfatı ancak sicile kayıtla doğar; ilanın bir sonucu yoktur',
            'D': 'Kişi, işletmeyi fiilen işletmeye başlasa dahi tacir sayılmaz',
            'E': 'Kişi, işletmeyi fiilen işletmese de tacir sayılır',
        },
        'E',
        'TTK md. 12/2: bir ticari işletmeyi kurup açtığını, sirküler, gazete, radyo, televizyon ve diğer ilan araçlarıyla halka bildirmiş veya işletmesini ticaret siciline tescil ettirerek durumu ilan etmiş olan kimse, fiilen işletmeye başlamamış olsa bile TACİR SAYILIR.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 3
    '0022': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, belirsiz süreli bir acentelik sözleşmesi, haklı bir sebep bulunmadığında en az ne kadar önceden ihbar edilerek feshedilebilir?',
        {
            'A': 'Bir ay',
            'B': 'İki ay',
            'C': 'Üç ay',
            'D': 'Altı ay',
            'E': 'Bir yıl',
        },
        'C',
        'TTK md. 121/1: belirsiz süreli acentelik sözleşmesini taraflardan her biri ÜÇ AY önceden ihbarda bulunarak feshedebilir. HAKLI SEBEP varsa sözleşme, belirli süreli olsa bile her zaman feshedilebilir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 121',
    ),
    # düzey 3
    '0023': patch(
        'Bir tacir, 3 Mart’ta aldığı faturanın içeriğine itiraz etmek istemektedir. 6102 sayılı Türk Ticaret Kanunu’na göre, tacir en geç hangi tarihte itiraz etmelidir? (Tatil günleri dikkate alınmayacaktır.)',
        {
            'A': '11 Mart',
            'B': '13 Mart',
            'C': '18 Mart',
            'D': '23 Mart',
            'E': '2 Nisan',
        },
        'A',
        'TTK md. 21/2: faturayı alan kişi, aldığı tarihten itibaren SEKİZ GÜN içinde itiraz etmezse içeriği kabul etmiş sayılır. Faturanın alındığı gün hesaba katılmaz; 4 Mart birinci gün sayıldığında sekizinci gün 11 MART olur.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 21; 6098 sayılı Türk Borçlar Kanunu md. 92',
    ),
    # düzey 2
    '0024': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, acentenin denkleştirme istemiyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'İstem, sözleşme ilişkisinin sona ermesinden itibaren bir yıl içinde ileri sürülür',
            'B': 'Acente, sözleşme yapılırken bu istemden vazgeçebilir',
            'C': 'Tutar, acentenin son beş yılda aldığı ödemelerin yıllık ortalamasını aşamaz',
            'D': 'Müvekkilin, acentenin bulduğu yeni müşterilerden önemli menfaat elde etmeyi sürdürmesi aranır',
            'E': 'Ödemenin hakkaniyete uygun düşmesi aranır',
        },
        'B',
        'TTK md. 122/4: denkleştirme isteminden ÖNCEDEN VAZGEÇİLEMEZ; istem, ilişkinin sona ermesinden itibaren BİR YIL içinde ileri sürülür. Müvekkilin yeni müşterilerden önemli menfaat elde etmesi, acentenin ücret kaybı ve ödemenin hakkaniyete uygunluğu aranır (md. 122/1). Tutar son beş yılın yıllık ortalamasını aşamaz (md. 122/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 122',
    ),
    # düzey 3
    '0025': patch(
        'Hesap dönemi takvim yılı olan bir tacir, yevmiye defterini fiziki ortamda tutmaktadır. 6102 sayılı Türk Ticaret Kanunu’na göre, 2026 yılı yevmiye defterinin kapanış onayı en geç hangi tarihe kadar yaptırılır?',
        {
            'A': '31 Aralık 2026',
            'B': '31 Ocak 2027',
            'C': '31 Mart 2027',
            'D': '30 Haziran 2027',
            'E': '31 Aralık 2027',
        },
        'D',
        'TTK md. 64/3: yevmiye defterinin kapanış onayı, izleyen faaliyet döneminin ALTINCI AYININ sonuna kadar notere yaptırılır; 2026 defteri için bu tarih 30 HAZİRAN 2027’dir. İzleyen dönemin birinci ayının sonu (31 Ocak), yönetim kurulu karar defterinin kapanış onayı için öngörülen süredir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 64',
    ),
    # düzey 2
    '0026': patch(
        'Kendisine belli bir bölge bırakılan acentenin ilişkisi sürerken, bu bölgedeki bir müşteri acentenin hiçbir katkısı olmadan doğrudan müvekkille sözleşme yapmıştır. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Acente, bu işlem için de ücret isteyebilir',
            'B': 'Acente, katkısı bulunmadığından ücret isteyemez',
            'C': 'Acente, yalnız olağan giderlerini isteyebilir',
            'D': 'Sözleşme, acente onay vermedikçe müvekkili bağlamaz',
            'E': 'Acente, ücretini müvekkilden değil müşteriden ister',
        },
        'A',
        'TTK md. 113/2: acenteye belli bir BÖLGE veya müşteri çevresi bırakılmışsa acente, ilişkinin devamı süresince bu bölgedeki müşterilerle KENDİ KATKISI OLMADAN kurulan işlemler için de ücret isteyebilir. Giderlerde ise ancak olağanüstü olanlar istenebilir (md. 117).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 113, 117',
    ),
    # düzey 3
    '0027': patch(
        '6100 sayılı Hukuk Muhakemeleri Kanunu’na göre, ticari defterlerin ticari davalarda delil olmasıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Usulüne uygun defterdeki kaydın aksi kesin delillerle de ispatlanamaz',
            'B': 'Defterdeki lehe ve aleyhe kayıtlar birbirinden ayrılarak değerlendirilir',
            'C': 'Mahkeme, defterlerin ibrazına ancak tarafların istemi üzerine karar verir',
            'D': 'Onayları yaptırılmamış defter de sahibi lehine delil olarak kullanılabilir',
            'E': 'Lehe delil olması için karşı tarafın usulüne uygun defterlerine de bakılır',
        },
        'E',
        'HMK md. 222/3: usulüne uygun tutulan defterin sahibi LEHİNE delil olabilmesi için karşı tarafın aynı şartlara uygun defterlerindeki kayıtların buna aykırı olmaması veya karşı tarafın defterlerini ibraz etmemesi yahut kaydın aksinin senet veya diğer kesin delillerle ispatlanmamış olması gerekir. Karşı tarafın usulüne uygun defterinde hiç kayıt yoksa defter lehe kullanılamaz. Mahkeme ibraza KENDİLİĞİNDEN de karar verebilir; onaylar yaptırılmış olmalıdır; lehe ve aleyhe kayıtlar birbirinden AYRILAMAZ.',
        ref='6100 sayılı Hukuk Muhakemeleri Kanunu md. 222',
    ),
    # düzey 2
    '0028': patch(
        'Bir tacir, işletmesini tanıtmak için ticaret unvanından farklı bir ad kullanmak istemektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'İşletme adı tüzel kişi tacirlere özgüdür',
            'B': 'İşletme adı ticaret unvanının yerine geçer',
            'C': 'İşletme adı kullanılamaz; işletmenin tanıtımı ticaret unvanıyla yapılır',
            'D': 'Kullanabilir; işletme adı da sicile tescil ve ilan edilir',
            'E': 'İşletme adı kullanılabilir ancak tescili gerekmez',
        },
        'D',
        'TTK md. 53: işletme sahibi ile ilgili olmaksızın doğrudan doğruya işletmeyi tanıtmak ve benzer işletmelerden ayırt etmek için kullanılan adların da tescili zorunludur. İşletme adı ticaret unvanının yerine geçmez; ikisi birlikte kullanılır.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 3
    '0029': patch(
        'Bir tacir, bir kişiyi ticari işletmesini yönetmek ve işletmeye ilişkin işlemlerde ticaret unvanı altında kendisini temsil etmek üzere yetkilendirmiştir. Başka bir kişiye ise temsilcilik yetkisi vermeksizin yalnız bazı işleri yürütme yetkisi tanımıştır.\n\n6098 sayılı Türk Borçlar Kanunu’na göre, tacir yardımcılarıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'İşletmeyi yönetmek ve ticaret unvanı altında temsil etmek üzere yetkilendirilen kişi ticari temsilcidir',
            'B': 'Ticari temsilcinin temsil yetkisi bir şubenin işleriyle sınırlandırılabilir',
            'C': 'İşletmenin yalnız bazı işlerini yürütmek için yetkilendirilen kişi ticari temsilcidir',
            'D': 'Ticari vekil, kendisine ticari temsilcilik yetkisi verilmeksizin yetkilendirilir',
            'E': 'Ticari temsilcilik yetkisinin verildiği ticaret siciline tescil ettirilir',
        },
        'C',
        'TBK md. 547: TİCARİ TEMSİLCİ, işletmeyi yönetmek ve ticaret unvanı altında işletme sahibini temsil etmek üzere yetkilendirilen kişidir; yetkinin verildiği ticaret siciline tescil ettirilir ve bir şubeyle sınırlandırılabilir (md. 549). Ticari temsilcilik yetkisi verilmeksizin işletmeyi yönetmek veya BAZI İŞLERİNİ yürütmek için yetkilendirilen kişi ise TİCARİ VEKİLDİR (md. 551).',
        ref='6098 sayılı Türk Borçlar Kanunu md. 547, 549, 551',
    ),
    # düzey 2
    '0030': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, anonim şirketin ticaret unvanıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': '“Türkiye” kelimesi unvana ancak Cumhurbaşkanı kararıyla konabilir',
            'B': 'Unvanda gerçek kişi adı varsa “anonim şirket” ibaresi kısaltılabilir',
            'C': 'İşletme konusu unvanda gösterilir',
            'D': 'Unvana hayalî adlardan oluşan ekler yapılabilir',
            'E': '“Anonim şirket” kelimeleri unvanda bulunur',
        },
        'B',
        'TTK md. 43: anonim şirket, işletme konusunu göstermek şartıyla unvanını serbestçe seçer; unvanda “anonim şirket” kelimeleri bulunur. Unvanda GERÇEK BİR KİŞİNİN adı veya soyadı varsa şirket türünü gösteren ibare KISALTILAMAZ. Hayalî ekler ve “Türkiye” kelimesi md. 46’da düzenlenmiştir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 43, 46',
    ),
    # düzey 2
    '0031': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, ticari işlerde teselsülle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Birlikte borçlananların müteselsil sorumluluğu sözleşmeyle kaldırılabilir',
            'B': 'Ticari borca kefalette kural olarak asıl borçlu ile kefil müteselsilen sorumludur',
            'C': 'İşin, borçlulardan yalnız biri için ticari olması teselsül için yeterlidir',
            'D': 'Kefile, ödemenin yapılmadığı ihbar edilmeden de temerrüt faizi yürütülür',
            'E': 'Ticari borca birden çok kişi kefilse kefiller arasında da teselsül geçerlidir',
        },
        'D',
        'TTK md. 7/1: içlerinden yalnız biri için ticari nitelikteki bir iş dolayısıyla birlikte borç altına girenler, kanunda veya sözleşmede aksi öngörülmemişse MÜTESELSİLEN sorumludur. Ancak kefile, taahhüdün veya ödemenin yerine getirilmediği İHBAR EDİLMEDEN temerrüt faizi yürütülemez. md. 7/2: teselsül, ticari borca kefalette asıl borçlu ile kefil ve kefillerin kendi aralarında da geçerlidir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 7',
    ),
    # düzey 2
    '0032': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, fiziki ortamda tutulan ticari defterlerle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Yevmiye defteri hem açılış hem kapanış onayına tabidir',
            'B': 'Pay defteri, yeterli yaprağı bulunsa da her yıl yeniden açılış onayına sunulur',
            'C': 'Genel kurul toplantı ve müzakere defterinin kapanış onayı öngörülmemiştir',
            'D': 'Envanter defteri, kullanılmaya başlanmadan önce açılış onayına tabidir',
            'E': 'Yönetim kurulu karar defteri de ticari defterler arasındadır',
        },
        'B',
        'TTK md. 64/3: PAY DEFTERİ ile genel kurul toplantı ve müzakere defteri, yeterli yaprağı bulunmak kaydıyla izleyen dönemlerde YENİ AÇILIŞ ONAYI OLMADAN kullanılabilir. Yevmiye, defterikebir, envanter ve md. 64/4’teki defterler ilk kullanımdan önce açılış onayına tabidir. Kapanış onayı yalnız yevmiye defteri ile yönetim kurulu karar defteri için öngörülmüştür. md. 64/4: yönetim kurulu karar defteri, muhasebeyle ilgili olmasa da ticari defterdir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 64',
    ),
    # düzey 0
    '0033': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, özel hükümler saklı kalmak üzere, tescil ve ilan edilen bir husus üçüncü kişiler hakkında ne zaman hukuki sonuç doğurmaya başlar?',
        {
            'A': 'İlanın tamamının yayımlanmasından on beş gün sonra',
            'B': 'Hususun ticaret siciline tescil edildiği günde',
            'C': 'Tescil isteminin sicil müdürlüğüne yapıldığı günde',
            'D': 'İlanın tamamının gazetede yayımlandığı günde',
            'E': 'İlanın tamamının yayımlandığı günü izleyen iş gününde',
        },
        'E',
        'TTK md. 36/1: sicil kayıtları üçüncü kişiler hakkında, tescilin Türkiye Ticaret Sicili Gazetesinde ilan edildiği GÜNÜ İZLEYEN İŞ GÜNÜNDEN itibaren sonuç doğurur; ilan birden çok nüshada yayımlanmışsa son kısmının yayımlandığı gün esas alınır. Tescille beraber derhâl sonuç doğuran özel hükümler saklıdır (md. 36/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 36',
    ),
    # düzey 0
    '0034': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, her tacirin ticari işletmesine ilişkin işlemleri yaparken ve belgeleri imzalarken kullandığı ad aşağıdakilerden hangisidir?',
        {
            'A': 'Ticaret unvanı',
            'B': 'Coğrafi işaret',
            'C': 'Marka',
            'D': 'İşletme adı',
            'E': 'Alan adı',
        },
        'A',
        'TTK md. 39: her tacir, ticari işletmesine ilişkin işlemleri TİCARET UNVANIYLA yapmak ve işletmesiyle ilgili senetlerle diğer belgeleri bu unvan altında imzalamak zorundadır. İşletme adı ise işletme sahibiyle ilgili olmaksızın doğrudan İŞLETMEYİ tanıtmaya ve benzerlerinden ayırmaya yarar (md. 53).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 39, 53',
    ),
    # düzey 1
    '0035': patch(
        'Bir tacir, ticari işletmesini ticaret siciline tescil ettirmemiştir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Ticaret siciline tescil ettirilmemiş bir işletmeyi kendi adına işleten kişi tacir sıfatını kazanmaz',
            'B': 'Tescil tüzel kişi tacirler için zorunlu, gerçek kişiler için isteğe bağlıdır',
            'C': 'Tacir sıfatı işletmenin işletilmesiyle doğar; tescil etmemek bunu kaldırmaz',
            'D': 'Tescil edilmeyen işletme için tacir yükümlülükleri doğmaz',
            'E': 'Tescil, tacir sıfatının kurucu unsurudur',
        },
        'C',
        'TTK md. 12: tacir sıfatı, bir ticari işletmenin kısmen de olsa kendi adına işletilmesiyle doğar; tescil BİLDİRİCİ etkilidir. Tescil ettirmemek tacir sıfatını kaldırmaz, aksine md. 18 uyarınca yükümlülüklere aykırılık oluşturur.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 1
    '0036': patch(
        'Merkezi yurt dışında bulunan bir ticari işletme, Türkiye’de ilk şubesini açmıştır. 6102 sayılı Türk Ticaret Kanunu’na göre, bu şubeyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Şubenin ticari mümessili, Türk vatandaşları arasından seçilir',
            'B': 'Şube unvanında merkezin bulunduğu yerin gösterilmesi gerekmez',
            'C': 'Şube, Türkiye’de tescil edilmekle merkezinden ayrı bir tüzel kişi olur',
            'D': 'Şube için Türkiye’de yerleşik, tam yetkili bir ticari mümessil atanır',
            'E': 'Şube, yalnız merkezinin bulunduğu ülkenin ticaret siciline kaydedilir',
        },
        'D',
        'TTK md. 40/4: merkezi Türkiye dışında bulunan işletmelerin Türkiye’deki şubeleri yerli işletmeler gibi TESCİL olunur ve bu şubeler için yerleşim yeri Türkiye’de bulunan TAM YETKİLİ bir ticari mümessil atanır; vatandaşlık şartı öngörülmemiştir. md. 48/3: şube unvanında merkezin ve şubenin bulunduğu yerler ile şube olduğu gösterilir. Şubenin ayrı tüzel kişiliği yoktur.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 40, 48',
    ),
    # düzey 2
    '0037': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, ticaret siciliyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Sicil müdürlüğü kararlarına, tebliğden itibaren bir ay içinde itiraz edilebilir',
            'B': 'Tescil, kural olarak istem üzerine yapılır',
            'C': 'Herkes sicilin içeriğini ve saklanan belgeleri inceleyebilir',
            'D': 'Sicilin tutulmasından doğan zararlardan Devlet ve ilgili oda müteselsilen sorumludur',
            'E': 'Aksine hüküm yoksa tescili isteme süresi on beş gündür',
        },
        'A',
        'TTK md. 34/1: tescil, değişiklik veya silinme istemleriyle ilgili kararlara, tebliğden itibaren SEKİZ GÜN içinde asliye ticaret mahkemesinde itiraz edilir. Tescil kural olarak istem üzerine yapılır (md. 27), süre on beş gündür (md. 30; yetki çevresi dışında oturanlar için bir ay), sicil herkese açıktır (md. 35), zararlardan Devlet ve oda müteselsilen sorumludur (md. 25/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 25, 27, 30, 34, 35',
    ),
    # düzey 2
    '0038': patch(
        '6098 sayılı Türk Borçlar Kanunu’na göre, ticari temsilcinin temsil yetkisinin sınırlandırılmasıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'İşletme sahibi, verdiği temsil yetkisini her zaman geri alabilir',
            'B': 'Yetki, yalnız bir şubenin işleriyle sınırlandırılabilir',
            'C': 'Tescil edilen tutar sınırlaması, iyiniyetli üçüncü kişileri de bağlar',
            'D': 'Yetkinin kullanılması, birden çok kişinin birlikte imzasına bağlanabilir',
            'E': 'Tescil edilmeyen şube sınırlaması iyiniyetli üçüncü kişileri bağlamaz',
        },
        'C',
        'TBK md. 549: temsil yetkisi bir ŞUBENİN işleriyle veya BİRLİKTE İMZA koşuluyla sınırlandırılabilir; bu sınırlamalar tescil edilmedikçe iyiniyetli üçüncü kişilere karşı hüküm doğurmaz. Tutar sınırı gibi DİĞER sınırlamalar ise tescil edilmiş olsa bile iyiniyetli üçüncü kişilere karşı İLERİ SÜRÜLEMEZ. md. 554: işletme sahibi yetkiyi her zaman geri alabilir.',
        ref='6098 sayılı Türk Borçlar Kanunu md. 549, 554',
    ),
    # düzey 2
    '0039': patch(
        'Ticari işletme ve tacir ile ilgili aşağıdaki ifadelerden hangileri doğrudur? I. Tacir her türlü borcu için iflasa tabidir. II. Tacir ticari defter tutmakla yükümlüdür. III. Esnaf ticari işletme işletir.',
        {
            'A': 'I, II ve III',
            'B': 'I ve II',
            'C': 'II ve III',
            'D': 'I ve III',
            'E': 'Yalnız I',
        },
        'B',
        'I ve II doğrudur (TTK md. 18). III YANLIŞTIR: md. 15 uyarınca esnafın faaliyeti sermayesinden çok bedeni çalışmasına dayanır ve geliri sınırı aşmaz; ticari işletme işletmez.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 3
    '0040': patch(
        'Ticari işletme, tacir ve ticari iş ile ilgili aşağıdaki ifadelerden hangileri yanlıştır? I. Ticari işletme bir bütün hâlinde devredilebilir. II. Belediyeler işlettikleri ticari işletmeler nedeniyle tacir sayılır. III. Ticari işlerde faiz oranı kanunla sabitlenmiş olup değiştirilemez. IV. Tacir basiretli bir iş adamı gibi hareket etmelidir.',
        {
            'A': 'I, II ve III',
            'B': 'Yalnız II',
            'C': 'II ve III',
            'D': 'III ve IV',
            'E': 'I ve IV',
        },
        'C',
        'II YANLIŞ: TTK md. 16/2 uyarınca belediye ve diğer kamu tüzel kişileri, ticari işletme işletseler bile kendileri TACİR SAYILMAZ. III YANLIŞ: md. 8/1 uyarınca ticari işlerde faiz oranı SERBESTÇE belirlenir. I (md. 11/3) ve IV (md. 18/2) doğrudur.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 8, 11, 16, 18',
    ),
    # düzey 3
    '0041': patch(
        '15 yaşındaki (K)’ye miras kalan ticari işletmeyi, vasisi (V) onun adına işletmektedir. 6102 sayılı Türk Ticaret Kanunu’na göre, işletmenin borçları bakımından aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'İşletmeyi fiilen yürüttüğünden iflasa tabi olan kişi (V)’dir',
            'B': 'Tacir sıfatı (K)’ye ait olduğundan iflasa tabi olan kişi (K)’dir',
            'C': '(K) ve (V) birlikte tacir sayıldığından ikisi de iflasa tabidir',
            'D': '(K) ergin oluncaya kadar iflasa tabi bir tacir bulunmaz',
            'E': '(V), işletmeyi tescil ettirmişse (K)’nin yerine iflasa tabi olur',
        },
        'B',
        'TTK md. 13: küçüğe ait ticari işletmeyi onun adına işleten yasal temsilci tacir sayılmaz; tacir sıfatı TEMSİL EDİLENE aittir ve erginliği beklemez. md. 18/1: tacir her türlü borcu için iflasa tabidir. Bu nedenle iflasa tabi olan (V) değil, (K)’dir; (V) yalnız ceza hükümleri yönünden tacir gibi sorumlu olur.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 13, 18',
    ),
    # düzey 3
    '0042': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, ticaret unvanıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Unvan, işletmeden ayrı olarak başkasına devredilemez',
            'B': 'Tek başına ticaret yapan gerçek kişi, unvanına şirket izlenimi veren ek yapabilir',
            'C': 'Tescilli bir unvandan ayırt edici ek, yalnız aynı ildeki siciller için gerekir',
            'D': 'İşletmenin devri, aksi kararlaştırılmadıkça unvanın devrini kapsamaz',
            'E': 'İşletmeyi devralan, unvanı aynen kullanamaz',
        },
        'A',
        'TTK md. 49: ticaret unvanı işletmeden AYRI olarak devredilemez. İşletmenin devri, aksi açıkça kabul edilmedikçe unvanın da devri sonucunu doğurur ve devralan unvanı AYNEN kullanabilir. Ayırt edici ek Türkiye’nin herhangi bir sicil dairesindeki tescilli unvana göre yapılır (md. 45); gerçek kişi, şirket izlenimi veren ek yapamaz (md. 46/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 45, 46, 49',
    ),
    # düzey 3
    '0043': patch(
        'Tacir (A) ile memur (B), (A)’nın işletmesi için birlikte mal alıp satıcıya 600.000 TL borçlanmıştır. Sözleşmede sorumluluğun biçimi düzenlenmemiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Satıcı, tacir olmayan (B)’den ödeme isteyemez',
            'B': 'Satıcı, (B)’den en çok 300.000 TL isteyebilir',
            'C': 'Satıcı, (B)’ye ancak (A) ödemezse başvurabilir',
            'D': 'Satıcı, (A)’dan en çok 300.000 TL isteyebilir',
            'E': 'Satıcı, borcun tamamını (B)’den isteyebilir',
        },
        'E',
        'TTK md. 7/1: iki veya daha fazla kişi, içlerinden YALNIZ BİRİ için bile ticari nitelikte olan bir iş dolayısıyla birlikte borç altına girerse, aksi öngörülmedikçe MÜTESELSİLEN sorumlu olur. İş (A) için ticaridir; bu nedenle satıcı borcun tamamını (A)’dan da (B)’den de isteyebilir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 7',
    ),
    # düzey 2
    '0044': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, faizin en az üç aylık dönemlerle anaparaya eklenip yeniden faiz yürütülmesi şartı aşağıdakilerden hangisinde geçerlidir?',
        {
            'A': 'İki tacirin işletmeleriyle ilgili satış sözleşmesi',
            'B': 'Bir tacirin memur arkadaşıyla ödünç sözleşmesi',
            'C': 'İki tacirin işletmeleriyle ilgili ödünç sözleşmesi',
            'D': 'Tacir olmayan iki kişinin cari hesap sözleşmesi',
            'E': 'Bir bankayla tüketici arasındaki kredi sözleşmesi',
        },
        'C',
        'TTK md. 8/2: bileşik faiz şartı yalnız CARİ HESAPLARLA her iki taraf bakımından da ticari iş niteliğindeki ÖDÜNÇ sözleşmelerinde, üç aydan aşağı olmamak üzere geçerlidir ve sözleşenleri tacir OLMAYANLARA uygulanmaz. Satış sözleşmesi bu kapsamda değildir; tüketicinin korunmasına ilişkin hükümler de saklıdır (md. 8/3).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 8',
    ),
    # düzey 2
    '0045': patch(
        'Gerçek kişi bir tacir, tacir olmayan komşusundan evinde kullanmak üzere bir masa satın almış, satın alırken bunun ticari işletmesiyle ilgisi olmadığını açıkça bildirmiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, bu borçla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Borç, satıcı da tacir olmadığından geçersizdir',
            'B': 'Borç, tacirin bütün borçları gibi ticari sayılır',
            'C': 'Borç, bedeli ödeninceye kadar ticari sayılır',
            'D': 'Borç, bu açık bildirim nedeniyle adi sayılır',
            'E': 'Borç, ancak mahkeme kararıyla adi sayılabilir',
        },
        'D',
        'TTK md. 19/1: tacirin borçlarının ticari olması asıldır. Ancak GERÇEK KİŞİ tacir, işlemi yaptığı anda bunun ticari işletmesiyle ilgili olmadığını diğer tarafa AÇIKÇA bildirirse veya iş ticari sayılmaya elverişli değilse borç ADİ sayılır. Tüzel kişi tacir için bu istisna yoktur.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 19',
    ),
    # düzey 2
    '0046': patch(
        'Bir tacir, ticari işletmesiyle ilgili olarak başka bir tacire verdiği hizmet için ücret kararlaştırılmadığını, bu nedenle ücret isteyemeyeceğini düşünmektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Ücret isteme hakkı tüzel kişi tacirlere özgüdür',
            'B': 'Tacir uygun bir ücret ve faiz isteyebilir',
            'C': 'Ücret ancak yazılı sözleşme varsa istenebilir',
            'D': 'Tacir yaptığı giderleri ve avansları isteyebilir; gördüğü iş veya hizmet için ayrıca ücret talep edemez',
            'E': 'Ücret kararlaştırılmamışsa tacir ücret ve faiz talep edemez',
        },
        'B',
        'TTK md. 20: tacir olan veya olmayan bir kişiye, ticari işletmesiyle ilgili bir iş veya hizmet görmüş olan tacir, uygun bir ÜCRET isteyebilir; ayrıca verdiği avanslar ve yaptığı giderler için ödeme tarihinden itibaren FAİZ isteyebilir.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 3
    '0047': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, hakkında ticari hüküm bulunmayan bir ticari işte mahkeme, karar verirken sırasıyla aşağıdakilerden hangilerine başvurur?',
        {
            'A': 'Genel hükümler – ticari örf ve âdet',
            'B': 'Genel hükümler – ticari teamül',
            'C': 'Ticari örf ve âdet – ticari teamül',
            'D': 'Ticari teamül – genel hükümler',
            'E': 'Ticari örf ve âdet – genel hükümler',
        },
        'E',
        'TTK md. 1/2: mahkeme, hakkında ticari hüküm bulunmayan ticari işlerde önce TİCARİ ÖRF VE ÂDETE, bu da yoksa GENEL HÜKÜMLERE göre karar verir. Ticari örf ve âdet olduğu belirlenmeyen teamül, kanunda aksine hüküm yoksa yargıya esas olamaz (md. 2/1).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 1, 2',
    ),
    # düzey 2
    '0048': patch(
        'I. Ticari işletmesini ticaret siciline tescil ettirme\nII. İşletmesiyle ilgili gördüğü iş için uygun bir ücret isteyebilme\nIII. İşletmesini tanıtan işletme adını tescil ettirme\n\n6102 sayılı Türk Ticaret Kanunu’na göre, tacirler hakkındaki yukarıdaki hususlardan hangileri esnaf hakkında da uygulanır?',
        {
            'A': 'Yalnız I',
            'B': 'I ve II',
            'C': 'II ve III',
            'D': 'I ve III',
            'E': 'I, II ve III',
        },
        'C',
        'TTK md. 15: tacirlere özgü hükümlerden 20’nci madde (ÜCRET İSTEME, II) ve 53’üncü madde (İŞLETME ADI, III) esnafa da uygulanır. Ticari işletmeyi ticaret siciline tescil ettirme (I) tacirin yükümlülüğüdür (md. 18/1, 40).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 15, 18, 20, 40, 53',
    ),
    # düzey 3
    '0049': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, cari hesap sözleşmesiyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Taraflar, alacaklarını ayrı ayrı istemekten karşılıklı olarak vazgeçer',
            'B': 'Sözleşme yazılı şekilde yapılmadıkça geçerli olmaz',
            'C': 'Sözleşme veya teamül yoksa hesap, takvim yılının son günü kapatılır',
            'D': 'Aksi kararlaştırılmamışsa, hesaba kaydedilen eski alacak yenilenmiş olur',
            'E': 'Bakiye cetveline bir ay içinde itiraz edilmezse bakiye kabul edilmiş sayılır',
        },
        'D',
        'TTK md. 90/1-b: sözleşmeden önce doğmuş bir alacak tarafların onayıyla cari hesaba kaydedilirse, aksi kararlaştırılmamışsa bu alacak YENİLENMİŞ OLMAZ. md. 89: taraflar alacaklarını teker teker istemekten vazgeçer; sözleşme yazılı yapılmadıkça geçerli olmaz. md. 94/2: sözleşme veya teamül yoksa hesap takvim yılının son günü kapatılır; bakiye cetveline bir ay içinde öngörülen yollarla itiraz edilmezse bakiye kabul edilmiş sayılır.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 89, 90, 94',
    ),
    # düzey 2
    '0050': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, tacir olmanın hüküm ve sonuçlarıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Borçlu tacir, aşırı sözleşme cezasının indirilmesini mahkemeden isteyebilir',
            'B': 'Tacir, işletmesiyle ilgili gördüğü iş için uygun bir ücret isteyebilir',
            'C': 'Tacir, ticari işletmesini ticaret siciline tescil ettirmekle yükümlüdür',
            'D': 'Tacir, işletmesine ilişkin avansları için ödeme tarihinden itibaren faiz isteyebilir',
            'E': 'Tacir, ticari faaliyetlerinde basiretli bir iş adamı gibi hareket eder',
        },
        'A',
        'TTK md. 22: tacir sıfatını taşıyan borçlu, aşırı ücret veya ceza kararlaştırıldığını ileri sürerek sözleşme cezasının İNDİRİLMESİNİ mahkemeden İSTEYEMEZ. Tacirin tescil ve basiretli davranma yükümlülüğü md. 18’de; ücret isteme ve verdiği avanslarla giderler için ödeme tarihinden itibaren faiz hakkı md. 20’de düzenlenmiştir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 18, 20, 22',
    ),
    # düzey 2
    '0051': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, tacirler arasında karşı tarafı temerrüde düşüren ihtar için aşağıdakilerden hangisi öngörülen yollardan biri değildir?',
        {
            'A': 'Taahhütlü mektup',
            'B': 'Adi elektronik posta',
            'C': 'Noter aracılığı',
            'D': 'Telgraf',
            'E': 'Güvenli elektronik imzalı kayıtlı elektronik posta',
        },
        'B',
        'TTK md. 18/3: tacirler arasında temerrüde düşürmeye, fesih ve sözleşmeden dönmeye ilişkin ihbar ve ihtarlar NOTER aracılığıyla, TAAHHÜTLÜ MEKTUPLA, TELGRAFLA veya güvenli elektronik imza kullanılarak KAYITLI ELEKTRONİK POSTA ile yapılır. Adi elektronik posta sayılmamıştır.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 18',
    ),
    # düzey 3
    '0052': patch(
        'Tacir olmanın hükümleri ile ilgili aşağıdaki ifadelerden hangileri yanlıştır? I. Tacir her türlü borcu için iflasa tabidir. II. Tacir basiretli bir iş adamı gibi hareket etmelidir. III. Faturaya itiraz süresi otuz gündür. IV. Ticari işlerde müteselsil sorumluluk karinesi bulunmaz.',
        {
            'A': 'Yalnız III',
            'B': 'I, III ve IV',
            'C': 'II ve III',
            'D': 'I ve II',
            'E': 'III ve IV',
        },
        'E',
        'III YANLIŞ: TTK md. 21 uyarınca faturaya itiraz süresi SEKİZ GÜNDÜR. IV YANLIŞ: md. 7 ticari işlerde MÜTESELSİL sorumluluk karinesi getirir. I (md. 18) ve II (md. 18/2) doğrudur.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0053': patch(
        'Ticaret sicili ve unvan ile ilgili aşağıdaki ifadelerden hangileri doğrudur? I. Ticaret sicili alenidir. II. Tacir işletmesiyle ilgili işlemleri ticaret unvanıyla yapar. III. Şube bağımsız bir tüzel kişilik kazanır.',
        {
            'A': 'I ve II',
            'B': 'I, II ve III',
            'C': 'I ve III',
            'D': 'Yalnız I',
            'E': 'II ve III',
        },
        'A',
        'I doğrudur (TTK md. 35 vd.). II doğrudur (md. 39). III YANLIŞTIR: şubenin ayrı tüzel kişiliği yoktur; merkeze bağlıdır ve unvanı merkezin unvanına ek yapılarak oluşturulur (md. 48).',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 0
    '0054': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, tarafların tacir olup olmadığına bakılmaksızın ticari dava sayılan hâller göz önüne alındığında, aşağıdakilerden hangisi ticari dava değildir?',
        {
            'A': 'Acentenin denkleştirme davası',
            'B': 'İki memur arasındaki konut kirası davası',
            'C': 'Tescilli markaya tecavüz davası',
            'D': 'Çeke dayanan alacak davası',
            'E': 'Anonim şirket genel kurul kararının iptali davası',
        },
        'B',
        'TTK md. 4/1: tarafların sıfatına bakılmaksızın bu Kanunda öngörülen hususlardan (ÇEK, ACENTELİK, ANONİM ŞİRKET) ve FİKRÎ MÜLKİYET mevzuatından (marka gibi) doğan davalar ticari davadır; ticari işletmeyi ilgilendirmeyen fikir ve sanat eseri davaları bunun dışındadır. Konut kirası Türk Borçlar Kanunu’nda düzenlenir, md. 4’te sayılmamıştır ve taraflar tacir değildir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 4',
    ),
    # düzey 1
    '0055': patch(
        'Aşağıdaki davaların ticari dava niteliği taşıdığı ve para istemli davaların konusunun belirli bir miktar para olduğu bilinmektedir. 6102 sayılı Türk Ticaret Kanunu’na göre, hangisi için dava açılmadan önce arabulucuya başvurulması dava şartı değildir?',
        {
            'A': 'Satış bedelinin ödenmesi için alacak davası',
            'B': 'İcra takibine yapılan itirazın iptali davası',
            'C': 'Sözleşmeye aykırılıktan tazminat davası',
            'D': 'Genel kurul kararının iptali davası',
            'E': 'Borçlu olunmadığına ilişkin menfi tespit davası',
        },
        'D',
        'TTK md. 5/A: ticari davalardan, konusu BİR MİKTAR PARA olan alacak, tazminat, itirazın iptali, menfi tespit ve istirdat davalarında arabulucuya başvurulmuş olması DAVA ŞARTIDIR. Genel kurul kararının iptali davasının konusu para değildir ve maddede sayılmamıştır.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 5/A',
    ),
    # düzey 1
    '0056': patch(
        'Bir tacir, ticari işletmesiyle ilgili verdiği hizmet için ücret ve yaptığı giderler için faiz talep etmektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Tacir ücret isteyebilir, faiz isteyemez',
            'B': 'Tacir uygun bir ücret ile avans ve giderleri için faiz isteyebilir',
            'C': 'Tacir giderlerini isteyebilir, ücret isteyemez',
            'D': 'Tacir ancak yazılı sözleşme varsa ücret isteyebilir',
            'E': 'Ücret ve faiz talebi, işlemde her iki tarafın da tacir olmasına bağlıdır; aksi hâlde istenemez',
        },
        'B',
        'TTK md. 20: ticari işletmesiyle ilgili bir iş veya hizmet görmüş olan tacir, uygun bir ÜCRET isteyebilir; ayrıca verdiği avanslar ve yaptığı giderler için ödeme tarihinden itibaren FAİZ isteyebilir. Karşı tarafın tacir olması şart değildir.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 1
    '0057': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, ticari davalara bakacak mahkemeyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Aksine hüküm yoksa dava değerine bakılmaksızın asliye ticaret mahkemesi görevlidir',
            'B': 'Asliye ticaret mahkemesi bulunmayan yerde asliye hukuk mahkemesi davaya devam eder',
            'C': 'Asliye ticaret mahkemesi, ticari nitelikteki çekişmesiz yargı işlerine de bakar',
            'D': 'Asliye ticaret ile asliye hukuk mahkemesi arasındaki ilişki iş bölümü ilişkisidir',
            'E': 'Asliye ticaret mahkemesi ile öteki hukuk mahkemeleri arasında görev kuralları uygulanır',
        },
        'D',
        'TTK md. 5/3: asliye ticaret mahkemesi ile asliye hukuk ve diğer hukuk mahkemeleri arasındaki ilişki İŞ BÖLÜMÜ değil GÖREV ilişkisidir. Asliye ticaret mahkemesi, aksine hüküm yoksa değere bakılmaksızın ticari davalara ve ticari çekişmesiz yargı işlerine bakar (md. 5/1). Bulunmadığı yerde asliye hukuk mahkemesi davaya devam eder (md. 5/4).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 5',
    ),
    # düzey 2
    '0058': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, ticari defterlerle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Ticari defterler, son kaydı izleyen yılbaşından itibaren beş yıl saklanır',
            'B': 'Yönetim kurulu karar defteri de ticari defterlerdendir',
            'C': 'Elektronik ortamda tutulan defterlerin açılışında noter onayı aranmaz',
            'D': 'Fiziki ortamda tutulan yevmiye defterinin kapanış onayı notere yaptırılır',
            'E': 'Yangında zıyaa uğrayan defterler için mahkemeden belge verilmesi istenebilir',
        },
        'A',
        'TTK md. 82/5: ticari defterler ON YIL saklanır. Yönetim kurulu karar defteri gibi muhasebeyle ilgili olmayan defterler de ticari defterdir (md. 64/4). Elektronik defterlerin açılışında onay aranmaz; fiziki yevmiye defterinin kapanış onayı noterce yapılır (md. 64/3). Afette zıyaı öğrenen tacir otuz gün içinde mahkemeden belge isteyebilir (md. 82/7).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 64, 82',
    ),
    # düzey 2
    '0059': patch(
        'Bir tacir, işletmesinde kullanmak üzere bir memurdan ikinci el bilgisayar satın almıştır. 6102 sayılı Türk Ticaret Kanunu’na göre, bu sözleşmeyle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Memur yazılı olarak kabul ederse iki taraf için ticari iş sayılır',
            'B': 'Bedel ödendiği anda memur bakımından ticari iş hâline gelir',
            'C': 'Kanunda aksine hüküm yoksa memur için de ticari iş sayılır',
            'D': 'Satıcı tacir olmadığından iki taraf için de ticari iş sayılmaz',
            'E': 'Yalnız alıcı tacir bakımından ticari iş sayılır',
        },
        'C',
        'TTK md. 19/2: taraflardan YALNIZ BİRİ için ticari iş niteliğinde olan sözleşmeler, Kanunda aksine hüküm bulunmadıkça DİĞERİ için de ticari iş sayılır. Alım, tacirin ticari işletmesini ilgilendirdiği için ticaridir (md. 3); bu nitelik memur satıcı bakımından da geçerlidir, kabulü aranmaz.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 3, 19',
    ),
    # düzey 2
    '0060': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, ticaret siciline tescil ve ilanla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Tescil edilen hususlar, aksine hüküm bulunmadıkça ilan edilir',
            'B': 'Herkes, ticaret sicilinin içeriğini inceleyebilir',
            'C': 'Tescil, kural olarak ilgililerin istemi üzerine yapılır',
            'D': 'Üçüncü kişiler, sonuç doğuran sicil kaydını bilmediklerini ileri sürebilir',
            'E': 'Tescil edilmemiş zorunlu husus, onu bilen üçüncü kişiye karşı ileri sürülebilir',
        },
        'D',
        'TTK md. 36/3: üçüncü kişilerin, kendilerine karşı sonuç doğurmaya başlayan sicil kayıtlarını BİLMEDİKLERİNE ilişkin iddiaları DİNLENMEZ. Tescili zorunlu olduğu hâlde tescil edilmemiş husus ise ancak bunu bilen veya bilmesi gereken üçüncü kişiye karşı ileri sürülebilir (md. 36/4). Tescil kural olarak istem üzerine yapılır (md. 27); sicil herkese açıktır ve tescil edilen hususlar kural olarak ilan edilir (md. 35).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 27, 35, 36',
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
    print(f"1 paket / {len(PATCHES)} soru ('Ticari Isletme ve Tacir' yapisal kalibrasyon) iki repoda dogrulandi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
