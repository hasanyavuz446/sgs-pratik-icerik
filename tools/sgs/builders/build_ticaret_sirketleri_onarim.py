#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ticaret Sirketleri — YAPISAL kalibrasyon (kalip kok -> kural uygulamasi).

Hukuk ailesi yapisal kalibrasyon turu. Paketin 60 sorusunun TAMAMI yeniden
yazildi. tools/sgs/yapisal_pipeline.py ile uretildi.

Agustos yapisal kalibrasyonundaki olay tabanli 60 soru korunarak onarildi: genisletilmis ELEME_ISARETI olcutune gore 46 mutlak ifadeli sik ayni dogruluk degerini koruyacak bicimde yeniden yazildi; gerekce tasiyan 9 dogru sik kisaltildi. Kor ogrenci %36 -> %22.

IKI KAPI: §5 boy (beraberlik + oncul secicileri DAHIL) · §1 bilissel duzey
(60'lik pakette duzey 0 <=6, duzey 0+1 <=24, duzey 2 >=24, duzey 3 >=12).

Dayanak: 6102 sayili Turk Ticaret Kanunu (ticaret sirketlerine iliskin genel hukumler, kollektif, komandit, anonim ve limited sirket hukumleri); 6183 sayili Kanun md. 35
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
APP_ROOT = ROOT.parent / "smmm_sgs_pratik" / "assets"
RELATIVE_PATH = "content/ticaret_hukuku/ticaret_sirketleri.json"
STYLE_REF = 'SGS Ticaret Hukuku (gercek sinav yapisina kalibre: olay + kural uygulamasi)'
ONEK = "tic-sirket-gen-"


def patch(stem, options, answer, solution, ref='6102 sayili Turk Ticaret Kanunu'):
    return {
        "stem": stem, "options": options, "answer": answer, "solution": solution,
        "source": {"kind": "generated", "styleRef": STYLE_REF,
                   "legislationRef": ref},
        "validYear": 2026, "mockExamId": None,
    }


_PATCHES = {
    # düzey 2
    '0001': patch(
        'Kollektif şirket ile adi ortaklık karşılaştırılmaktadır. 6102 sayılı Türk Ticaret Kanunu ve 6098 sayılı Türk Borçlar Kanunu’na göre, aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Her ikisinde de ortakların müteselsil sorumluluğu söz konusu olabilir',
            'B': 'Her ikisi de sözleşmenin yapılmasıyla tüzel kişilik kazanır',
            'C': 'Kollektif şirket sözleşmesi yazılı şekle tabidir',
            'D': 'Her ikisine de kişisel emek, katılım payı olarak konulabilir',
            'E': 'Kollektif şirketin ortakları gerçek kişi olmalıdır',
        },
        'B',
        'Kollektif şirket ticaret siciline TESCİL ile tüzel kişilik kazanır (TTK md. 232); adi ortaklığın ise tüzel kişiliği YOKTUR. Kollektif şirket gerçek kişiler arasında kurulur (TTK md. 211) ve sözleşmesi yazılı şekle tabidir (md. 212). Emek, ikisine de konulabilir (TTK md. 127; TBK md. 621). Kollektif ortaklar müteselsilen sorumludur (TTK md. 236); adi ortaklar da aksi kararlaştırılmamışsa birlikte üstlendikleri borçlardan müteselsilen sorumludur (TBK md. 638).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 127, 211, 212, 232, 236; 6098 sayılı Türk Borçlar Kanunu md. 620, 621, 638',
    ),
    # düzey 3
    '0002': patch(
        'Bir kollektif şirketin alacaklısı, şirketten alacağını tahsil edemeyince doğrudan ortaklardan birinin kişisel malvarlığına başvurmak istemektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Alacaklı, şirketten tahsil edemediği alacağı için ortakların kişisel malvarlığına başvurabilir',
            'B': 'Alacaklı ortakların kişisel malvarlığına başvuramaz; şirkete gidebilir',
            'C': 'Alacaklı doğrudan ortağa başvurabilir; şirkete başvurma koşulu aranmaz',
            'D': 'Ortakların kişisel malvarlığına başvurabilmek için şirketin iflasına karar verilmiş olması dahi yeterli değildir',
            'E': 'Ortakların sorumluluğu koydukları sermaye ile sınırlıdır',
        },
        'A',
        'TTK md. 236-237: ortaklar şirket borçlarından MÜTESELSİLEN ve bütün malvarlığıyla sorumludur; ancak birinci derecede şirket sorumludur. Şirkete karşı yapılan icra takibi SEMERESİZ kalmış veya şirket herhangi bir sebeple SONA ERMİŞSE yalnız ortağa ya da ortakla birlikte şirkete karşı dava açılabilir ve takip yapılabilir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 236, 237',
    ),
    # düzey 2
    '0003': patch(
        'Bir girişimci, tek başına anonim şirket kurmak istemekte ancak en az beş kurucu gerektiğini düşünmektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Anonim şirket en az beş pay sahibiyle kurulabilir',
            'B': 'Anonim şirket en az iki pay sahibiyle kurulabilir',
            'C': 'Anonim şirket tek pay sahibiyle kurulabilir; tek pay sahipliği ticaret siciline tescil ve ilan edilir',
            'D': 'Tek pay sahipli anonim şirket kurulabilir; ancak bu durumun ticaret siciline tescil ve ilan edilmesi gerekmez',
            'E': 'Anonim şirket en az üç pay sahibiyle kurulabilir',
        },
        'C',
        'TTK md. 338: anonim şirket, bir veya daha fazla kurucunun varlığıyla kurulabilir. Pay sahibi sayısı BİRE düşerse ya da şirket tek pay sahibiyle kurulursa bu durum yönetim kurulunca ticaret siciline TESCİL ve İLAN ettirilir.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 3
    '0004': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi anonim şirket genel kurulunun devredilemez yetkilerinden biri değildir?',
        {
            'A': 'Önemli miktarda şirket varlığının toptan satışı',
            'B': 'Yönetim kurulu üyelerinin huzur hakkının belirlenmesi',
            'C': 'Yedek akçenin dağıtılacak kâra katılması',
            'D': 'Şirket yönetim teşkilatının belirlenmesi',
            'E': 'Yönetim kurulu üyelerinin ibrası',
        },
        'D',
        'TTK md. 375/1-b: şirket YÖNETİM TEŞKİLATININ BELİRLENMESİ yönetim kurulunun devredilemez görev ve yetkisidir. md. 408/2: yönetim kurulu üyelerinin seçimi, ücretleri ile huzur hakkı gibi haklarının belirlenmesi ve ibraları, yedek akçenin sermayeye veya dağıtılacak kâra katılması ile önemli miktarda şirket varlığının toptan satışı genel kurula aittir ve devredilemez.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 375, 408',
    ),
    # düzey 2
    '0005': patch(
        'Bir limited şirkete 52 ortak alınmak istenmektedir. Buna göre ortak sayısı bakımından aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Limited şirkette ortak sayısı bakımından herhangi bir üst sınır öngörülmemiştir',
            'B': 'Üst sınır tüzel kişi ortaklar için uygulanır, gerçek kişileri kapsamaz',
            'C': 'Limited şirkette ortak sayısı en çok yirmidir',
            'D': 'Limited şirkette ortak sayısı en çok yüzdür',
            'E': 'Limited şirkette ortak sayısı elliyi aşamaz; bu nedenle 52 ortakla kurulamaz',
        },
        'E',
        'TTK md. 574: limited şirketin ortak sayısı ELLİYİ AŞAMAZ. Alt sınır ise birdir; şirket tek ortakla da kurulabilir. Ortak sayısı bire düşerse durum ticaret siciline tescil ve ilan ettirilir.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 3
    '0006': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, limited şirkette esas sermaye payının devriyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Devir borcu doğuran ön sözleşmede noter onayı aranmaz',
            'B': 'Şirket sözleşmesiyle esas sermaye payının devri yasaklanabilir',
            'C': 'Devirler, şirketin tuttuğu pay defterine yazılır',
            'D': 'Devir sözleşmesinde tarafların imzaları noterce onanır',
            'E': 'Aksi öngörülmemişse devir, genel kurulun onayıyla geçerli olur',
        },
        'A',
        'TTK md. 595/1: esas sermaye payının devri VE DEVİR BORCUNU DOĞURAN işlemler yazılı şekilde yapılır ve tarafların imzaları NOTERCE ONANIR; bu nedenle devri vaat eden ön sözleşme de aynı şekle tabidir. Sözleşmede aksi öngörülmemişse genel kurul onayı şarttır (md. 595/2); devir şirket sözleşmesiyle yasaklanabilir (md. 595/4). Devirler pay defterine yazılır (md. 594).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 594, 595',
    ),
    # düzey 2
    '0007': patch(
        'Halka açık olmayan bir anonim şirket 1.000.000 TL sermayeyle kurulmaktadır. Payların tamamı nakden taahhüt edilmiş, ayrıca 200.000 TL çıkarma primi kararlaştırılmıştır. 6102 sayılı Türk Ticaret Kanunu’na göre, tescilden önce en az kaç TL ödenmelidir?',
        {
            'A': '200.000',
            'B': '250.000',
            'C': '300.000',
            'D': '450.000',
            'E': '1.200.000',
        },
        'D',
        'TTK md. 344/1: nakden taahhüt edilen payların itibarî değerlerinin en az YÜZDE YİRMİ BEŞİ tescilden önce, kalanı tescili izleyen yirmi dört ay içinde ödenir. ÇIKARMA PRİMLERİNİN ise TAMAMI tescilden önce ödenir. 1.000.000 × %25 = 250.000 TL; 250.000 + 200.000 = 450.000 TL.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 344',
    ),
    # düzey 2
    '0008': patch(
        'Birden fazla müdürü bulunan bir limited şirketin sözleşmesinde müdürlerin karar almasına ilişkin özel hüküm yoktur. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Müdürler, kararlarını çoğunlukla alır',
            'B': 'Oylarda eşitlik hâlinde konu, genel kurulun kararına bırakılır',
            'C': 'Genel kurula bırakılmayan yönetim işlerinde müdürler yetkilidir',
            'D': 'Müdürler kurulu başkanını genel kurul atar',
            'E': 'Müdürler kurulu başkanının şirket ortağı olması gerekmez',
        },
        'B',
        'TTK md. 624: birden fazla müdür varsa genel kurul bunlardan birini, ORTAK OLUP OLMADIĞINA BAKILMAKSIZIN müdürler kurulu başkanı olarak atar. Müdürler çoğunlukla karar alır; eşitlik hâlinde BAŞKANIN OYU ÜSTÜN sayılır. Şirket sözleşmesi farklı bir düzenleme öngörebilir. Kanunla veya sözleşmeyle genel kurula bırakılmayan yönetim konularında müdürler yetkilidir (md. 623/3).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 623, 624',
    ),
    # düzey 2
    '0009': patch(
        'Bir anonim şirkette yönetim kurulu üyesi olabilmek için pay sahibi olma koşulunun aranıp aranmadığı tartışılmaktadır. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Yönetim kurulu üyesinin pay sahibi olması ve ayrıca şirkete teminat göstermesi gerekir',
            'B': 'Yönetim kuruluna gerçek kişiler seçilebilir, tüzel kişiler seçilemez',
            'C': 'Yönetim kurulu üyeliği kurucu pay sahiplerine özgüdür',
            'D': 'Yönetim kurulu üyesi mutlaka pay sahibi olmalıdır',
            'E': 'Yönetim kurulu üyesinin pay sahibi olması gerekmez; tüzel kişiler de üye seçilebilir',
        },
        'E',
        'TTK md. 359: anonim şirketin yönetim kurulu bir veya daha fazla kişiden oluşur ve üyelerin PAY SAHİBİ OLMASI ŞART DEĞİLDİR. Tüzel kişiler de yönetim kuruluna üye seçilebilir; bu hâlde tüzel kişi adına yalnızca bir gerçek kişi tescil ve ilan edilir.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0010': patch(
        'Bir hukuk öğrencisi ticaret şirketlerinin türlerini ve niteliklerini karşılaştırmaktadır. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Limited şirket bir sermaye şirketidir',
            'B': "Kooperatifler de TTK'da ticaret şirketleri arasında sayılmıştır",
            'C': 'Sermayesi paylara bölünmüş komandit şirket bir şahıs şirketidir',
            'D': 'Anonim şirket bir sermaye şirketidir',
            'E': 'Kollektif şirket bir şahıs şirketidir',
        },
        'C',
        'TTK md. 124/2: kollektif ile komandit şirket ŞAHIS; anonim, limited ve SERMAYESİ PAYLARA BÖLÜNMÜŞ KOMANDİT şirket SERMAYE şirketi sayılır. Sıradan komandit şahıs şirketiyken, sermayesi paylara bölünmüş komandit sermaye şirketidir.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0011': patch(
        'I. Kollektif şirket\nII. Adi komandit şirket\nIII. Sermayesi paylara bölünmüş komandit şirket\nIV. Limited şirket\n\n6102 sayılı Türk Ticaret Kanunu’na göre, yukarıdaki şirketlerden hangilerinde en az bir ortağın şirket borçlarından sorumluluğu alacaklılara karşı sınırlandırılmamıştır?',
        {
            'A': 'Yalnız I',
            'B': 'I ve II',
            'C': 'II ve IV',
            'D': 'I, II ve IV',
            'E': 'I, II ve III',
        },
        'E',
        'TTK: KOLLEKTİF şirkette hiçbir ortağın (md. 211), KOMANDİT şirkette komanditelerin (md. 304), SERMAYESİ PAYLARA BÖLÜNMÜŞ KOMANDİT şirkette ise bir veya birkaç ortağın (md. 564) sorumluluğu sınırlandırılmamıştır. LİMİTED şirket ortakları şirket borçlarından sorumlu değildir (md. 573/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 211, 304, 564, 573',
    ),
    # düzey 3
    '0012': patch(
        'Ortakların sorumluluğu ile ilgili aşağıdaki ifadelerden hangileri yanlıştır? I. Kollektif şirkette ortakların sorumluluğu sınırsız ve müteselsildir. II. Anonim şirkette pay sahibi şirket borçlarından kişisel olarak sorumludur. III. Komanditer ortağın sorumluluğu koyduğu sermaye ile sınırlıdır. IV. Limited şirket ortakları kamu borcundan sermaye payları oranında sorumludur.',
        {
            'A': 'II ve IV',
            'B': 'Yalnız II',
            'C': 'I, II ve IV',
            'D': 'II ve III',
            'E': 'I ve II',
        },
        'B',
        'II YANLIŞ: TTK md. 329/2 uyarınca pay sahibi yalnızca taahhüt ettiği sermaye payı ile ve şirkete karşı sorumludur. I (md. 236-237), III (md. 304) ve IV (6183 md. 35) doğrudur.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0013': patch(
        'Ticaret şirketlerinde yapısal değişiklikler ile ilgili aşağıdaki ifadelerden hangileri doğrudur? I. Birleşme devralma veya yeni kuruluş şeklinde olabilir. II. Tür değiştiren şirket eskisinin devamıdır. III. Birleşmede devrolunan şirket tasfiye edilir.',
        {
            'A': 'I ve II',
            'B': 'Yalnız I',
            'C': 'I, II ve III',
            'D': 'I ve III',
            'E': 'II ve III',
        },
        'A',
        'I doğrudur (TTK md. 136). II doğrudur (md. 180). III YANLIŞTIR: birleşmede devrolunan şirket TASFİYESİZ sona erer; malvarlığı külli halefiyetle devralana geçer.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 0
    '0014': patch(
        'Bir yatırımcı, sorumluluğu koyduğu sermaye ile sınırlı olacak biçimde komandit şirkete girmek istemektedir. Buna göre bu ortağın sıfatı aşağıdakilerden hangisidir?',
        {
            'A': 'İmtiyazlı ortak',
            'B': 'Kollektif ortak',
            'C': 'Kurucu ortak',
            'D': 'Komanditer ortak',
            'E': 'Komandite ortak',
        },
        'D',
        "TTK md. 304: komandit şirkette sorumluluğu belirli bir sermaye ile sınırlandırılmış ortak KOMANDİTER, sorumluluğu sınırlandırılmamış ortak ise KOMANDİTE'dir.",
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 0
    '0015': patch(
        'Ticaret şirketlerinin tüzel kişilik kazandığı an aşağıdakilerden hangisidir?',
        {
            'A': 'Şirket sözleşmesinin imzalandığı an',
            'B': 'Sermayenin tamamının ödendiği an',
            'C': 'Ticaret siciline tescil edildikleri an',
            'D': 'İlk genel kurulun toplandığı an',
            'E': 'Vergi dairesine kayıt yaptırıldığı an',
        },
        'C',
        'Ticaret şirketleri ticaret siciline TESCİL ile tüzel kişilik kazanır (TTK md. 355 ve ilgili hükümler). Sözleşmenin imzalanması, sermayenin ödenmesi ya da vergi kaydı tek başına tüzel kişilik doğurmaz.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 1
    '0016': patch(
        'Sermayesi 1.000.000 TL olan bir limited şirkette (A)’nın payı 300.000 TL’dir; (A) payının tamamını ödemiştir ve müdür değildir. Şirketin 500.000 TL’lik vergi borcu şirketten tahsil edilememiştir. 6183 sayılı Kanun’a göre, (A) ortak sıfatıyla bu borcun ne kadarından sorumludur?',
        {
            'A': '150.000 TL',
            'B': '200.000 TL',
            'C': '300.000 TL',
            'D': '500.000 TL',
            'E': 'Sorumlu değildir',
        },
        'A',
        '6183 sayılı Kanun md. 35: limited şirket ortakları, şirketten tamamen veya kısmen tahsil edilemeyen amme alacağından SERMAYE HİSSELERİ ORANINDA doğrudan doğruya sorumludur. (A)’nın payı 300.000 / 1.000.000 = %30’dur; 500.000 × %30 = 150.000 TL. Sermaye borcunun ödenmiş olması bu sorumluluğu kaldırmaz.',
        ref='6183 sayılı Amme Alacaklarının Tahsil Usulü Hakkında Kanun md. 35',
    ),
    # düzey 1
    '0017': patch(
        'Bir kollektif şirket limited şirkete dönüşmüştür. 6102 sayılı Türk Ticaret Kanunu’na göre, ortakların, tür değiştirme kararının ilanından önce doğmuş ve muaccel olmuş şirket borçlarından kişisel sorumluluğuyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Taahhüt edilen esas sermaye payının tutarıyla sınırlı hâle gelir',
            'B': 'Yeni türdeki şirketin iflasına karar verilirse yeniden doğar',
            'C': 'Tür değiştirmenin tesciliyle birlikte kendiliğinden sona erer',
            'D': 'Devam eder; istemler ilandan itibaren üç yılda zamanaşımına uğrar',
            'E': 'Devam eder; istemler ilandan itibaren on yılda zamanaşımına uğrar',
        },
        'D',
        'TTK md. 190, tür değiştirmede ortakların kişisel sorumluluğu için md. 158’e yollama yapar. Buna göre önceden sorumlu olan ortakların, kararın ilanından ÖNCE doğmuş borçlardan sorumluluğu DEVAM EDER; istemler ilan tarihinden itibaren ÜÇ YIL geçince zamanaşımına uğrar. Alacak ilandan sonra muaccel olursa süre muacceliyetten başlar.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 158, 190',
    ),
    # düzey 2
    '0018': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, bir anonim şirketin esas sözleşmesine konulan aşağıdaki hükümlerden hangisi geçersizdir?',
        {
            'A': 'Genel kurulun, şirket merkezinden başka bir yerde toplanması',
            'B': 'Yıllık kâr üzerinde tasarrufa yönetim kurulunun karar vermesi',
            'C': 'Yönetimin, iç yönergeyle kısmen üçüncü bir kişiye devredilebilmesi',
            'D': 'Yönetim kurulu başkanının genel kurulca seçilmesi',
            'E': 'Genel kurula çağrı istemi hakkının yüzde beş paya da tanınması',
        },
        'B',
        'TTK md. 408/2-d: YILLIK KÂR ÜZERİNDE TASARRUF ve kâr paylarının belirlenmesi genel kurulun DEVREDİLEMEZ yetkisidir; esas sözleşmeyle yönetim kuruluna bırakılamaz. Diğerlerine Kanun izin verir: başkanın genel kurulca seçilmesi (md. 366/1), yönetimin iç yönergeyle devri (md. 367/1), farklı toplantı yeri (md. 409/3) ve çağrı hakkının daha az paya sahip olanlara tanınması (md. 411/1).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 366, 367, 408, 409, 411',
    ),
    # düzey 2
    '0019': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi hem anonim hem limited şirket için doğrudur?',
        {
            'A': 'Ortak sayısı elliyi aşamaz',
            'B': 'Payın devri için imzaların noterce onaylanması gerekir',
            'C': 'Yönetim kurulu tarafından yönetilir',
            'D': 'En az sermaye tutarı elli bin Türk lirasıdır',
            'E': 'Tek kişi tarafından da kurulabilir',
        },
        'E',
        'TTK: anonim şirket bir veya daha fazla kurucuyla (md. 338), limited şirket bir veya daha çok kişiyle (md. 573) KURULABİLİR. Elli ortak sınırı (md. 574) ve pay devrinde noter onayı (md. 595) limited şirkete, yönetim kurulu (md. 359) anonim şirkete özgüdür. En az sermaye, 7887 sayılı Cumhurbaşkanı Kararı’yla LİMİTED şirkette 50.000 TL, ANONİM şirkette 250.000 TL’dir; kayıtlı sermaye sistemindeki halka açık olmayan anonim şirkette başlangıç sermayesi en az 500.000 TL’dir (md. 332, 580).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 332, 338, 359, 573, 574, 580, 595; 7887 sayılı Cumhurbaşkanı Kararı',
    ),
    # düzey 3
    '0020': patch(
        'Ticaret şirketlerinde organlar ve sorumluluk ile ilgili aşağıdaki ifadelerden hangileri yanlıştır? I. Anonim şirkette denetçi zorunlu bir organdır. II. Limited şirket müdür veya müdürlerce yönetilir. III. Anonim şirkette pay sahibi şirket borçlarından kişisel olarak sorumludur. IV. Genel kurulun devredilemez yetkileri esas sözleşmeyle devredilemez.',
        {
            'A': 'Yalnız I',
            'B': 'III ve IV',
            'C': 'I, II ve III',
            'D': 'I ve III',
            'E': 'II ve IV',
        },
        'D',
        'I YANLIŞ: 6102 sayılı TTK ile denetçi organ olmaktan çıkarılmıştır; zorunlu organlar genel kurul ve yönetim kuruludur. III YANLIŞ: md. 329/2 uyarınca pay sahibi yalnızca taahhüt ettiği sermaye payı ile ve şirkete karşı sorumludur. II (md. 623) ve IV (md. 408) doğrudur.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 3
    '0021': patch(
        'Üç ortaklık kurulmuştur: (A) iki gerçek kişinin sınırsız sorumlu olduğu kollektif şirket, (B) pay sahiplerinin yalnızca taahhüt ettikleri sermaye ile sorumlu olduğu anonim şirket, (C) sermayesi paylara bölünmüş komandit şirket. Buna göre şahıs–sermaye şirketi ayrımı bakımından aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Üçü de sermaye şirketidir',
            'B': 'Üçü de şahıs şirketidir',
            'C': 'A şahıs şirketi; B sermaye şirketi; C karma bir gruptur',
            'D': 'A ve C şahıs şirketi; B sermaye şirketidir',
            'E': 'A şahıs şirketi; B ve C sermaye şirketidir',
        },
        'E',
        'TTK md. 124/2: kollektif ile komandit şirket ŞAHIS; anonim, limited ve SERMAYESİ PAYLARA BÖLÜNMÜŞ KOMANDİT şirket ise SERMAYE şirketi sayılır. Sıradan komandit şirket şahıs şirketiyken, sermayesi paylara bölünmüş komandit şirket sermaye şirketidir.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0022': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdaki şirketlerden hangisinin kurucuları beş kişiden az olamaz?',
        {
            'A': 'Limited şirket',
            'B': 'Anonim şirket',
            'C': 'Sermayesi paylara bölünmüş komandit şirket',
            'D': 'Kollektif şirket',
            'E': 'Adi komandit şirket',
        },
        'C',
        'TTK md. 568/2: SERMAYESİ PAYLARA BÖLÜNMÜŞ KOMANDİT şirkette kurucular BEŞ kişiden az olamaz ve en az biri komandite olmalıdır. Anonim (md. 338) ve limited (md. 573) şirket tek kişiyle kurulabilir; kollektif (md. 211) ve adi komandit (md. 304) şirkette en az iki ortak yeterlidir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 211, 304, 338, 568, 573',
    ),
    # düzey 2
    '0023': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdaki ticaret şirketlerinden hangisi şahıs şirketi veya sermaye şirketi olarak nitelendirilmemiştir?',
        {
            'A': 'Kooperatif şirket',
            'B': 'Kollektif şirket',
            'C': 'Limited şirket',
            'D': 'Komandit şirket',
            'E': 'Sermayesi paylara bölünmüş komandit şirket',
        },
        'A',
        'TTK md. 124: kollektif, komandit, anonim, limited ve kooperatif şirketler ticaret şirketidir. Kollektif ile komandit ŞAHIS; anonim, limited ve sermayesi paylara bölünmüş komandit SERMAYE şirketi sayılır. KOOPERATİF bu ayrımda anılmamıştır.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 124',
    ),
    # düzey 2
    '0024': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, özel kanunlara tabi olmayan bir anonim şirketin kuruluşuyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Esas sözleşmenin sözlü olarak yapılması yeterlidir',
            'B': 'Kuruluş, yalnız Bakanlıkça belirlenen faaliyet alanlarında izne bağlıdır',
            'C': 'Kurucular, sermayenin yarısını taahhüt ederek şirketi kurabilir',
            'D': 'Kurucuların tamamının gerçek kişi olması gerekir',
            'E': 'Nakden taahhüt edilen payların bedeli tescilden önce tamamen ödenir',
        },
        'B',
        'TTK md. 333: yalnız Ticaret Bakanlığının tebliğle belirlediği FAALİYET ALANLARINDAKİ anonim şirketler izinle kurulur; bunun dışında kuruluş izne bağlanamaz (özel kanuna tabi şirketlerde özel hükümler uygulanır, md. 330). Kurucular gerçek veya tüzel kişi olabilir (md. 337), esas sözleşme yazılıdır (md. 339), sermayenin TAMAMI taahhüt edilir (md. 335), nakdî payların en az yüzde yirmi beşi tescilden önce ödenir (md. 344).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 330, 333, 335, 337, 339, 344',
    ),
    # düzey 3
    '0025': patch(
        'Bir limited şirketin ödenmemiş vergi borcu bulunmaktadır. Alacaklı idare, tahsil edemediği bu borç için ortaklara başvurmak istemektedir. Aynı durumda bir anonim şirketin pay sahipleri de gündeme gelmiştir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Hem limited şirket ortakları hem de anonim şirket pay sahipleri, kamu borcundan sermaye payları oranında doğrudan doğruya sorumlu tutulur',
            'B': 'Sorumluluk her iki şirkette de kanuni temsilcilere aittir, ortaklara gidilemez',
            'C': 'Anonim şirket pay sahipleri sorumlu; limited ortakları sorumlu değildir',
            'D': 'Limited ortakları kamu borcundan payları oranında sorumludur; AŞ pay sahipleri değildir',
            'E': 'Her iki şirkette de ortakların kamu borcundan sorumluluğu bulunmaz',
        },
        'D',
        '6183 sayılı Kanun md. 35: limited şirket ORTAKLARI, şirketten tahsil edilemeyen amme alacağından SERMAYE HİSSELERİ ORANINDA doğrudan doğruya sorumludur. Anonim şirkette ise pay sahibinin böyle bir sorumluluğu yoktur; sorumluluk mükerrer md. 35 uyarınca KANUNİ TEMSİLCİLERE (yönetim kurulu) aittir.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0026': patch(
        'Kurulmakta olan bir anonim şirket için sözleşme yapılmış ve bunun ileride kurulacak şirket adına yapıldığı açıkça bildirilmiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, yalnız şirketin sorumlu olması için taahhüt, şirketin tescilinden sonra ne kadar sürede kabul edilmelidir?',
        {
            'A': 'Üç ay',
            'B': 'Altı ay',
            'C': 'Bir yıl',
            'D': 'İki yıl',
            'E': 'Beş yıl',
        },
        'A',
        'TTK md. 355/2: tescilden önce şirket adına işlem yapanlar şahsen ve müteselsilen sorumludur. İşlemin ileride kurulacak şirket adına yapıldığı açıkça bildirilmiş ve taahhüt, şirketin tescilinden sonra ÜÇ AYLIK süre içinde şirketçe kabul edilmişse YALNIZ ŞİRKET sorumlu olur.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 355',
    ),
    # düzey 2
    '0027': patch(
        'Bir kollektif şirket ile bir anonim şirket birleşmek istemektedir. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Ancak kollektif şirket önce limited şirkete dönüşürse birleşebilirler',
            'B': 'Ancak kollektif şirket önce tasfiye edilirse birleşebilirler',
            'C': 'Biri şahıs, öteki sermaye şirketi olduğundan birleşemezler',
            'D': 'Kollektif şirketin devralan şirket olması şartıyla birleşebilirler',
            'E': 'Anonim şirketin devralan şirket olması şartıyla birleşebilirler',
        },
        'E',
        'TTK md. 137: sermaye şirketleri, DEVRALAN şirket olmaları şartıyla kollektif ve komandit şirketlerle birleşebilir; şahıs şirketleri de sermaye şirketleriyle ancak DEVROLUNAN şirket olarak birleşebilir. Önceden tasfiye veya tür değiştirme aranmaz.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 137',
    ),
    # düzey 3
    '0028': patch(
        'Bir kollektif şirket ortağı, diğer ortakların izni olmadan şirketin konusuna giren bir işi kendi adına yapmıştır. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Diğer ortaklar, tazminat istenirse şirketin feshini isteme hakkını kaybeder',
            'B': 'Şirket, tazminat yerine bu işin şirket adına yapılmış sayılmasını isteyebilir',
            'C': 'Yapılan iş, üçüncü kişi iyiniyetli olsa bile kendiliğinden hükümsüz sayılır',
            'D': 'Hangi yaptırımın seçileceğine, bu işi yapan ortak da katılarak karar verilir',
            'E': 'Şirketin istem hakkı, işin öğrenilmesinden itibaren üç yılda zamanaşımına uğrar',
        },
        'B',
        'TTK md. 231: şirket, rekabet yasağına (md. 230) aykırı davranan ortaktan TAZMİNAT isteyebilir veya tazminat yerine ortağın kendi adına yaptığı işi ŞİRKET ADINA YAPILMIŞ sayabilir. Seçime DİĞER ortaklar çoğunlukla karar verir; hak, öğrenmeden itibaren üç ay ve her hâlde işlemden itibaren bir yılda zamanaşımına uğrar. Ortakların fesih isteme hakkı etkilenmez.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 230, 231',
    ),
    # düzey 2
    '0029': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdaki hukuki sonuçlardan hangisinin doğması ticaret siciline tescile bağlı değildir?',
        {
            'A': 'Anonim şirketin tüzel kişilik kazanması',
            'B': 'Limited şirketin tüzel kişilik kazanması',
            'C': 'Gerçek kişinin tacir sıfatını kazanması',
            'D': 'Şirket bölünmesinin geçerlilik kazanması',
            'E': 'Şirket birleşmesinin geçerlilik kazanması',
        },
        'C',
        'TTK md. 12/1: tacir sıfatı, bir ticari işletmeyi kısmen de olsa KENDİ ADINA İŞLETMEKLE kazanılır; tescil yalnız mevcut durumu açıklar. Anonim (md. 355) ve limited (md. 588) şirket tescille tüzel kişilik, birleşme (md. 153) ve bölünme (md. 179) ise tescille geçerlilik kazanır.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 12, 153, 179, 355, 588',
    ),
    # düzey 2
    '0030': patch(
        'Bir yatırımcı, ortak olacağı şirket türüne göre üstleneceği riski değerlendirmektedir. Buna göre ortakların sorumluluğu bakımından aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Komanditer ortağın şirket alacaklılarına karşı sorumluluğu, koyduğu sermaye tutarı ile sınırlıdır',
            'B': 'Anonim şirkette pay sahibi, şirket borçlarından payı oranında alacaklılara karşı sorumludur',
            'C': 'Kollektif şirkette ortaklar sınırsız ve müteselsilen sorumludur',
            'D': 'Limited şirkette ortak, kural olarak taahhüt ettiği esas sermaye payını ödemekle yükümlüdür',
            'E': 'Adi şirkette ortaklar, şirket borçlarından kişisel malvarlıklarıyla müteselsilen sorumludur',
        },
        'B',
        'TTK md. 329/2: anonim şirkette pay sahibi yalnızca taahhüt ettiği sermaye payı ile ve ŞİRKETE karşı sorumludur; alacaklılara karşı kişisel ya da oransal bir sorumluluğu yoktur.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 3
    '0031': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi anonim şirket yönetim kurulunun devredilemez ve vazgeçilemez görevlerinden biridir?',
        {
            'A': 'Yönetim kurulu üyelerinin ücretlerinin belirlenmesi',
            'B': 'Önemli miktarda şirket varlığının toptan satışı',
            'C': 'Yıllık kâr üzerinde tasarruf kararının alınması',
            'D': 'Finans denetimi için gerekli düzenin kurulması',
            'E': 'Şube müdürlerinin atanması ve görevden alınması',
        },
        'D',
        'TTK md. 375/1-c: muhasebe, FİNANS DENETİMİ ve gerekli ölçüde finansal planlama için DÜZENİN KURULMASI yönetim kurulunun devredilemez görevidir. ŞUBE MÜDÜRLERİNİN atanması, 7511 sayılı Kanun’la (d) bendinin kapsamı dışına çıkarılmıştır. Üye ücretleri, kâr üzerinde tasarruf ve önemli miktarda varlığın toptan satışı genel kurula aittir (md. 408).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 375, 408',
    ),
    # düzey 2
    '0032': patch(
        'Ticaret şirketleri ile ilgili aşağıdaki ifadelerden hangileri doğrudur? I. Kollektif ve komandit şirketler şahıs şirketidir. II. Anonim ve limited şirketler sermaye şirketidir. III. Adi şirket bir ticaret şirketidir.',
        {
            'A': 'I, II ve III',
            'B': 'I ve II',
            'C': 'II ve III',
            'D': 'Yalnız I',
            'E': 'I ve III',
        },
        'B',
        "I ve II doğrudur (TTK md. 124/2). III YANLIŞTIR: adi şirket TBK md. 620 vd.'da düzenlenmiştir, ticaret şirketi değildir ve tüzel kişiliği yoktur.",
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 0
    '0033': patch(
        'Aşağıdakilerden hangisi 6102 sayılı Türk Ticaret Kanunu’nda sayılan ticaret şirketlerinden biri değildir?',
        {
            'A': 'Komandit şirket',
            'B': 'Kooperatif şirket',
            'C': 'Kollektif şirket',
            'D': 'Limited şirket',
            'E': 'Adi ortaklık',
        },
        'E',
        'TTK md. 124/1: ticaret şirketleri kollektif, komandit, anonim, limited ve KOOPERATİF şirketlerden ibarettir. ADİ ORTAKLIK, 6098 sayılı Türk Borçlar Kanunu md. 620 ve devamında düzenlenmiştir; ticaret şirketi değildir ve tüzel kişiliği yoktur.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 124; 6098 sayılı Türk Borçlar Kanunu md. 620',
    ),
    # düzey 0
    '0034': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, limited şirketin yönetimi ve temsili aşağıdakilerden hangisine aittir?',
        {
            'A': 'Müdür veya müdürler',
            'B': 'Yönetim kurulu',
            'C': 'Genel kurul',
            'D': 'Ticari mümessil',
            'E': 'Komandite ortaklar',
        },
        'A',
        'TTK md. 623/1: limited şirketin yönetimi ve temsili şirket sözleşmesiyle düzenlenir ve MÜDÜR sıfatını taşıyan bir veya birden fazla ortağa, tüm ortaklara ya da üçüncü kişilere verilebilir; en azından bir ortağın yönetim hakkı ve temsil yetkisi bulunmalıdır. Yönetim kurulu anonim şirketin, komandite ortak komandit şirketin yönetimiyle ilgilidir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 623',
    ),
    # düzey 1
    '0035': patch(
        'Bir kollektif şirkette ortak olacak kişilerin niteliği tartışılmaktadır. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Kollektif şirkete ancak tacir sıfatı taşıyanlar ortak olabilir',
            'B': 'Kollektif şirkete gerçek ve tüzel kişiler birlikte ortak olabilir',
            'C': 'Kollektif şirketin ortakları gerçek kişi olmalıdır',
            'D': 'Kollektif şirkete tüzel kişiler ortak olabilir, gerçek kişiler olamaz',
            'E': 'Kollektif şirkette ortak sayısı en az beş olmalıdır',
        },
        'C',
        'TTK md. 211: kollektif şirket, ticari bir işletmeyi bir ticaret unvanı altında işletmek amacıyla GERÇEK KİŞİLER arasında kurulur. Tüzel kişiler kollektif şirkete ortak olamaz.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 1
    '0036': patch(
        'Bir anonim şirketin ticaret siciline tescilinden önce şirket adına yapılan bir işlemin sonucu bakımından aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'İşlem yok hükmündedir ve sonuç doğurmaz',
            'B': 'Tescilden önce yapılan işlemden kurucu ortaklar payları oranında sorumlu olur',
            'C': 'İşlem ancak genel kurul onayıyla geçerli olur',
            'D': 'Yapanlar şahsen ve müteselsilen sorumludur; şirket üstlenirse ona geçer',
            'E': 'İşlem tescille birlikte şirketi bağlar',
        },
        'D',
        'TTK md. 355/2: şirket adına tescilden önce işlem yapanlar bu işlemlerden ŞAHSEN ve MÜTESELSİLEN sorumludur. İşlemin açıkça şirket adına yapıldığı ve şirketin tescilden sonraki belirli süre içinde bu işlemleri kabul ettiği hâllerde sorumluluk şirkete geçer.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 1
    '0037': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi anonim şirketin sona erme sebeplerinden biri değildir?',
        {
            'A': 'Pay sahiplerinden birinin iflasına karar verilmesi',
            'B': 'Genel kurulun gerekli nisaplarla sona erme kararı alması',
            'C': 'Şirketin iflasına karar verilmesi',
            'D': 'İşletme konusunun gerçekleşmesinin imkânsız hâle gelmesi',
            'E': 'Esas sözleşmede öngörülen bir sona erme sebebinin gerçekleşmesi',
        },
        'A',
        'TTK md. 529: işletme konusunun gerçekleşmesi veya İMKÂNSIZ hâle gelmesi, esas sözleşmedeki sona erme sebebinin gerçekleşmesi, gerekli nisapla alınan genel kurul kararı ve ŞİRKETİN iflası sona erme sebebidir. Pay sahibinin iflası sayılmamıştır; pay sahibi şirket borçlarından sorumlu da değildir (md. 329).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 329, 529',
    ),
    # düzey 2
    '0038': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, tam bölünen bir şirketle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Tasfiye edildikten sonra malvarlığı devralan şirketlere geçer',
            'B': 'Devralan şirketlerin payları kendisine verilir ve yavru şirketi oluşur',
            'C': 'Sona erer ve unvanı ticaret sicilinden silinir',
            'D': 'Malvarlığının kalan bölümüyle faaliyetini sürdürür',
            'E': 'Ortakları, devralan şirketlerin ortağı değil alacaklısı olur',
        },
        'C',
        'TTK md. 159/1-a: TAM bölünmede malvarlığının TAMAMI bölümlere ayrılıp diğer şirketlere devrolunur; ortaklar devralan şirketlerin paylarını ve haklarını iktisap eder, bölünen şirket SONA ERER ve unvanı sicilden silinir. Yavru şirket oluşturma KISMİ bölünmeye özgüdür (md. 159/1-b).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 159',
    ),
    # düzey 2
    '0039': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, anonim şirketin olağan genel kurul toplantısı, her faaliyet dönemi sonundan itibaren ne kadar süre içinde yapılır?',
        {
            'A': 'Bir ay',
            'B': 'Üç ay',
            'C': 'Dört ay',
            'D': 'Altı ay',
            'E': 'Bir yıl',
        },
        'B',
        'TTK md. 409/1: olağan genel kurul toplantısı her faaliyet dönemi sonundan itibaren ÜÇ AY içinde yapılır. Toplantıda organların seçimi, finansal tablolar, kârın kullanım şekli ve ibra gibi konular görüşülür; gerektiğinde genel kurul olağanüstü toplanır.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 409',
    ),
    # düzey 3
    '0040': patch(
        'Anonim ve limited şirketlerin karşılaştırılması ile ilgili aşağıdaki ifadelerden hangileri doğrudur? I. Her ikisi de sermaye şirketidir. II. Limited şirkette ortak sayısı elliyi aşamaz; anonim şirkette üst sınır yoktur. III. Limited şirket ortakları kamu borcundan payları oranında sorumludur.',
        {
            'A': 'II ve III',
            'B': 'I ve II',
            'C': 'I ve III',
            'D': 'Yalnız I',
            'E': 'I, II ve III',
        },
        'E',
        'Üç ifade de doğrudur. TTK md. 124/2 her iki şirketi de sermaye şirketi sayar; md. 574 limited için elli ortak üst sınırı getirir (anonimde üst sınır yoktur); 6183 md. 35 limited ortaklarının kamu borcundan sermaye payları oranında sorumluluğunu düzenler.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0041': patch(
        'Ortakları Burak Kaya ve Selin Demir olan, inşaat işleriyle uğraşan bir kollektif şirket kurulacaktır. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi bu şirket için kanuna uygun bir ticaret unvanıdır?',
        {
            'A': 'Anadolu İnşaat İşleri Kollektif Şirketi',
            'B': 'Burak Kaya ve Ortağı Kollektif Şirketi',
            'C': 'Kaya ve Demir İnşaat Kollektif Şirketi',
            'D': 'Burak Kaya ve Selin Demir İnşaat İşleri',
            'E': 'Kaya İnşaat İşleri Kollektif Şirketi',
        },
        'B',
        'TTK md. 42/1: kollektif şirketin unvanı, ortakların tamamının veya EN AZ BİRİNİN ADI VE SOYADIYLA şirketi ve TÜRÜNÜ gösteren bir ibareyi içerir. Yalnız soyadı kullanılan, hiçbir ortağın adı bulunmayan veya şirket türü gösterilmeyen unvan bu şartı karşılamaz.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 42',
    ),
    # düzey 3
    '0042': patch(
        'Bir komandit şirkette (A) ortağı sınırsız sorumlu, (B) ortağı ise yalnızca koyduğu sermaye ile sorumludur. (B) ortağı bir tüzel kişidir. Buna göre aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Komandite ortak da tüzel kişi olabilir; sorumluluğun sınırsızlığı tüzel kişiliğe engel değildir',
            'B': 'Komanditer ortağın şirket alacaklılarına karşı sorumluluğu, koyduğu sermaye tutarı ile sınırlıdır',
            'C': 'Komandite ortağın sorumluluğu sınırsızdır',
            'D': 'A komandite, B komanditer ortaktır',
            'E': 'Komanditer ortak tüzel kişi olabilir',
        },
        'A',
        'TTK md. 304: komandit şirkette şirket alacaklılarına karşı ortaklardan bir veya birkaçının sorumluluğu sınırlandırılmamış (KOMANDİTE), diğerlerininki belirli bir sermaye ile sınırlandırılmıştır (KOMANDİTER). md. 304/3: komandite ortakların GERÇEK KİŞİ olması gerekir; komanditer ortak tüzel kişi de olabilir.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0043': patch(
        'Bir anonim şirketin alacaklısı, şirketten tahsil edemediği alacağı için pay sahiplerinin kişisel malvarlığına başvurmak istemektedir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Pay sahibi şirket borçlarından payı oranında doğrudan sorumludur',
            'B': 'Pay sahibinin kişisel sorumluluğu şirketin ödenmemiş kamu borçları için payı oranında doğar',
            'C': 'Pay sahibi şirket borçlarından sınırsız sorumludur',
            'D': 'Alacaklı önce şirkete, sonuç alamazsa pay sahibine başvurabilir',
            'E': 'Pay sahibi taahhüt ettiği payla ve şirkete karşı sorumludur; alacaklı ona başvuramaz',
        },
        'E',
        'TTK md. 329/2: pay sahipleri, sadece taahhüt ettikleri sermaye payları ile ve ŞİRKETE karşı sorumludur. Şirket alacaklıları pay sahiplerinin kişisel malvarlığına başvuramaz; sorumluluk tali ya da oransal da değildir.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0044': patch(
        'Bir anonim şirkette uzun süredir yönetim kurulu bulunmamaktadır. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Mahkemeye yalnız sermayenin onda birine sahip pay sahipleri başvurabilir',
            'B': 'Şirket, organ eksikliğinin ortaya çıktığı anda kendiliğinden sona erer',
            'C': 'Mahkeme önce süre verir; durum düzeltilmezse şirketin feshine karar verir',
            'D': 'Şirket alacaklıları bu nedenle mahkemeye başvuramaz',
            'E': 'Mahkeme, süre vermeksizin şirketin iflasına karar verir',
        },
        'C',
        'TTK md. 530: genel kurul ve YÖNETİM KURULU anonim şirketin kanunen gerekli organlarıdır. Bunlardan biri uzun süreden beri yoksa PAY SAHİPLERİ, ŞİRKET ALACAKLILARI veya Ticaret Bakanlığının istemi üzerine asliye ticaret mahkemesi, durumun kanuna uygun hâle getirilmesi için bir SÜRE belirler; süre içinde düzeltilmezse FESHE karar verir. Pay sahipleri için oran aranmaz.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 530',
    ),
    # düzey 3
    '0045': patch(
        'Bir anonim şirketin yönetim kurulu, şirketin borca batık olduğunu tespit etmiş ancak durumu mahkemeye bildirmemiştir. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Bildirim yükümlülüğü denetçiye aittir',
            'B': 'Borca batıklık hâlinde bildirim yükümlülüğü öngörülmemiştir',
            'C': 'Borca batıklık bildirimi genel kurulun görevi olup yönetim kurulunun bu konuda bir yükümlülüğü yoktur',
            'D': 'Borca batıklık durumunun mahkemeye bildirilmesi yönetim kurulunun devredilemez görevlerindendir',
            'E': 'Bildirim yükümlülüğü pay sahiplerine aittir',
        },
        'D',
        'TTK md. 376/3: borca batıklık şüphesi doğuran işaretler varsa yönetim kurulu ara bilanço çıkartır; aktiflerin alacakları karşılamadığı anlaşılırsa durumu MAHKEMEYE BİLDİRİR ve iflas ister. Bu bildirim, yönetim kurulunun DEVREDİLEMEZ görevlerindendir (md. 375/1-g).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 375, 376',
    ),
    # düzey 2
    '0046': patch(
        'Bir anonim şirketin temsile yetkili kişisi, üçüncü kişiyle şirketin işletme konusu dışında kalan bir işlem yapmıştır. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Üçüncü kişi durumun gereğinden bunu bilebilecekse şirket bağlı olmaz',
            'B': 'Esas sözleşmenin ilanı, üçüncü kişinin bunu bildiğini tek başına ispatlar',
            'C': 'Üçüncü kişinin durumu bildiği ispatlanırsa işlem şirketi bağlamaz',
            'D': 'Şirketin, işlemi yapan kişiye rücu hakkı saklıdır',
            'E': 'İşlem, kural olarak şirketi bağlar',
        },
        'B',
        'TTK md. 371/2: temsile yetkili olanların işletme konusu DIŞINDA yaptığı işlemler de şirketi BAĞLAR; meğerki üçüncü kişinin bunu bildiği veya bilebilecek durumda olduğu ispat edilsin. Esas sözleşmenin İLAN edilmiş olması, bu ispat bakımından TEK BAŞINA YETERLİ DELİL DEĞİLDİR. Kanuna ve esas sözleşmeye aykırı işlemlerde şirketin rücu hakkı saklıdır (md. 371/1).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 371',
    ),
    # düzey 2
    '0047': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, iki anonim şirketin birleşmesiyle ilgili aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'Devrolunan şirketin malvarlığı, bir bütün hâlinde devralan şirkete geçer',
            'B': 'Birleşme sözleşmesi yazılı şekilde yapılır',
            'C': 'Sözleşmede ortaklara yalnız ayrılma akçesi verilmesi öngörülebilir',
            'D': 'Birleşme sözleşmesi, kural olarak genel kurulların onayına sunulur',
            'E': 'Teminat isteme hakkı yalnız devralan şirketin alacaklılarına aittir',
        },
        'E',
        'TTK md. 157/1: BİRLEŞMEYE KATILAN şirketlerin alacaklıları, birleşmenin geçerlilik kazanmasından itibaren üç ay içinde isterse devralan şirket alacaklarını teminat altına alır; bu hak devrolunan şirketin alacaklılarını da kapsar. Sözleşme yazılı yapılır, yönetim organlarınca imzalanır ve genel kurullarca onaylanır (md. 145); kolaylaştırılmış birleşmede genel kurul onayından vazgeçilebilir (md. 156). Yalnız ayrılma akçesi öngörülebilir (md. 141/2). Malvarlığı bütün hâlinde geçer (md. 136/4).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 136, 141, 145, 156, 157',
    ),
    # düzey 3
    '0048': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, anonim şirkette yönetim kurulu üyelerinin görevden alınmasıyla ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Genel kurulca görevden alınan üye, şirketten tazminat isteme hakkını kaybeder',
            'B': 'Esas sözleşmeyle atanan üye, görev süresi dolmadan görevden alınamaz',
            'C': 'Haklı sebep varsa genel kurul, gündemde madde olmasa da üyeyi görevden alabilir',
            'D': 'Üyenin görevden alınması için asliye ticaret mahkemesinin kararı gerekir',
            'E': 'Üyeyi görevden alma kararı, yönetim kurulunca oybirliğiyle verilir',
        },
        'C',
        'TTK md. 364: yönetim kurulu üyeleri, ESAS SÖZLEŞMEYLE ATANMIŞ olsalar dahi, gündemde ilgili madde bulunması ya da madde bulunmasa bile HAKLI SEBEP varlığında GENEL KURUL kararıyla her zaman görevden alınabilir. Görevden alınan üyenin tazminat hakkı saklıdır. Görevden alma, genel kurulun devredilemez yetkisidir (md. 408/2-b).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 364, 408',
    ),
    # düzey 2
    '0049': patch(
        'Bir limited şirkette ortak sayısı bire düşmüştür. Buna göre aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Şirket adi şirkete dönüşür',
            'B': 'Durum sicile bildirilmez; ortak sayısı şirketin iç işidir',
            'C': 'Şirketin altı ay içinde yeni ortak alması gerekir; aksi hâlde mahkemece feshine karar verilir',
            'D': 'Şirket tek ortakla varlığını sürdürebilir; durum ticaret siciline tescil ve ilan ettirilir',
            'E': 'Şirket başka bir karara gerek olmadan sona erer ve tasfiyeye girer',
        },
        'D',
        'TTK md. 574: limited şirket tek ortakla kurulabilir ve varlığını sürdürebilir. Ortak sayısı bire düşerse bu durum, sonucu doğuran işlem tarihinden itibaren müdürlere yazıyla bildirilir ve müdürler tarafından ticaret siciline TESCİL ve İLAN ettirilir.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0050': patch(
        'Anonim şirket ile limited şirket karşılaştırılmaktadır. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi yanlıştır?',
        {
            'A': 'İkisi de ticaret siciline tescille tüzel kişilik kazanır',
            'B': 'Ortak sayısının üst sınırı yalnız limited şirkette öngörülmüştür',
            'C': 'İkisinde de nakdî payların en az dörtte biri tescilden önce ödenir',
            'D': 'İkisine de ticari itibar sermaye olarak konulamaz',
            'E': 'İkisi de tek gerçek kişi tarafından kurulabilir',
        },
        'C',
        'TTK md. 344: nakden taahhüt edilen payların itibarî değerinin en az yüzde yirmi beşinin tescilden önce ödenmesi ANONİM şirkette aranır; md. 585’e 2018’de eklenen cümle uyarınca bu şart LİMİTED ŞİRKETE UYGULANMAZ. İkisi de tek kişiyle kurulabilir (md. 338, 573) ve tescille tüzel kişilik kazanır (md. 355, 588). Ticari itibar sermaye olamaz (md. 342, 581). Elli ortak sınırı limited şirkete özgüdür (md. 574).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 338, 342, 344, 355, 573, 574, 581, 585, 588',
    ),
    # düzey 2
    '0051': patch(
        'Bir limited şirketin sözleşmesinde pay geçişine ilişkin özel hüküm yoktur. 6102 sayılı Türk Ticaret Kanunu’na göre, esas sermaye payına bağlı hak ve borçlar aşağıdakilerden hangisinde genel kurulun onayına gerek olmaksızın geçer?',
        {
            'A': 'Bir ortağın payını başka bir malla trampa etmesi',
            'B': 'Bir ortağın payını şirket müdürüne satması',
            'C': 'Payın eşler arasındaki mal rejimi gereği geçmesi',
            'D': 'Bir ortağın payını kardeşine bağışlaması',
            'E': 'Bir ortağın payını diğer ortağa satması',
        },
        'C',
        'TTK md. 596/1: payın MİRAS, EŞLER ARASINDAKİ MAL REJİMİNE ilişkin hükümler veya İCRA yoluyla geçmesinde bütün hak ve borçlar genel kurulun onayına gerek olmaksızın geçer; şirket, üç ay içinde payı gerçek değeriyle devralmayı önererek geçişi reddedebilir. Satış, bağışlama ve trampa gibi devirlerde ise, sözleşmede aksi yoksa, devralan ortak olsa bile genel kurul onayı şarttır (md. 595/2).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 595, 596',
    ),
    # düzey 2
    '0052': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, iki anonim şirketin birleşmesi hangi anda geçerlilik kazanır?',
        {
            'A': 'Birleşme sözleşmesi imzalandığında',
            'B': 'Birleşme kararı genel kurullarca alındığında',
            'C': 'Devrolunan şirketin tasfiyesi tamamlandığında',
            'D': 'Birleşme Türkiye Ticaret Sicili Gazetesinde ilan edildiğinde',
            'E': 'Birleşme ticaret siciline tescil edildiğinde',
        },
        'E',
        'TTK md. 153/1: birleşme TİCARET SİCİLİNE TESCİL ile geçerlilik kazanır; devrolunan şirketin bütün aktif ve pasifi tescil anında kendiliğinden devralan şirkete geçer. Devrolunan şirket tescille infisah eder (md. 152/3); tasfiye yapılmaz.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 152, 153',
    ),
    # düzey 3
    '0053': patch(
        'Limited şirket ile ilgili aşağıdaki ifadelerden hangileri yanlıştır? I. Ortak sayısı elliyi aşamaz. II. Şirket tek ortakla kurulabilir. III. Şirket yönetim kurulu tarafından yönetilir. IV. Esas sermaye payının devrinde noter onayı aranmaz.',
        {
            'A': 'III ve IV',
            'B': 'I ve II',
            'C': 'I, III ve IV',
            'D': 'Yalnız III',
            'E': 'II ve III',
        },
        'A',
        'III YANLIŞ: TTK md. 623 uyarınca limited şirket MÜDÜR veya müdürlerce yönetilir; yönetim kurulu anonim şirkete özgüdür. IV YANLIŞ: md. 595 pay devrinde yazılı şekil ve NOTER ONAYI arar. I (md. 574) ve II (md. 573) doğrudur.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 0
    '0054': patch(
        'I. Pay sahibinin şirkete vereceği danışmanlık hizmeti\nII. Pay sahibinin vadesi gelmemiş alacağı\nIII. Üzerinde sınırlı ayni hak, haciz ve tedbir bulunmayan, devrolunabilen bir patent\n\n6102 sayılı Türk Ticaret Kanunu’na göre, yukarıdakilerden hangileri anonim şirkete ayni sermaye olarak konulabilir?',
        {
            'A': 'Yalnız I',
            'B': 'Yalnız III',
            'C': 'I ve II',
            'D': 'II ve III',
            'E': 'I, II ve III',
        },
        'B',
        'TTK md. 342/1: üzerinde sınırlı ayni hak, haciz ve tedbir bulunmayan, nakden değerlendirilebilen ve devrolunabilen malvarlığı unsurları, FİKRÎ MÜLKİYET HAKLARI dâhil, ayni sermaye olabilir (III). HİZMET EDİMLERİ (I) ve VADESİ GELMEMİŞ ALACAKLAR (II) sermaye olamaz.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 342',
    ),
    # düzey 1
    '0055': patch(
        'Bir anonim şirkette pay sahibinin şirkete karşı temel yükümlülüğü aşağıdakilerden hangisidir?',
        {
            'A': 'Şirket yönetiminde bizzat görev almak',
            'B': 'Şirket borçlarını kişisel malvarlığıyla karşılamak',
            'C': 'Şirketin kamu borçlarından payı oranında sorumlu olmak',
            'D': 'Taahhüt ettiği sermaye payını ödemek',
            'E': 'Şirkete ek teminat göstermek',
        },
        'D',
        'TTK md. 329/2: pay sahipleri yalnızca taahhüt ettikleri SERMAYE PAYLARI ile ve şirkete karşı sorumludur. Şirket borçlarından kişisel sorumlulukları yoktur; yönetimde görev alma yükümlülüğü de bulunmaz.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 1
    '0056': patch(
        'Bir tüzel kişi, anonim şirketin yönetim kuruluna üye seçilmiştir. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Tüzel kişi, kendi adına tescil edilmiş gerçek kişiyi görev süresince değiştiremez',
            'B': 'Tüzel kişinin belirlediği tek bir gerçek kişi, onun adına tescil edilip oy kullanır',
            'C': 'Tüzel kişi, her toplantıya farklı bir gerçek kişi göndererek oy kullanabilir',
            'D': 'Tüzel kişinin üyeliği, ancak şirkette pay sahibi olması hâlinde geçerlidir',
            'E': 'Üyelik sıfatı tüzel kişiye değil, adına tescil edilen gerçek kişiye ait olur',
        },
        'B',
        'TTK md. 359/2: tüzel kişi üye seçilirse onunla birlikte, onun belirlediği SADECE BİR gerçek kişi de tescil ve ilan olunur; toplantılara katılıp oy kullanabilecek kişi yalnız odur. Üye, tüzel kişinin kendisidir ve pay sahibi olması aranmaz. md. 364/1: tüzel kişi, adına tescil edilen kişiyi HER AN değiştirebilir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 359, 364',
    ),
    # düzey 1
    '0057': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, ortak sayısı bire düşen bir limited şirketle ilgili aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Durum otuz gün içinde mahkemeye bildirilir; mahkeme şirkete uygun süre verir',
            'B': 'Kalan ortak, şirketin borçlarından kişisel malvarlığıyla sınırsız sorumlu olur',
            'C': 'Şirketin faaliyetini sürdürmesi, bir yıl içinde anonim şirkete dönüşmesine bağlıdır',
            'D': 'Üç ay içinde yeni ortak bulunmazsa şirket kendiliğinden sona erer',
            'E': 'Durum yedi gün içinde müdürlere bildirilir; müdürler bunu tescil ve ilan ettirir',
        },
        'E',
        'TTK md. 574/2: ortak sayısı bire düşerse durum, bu sonucu doğuran işlemden itibaren YEDİ GÜN içinde MÜDÜRLERE yazıyla bildirilir. Müdürler, bildirimin alınmasından başlayarak yedinci günün sonuna kadar şirketin tek ortaklı olduğunu TESCİL VE İLAN ettirir. Limited şirket tek ortakla varlığını sürdürebilir (md. 573/1).',
        ref='6102 sayılı Türk Ticaret Kanunu md. 573, 574',
    ),
    # düzey 2
    '0058': patch(
        'Bir anonim şirket kurulurken kanun hükümlerine aykırı davranılmış ve alacaklıların menfaatleri önemli şekilde tehlikeye düşürülmüştür. 6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi doğrudur?',
        {
            'A': 'Mahkeme, süresinde açılan davada şirketin feshine karar verebilir',
            'B': 'Şirket, tescil edilmiş olsa da adi şirket hükümlerine tabi olur',
            'C': 'Ticaret sicili müdürü, aykırılık nedeniyle şirketin kaydını resen siler',
            'D': 'Şirket, tescil edilmiş olsa da baştan itibaren yok hükmündedir',
            'E': 'Mahkeme, süresinde açılan davada şirketin butlanına karar verir',
        },
        'A',
        'TTK md. 353: anonim şirketin BUTLANINA veya YOKLUĞUNA karar verilemez. Kuruluşta kanuna aykırılıkla menfaatler önemli şekilde tehlikeye düşürülmüşse yönetim kurulu, Bakanlık, ilgili alacaklı veya pay sahibi, tescil ve ilandan itibaren ÜÇ AY içinde asliye ticaret mahkemesinden şirketin FESHİNİ isteyebilir; mahkeme eksikliğin giderilmesi için süre de verebilir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 353',
    ),
    # düzey 3
    '0059': patch(
        'Ticaret şirketleri ile ilgili aşağıdaki ifadelerden hangileri yanlıştır? I. Ticaret şirketleri ticaret siciline tescille tüzel kişilik kazanır. II. Ultra vires ilkesi 6102 sayılı TTK ile kaldırılmıştır. III. Adi şirket tüzel kişiliğe sahiptir. IV. Kollektif şirkete tüzel kişiler de ortak olabilir.',
        {
            'A': 'I, III ve IV',
            'B': 'Yalnız III',
            'C': 'III ve IV',
            'D': 'I ve II',
            'E': 'II ve III',
        },
        'C',
        'III YANLIŞ: adi şirketin tüzel kişiliği yoktur (TBK md. 620 vd.). IV YANLIŞ: TTK md. 211 uyarınca kollektif şirket yalnızca GERÇEK KİŞİLER arasında kurulur. I ve II doğrudur.',
        '6102 sayili Turk Ticaret Kanunu',
    ),
    # düzey 2
    '0060': patch(
        '6102 sayılı Türk Ticaret Kanunu’na göre, aşağıdakilerden hangisi geçerli bir tür değiştirme değildir?',
        {
            'A': 'Komandit şirketin kollektif şirkete dönüşmesi',
            'B': 'Limited şirketin kooperatife dönüşmesi',
            'C': 'Anonim şirketin limited şirkete dönüşmesi',
            'D': 'Kollektif şirketin anonim şirkete dönüşmesi',
            'E': 'Kooperatifin kollektif şirkete dönüşmesi',
        },
        'E',
        'TTK md. 181: sermaye şirketi başka tür bir sermaye şirketine veya kooperatife; kollektif ve komandit şirket sermaye şirketine, kooperatife veya birbirine dönüşebilir. KOOPERATİF ise yalnız bir SERMAYE ŞİRKETİNE dönüşebilir.',
        ref='6102 sayılı Türk Ticaret Kanunu md. 181',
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
    print(f"1 paket / {len(PATCHES)} soru ('Ticaret Sirketleri' yapisal kalibrasyon) iki repoda dogrulandi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
