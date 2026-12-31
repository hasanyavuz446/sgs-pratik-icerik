#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kambiyo Senetleri — YAPISAL kalibrasyon (kalip kok -> kural uygulamasi).

Hukuk ailesi yapisal kalibrasyon turu. Paketin 60 sorusunun TAMAMI yeniden
yazildi. tools/sgs/yapisal_pipeline.py ile uretildi.

Agustos yapisal kalibrasyonundaki olay tabanli 60 soru korunarak onarildi: genisletilmis ELEME_ISARETI olcutune gore 38 mutlak ifadeli sik ayni dogruluk degerini koruyacak bicimde yeniden yazildi; gerekce tasiyan 9 dogru sik kisaltildi. Kor ogrenci %36 -> %24.

IKI KAPI: §5 boy (beraberlik + oncul secicileri DAHIL) · §1 bilissel duzey
(60'lik pakette duzey 0 <=6, duzey 0+1 <=24, duzey 2 >=24, duzey 3 >=12).

Dayanak: 6102 sayili Turk Ticaret Kanunu (police, bono, cek hukumleri)
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
APP_ROOT = ROOT.parent / "smmm_sgs_pratik" / "assets"
RELATIVE_PATH = "content/ticaret_hukuku/kambiyo_senetleri.json"
STYLE_REF = 'SGS Ticaret Hukuku (gercek sinav yapisina kalibre: olay + kural uygulamasi)'
ONEK = "kmb-gen-"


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
        'Bir senette “poliçe” kelimesi yer almakta ancak vade kaydı bulunmamaktadır. Türkçe düzenlenmiş başka bir senette ise yalnızca ödeme vaadi yazmakta, “bono” kelimesi ve senedin emre yazılı olduğunu gösteren bir ifade bulunmamaktadır. İki senedin öteki unsurları tamdır. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Poliçe vadesi gösterilmediği için geçersizdir; ikinci senet ise bono sayılır',
            'B': 'Poliçe düzenlenmesinden bir ay sonra ödenecek sayılır; ikinci senet ise bono sayılmaz',
            'C': 'Poliçe görüldüğünde ödenecek sayılır; ikinci senet de bono sayılır',
            'D': 'Poliçe görüldüğünde ödenecek sayılır; ikinci senet ise bono sayılmaz',
            'E': 'Poliçe vadesi gösterilmediği için geçersizdir; ikinci senet de bono sayılmaz',
        },
        'D',
        'TTK md. 672/2: vadesi gösterilmeyen poliçenin GÖRÜLDÜĞÜNDE ödenmesi şart edilmiş sayılır. md. 776-777: senet metninde “bono” veya “emre yazılı senet” kelimesinin bulunması zorunludur; kelime yoksa senet BONO SAYILMAZ. Yalnız, açıkça emre yazılı düzenlenen ve öteki unsurları içeren ödeme vaadi bono hükmündedir (md. 830); buradaki senet emre yazılı değildir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 671, 672, 776, 777, 830',
    ),
    # düzey 2
    '0002': patch(
        "Bir bononun üzerine 'emre yazılı değildir' kaydı düşülmüştür. Buna göre senedin devri bakımından aşağıdakilerden hangisi doğrudur?",
        {
            'A': 'Senet yine ciro ile devredilir; kayıt sonuç doğurmaz',
            'B': 'Senet hamiline yazılı hâle gelir ve bundan sonra zilyetliğin devriyle devredilir',
            'C': 'Senet devredilemez hâle gelir',
            'D': 'Senet nama yazılı hâle gelir ve alacağın temliki hükümlerine göre devredilir',
            'E': 'Kayıt senedi geçersiz kılar',
        },
        'D',
        "TTK md. 681: kambiyo senetleri KANUNEN EMRE YAZILIDIR; ciro ile devredilir. Ancak senede 'EMRE YAZILI DEĞİLDİR' ya da buna eş bir kayıt konulmuşsa senet nama yazılı hâle gelir ve ALACAĞIN TEMLİKİ hükümlerine göre devredilir.",
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 3
    '0003': patch(
        'Bir çekin üzerine ileri bir tarih vade olarak yazılmış; ayrıca muhatap bankaya kabul için ibraz edilmiştir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Çekte kabul mümkün olup kabul şerhiyle birlikte muhatap banka çekin asıl borçlusu hâline gelir',
            'B': 'Çekte vade bulunmaz; çek görüldüğünde ödenir ve kabul yasaktır, kabul şerhi yazılmamış sayılır',
            'C': 'Vade yazılması çeki geçersiz kılar',
            'D': 'Kabul için ibraz çeki bonoya dönüştürür',
            'E': 'Çekteki vade geçerlidir; çek vade tarihinde ödenir',
        },
        'B',
        'TTK md. 795: çek GÖRÜLDÜĞÜNDE ödenir; buna aykırı herhangi bir kayıt yazılmamış hükmündedir. md. 784: çekte KABUL YASAKTIR; çek üzerine yazılan kabul şerhi yazılmamış sayılır. Muhatap banka kabul yoluyla asıl borçlu hâline gelmez.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 3
    '0004': patch(
        'Bir poliçe muhataba ibraz edilmiş ve muhatap poliçeyi kabul etmiştir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Kabul muhatabın ödeme niyetini gösterir; borç doğurmaz',
            'B': 'Kabul edilen poliçede protesto çekilmesi gerekmez',
            'C': 'Kabulle düzenleyenin sorumluluğu sona erer',
            'D': 'Kabul eden muhatap ikinci derecede sorumlu olur',
            'E': 'Kabul eden muhatap poliçenin asıl borçlusu hâline gelir',
        },
        'E',
        'TTK md. 698: muhatap kabul ile poliçe bedelini vadesinde ödemek yükümlülüğü altına girer; poliçenin ASIL BORÇLUSU olur. Düzenleyenin sorumluluğu sona ermez; kabul etmeme ya da ödememe hâlinde müracaat hakkı için protesto gerekir.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 3
    '0005': patch(
        '5941 sayılı Çek Kanunu’na göre, muhatap bankanın her çek yaprağı için ödemekle yükümlü olduğu tutara ilişkin sorumluluğu, çek ne zamana kadar ibraz edilmezse sona erer?',
        {
            'A': 'Düzenleme tarihinden itibaren üç yıl içinde',
            'B': 'Bankaca hesap sahibine tesliminden itibaren üç yıl içinde',
            'C': 'Üzerinde yazılı baskı tarihinden itibaren on yıl içinde',
            'D': 'Üzerinde yazılı baskı tarihinden itibaren beş yıl içinde',
            'E': 'Düzenleme tarihinden itibaren beş yıl içinde',
        },
        'D',
        '5941 sayılı Kanun md. 3/9: çek, üzerinde yazılı BASKI TARİHİNDEN itibaren BEŞ YIL içinde ibraz edilmezse muhatap bankanın md. 3/3’e göre ödemekle yükümlü olduğu tutara ilişkin sorumluluğu sona erer. Süre düzenleme veya teslim tarihinden başlamaz.',
        ref='5941 sayılı Çek Kanunu md. 3',
    ),
    # düzey 3
    '0006': patch(
        "Bir hamil, vadesinde ödenmeyen bonoyu protesto ettirmeden doğrudan cirantalara başvurmuştur. Senette 'protestosuz' kaydı bulunmamaktadır. Buna göre aşağıdakilerden hangisi doğrudur?",
        {
            'A': 'Cirantalara başvuru için ödememe protestosu çekilmesi gerekir',
            'B': "Protesto ancak 'protestosuz' kaydı varsa gerekir",
            'C': 'Protesto eksikliği düzenleyene başvuruyu da engeller',
            'D': 'Protesto poliçeye özgüdür',
            'E': 'Protesto çekilmesi gerekmez; hamil müracaat hakkını doğrudan bütün cirantalara karşı kullanabilir',
        },
        'A',
        "TTK md. 713 ve 714: kabul etmeme veya ödememe, PROTESTO adı verilen resmî bir belgeyle belirlenir; hamilin cirantalara, düzenleyene ve diğer borçlulara müracaat hakkı protestonun çekilmesine bağlıdır. 'PROTESTOSUZ' kaydı bu külfeti kaldırır. Bono düzenleyeni asıl borçlu olduğundan ona başvuru için protesto gerekmez.",
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0007': patch(
        'Poliçe, bono ve çekin ortak yönleriyle ilgili, 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Üçünde de asıl borçlu, senedi düzenleyen kişidir',
            'B': 'Üçünde de geçersiz imza, öteki imzaları etkilemez',
            'C': 'Üçünde de düzenlenme tarihi zorunlu unsurdur',
            'D': 'Üçünde de aval verilebilir',
            'E': 'Üçü de emre yazılı olarak düzenlenebilir',
        },
        'A',
        'Yalnız BONODA düzenleyen, poliçeyi kabul eden gibi asıl borçludur (TTK md. 779/1). POLİÇEDE asıl borçlu, kabul eden MUHATAPTIR; düzenleyen kabul edilmemeden ve ödenmemeden sorumlu olur (md. 679). Çekte kabul yasak olduğundan muhatap banka da çek hamiline karşı kabulle borçlanmaz (md. 784); düzenleyen başvuru borçlusudur. Aval (md. 700, 778, 794), düzenlenme tarihi (md. 671, 776, 780) ve imzaların bağımsızlığı (md. 677, 778, 818) ortaktır.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 671, 677, 679, 700, 776, 778, 779, 780, 784, 785, 794, 818',
    ),
    # düzey 2
    '0008': patch(
        'Bono ile poliçe karşılaştırılmaktadır. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Bono iki taraflıdır: düzenleyen ve lehtar',
            'B': 'Bonoda düzenleyen bizzat ödeme vaadinde bulunur',
            'C': 'Bonoda muhatap bulunur ve düzenleyen muhataba havale verir',
            'D': 'Bono düzenleyeni poliçeyi kabul eden muhatap gibi sorumludur',
            'E': 'Poliçe üç taraflıdır: düzenleyen, muhatap ve lehtar',
        },
        'C',
        'TTK md. 776: bonoda MUHATAP YOKTUR; düzenleyen bizzat ödeme vaadinde bulunur ve senet iki taraflıdır. Havale ve muhatap POLİÇEYE (md. 671) ve çeke özgüdür.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0009': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, poliçede avalle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Aval, poliçe bedelinin bir kısmı için de verilebilir',
            'B': 'Aval şerhi, poliçeye bağlı alonj üzerine de yazılabilir',
            'C': 'Bedeli ödeyen aval veren, poliçeden doğan hakları kazanır',
            'D': 'Aval, poliçede imzası bulunan bir kişi tarafından da verilebilir',
            'E': 'Kimin için verildiği belirtilmeyen aval, lehtar için verilmiş sayılır',
        },
        'E',
        'TTK md. 701/4: aval şerhinde kimin için verildiği belirtilmemişse aval DÜZENLEYEN için verilmiş sayılır. Aval bedelin tamamı veya BİR KISMI için, üçüncü bir kişi ya da poliçede imzası bulunan biri tarafından verilebilir (md. 700); poliçeye veya alonja yazılır (md. 701/1). Ödeyen avalist, lehine aval verdiği kişiye ve ona karşı sorumlu olanlara karşı poliçeden doğan hakları kazanır (md. 702/3).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 700, 701, 702',
    ),
    # düzey 2
    '0010': patch(
        'Bir çekin düzenlenme yeri Ankara, ödeme yeri İzmir’dir. 6102 sayılı Türk Ticaret Kanunu’na göre, bu çek ne kadar süre içinde muhataba ibraz edilmelidir?',
        {
            'A': 'On gün',
            'B': 'Bir ay',
            'C': 'İki ay',
            'D': 'Üç ay',
            'E': 'Altı ay',
        },
        'B',
        'TTK md. 796/1: çek düzenlendiği yerde ödenecekse on gün, düzenlendiği yerden BAŞKA BİR YERDE ödenecekse BİR AY içinde ibraz edilmelidir. Süre, çekte yazılı düzenlenme tarihinin ertesi günü başlar (md. 796/3).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 796',
    ),
    # düzey 2
    '0011': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, vadesi geçmiş bir poliçenin cirosuyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Protesto süresinin geçmesinden sonraki ciro, temlik hükümlerini doğurur',
            'B': 'Tarihsiz ciro, aksi ispatlanmadıkça protesto süresi dolmadan yapılmış sayılır',
            'C': 'Vadenin geçmiş olması, poliçenin ciro edilmesine engel oluşturmaz',
            'D': 'Protestonun düzenlenmesinden sonraki ciro, temlik hükümlerini doğurur',
            'E': 'Protesto süresi içinde, protestodan önce yapılan ciro, temlik hükümlerini doğurur',
        },
        'E',
        'TTK md. 690/1: vadenin geçmesinden sonra yapılan ciro, KURAL OLARAK VADEDEN ÖNCEKİ cironun hükümlerini doğurur. Yalnız alacağın TEMLİKİ hükümlerini doğuran ciro, ödenmeme PROTESTOSUNDAN veya protesto SÜRESİNİN geçmesinden sonra yapılandır. Tarihsiz ciro, aksi sabit oluncaya kadar bu sürenin geçmesinden önce yapılmış sayılır (md. 690/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 690',
    ),
    # düzey 2
    '0012': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, bir poliçede vade aşağıdakilerden hangisi gibi gösterilirse poliçe batıl olur?',
        {
            'A': 'Yarısı 1 Mart, yarısı 1 Nisan 2027’de',
            'B': 'Görüldükten otuz gün sonra',
            'C': 'Görüldüğünde',
            'D': 'Düzenlenme gününden iki ay sonra',
            'E': '1 Mart 2027 gününde',
        },
        'A',
        'TTK md. 703/1: poliçe görüldüğünde, görüldükten veya düzenlenme gününden belirli bir süre sonra ya da belirli bir günde ödenmek üzere düzenlenebilir. Vadesi başka şekilde yazılan veya BİRBİRİNİ TAKİP EDEN ÇEŞİTLİ VADELERİ gösteren poliçeler BATILDIR (md. 703/2); taksitli vade bu nedenle geçersizdir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 703',
    ),
    # düzey 0
    '0013': patch(
        'Türkiye’de ödenecek bir çekte muhatap olarak, banka olmayan bir limited şirket gösterilmiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, bu senet aşağıdakilerden hangisinin hükmündedir?',
        {
            'A': 'Kefalet',
            'B': 'Çek',
            'C': 'Havale',
            'D': 'Bono',
            'E': 'Poliçe',
        },
        'C',
        'TTK md. 782/1: Türkiye’de ödenecek çeklerde muhatap ANCAK BİR BANKA olabilir. Diğer bir kişi üzerine düzenlenen çek yalnız HAVALE hükmündedir (md. 782/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 782',
    ),
    # düzey 0
    '0014': patch(
        'Kambiyo senedi bedelinin ödenmesini güvence altına alan kambiyo hukuku kurumu aşağıdakilerden hangisidir?',
        {
            'A': 'Kabul',
            'B': 'İbraz',
            'C': 'Aval',
            'D': 'Protesto',
            'E': 'Ciro',
        },
        'C',
        'TTK md. 700: poliçede bedelin ödenmesi, aval şerhiyle tamamen veya kısmen güvence altına alınabilir; AVAL bir kambiyo taahhüdüdür.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 1
    '0015': patch(
        'Bir poliçe muhataba ibraz edilmiş ancak muhatap kabulden kaçınmıştır. Buna göre hamilin izleyeceği yol aşağıdakilerden hangisidir?',
        {
            'A': 'Senedi geçersiz saymak',
            'B': 'Muhatabı kabule zorlamak için dava açmak',
            'C': 'Vadenin gelmesini beklemek dışında bir yol izlememek',
            'D': 'Protesto çekmeksizin doğrudan icra takibi başlatmak ve müracaat hakkını kullanmak',
            'E': 'Kabul etmeme protestosu çekerek müracaat hakkını kullanmak',
        },
        'E',
        'TTK md. 713 ve 714: muhatap kabulden kaçınırsa hamil KABUL ETMEME PROTESTOSU çekerek vadeden önce müracaat hakkını kullanabilir; muhatabı kabule zorlama imkânı yoktur.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 1
    '0016': patch(
        'Bir poliçede vade gösterilmemiştir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Vadeyi hamil dilediği gibi doldurur',
            'B': 'Poliçe geçersizdir',
            'C': 'Poliçe görüldüğünde ödenecek sayılır',
            'D': 'Vade muhatabın belirlediği tarihtir',
            'E': 'Poliçe bir yıl sonra ödenecek sayılır',
        },
        'C',
        'TTK md. 672: vadesi gösterilmemiş poliçe, GÖRÜLDÜĞÜNDE ödenecek poliçe sayılır.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 1
    '0017': patch(
        "Bir kambiyo senedinde 'protestosuz' kaydı bulunmaktadır. Buna göre aşağıdakilerden hangisi doğrudur?",
        {
            'A': 'Kayıt çeklere özgüdür',
            'B': 'Kayıt senedi geçersiz kılar',
            'C': "'Protestosuz' kaydı, hamilin cirantalara ve düzenleyene karşı müracaat hakkını ortadan kaldırır",
            'D': 'Hamil, müracaat hakkını kullanmak için protesto çekme külfetinden kurtulur',
            'E': 'Kayıt geçersizdir ve protesto yine gereklidir',
        },
        'D',
        "TTK md. 722: düzenleyen, ciranta veya aval veren, senede 'PROTESTOSUZ' ya da 'masrafsız' kaydını koyarak hamili protesto çekme külfetinden kurtarabilir; müracaat hakkı devam eder.",
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0018': patch(
        'Aval ve ciro ile ilgili aşağıdaki ifadelerden hangileri doğrudur? I. Aval veren, lehine aval verdiği kişi gibi sorumludur. II. Tahsil cirosu mülkiyeti devretmez. III. Beyaz ciro geçersizdir.',
        {
            'A': 'I, II ve III',
            'B': 'II ve III',
            'C': 'I ve II',
            'D': 'Yalnız I',
            'E': 'I ve III',
        },
        'C',
        'I doğrudur (TTK md. 702). II doğrudur (md. 688). III YANLIŞTIR: md. 683 uyarınca beyaz ciro geçerlidir ve yalnızca cirantanın imzasıyla yapılır.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0019': patch(
        'Bir poliçede ödeme yeri gösterilmemiştir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Ödeme yeri, poliçeyi düzenleyen kişinin yerleşim yeri olarak kabul edilir',
            'B': 'Poliçe geçersizdir',
            'C': 'Muhatabın adı yanında yazılı yer ödeme yeri sayılır',
            'D': 'Ödeme yeri mahkemece belirlenir',
            'E': 'Ödeme yeri hamilin yerleşim yeridir',
        },
        'C',
        'TTK md. 672: ödeme yeri gösterilmemiş poliçede, MUHATABIN ADI YANINDA yazılı olan yer ödeme yeri ve aynı zamanda muhatabın yerleşim yeri sayılır.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0020': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, poliçenin unsurlarıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Vadesi gösterilmeyen poliçenin görüldüğünde ödenmesi şart edilmiş sayılır',
            'B': 'Düzenlenme tarihi yazılmayan poliçe, ibraz gününde düzenlenmiş sayılır',
            'C': 'Muhatabın adını içermeyen senet poliçe sayılmaz',
            'D': 'Düzenlenme yeri yoksa düzenleyenin adı yanındaki yer esas alınır',
            'E': 'Türkçe yazılan senedin metninde “poliçe” kelimesi bulunmalıdır',
        },
        'B',
        'TTK md. 671-672: Kanun yalnız VADE, ÖDEME YERİ ve DÜZENLENME YERİ eksikliğini tamamlar. DÜZENLENME TARİHİ için böyle bir kural yoktur; tarihi içermeyen senet poliçe SAYILMAZ. “Poliçe” kelimesi ve muhatabın adı da tamamlanamayan unsurlardandır. Vadesi gösterilmeyen poliçe görüldüğünde ödenir (md. 672/2); düzenlenme yeri için düzenleyenin adı yanındaki yere bakılır (md. 672/4).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 671, 672',
    ),
    # düzey 3
    '0021': patch(
        'Bir bononun düzenleyeni (A) senetle borçlanmaya ehil değildir; ciranta (B)’nin imzası sahtedir; son ciranta (C)’nin imzası ise geçerlidir. Hamil, başvuru koşullarını yerine getirmiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, hamil bunlardan hangisine başvurabilir?',
        {
            'A': '(B) ve (C)’ye',
            'B': 'Hiçbirine',
            'C': 'Yalnız (A)’ya',
            'D': '(A) ve (C)’ye',
            'E': 'Yalnız (C)’ye',
        },
        'E',
        'TTK md. 677: senet, borçlanmaya ehil olmayanların imzasını veya SAHTE imzaları içerse bile DİĞER İMZALARIN GEÇERLİLİĞİ ETKİLENMEZ; hüküm bonoya da uygulanır (md. 778/2-d). Ehliyetsiz (A) ve imzası sahte olan (B) sorumlu tutulamaz. Geçerli imzasıyla (C) ödenmemeden sorumludur (md. 685/1, 778/1-a).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 677, 685, 778',
    ),
    # düzey 3
    '0022': patch(
        'Bir bonoyu (D) düzenlemiş; bono sırasıyla (K) ve (L) tarafından ciro edilmiştir. Süresinde protesto çeken hamil (H), önce (K)’ye başvurmuş ancak ödeme alamamıştır. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': '(H), ancak (D) iflas ederse (L)’ye başvurabilir',
            'B': '(H), bundan sonra yalnız (L)’ye başvurabilir',
            'C': '(H), hem (L)’ye hem de (D)’ye başvurabilir',
            'D': '(H), bundan sonra yalnız (D)’ye başvurabilir',
            'E': '(H), (K)’yi seçtiğinden başkasına başvuramaz',
        },
        'C',
        'TTK md. 724: düzenleyen, ciro eden ve aval verenler hamile karşı MÜTESELSİL borçludur; hamil bunlara borçlanma SIRASIYLA BAĞLI OLMAKSIZIN tek tek veya birlikte başvurabilir. Yalnız birine başvurmakla, ondan SONRA gelenlere karşı da haklarını kaybetmez (md. 724/4). Hükümler bonoya da uygulanır (md. 778/1-d).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 724, 778',
    ),
    # düzey 2
    '0023': patch(
        "Türk Ticaret Kanunu'na göre kambiyo senetleri ile ilgili aşağıdaki ifadelerden hangileri doğrudur? I. Poliçe, bono ve çek kambiyo senetleridir. II. Kambiyo senetleri kanunen emre yazılıdır. III. Konşimento da bir kambiyo senedidir.",
        {
            'A': 'II ve III',
            'B': 'I ve II',
            'C': 'Yalnız I',
            'D': 'I ve III',
            'E': 'I, II ve III',
        },
        'B',
        'I doğrudur (TTK md. 670 vd.). II doğrudur (md. 681, 824). III YANLIŞTIR: konşimento bir emtia senedidir; kambiyo senedi değildir.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 3
    '0024': patch(
        'Bir poliçede ödeme yeri ve düzenlenme yeri gösterilmemiştir; muhatabın adı yanında bir yer, düzenleyenin adı yanında da başka bir yer yazılıdır. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Ödeme yeri eksikliği poliçeyi geçersiz kılar; düzenlenme yeri eksikliği ise kanun gereği tamamlanabilir',
            'B': 'Eksik yerler muhatabın beyanına göre belirlenir',
            'C': 'Her iki eksiklik de poliçeyi geçersiz kılar',
            'D': 'Her iki yeri de hamil dilediği gibi doldurur',
            'E': 'Muhatabın adı yanındaki yer ödeme yeri, düzenleyenin adı yanındaki yer düzenlenme yeri sayılır',
        },
        'E',
        'TTK md. 672: ödeme yeri gösterilmeyen poliçede muhatabın adı yanında yazılı yer ödeme yeri ve aynı zamanda muhatabın yerleşim yeri sayılır. Düzenlenme yeri gösterilmeyen poliçe, düzenleyenin adı yanında yazılı yerde düzenlenmiş sayılır.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0025': patch(
        'Bir senedin çek sayılabilmesi için taşıması gereken unsurlar belirlenmektedir. Buna göre aşağıdakilerden hangisi çekin zorunlu unsurlarından biri değildir?',
        {
            'A': 'Senedin vadesini gösteren kayıt',
            'B': 'Kayıtsız ve şartsız belirli bir bedelin ödenmesi için havale',
            'C': 'Muhatap bankanın ticaret unvanı',
            'D': "Senet metninde 'çek' kelimesi",
            'E': 'Düzenlenme tarihi ve yeri ile düzenleyenin imzası',
        },
        'A',
        "TTK md. 780: çekin zorunlu unsurları arasında VADE YOKTUR; md. 795 uyarınca çek görüldüğünde ödenir ve aksine kayıtlar yazılmamış sayılır. Muhatabın BANKA olması ise md. 782'nin gereğidir.",
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 3
    '0026': patch(
        '(A), bir bonoya ciranta (C) lehine aval vermiştir. Sonradan (C)’nin imzasının sahte olduğu anlaşılmıştır. 6102 sayılı Türk Ticaret Kanunu’na göre, (A)’nın sorumluluğuyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Devam eder; ancak hamil, önce düzenleyeni takip etmek zorunda kalır',
            'B': 'Sona erer; sahte imza, senetteki bütün imzaları geçersiz kılar',
            'C': 'Devam eder; ancak aval bundan sonra düzenleyen için verilmiş sayılır',
            'D': 'Devam eder; aval, şekil noksanı dışındaki geçersizlikten etkilenmez',
            'E': 'Sona erer; aval, teminat altına aldığı borçla birlikte geçersiz olur',
        },
        'D',
        'TTK md. 702/2: aval verenin teminat altına aldığı borç, ŞEKLE AİT NOKSANDAN BAŞKA bir sebeple batıl olsa da avalistin taahhüdü GEÇERLİDİR. İmzanın sahte olması şekil noksanı değildir. Sahte imza diğer imzaları da etkilemez (md. 677). Hamil, borçlulara sıra gözetmeden başvurabilir (md. 724/2). Bu hükümler bonoya da uygulanır (md. 778).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 677, 702, 724, 778',
    ),
    # düzey 3
    '0027': patch(
        'Zamanaşımı nedeniyle poliçeden doğan hakkını kaybeden hamil, sebepsiz zenginleşmeye dayanmaktadır. 6102 sayılı Türk Ticaret Kanunu’na göre, bu istemle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Zenginleşmediğini ispat yükü, bunu iddia eden tarafa düşer',
            'B': 'Poliçeden doğan borcu düşmüş olan cirantaya karşı da ileri sürülebilir',
            'C': 'Poliçeyi kabul etmiş olan muhataba karşı ileri sürülebilir',
            'D': 'Hamilin zararına zenginleşilen tutarla sınırlı olarak ileri sürülebilir',
            'E': 'Poliçenin zamanaşımına uğramasından itibaren bir yılda zamanaşımına uğrar',
        },
        'B',
        'TTK md. 732/3: poliçeden doğan borcu düşmüş olan CİRANTAYA karşı sebepsiz zenginleşme istemi İLERİ SÜRÜLEMEZ. Düzenleyen ve kabul eden, hamilin zararına zenginleştikleri ölçüde borçlu kalır (md. 732/1). Süre, poliçenin zamanaşımına uğradığı tarihi izleyen tarihten itibaren BİR YILDIR; ispat yükü, zenginleşmediğini iddia edene düşer (md. 732/4).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 732',
    ),
    # düzey 2
    '0028': patch(
        'Üzerinde düzenleme tarihi olarak 15 Mart 2027 yazılı bir çek, 1 Şubat 2027’de ödenmek üzere muhatap bankaya ibraz edilmiştir. 6102 sayılı Türk Ticaret Kanunu ve 5941 sayılı Çek Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Çekte ileri tarih yazılması senedi geçersiz kılar',
            'B': 'Banka, karşılık yoksa karşılıksızdır işlemi yapar',
            'C': 'Çek, yazılı tarihe kadar bono hükmündedir',
            'D': 'Yazılı düzenleme tarihinden önce yapılan bu ibraz geçersizdir',
            'E': 'Çek görüldüğünde ödeneceğinden banka ibraz günü ödeme yapar',
        },
        'D',
        '5941 sayılı Kanun geçici md. 3/5: 31/12/2028 tarihine kadar, çekin üzerinde yazılı DÜZENLEME TARİHİNDEN ÖNCE ödenmek için muhatap bankaya ibrazı GEÇERSİZDİR. Bu özel hüküm, çekin ibraz günü ödeneceğini söyleyen TTK md. 795/2’nin uygulanmasını bu süre için engeller. İleri tarihli çek geçerlidir.',
        ref='5941 sayılı Çek Kanunu geçici md. 3; 6102 sayılı Türk Ticaret Kanunu md. 795',
    ),
    # düzey 2
    '0029': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, poliçeyi düzenleyenle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Poliçeyi üçüncü bir kişinin hesabına düzenleyebilir',
            'B': 'Ödenmeme hâlinde sorumlu olmayacağını şart edebilir',
            'C': 'Poliçeye “emre yazılı değildir” kaydını koyabilir',
            'D': 'Poliçeyi kendi emrine yazılı olarak düzenleyebilir',
            'E': 'Kabul edilmeme hâlinde sorumlu olmayacağını şart edebilir',
        },
        'B',
        'TTK md. 679: düzenleyen kabul edilmeme hâlinde sorumlu olmayacağını şart edebilir; ancak ÖDENMEMEDEN sorumlu olmayacağına ilişkin kayıt YAZILMAMIŞ SAYILIR. Poliçe düzenleyenin kendi emrine yazılabilir, kendi üzerine veya üçüncü bir kişi hesabına düzenlenebilir (md. 673). “Emre yazılı değildir” kaydı konulursa poliçe ancak alacağın temliki yoluyla devredilir (md. 681/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 673, 679, 681',
    ),
    # düzey 2
    '0030': patch(
        'Kambiyo senetlerinde protesto incelenmektedir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Cirantalara müracaat için kural olarak protesto gerekir',
            'B': 'Bono düzenleyenine başvuru için protesto gerekmez',
            'C': "'Protestosuz' kaydı protesto külfetini kaldırır",
            'D': 'Protesto, senedin geçerliliği için aranan bir şekil şartıdır',
            'E': 'Protesto kabul etmeme veya ödememenin resmî belgeyle tespitidir',
        },
        'D',
        'TTK md. 714 vd.: protesto senedin GEÇERLİLİK ŞARTI DEĞİLDİR; müracaat hakkının korunması için aranan bir işlemdir. Senedin geçerliliği zorunlu şekil unsurlarına bağlıdır.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0031': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, poliçede zamanaşımıyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Cirantaların birbirlerine karşı istemleri altı ayda zamanaşımına uğrar',
            'B': 'Zamanaşımından sonra düzenleyene karşı sebepsiz zenginleşme istemi ileri sürülebilir',
            'C': 'Hamilin cirantalara karşı istemleri, süresinde çekilen protesto tarihinden itibaren bir yılda zamanaşımına uğrar',
            'D': 'Zamanaşımını kesen işlem, ancak hakkında yapıldığı kişiye karşı hüküm ifade eder',
            'E': 'Kabul edene karşı istemler, vadeden itibaren on yılda zamanaşımına uğrar',
        },
        'E',
        'TTK md. 749: poliçeyi KABUL EDENE karşı istemler vadeden itibaren ÜÇ YIL geçmekle zamanaşımına uğrar; hamilin cirantalarla düzenleyene karşı istemlerinde süre bir yıl, cirantaların kendi aralarındaki istemlerinde altı aydır. Sebepsiz zenginleşme istemi md. 732’de, kesilmenin yalnız ilgili kişiye etkisi md. 751’de düzenlenmiştir. Çekte süreler farklıdır (md. 814).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 732, 749, 751',
    ),
    # düzey 2
    '0032': patch(
        'Poliçede kabul kurumu incelenmektedir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Kabul poliçe üzerine yazılır ve imzalanır',
            'B': 'Muhatap kabul ile poliçenin asıl borçlusu olur',
            'C': 'Kabul etmeme hâlinde protesto çekilebilir',
            'D': 'Çekte kabul yasaktır',
            'E': 'Kabulle birlikte düzenleyenin sorumluluğu sona erer',
        },
        'E',
        'TTK md. 698 ve 724: muhatap kabul ile asıl borçlu olur; ancak DÜZENLEYENİN sorumluluğu SONA ERMEZ, müracaat borçlusu olarak devam eder.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 0
    '0033': patch(
        'Vadesi 14 Nisan 2027 Çarşamba günü olan bir bono, ödeme gününde ibraz edilmiş ancak ödenmemiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, ödememe protestosu en geç hangi gün çekilmelidir? (Araya resmî tatil girmediği kabul edilecektir.)',
        {
            'A': '14 Nisan Çarşamba',
            'B': '15 Nisan Perşembe',
            'C': '16 Nisan Cuma',
            'D': '19 Nisan Pazartesi',
            'E': '21 Nisan Çarşamba',
        },
        'C',
        'TTK md. 714/3: belirli bir günde ödenecek senette ödememe protestosu, ödeme gününü izleyen İKİ İŞ GÜNÜ içinde çekilir; hüküm bonoya da uygulanır (md. 778/1-d). Ödeme günü 14 Nisan Çarşambadır; izleyen iki iş günü 15 Nisan Perşembe ve 16 NİSAN CUMADIR. Süre geçerse cirantalara karşı başvurma hakkı düşer (md. 730).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 714, 730, 778',
    ),
    # düzey 0
    '0034': patch(
        'Kabul etmeme veya ödememenin resmî bir belgeyle tespit edilmesi işlemi aşağıdakilerden hangisidir?',
        {
            'A': 'Kabul',
            'B': 'Aval',
            'C': 'Ciro',
            'D': 'Protesto',
            'E': 'Ödeme yasağı',
        },
        'D',
        'TTK md. 714: kabul etmeme veya ödememe, PROTESTO adı verilen resmî bir belgeyle belirlenir; müracaat hakkının korunması için gereklidir.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 1
    '0035': patch(
        'Bir bononun düzenleyeni ödeme yapmamıştır. Hamil düzenleyene başvurmak istemektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Düzenleyene başvuru için mahkeme kararı gerekir',
            'B': 'Bono düzenleyeni asıl borçlu olduğundan ona başvuru için protesto gerekmez',
            'C': 'Bono düzenleyeni, ancak cirantalar ödeme yapmazsa ikinci derecede sorumlu tutulur',
            'D': 'Düzenleyene başvuru için de protesto çekilmesi gerekir',
            'E': 'Düzenleyenin sorumluluğu vadeyle sona erer',
        },
        'B',
        'TTK md. 779: bono düzenleyeni poliçeyi KABUL EDEN MUHATAP gibi sorumludur; asıl borçlu olduğundan ona başvurmak için protesto çekilmesi gerekmez.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 1
    '0036': patch(
        'Türkçe düzenlenmiş bir ödeme vaadinin metninde ne “bono” ne de “emre yazılı senet” kelimesi bulunmaktadır; senet açıkça emre yazılı olarak da düzenlenmemiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, bu senetle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Senet, poliçe hükümlerine tabi bir poliçe sayılır',
            'B': 'Düzenleyenin adının yanında yazılı yer, bu eksikliği kanunen giderir',
            'C': 'Senet, zorunlu unsurlarından birini içermediği için bono sayılmaz',
            'D': 'Senet, çek hükümlerine tabi bir çek sayılır',
            'E': 'Öteki unsurları tamsa senet yine bono sayılır',
        },
        'C',
        'TTK md. 776/1-a ve 777: senet metninde “BONO” veya “EMRE YAZILI SENET” kelimesinin bulunması zorunludur. Bu unsur, eksikliği kanunen tamamlanan unsurlardan (vade, ödeme yeri, düzenlenme yeri) değildir; senet bono sayılmaz. Düzenleyenin adının yanındaki yer, yalnız gösterilmeyen DÜZENLENME YERİNİ tamamlar (md. 777/4). Senet açıkça EMRE YAZILI düzenlenmiş ve öteki unsurları tam olsaydı bono hükmünde olurdu (md. 830).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 776, 777, 830',
    ),
    # düzey 1
    '0037': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, poliçede cirantanın sorumluluğuyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Ciranta, poliçenin tekrar ciro edilmesini yasaklayabilir',
            'B': 'Ciranta, ödenmemeden sorumlu olmayacağını şart edemez',
            'C': 'Ciranta, kural olarak kabul edilmemeden de sorumludur',
            'D': 'Hamil, sıra gözetmeden dilediği cirantaya başvurabilir',
            'E': 'Ciroya konulan şart yazılmamış sayılır, ciro geçerli kalır',
        },
        'B',
        'TTK md. 685/1: AKSİ ŞART EDİLMEDİKÇE ciranta kabul edilmemeden ve ödenmemeden sorumludur; ciranta bu sorumluluğu ciroya koyacağı kayıtla KALDIRABİLİR. Ödenmemeden sorumsuzluk kaydının geçersizliği DÜZENLEYENE ilişkindir (md. 679). Ciranta yeniden ciroyu yasaklayabilir (md. 685/2). Cironun bağlandığı şart yazılmamış sayılır (md. 682/1). Hamil borçlulara sıra gözetmeden başvurabilir (md. 724/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 679, 682, 685, 724',
    ),
    # düzey 3
    '0038': patch(
        'Zamanaşımı ve müracaat ile ilgili aşağıdaki ifadelerden hangileri yanlıştır? I. Kabul edene karşı talepler vadeden itibaren üç yılda zamanaşımına uğrar. II. Protesto senedin geçerlilik şartıdır. III. Zamanaşımı dolsa da sebepsiz zenginleşme davası açılabilir. IV. Bono düzenleyenine başvuru için protesto gerekir.',
        {
            'A': 'Yalnız II',
            'B': 'I, II ve IV',
            'C': 'II ve III',
            'D': 'I ve III',
            'E': 'II ve IV',
        },
        'E',
        'II YANLIŞ: protesto geçerlilik şartı değil, müracaat hakkının korunması için gereken bir işlemdir. IV YANLIŞ: bono düzenleyeni asıl borçludur, ona başvuru için protesto gerekmez (TTK md. 779). I (md. 749) ve III (md. 732) doğrudur.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0039': patch(
        'Çek ile ilgili aşağıdaki ifadelerden hangileri doğrudur? I. Çek görüldüğünde ödenir. II. Çekte kabul yasaktır. III. Çekte muhatap herhangi bir tüzel kişi olabilir.',
        {
            'A': 'I ve II',
            'B': 'I ve III',
            'C': 'Yalnız I',
            'D': 'II ve III',
            'E': 'I, II ve III',
        },
        'A',
        'I doğrudur (TTK md. 795). II doğrudur (md. 784). III YANLIŞTIR: md. 782 uyarınca çekte muhatap ancak BANKA olabilir.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0040': patch(
        'Bir hamil, süresinde ibraz etmediği çekin bedelini cirantadan istemektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Çekte ibraz süresi bulunmadığından sorun doğmaz',
            'B': 'Müracaat hakkı düzenleyene karşı düşer, cirantalara karşı düşmez',
            'C': 'İbraz süresi geçtiğinde çek geçersiz olur',
            'D': 'İbraz süresi geçmiş olsa dahi hamilin cirantalara ve düzenleyene karşı müracaat hakkı devam eder',
            'E': 'Süresinde ibraz edilmeyen çekte hamilin cirantalara karşı müracaat hakkı düşer',
        },
        'E',
        'TTK md. 808: süresi içinde ibraz edilmeyen çekte hamilin cirantalara, düzenleyene ve diğer borçlulara karşı MÜRACAAT HAKKI DÜŞER. Çek geçersiz olmaz; sebepsiz zenginleşme ve temel ilişkiye dayanan talepler ayrıca değerlendirilir.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 3
    '0041': patch(
        'Bir bono, mal alım satımından doğan bir borç için düzenlenmiştir. Satış sözleşmesi sonradan geçersiz sayılmış; senedi ciro yoluyla devralan iyiniyetli hamil ödeme talep etmektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Hamil ancak temel ilişki geçerliyse ödeme talep edebilir',
            'B': "Temel ilişkiye dayanan def'i iyiniyetli hamile karşı ileri sürülemez",
            'C': "Borçlu, temel ilişkiye dayanan def'iyi hamilin iyiniyetli olup olmadığına bakılmaksızın herkese karşı ileri sürebilir",
            'D': 'Mücerretlik poliçeye özgüdür',
            'E': 'Temel ilişkinin geçersizliği senedi de geçersiz kılar',
        },
        'B',
        "Kambiyo senetleri MÜCERRET (soyut) senetlerdir; senetteki borç temel ilişkiden bağımsızdır. TTK md. 687: borçlu, temel ilişkiye dayanan kişisel def'ileri, hamil senedi devralırken bilerek borçlunun zararına hareket etmiş olmadıkça ileri süremez.",
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 3
    '0042': patch(
        'Üç kambiyo senedinin özellikleri şöyledir:\n\nI. Asıl borçlusu, onu kabul eden muhataptır.\nII. Düzenleyeni, poliçeyi kabul eden gibi sorumludur.\nIII. Üzerine yazılan kabul kaydı yazılmamış sayılır.\n\n6102 sayılı Türk Ticaret Kanunu’na göre, bu senetler sırasıyla aşağıdakilerden hangisidir?',
        {
            'A': 'Bono – çek – poliçe',
            'B': 'Poliçe – bono – çek',
            'C': 'Bono – poliçe – çek',
            'D': 'Poliçe – çek – bono',
            'E': 'Çek – bono – poliçe',
        },
        'B',
        'I POLİÇEDİR: muhatap, kabul ile vadede ödeme borcu altına girer ve asıl borçlu olur (TTK md. 698). II BONODUR: düzenleyen, tıpkı poliçeyi kabul eden gibi sorumludur (md. 779/1). III ÇEKTİR: çek hakkında kabul işlemi yapılamaz; yazılmış kabul kaydı yazılmamış sayılır (md. 784).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 698, 779, 784',
    ),
    # düzey 3
    '0043': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, bir bonoyu düzenleyen kişinin sorumluluğu aşağıdakilerden hangisinin sorumluluğuyla aynıdır?',
        {
            'A': 'Poliçeyi ciro edenin',
            'B': 'Poliçeyi düzenleyenin',
            'C': 'Çeki düzenleyenin',
            'D': 'Çeki ciro edenin',
            'E': 'Poliçeyi kabul edenin',
        },
        'E',
        'TTK md. 779/1: bonoyu düzenleyen kişi, tıpkı bir POLİÇEYİ KABUL EDEN gibi sorumludur; yani asıl borçludur. Bu nedenle ona karşı istem vadeden itibaren üç yılda zamanaşımına uğrar (md. 749/1, 778/1-h). Poliçeyi veya çeki düzenleyen ile cirantalar ise başvuru borçlusudur.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 749, 778, 779',
    ),
    # düzey 2
    '0044': patch(
        'Bir senedin bono sayılabilmesi için taşıması gereken unsurlar belirlenmektedir. Buna göre aşağıdakilerden hangisi bononun zorunlu unsurlarından biri değildir?',
        {
            'A': 'Ödemeyi yapacak kişi olan muhatabın adı',
            'B': 'Kayıtsız ve şartsız belirli bir bedeli ödemek vaadi',
            'C': 'Kime veya kimin emrine ödenecekse onun adı',
            'D': 'Düzenlenme tarihi ile düzenleyenin imzası',
            'E': 'Senet metninde “bono” veya “emre yazılı senet” kelimesi',
        },
        'A',
        'TTK md. 776: bononun unsurları “bono” veya “emre yazılı senet” kelimesi, kayıtsız şartsız ödeme vaadi, vade, ödeme yeri, lehtar, düzenlenme tarihi ve yeri ile düzenleyenin imzasıdır. Bonoda MUHATAP YOKTUR; ödeme vaadinde bulunan düzenleyenin kendisidir. Muhatap poliçe ve çekte bulunur.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 776',
    ),
    # düzey 3
    '0045': patch(
        'Bir çek, düzenlendiği yerde ödenecek biçimde düzenlenmiştir. Hamil çeki düzenlenme tarihinden 20 gün sonra bankaya ibraz etmiştir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'On günlük ibraz süresi geçtiğinden müracaat hakkı düşer',
            'B': 'Süre geçse de müracaat hakkı devam eder',
            'C': 'İbraz süresi bir ay olduğundan ibraz süresindedir',
            'D': 'Çekte ibraz süresi öngörülmemiştir',
            'E': 'Çekte ibraz süresi yurt dışında düzenlenip yurt içinde ödenecek çeklere özgüdür',
        },
        'A',
        'TTK md. 796: bir çek düzenlendiği yerde ödenecekse ON GÜN, düzenlendiği yerden başka bir yerde ödenecekse BİR AY içinde muhataba ibraz edilmelidir. Süresinde ibraz edilmeyen çekte hamilin cirantalara ve düzenleyene karşı MÜRACAAT HAKKI düşer (md. 808).',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0046': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, “bedeli teminattır” kaydıyla yapılan bir poliçe cirosuyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Borçlu, cirantaya ait kişisel def’ileri kural olarak hamile yöneltemez',
            'B': 'Hamil, vadede poliçeyi ödenmek üzere ibraz edebilir',
            'C': 'Hamil, poliçeden doğan bütün hakları kullanabilir',
            'D': 'Hamil, poliçeyi temlik cirosuyla başkasına devredebilir',
            'E': 'Bu kayıt, cironun rehin cirosu olduğunu gösterir',
        },
        'D',
        'TTK md. 689/1: “bedeli teminattır” kaydı REHİN cirosunu gösterir. Hamil poliçeden doğan bütün hakları kullanabilir ve poliçeyi ödeme için ibraz edebilir; ancak yapacağı ciro yalnız TAHSİL CİROSU hükmündedir, bu nedenle poliçeyi TEMLİK EDEMEZ. Borçlular, ciranta ile ilişkilerine dayanan def’ileri hamile karşı kural olarak ileri süremez; hamilin bile bile borçlunun zararına hareket etmesi istisnadır (md. 689/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 689',
    ),
    # düzey 3
    '0047': patch(
        'Bir bonoda vade 1 Haziran’dır. Hamil, bonoyu düzenleyene karşı istemini ne kadar süreyle ileri sürebileceğini araştırmaktadır. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Düzenleyene karşı istemler vadeden itibaren bir yılda zamanaşımına uğrar',
            'B': 'Düzenleyene karşı istemler vadeden itibaren üç yılda zamanaşımına uğrar',
            'C': 'Düzenleyene karşı istemler zamanaşımına uğramaz',
            'D': 'Düzenleyene karşı istemler vadeden itibaren altı ayda zamanaşımına uğrar',
            'E': 'Düzenleyene karşı istemler vadeden itibaren on yılda zamanaşımına uğrar',
        },
        'B',
        'TTK md. 779/1: bonoyu DÜZENLEYEN, poliçeyi KABUL EDEN gibi sorumludur. Kabul edene karşı istemler vadeden itibaren ÜÇ YILDA zamanaşımına uğrar (md. 749/1; bonoya md. 778 yoluyla uygulanır). Hamilin cirantalara karşı istemlerinde süre bir yıl, cirantaların kendi aralarındaki istemlerinde altı aydır.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 749, 778, 779',
    ),
    # düzey 2
    '0048': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, Türkiye’de düzenlenip ödenecek bir çekle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Çekte ödeme gününe ilişkin vade kaydı yazılmamış sayılır',
            'B': 'Çekte muhatap olarak ancak bir banka gösterilebilir',
            'C': 'Çek üzerine yazılan kabul kaydı yazılmamış sayılır',
            'D': 'Muhatapta karşılığı bulunmayan senet, çek sayılmaz',
            'E': 'İbraz süresi, düzenlenme tarihinin ertesi günü başlar',
        },
        'D',
        'TTK md. 783/1: çek düzenlemek için muhatapta karşılık bulunması gerekir; ancak buna uyulmaması senedin ÇEK OLARAK GEÇERLİLİĞİNİ ETKİLEMEZ. Muhatap ancak bir banka olabilir (md. 782/1). Kabul kaydı yazılmamış sayılır (md. 784). Çek görüldüğünde ödenir; buna aykırı kayıt yazılmamış sayılır (md. 795/1). İbraz süreleri düzenlenme tarihinin ertesi günü başlar (md. 796/3).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 782, 783, 784, 795, 796',
    ),
    # düzey 2
    '0049': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, poliçede “protestosuz” kaydı ve ödememe hâlinde yapılacak ihbarla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Kaydı bir ciranta yazmışsa, kayıt yalnız onun hakkında geçerli olur',
            'B': 'Hamil, ödememeyi dört iş günü içinde kendi cirantasına ihbar eder',
            'C': 'Bu kayıt, hamili poliçeyi süresinde ibraz etme yükümünden de kurtarır',
            'D': 'Ciranta, aldığı ihbarı iki iş günü içinde kendi cirantasına iletir',
            'E': 'Kaydı düzenleyen yazmışsa, kayıt bütün borçlular hakkında geçerli olur',
        },
        'C',
        'TTK md. 722/2: “protestosuz” veya “gidersiz” kaydı hamili yalnız PROTESTO düzenlemekten kurtarır; poliçeyi SÜRESİNDE İBRAZ etme ve gereken İHBARLARI yapma yükümü DEVAM EDER. Kaydı düzenleyen yazmışsa herkes, ciranta veya avalist yazmışsa yalnız o kişi hakkında geçerlidir (md. 722/3). İhbar süresi hamil için dört, cirantalar için iki iş günüdür (md. 723/1-2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 722, 723',
    ),
    # düzey 2
    '0050': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, bononun mücerretliğiyle (soyutluğuyla) ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Bononun geçerliliği, borcun sebebinin senette yazılı olmasına bağlıdır',
            'B': 'Düzenleyen, temel ilişkiden doğan def’iyi lehtara karşı ileri sürebilir',
            'C': 'Bonodaki ödeme vaadi kayıtsız ve şartsız olmalıdır',
            'D': 'Temel ilişkinin geçersizliği, bonoyu kendiliğinden hükümsüz kılmaz',
            'E': 'İyiniyetli hamile karşı temel ilişkiden doğan def’i ileri sürülemez',
        },
        'A',
        'Bono MÜCERRET bir senettir: borcun SEBEBİ, TTK md. 776’da sayılan zorunlu unsurlar arasında DEĞİLDİR ve temel ilişkinin geçersizliği senedi kendiliğinden hükümsüz kılmaz. Ödeme vaadi kayıtsız ve şartsız olmalıdır (md. 776/1-b). Temel ilişkiden doğan def’i, ilişkinin tarafı olan lehtara karşı ileri sürülebilir; bile bile borçlunun zararına hareket etmemiş hamile karşı ileri sürülemez (md. 687, 778, 825).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 687, 776, 778, 825',
    ),
    # düzey 2
    '0051': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, poliçenin cirosuyla ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Tahsil cirosuyla poliçenin mülkiyeti ciro edilene geçer',
            'B': 'Beyaz ciro, cirantanın yalnız imzasından ibaret olabilir',
            'C': 'Rehin cirosu, senedin teminat olarak verildiğini gösterir',
            'D': 'Ciro, poliçenin veya poliçeye bağlı alonjun üzerine yazılır',
            'E': 'Temlik cirosu mülkiyeti devreder',
        },
        'A',
        'TTK md. 688: tahsil cirosunda hamil poliçeden doğan bütün hakları kullanabilir ancak MÜLKİYET GEÇMEZ; poliçeyi yalnız yeni bir tahsil cirosuyla ciro edebilir. Ciro poliçe veya alonj üzerine yazılır; beyaz ciro cirantanın yalnız imzasından ibaret olabilir ve ARKA YÜZE ya da alonja yazılması gerekir (md. 683). Rehin cirosu md. 689’dadır.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 683, 688, 689',
    ),
    # düzey 2
    '0052': patch(
        'Bir çek düzenlenip lehtara verildikten sonra, ibraz süresi içinde düzenleyen ölmüştür. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Çekin ibraz süresi, mirasın kabulüne kadar durur',
            'B': 'Çek, düzenleyenin ölümüyle geçersiz hâle gelir',
            'C': 'Düzenleyenin ölümü, çekin geçerliliğini etkilemez',
            'D': 'Çek, ancak mirasçıların onayıyla ödenebilir',
            'E': 'Çek, yalnız düzenleyenin mirasçılarına karşı havale sayılır',
        },
        'C',
        'TTK md. 800: çekin TEDAVÜLE ÇIKARILMASINDAN SONRA düzenleyenin ÖLÜMÜ, medenî haklarını kullanma ehliyetini kaybetmesi veya İFLASI çekin geçerliliğini ETKİLEMEZ. İbraz süresi de bu nedenle durmaz.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 800',
    ),
    # düzey 0
    '0053': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, düzenleyenin kayıtsız ve şartsız belirli bir bedeli ödeme vaadini içeren kambiyo senedi aşağıdakilerden hangisidir?',
        {
            'A': 'Bono',
            'B': 'Çek',
            'C': 'Varant',
            'D': 'Emre yazılı havale',
            'E': 'Poliçe',
        },
        'A',
        'TTK md. 776/1-b: BONO, düzenleyenin kayıtsız ve şartsız belirli bir bedeli ödeme VAADİNİ içerir. Poliçe (md. 671) ve çek (md. 780) ise muhataba yönelik bir HAVALE içerir. Varant emtiayla ilgili bir senettir (md. 832 vd.); emre yazılı havale de vaat değil, havaledir (md. 826).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 671, 776, 780, 826, 832',
    ),
    # düzey 0
    '0054': patch(
        'Bir kambiyo senedinin ciro ve teslimle devredilmesini sağlayan özelliği aşağıdakilerden hangisidir?',
        {
            'A': 'Şekle bağlı olması',
            'B': 'Kanunen emre yazılı olması',
            'C': 'Mücerret olması',
            'D': 'Hamiline yazılı olması',
            'E': 'Nama yazılı olması',
        },
        'B',
        'TTK md. 681 ve 824: kambiyo senetleri KANUNEN EMRE YAZILIDIR; bu nedenle ayrıca emre kaydı aranmaksızın ciro ve teslimle devredilir.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 1
    '0055': patch(
        "Bir çekin üzerine 'kabul edilmiştir' şerhi düşülmüştür. Buna göre aşağıdakilerden hangisi doğrudur?",
        {
            'A': 'Şerh geçerlidir ve banka asıl borçlu olur',
            'B': 'Şerh çeki bonoya dönüştürür',
            'C': 'Şerh çeki geçersiz kılar',
            'D': 'Çekte kabul yasak olduğundan şerh yazılmamış sayılır',
            'E': 'Kabul şerhi, muhatap bankanın ayrıca yazılı onay vermesi hâlinde geçerli olur',
        },
        'D',
        'TTK md. 784: çekte KABUL YASAKTIR; çek üzerine yazılan kabul şerhi YAZILMAMIŞ sayılır. Banka kabul yoluyla asıl borçlu hâline gelmez.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 1
    '0056': patch(
        'Lehtar satılan malı teslim etmemiştir. (H), bunu bilerek ve düzenleyen (D)’yi bu savunmadan yoksun bırakmak amacıyla bonoyu lehtardan ciroyla devralmıştır. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': '(D), malın teslim edilmediğini (H)’ye karşı da ileri sürebilir',
            'B': '(D), malın teslim edilmediğini yalnız lehtara karşı ileri sürebilir',
            'C': '(D), bonoyu (H)’ye ödedikten sonra lehtara karşı def’i hakkı kazanır',
            'D': '(D), bu def’iyi ancak bononun iptaline karar verilmişse ileri sürebilir',
            'E': '(D), (H)’ye karşı yalnız senet metninden anlaşılan def’ileri ileri sürebilir',
        },
        'A',
        'TTK md. 687/1: önceki hamille doğrudan ilişkiye dayanan KİŞİSEL def’iler hamile karşı ileri sürülemez; MEĞERKİ hamil, senedi iktisap ederken BİLE BİLE BORÇLUNUN ZARARINA hareket etmiş olsun. (H) bu istisnaya girer; (D) malın teslim edilmediğini ona karşı da ileri sürebilir. Hüküm bonoya da uygulanır (md. 778/1-a).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 687, 778',
    ),
    # düzey 2
    '0057': patch(
        'Kambiyo senetleri ile ilgili aşağıdaki ifadelerden hangileri doğrudur? I. Kambiyo senetleri kanunen emre yazılıdır. II. Kambiyo senetleri mücerret senetlerdir. III. Çekte vade gösterilebilir.',
        {
            'A': 'I, II ve III',
            'B': 'I ve III',
            'C': 'I ve II',
            'D': 'II ve III',
            'E': 'Yalnız I',
        },
        'C',
        'I doğrudur (TTK md. 681, 824). II doğrudur. III YANLIŞTIR: md. 795 uyarınca çek görüldüğünde ödenir; aksine kayıtlar yazılmamış sayılır.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 3
    '0058': patch(
        'Kambiyo senetleri ile ilgili aşağıdaki ifadelerden hangileri yanlıştır? I. Bonoda muhatap bulunur. II. Çekte muhatap ancak banka olabilir. III. İmzaların bağımsızlığı ilkesi geçerlidir. IV. Vadesi gösterilmeyen poliçe geçersizdir.',
        {
            'A': 'I ve II',
            'B': 'Yalnız I',
            'C': 'I, III ve IV',
            'D': 'I ve IV',
            'E': 'II ve III',
        },
        'D',
        'I YANLIŞ: bonoda muhatap yoktur (TTK md. 776). IV YANLIŞ: vadesi gösterilmeyen poliçe görüldüğünde ödenecek sayılır (md. 672). II (md. 782) ve III (md. 677) doğrudur.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0059': patch(
        'Belirli bir günde ödenecek bir poliçeye düzenleyen, bedele ek olarak faiz şartı koymuştur. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Faiz şartı, muhatap poliçeyi kabul ederse geçerli olur',
            'B': 'Faiz şartı yazılmamış sayılır; poliçe geçerli kalır',
            'C': 'Faiz, poliçenin düzenlenme gününden itibaren işler',
            'D': 'Faiz şartı, poliçeyi tümüyle geçersiz hâle getirir',
            'E': 'Faiz, poliçenin vadesinden itibaren işlemeye başlar',
        },
        'B',
        'TTK md. 675/1: faiz şartı ancak GÖRÜLDÜĞÜNDE veya GÖRÜLDÜĞÜNDEN BELİRLİ BİR SÜRE SONRA ödenecek poliçelere konulabilir; DİĞER poliçelerde faiz şartı YAZILMAMIŞ SAYILIR. Belirli günde ödenecek poliçede şart hüküm doğurmaz, poliçe ise geçerliliğini korur. Geçerli faiz şartında oran gösterilir ve başka gün belirtilmemişse faiz düzenlenme gününden işler (md. 675/2-3).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 675',
    ),
    # düzey 3
    '0060': patch(
        'Kambiyo senetleri ile ilgili aşağıdaki ifadelerden hangileri yanlıştır? I. Kambiyo senetleri poliçe, bono ve çektir. II. Aval veren, lehine aval verilenin borcu şekil noksanı dışında geçersiz olsa da sorumludur. III. Tahsil cirosu mülkiyeti devreder. IV. Çekte kabul mümkündür.',
        {
            'A': 'II ve III',
            'B': 'Yalnız III',
            'C': 'III ve IV',
            'D': 'I, III ve IV',
            'E': 'I ve II',
        },
        'C',
        'III YANLIŞ: tahsil cirosu mülkiyeti devretmez (TTK md. 688). IV YANLIŞ: md. 784 uyarınca çekte KABUL YASAKTIR. I (md. 670 vd.) ve II (md. 702) doğrudur.',
        '6102 sayili Turk Ticaret Kanunu',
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
    print(f"1 paket / {len(PATCHES)} soru ('Kambiyo Senetleri' yapisal kalibrasyon) iki repoda dogrulandi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
