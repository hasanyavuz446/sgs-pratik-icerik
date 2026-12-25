#!/usr/bin/env python3
import importlib.util
import json
import os
import tempfile
import unittest


AUDIT_PATH = os.path.join(os.path.dirname(__file__), "..", "audit.py")
SPEC = importlib.util.spec_from_file_location("sgs_audit", AUDIT_PATH)
audit = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(audit)

GENEL_KOK = "Aşağıdakilerden hangisi muhasebenin temel kavramlarından biri değildir?"


def soru(qid, stem, options, answer="A", ders="finansal_muhasebe"):
    return {
        "id": qid,
        "ders": ders,
        "konu": "muhasebenin_temel_kavramlari",
        "stem": stem,
        "options": options,
        "answer": answer,
        "solution": f"Gerekçe. Doğru cevap {answer}.",
    }


def audit_et(questions):
    """Geçici dosyaya yazıp audit'i çalıştırır, FATAL listesini döndürür."""
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as fh:
        json.dump(questions, fh, ensure_ascii=False)
        path = fh.name
    try:
        _, issues = audit.audit(path)
        return [msg for level, msg in issues if level == "FATAL"]
    finally:
        os.unlink(path)


def sorunlar(questions):
    """Geçici dosyada denetimi çalıştırıp bütün seviye/mesaj çiftlerini döndürür."""
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as fh:
        json.dump(questions, fh, ensure_ascii=False)
        path = fh.name
    try:
        return audit.audit(path)[1]
    finally:
        os.unlink(path)


def havuz(uzunluklar, answer_index):
    """Verilen karakter uzunluklarında 5 şıklı 30 soruluk havuz üretir.

    `answer_index`, doğru cevabın `uzunluklar` içindeki konumudur; şıklar
    A–E'ye sırayla dağıtılır, doğru harf her soruda kaydırılarak harf dizisi
    dengeli tutulur (harf örüntüsü dedektörünü tetiklememesi için).
    """
    questions = []
    for i in range(30):
        kaydir = i % 5
        metinler = uzunluklar[-kaydir:] + uzunluklar[:-kaydir] if kaydir else list(uzunluklar)
        yer = (answer_index + kaydir) % 5
        options = {harf: f"{'x' * metinler[j]} {i}" for j, harf in enumerate("ABCDE")}
        questions.append(soru(f"q{i}", f"{i}. soru kökü nedir?", options, answer="ABCDE"[yer]))
    return questions


class SgsAuditTest(unittest.TestCase):
    def test_yazimi_farkli_esit_sayisal_siklar_fataldir(self):
        es = audit.es_degerli_siklar
        self.assertEqual(es({"A": "2,00", "B": "1,75", "C": "1,50", "D": "1,5", "E": "1,25"}),
                         [("C", "D")])
        self.assertEqual(es({"A": "1.500 ₺", "B": "1500 TL", "C": "%6", "D": "6%", "E": "-3"}),
                         [("A", "B"), ("C", "D")])
        # Birim, yüzde ve işaret farkı ile sayı dışı metin eş değer sayılmaz.
        self.assertEqual(es({"A": "6", "B": "%6", "C": "6 gün", "D": "6 ay", "E": "-6"}), [])
        self.assertEqual(es({"A": "2 ve 1,5", "B": "2 ve 1,50", "C": "I", "D": "II", "E": "Yok"}), [])

        siklar = {"A": "0,6", "B": "1,80", "C": "1,50", "D": "1,20", "E": "0,60"}
        self.assertTrue(any("aynı değer" in m for m in audit_et([soru("x", "Oran kaçtır?", siklar)])))
        siklar["E"] = "0,90"
        self.assertFalse(any("aynı değer" in m for m in audit_et([soru("x", "Oran kaçtır?", siklar)])))

    def test_short_nonperiodic_sequence_is_allowed(self):
        self.assertFalse(audit.letter_pattern("ABCDEBACDE"))

    def test_repeating_sequence_is_rejected(self):
        self.assertTrue(audit.letter_pattern("ABCDEABCDEABCDE"))

    def test_dogal_dagilim_tam_esit_olmak_zorunda_degil(self):
        sequence = "CDBCDACABCDAADEBECCBCEAAEAEEDABEBDBEDCBAEEDDBCAADEAABCCBDBBC"
        questions = []
        for i, answer in enumerate(sequence):
            options = {letter: f"{i}-{letter} seçeneği" for letter in "ABCDE"}
            questions.append(soru(
                f"q{i}", f"{i}. uygulama sorusunun doğru sonucu hangisidir?", options,
                answer=answer,
            ))

        self.assertFalse(audit.letter_pattern(sequence))
        self.assertEqual(
            [msg for _, msg in sorunlar(questions) if "cevap harfi dağılımı dengesiz" in msg],
            [],
        )

    def test_ayni_kok_farkli_siklar_kopya_sayilmaz(self):
        """Genel kök farklı şıklarla meşru olarak tekrar eder — 43 sahte FATAL'ın kaynağı."""
        fatals = audit_et([
            soru("q1", GENEL_KOK, {"A": "Tarafsızlık", "B": "Sosyal Sorumluluk",
                                   "C": "Parayla Ölçülme", "D": "Vergiye mutlak uygunluk",
                                   "E": "İhtiyatlılık"}, answer="D"),
            soru("q2", GENEL_KOK, {"A": "Tam Açıklama", "B": "Gizlilik", "C": "Özün Önceliği",
                                   "D": "Tutarlılık", "E": "Önemlilik"}, answer="B"),
        ])
        self.assertEqual([f for f in fatals if "yinelenen soru" in f], [])

    def test_ayni_kok_ayni_siklar_kopya_sayilir(self):
        """Gerçek kopya hâlâ yakalanmalı."""
        secenekler = {"A": "Tam Açıklama", "B": "Gizlilik", "C": "Özün Önceliği",
                      "D": "Tutarlılık", "E": "Önemlilik"}
        fatals = audit_et([
            soru("q1", GENEL_KOK, dict(secenekler), answer="B"),
            soru("q2", GENEL_KOK, dict(secenekler), answer="B"),
        ])
        self.assertTrue(any("yinelenen soru" in f and "q2" in f for f in fatals), fatals)

    def test_siklari_permute_edilmis_kopya_yakalanir(self):
        """Aynı şıklar harf sırası değiştirilerek çoğaltılmışsa yine kopyadır."""
        fatals = audit_et([
            soru("q1", GENEL_KOK, {"A": "Tam Açıklama", "B": "Gizlilik", "C": "Özün Önceliği",
                                   "D": "Tutarlılık", "E": "Önemlilik"}, answer="B"),
            soru("q2", GENEL_KOK, {"A": "Gizlilik", "B": "Tam Açıklama", "C": "Tutarlılık",
                                   "D": "Özün Önceliği", "E": "Önemlilik"}, answer="A"),
        ])
        self.assertTrue(any("yinelenen soru" in f and "q2" in f for f in fatals), fatals)


class CozumHarfiTest(unittest.TestCase):
    def test_cozum_harfi_cevapla_uyusmuyorsa_fatal(self):
        q = soru("q1", "Kök?", {"A": "a", "B": "b", "C": "c", "D": "d", "E": "e"}, answer="C")
        q["solution"] = "Gerekçe burada. Doğru cevap B."
        self.assertTrue(any("çözüm" in f for f in audit_et([q])), audit_et([q]))

    def test_cozum_harfi_uyusuyorsa_temiz(self):
        q = soru("q1", "Kök?", {"A": "a", "B": "b", "C": "c", "D": "d", "E": "e"}, answer="C")
        q["solution"] = "Gerekçe burada. Doğru cevap C."
        self.assertEqual([f for f in audit_et([q]) if "çözüm" in f], [])

    def test_kalin_harf_atfi_yeniden_harflendirmede_yakalanir(self):
        # Olumsuz kökte "**E yanlıştır.**" yazılmış, builder harfleri yeniden dağıtmış.
        q = soru("q1", "Hangisi yanlıştır?", {"A": "a", "B": "b", "C": "c", "D": "d", "E": "e"}, answer="C")
        q["solution"] = "**E yanlıştır.** Gerekçe burada."
        self.assertTrue(any("şıkkını anıyor" in f for f in audit_et([q])), audit_et([q]))
        q["solution"] = "Gerekçe burada; bu nedenle **C yanlıştır**."
        self.assertEqual([f for f in audit_et([q]) if "şıkkını anıyor" in f], [])

    def test_tek_basina_kalin_harf_atfi_yakalanir(self):
        q = soru("q1", "Hangisi doğrudur?", {"A": "a", "B": "b", "C": "c", "D": "d", "E": "e"}, answer="D")
        q["solution"] = "Doğru eşleştirme **B**'dir: gerekçe."
        self.assertTrue(any("şıkkını anıyor" in f for f in audit_et([q])), audit_et([q]))

    def test_yanlis_olan_harf_atfi_yakalanir(self):
        # "**YANLIŞ olan D'dir:**" yazılmış, cevap A (iki soruda canlıda bulundu).
        q = soru("q1", "Hangisi yanlıştır?", {"A": "a", "B": "b", "C": "c", "D": "d", "E": "e"}, answer="A")
        q["solution"] = "**YANLIŞ olan D'dir:** Gerekçe burada."
        self.assertTrue(any("şıkkını anıyor" in f for f in audit_et([q])), audit_et([q]))
        q["solution"] = "**Yanlış olan A'dır:** Gerekçe burada."
        self.assertEqual([f for f in audit_et([q]) if "şıkkını anıyor" in f], [])


class GorunumTest(unittest.TestCase):
    def test_tablo_satirina_yapisan_soru_yakalanir(self):
        kok = "Bilgiler:\n\n| Kalem | Tutar |\n|---|---|\n| Satış | 280 | Buna göre hangisi yanlıştır?"
        q = soru("q1", kok, {"A": "a", "B": "b", "C": "c", "D": "d", "E": "e"}, answer="C")
        self.assertTrue(any("tablo" in f for f in audit_et([q])), audit_et([q]))
        q["stem"] = "Bilgiler:\n\n| Kalem | Tutar |\n|---|---|\n| Satış | 280 |\n\nBuna göre hangisi yanlıştır?"
        self.assertEqual([f for f in audit_et([q]) if "tablo" in f], [])
        q["stem"] = "|x − 2| ≤ 5 koşulunu sağlayan kaç tam sayı vardır?"
        self.assertEqual([f for f in audit_et([q]) if "tablo" in f], [])

    def test_isaretsiz_alti_cizili_atfi_yakalanir(self):
        q = soru("q1", "\"Eve koşarak geldi.\" cümlesinde altı çizili bölümün anlamı nedir?",
                 {"A": "a", "B": "b", "C": "c", "D": "d", "E": "e"})
        self.assertTrue(any("işaretli" in f for f in audit_et([q])), audit_et([q]))
        q["stem"] = "\"Eve **koşarak** geldi.\" cümlesinde altı çizili sözcüğün anlamı nedir?"
        self.assertEqual([f for f in audit_et([q]) if "işaretli" in f], [])

    def test_ham_kod_citi_kullaniciya_tasinamaz(self):
        q = soru("q1", "Kök?", {"A": "```text\n100 KASA  1.000\n```", "B": "b",
                                  "C": "c", "D": "d", "E": "e"})
        self.assertTrue(any("kod çiti" in f for f in audit_et([q])), audit_et([q]))

    def test_kucuk_harfli_bu_kelimesi_cevap_harfi_sanilmaz(self):
        """`re.I` ile arayan bir regex 'Doğru seçenek bu…' içindeki b'yi B sanar."""
        q = soru("q1", "Kök?", {"A": "a", "B": "b", "C": "c", "D": "d", "E": "e"}, answer="C")
        q["solution"] = "Doğru seçenek bu nedenle kapanış kuruna dayanır."
        self.assertEqual([f for f in audit_et([q]) if "çözüm" in f], [])


class KorOgrenciTest(unittest.TestCase):
    """Şıkların içerikten bağımsız örüntü sızdırması — soru okumadan çözülebilirlik."""

    def test_dogru_hep_en_uzunsa_yakalanir(self):
        """Babanın en baştaki şikâyeti. Eski dedektör 1.5× eşiğinin altını kaçırıyordu."""
        # 150 ↔ 100: oran 1.5'in ALTINDA, yani eski dedektör bunu onaylardı.
        fatals = audit_et(havuz([150, 100, 100, 100, 100], answer_index=0))
        self.assertTrue(any("kör öğrenci" in f for f in fatals), fatals)

    def test_dogru_hep_en_kisaysa_da_yakalanir(self):
        """Ters yön de aynı derecede zararlı: 'en kısayı işaretle' de bir kuraldır."""
        fatals = audit_et(havuz([60, 100, 100, 100, 100], answer_index=0))
        self.assertTrue(any("kör öğrenci" in f for f in fatals), fatals)

    def test_boy_dengeliyse_temiz(self):
        """Doğru şık boy sıralamasında gezinirse örüntü yoktur — yanlış alarm olmamalı."""
        fatals = audit_et(havuz([140, 120, 100, 80, 60], answer_index=2))
        self.assertEqual([f for f in fatals if "kör öğrenci" in f], [])

    def test_esit_uzunluklar_boy_ipucu_sayilmaz(self):
        """Eşit boydaki şıklar birbirinden ayırt edilemez; iki uçta da sayılmamalıdır."""
        uzun, kisa, olcum = audit.boy_egilimi(havuz([20, 20, 20, 20, 20], answer_index=0))
        self.assertEqual((uzun, kisa, olcum), (0, 0, 30))

    def test_sayisal_ortanca_deger_yakalanir(self):
        """Tutar şıklarında boy eşittir; ipucu büyüklük sırasındadır.

        Çeldiriciler doğru değerin altına ve üstüne ikişer yazılınca doğru cevap hep
        ortanca kalır. Boy stratejileri bunu göremez (bütün şıklar aynı uzunlukta).
        """
        questions = []
        for i in range(30):
            dogru = 40_000 + i * 1_000
            degerler = [dogru - 4_000, dogru - 2_000, dogru, dogru + 2_000, dogru + 4_000]
            rnd = [2, 0, 4, 1, 3]
            sira = rnd[i % 5:] + rnd[:i % 5]
            options = {h: f"{degerler[j]:,} ₺".replace(",", ".") for h, j in zip("ABCDE", sira)}
            harf = "ABCDE"[sira.index(2)]
            questions.append(soru(f"q{i}", f"{i}. işletmenin tutarı kaç ₺'dir?", options, answer=harf))
        fatals = audit_et(questions)
        self.assertTrue(any("kör öğrenci" in f and "sayısal" in f for f in fatals), fatals)

    def test_sayisal_sira_dagiliminda_temiz(self):
        """Doğru değer sıralamada gezinirse sayısal strateji yanlış alarm vermez."""
        questions = []
        for i in range(30):
            dogru = 140_000 + i * 1_000
            r = i % 5
            degerler = [dogru + (j - r) * 2_000 for j in range(5)]
            sira = [(j + 2 * i) % 5 for j in range(5)]
            options = {h: f"{degerler[j]:,} ₺".replace(",", ".") for h, j in zip("ABCDE", sira)}
            harf = "ABCDE"[sira.index(r)]
            questions.append(soru(f"q{i}", f"{i}. işletmenin tutarı kaç ₺'dir?", options, answer=harf))
        fatals = audit_et(questions)
        self.assertEqual([f for f in fatals if "kör öğrenci" in f], [])

    def test_dolgu_yalniz_celdiricideyse_yakalanir(self):
        """Dolgu kalıbı yalnız çeldiricilerde ise kalıp 'yanlış' işareti olur."""
        questions = []
        for i in range(30):
            yer = i % 5
            options = {}
            for j, harf in enumerate("ABCDE"):
                options[harf] = (f"{i}. doğru önerme burada yer alır" if j == yer
                                 else f"{i}-{j}. önerme her hâlde uygulanmak zorunda bulunmaktadır")
            questions.append(soru(f"q{i}", f"{i}. soru kökü nedir?", options, answer="ABCDE"[yer]))
        fatals = audit_et(questions)
        self.assertTrue(any("kör öğrenci" in f for f in fatals), fatals)

    def test_mutlak_dil_isareti_boy_esitken_de_yakalanir(self):
        """Sözcük tell'i: boy ölçen stratejilerin göremediği eleme ipucu.

        Şıklar EŞİT uzunlukta, dolayısıyla "en kısayı/uzunu seç" ve "ortadan
        tahmin et" hiçbir şey bulamaz. Ayrıcı işaret yalnız `hiçbir biçimde` —
        eski DOLGU kümesinde YOK. Aday işaretlileri eleyip kalandan seçtiğinde
        doğruyu bulur; bunu ancak altıncı strateji görür.
        """
        questions = []
        for i in range(30):
            yer = i % 5
            options = {}
            for j, harf in enumerate("ABCDE"):
                options[harf] = (f"{i:02d}{j} kalem dönemde yeniden ölçülür ve fark kâra yazılır"
                                 if j == yer else
                                 f"{i:02d}{j} kalem hiçbir biçimde ölçülmez ve fark hiç doğurmaz")
            uzunluklar = {len(v) for v in options.values()}
            self.assertEqual(len(uzunluklar), 1, f"şıklar eşit uzunlukta olmalı: {uzunluklar}")
            questions.append(soru(f"q{i}", f"{i}. soru kökü nedir?", options, answer="ABCDE"[yer]))
        fatals = audit_et(questions)
        self.assertTrue(any("kör öğrenci" in f for f in fatals), fatals)

    def test_anlamli_hicbir_kullanimi_isaret_sayilmaz(self):
        """`hiçbir istisna/fark/etkisi` iddianın kendisidir, mutlak dil kalıbı değil.

        Bunları işaret saymak, meşru çeldiricileri eleyip yanlış alarm üretir.
        """
        self.assertIsNone(audit.ELEME_ISARETI.search("Kural hiçbir istisna tanımaz"))
        self.assertIsNone(audit.ELEME_ISARETI.search("İki kurum arasında hiçbir fark yoktur"))
        self.assertIsNone(audit.ELEME_ISARETI.search("Bu durumun hiçbir etkisi bulunmaz"))
        self.assertIsNotNone(audit.ELEME_ISARETI.search("Tutar hiçbir biçimde düzeltilmez"))
        self.assertIsNotNone(audit.ELEME_ISARETI.search("Kalem her hâlde kapanış kuruyla çevrilir"))

    def test_oncul_secicileri_atma_sikki_sayilmaz(self):
        """'Yalnız I', 'II ve III' meşru olarak tekrar eder — atma-şıkkı değildir."""
        questions = []
        for i in range(30):
            yer = i % 5
            metinler = ["I ve II", "I, II ve III", "Yalnız I", "II ve III", "I ve III"]
            options = {harf: metinler[j] for j, harf in enumerate("ABCDE")}
            questions.append(soru(f"q{i}", f"{i}. hangileri doğrudur?\n\nI. a\n\nII. b\n\nIII. c",
                                  options, answer="ABCDE"[yer]))
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as fh:
            json.dump(questions, fh, ensure_ascii=False)
            path = fh.name
        try:
            _, issues = audit.audit(path)
        finally:
            os.unlink(path)
        self.assertEqual([m for _, m in issues if "atma-şıkkı" in m], [])


class TekrarTest(unittest.TestCase):
    """Alıştırma ↔ klon ayrımı. Kural yalnız 'aynı şablon' derse matematiği yakar."""

    def sayisal(self, qid, a, b, cevap):
        return soru(qid, f"Baz yılda {a} ₺ olan kalem {b} ₺ olmuştur. Trend yüzdesi kaçtır?",
                    {"A": cevap, "B": "%90", "C": "%150", "D": "%75", "E": "%200"}, answer="A")

    def test_ayni_sablon_ayni_cevap_klondur(self):
        """600.000/500.000 ve 960.000/800.000 → ikisi de %120: aynı işlem, aynı sonuç."""
        fatals = audit_et([self.sayisal("q1", "500.000", "600.000", "%120"),
                           self.sayisal("q2", "800.000", "960.000", "%120")])
        self.assertTrue(any("aynı şablon VE aynı cevap" in f for f in fatals), fatals)

    def test_ayni_sablon_farkli_cevap_alistirmadir(self):
        """Mekanik beceride şablon tekrarı istenen şeydir — yakılmamalı."""
        fatals = audit_et([self.sayisal("q1", "500.000", "600.000", "%120"),
                           self.sayisal("q2", "200.000", "260.000", "%130")])
        self.assertEqual([f for f in fatals if "aynı şablon" in f], [])

    def test_ilk_soru_farkli_cevapliysa_sonraki_klonlar_kacmaz(self):
        """Şablon başına yalnız İLK soruyu tutan sürüm bu çifti kaçırıyordu.

        İskelet üçünde de aynı; ilki %120, sonraki İKİSİ %130. Yalnız ilke bakan
        bir dedektör 2↔3'ü hiç karşılaştırmaz. Klonu bu yamanın kendi assertion'ı
        buldu, denetim değil.
        """
        fatals = audit_et([self.sayisal("q1", "500.000", "600.000", "%120"),
                           self.sayisal("q2", "200.000", "260.000", "%130"),
                           self.sayisal("q3", "600.000", "780.000", "%130")])
        self.assertTrue(any("q3" in f and "q2" in f for f in fatals), fatals)

    def test_artis_ve_azalis_ayni_cevap_sayilmaz(self):
        """“%10” ile “−%10” farklı cevaplardır; biri artış, öteki azalış.

        `metin()` sözcük olmayan karakteri attığı için ikisini de “10” yapıyor
        ve 4 sahte klon üretiyordu. Cevap karşılaştırması işaretleri korumalı.
        """
        fatals = audit_et([self.sayisal("q1", "400.000", "440.000", "%10"),
                           self.sayisal("q2", "400.000", "360.000", "\u2212%10")])
        self.assertEqual([f for f in fatals if "aynı şablon" in f], [])

    def test_birebir_ayni_cozum_yakalanir(self):
        ortak = "Trend yüzdesi, cari dönem tutarının baz yıl tutarına bölünüp yüz ile çarpılmasıdır."
        a = self.sayisal("q1", "500.000", "600.000", "%120"); a["solution"] = ortak
        b = self.sayisal("q2", "200.000", "260.000", "%130"); b["solution"] = ortak
        self.assertTrue(any("birebir aynı" in f for f in audit_et([a, b])))


class GuncellikTest(unittest.TestCase):
    def test_ciplak_mevzuat_orani_cevapsa_uyari(self):
        q = soru("q1", "Türkiye'de teslim edilen mallarda KDV oranı yüzde kaçtır?",
                 {"A": "%20", "B": "%1", "C": "%10", "D": "%8", "E": "%18"}, answer="A")
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as fh:
            json.dump([q], fh, ensure_ascii=False)
            path = fh.name
        try:
            _, issues = audit.audit(path)
        finally:
            os.unlink(path)
        self.assertTrue(any("sayısal mevzuat" in m for _, m in issues), issues)

    def test_guncel_yil_ve_kaynakli_dogrudan_oran_serbesttir(self):
        q = soru("q1", "Türkiye'de teslim edilen mallarda KDV oranı yüzde kaçtır?",
                 {"A": "%20", "B": "%1", "C": "%10", "D": "%8", "E": "%18"}, answer="A")
        q["validYear"] = 2026
        q["source"] = {"legislationRef": "3065 sayılı KDVK m. 28 ve ilgili CB Kararı"}
        self.assertEqual([m for _, m in sorunlar([q]) if "sayısal mevzuat" in m], [])

    def test_guncel_yil_ve_kaynakli_dogrudan_sure_serbesttir(self):
        q = soru("q1", "İlgili kanuna göre başvuru süresi kaç gündür?",
                 {"A": "30 gün", "B": "7 gün", "C": "10 gün", "D": "15 gün", "E": "60 gün"})
        q["validYear"] = 2026
        q["source"] = {"legislationRef": "Örnek Kanun m. 10/2"}
        self.assertEqual([m for _, m in sorunlar([q]) if "sayısal mevzuat" in m], [])

    def test_turetilmis_oran_uyari_degildir(self):
        """'4 yıllık ömrün amortisman oranı %25' türetilmiştir; mevzuat değişse bayatlamaz."""
        q = soru("q1", "Faydalı ömrü 4 yıl olan bir varlığın yıllık amortisman oranı yüzde kaçtır?",
                 {"A": "%25", "B": "%10", "C": "%40", "D": "%50", "E": "%20"}, answer="A")
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as fh:
            json.dump([q], fh, ensure_ascii=False)
            path = fh.name
        try:
            _, issues = audit.audit(path)
        finally:
            os.unlink(path)
        self.assertEqual([m for _, m in issues if "mevzuat oranı" in m], [])

    def test_cari_oran_finansal_rasyodur_uyari_degildir(self):
        """“Cari oran” = current ratio; “hâlihazırda geçerli oran” değil.

        İlk sürüm bunu kalıba alıp Mali Tablolar Analizi'nin temel terimini
        10 kez mevzuat ihlali sandı.
        """
        q = soru("q1", "Cari oran aşağıdakilerden hangisiyle hesaplanır?",
                 {"A": "Dönen Varlıklar ÷ Kısa Vadeli Yabancı Kaynaklar",
                  "B": "Dönen Varlıklar ÷ Toplam Varlıklar", "C": "Öz Kaynaklar ÷ Toplam Varlıklar",
                  "D": "Net Satışlar ÷ Stoklar", "E": "Duran Varlıklar ÷ Öz Kaynaklar"}, answer="A")
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as fh:
            json.dump([q], fh, ensure_ascii=False)
            path = fh.name
        try:
            _, issues = audit.audit(path)
        finally:
            os.unlink(path)
        self.assertEqual([m for _, m in issues if "dönem/oran vermeden" in m], [])

    def test_yururlukteki_oran_uyaridir(self):
        q = soru("q1", "Bir teslimde yürürlükteki oran üzerinden hesaplanacak vergi nedir?",
                 {"A": "Katma Değer Vergisi", "B": "Damga Vergisi", "C": "Emlak Vergisi",
                  "D": "Motorlu Taşıtlar Vergisi", "E": "Veraset Vergisi"}, answer="A")
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as fh:
            json.dump([q], fh, ensure_ascii=False)
            path = fh.name
        try:
            _, issues = audit.audit(path)
        finally:
            os.unlink(path)
        self.assertTrue(any("dönem/oran vermeden" in m for _, m in issues), issues)

    def test_kokte_verilen_oran_uyari_degildir(self):
        """Oran kökte verilmişse ölçülen kayıttır; soru kendi içinde tutarlı kalır."""
        q = soru("q1", "5.000 ₺ + %20 KDV ile satılan malın toplam tutarı kaç ₺'dir?",
                 {"A": "6.000 ₺", "B": "5.000 ₺", "C": "5.200 ₺", "D": "4.000 ₺", "E": "6.500 ₺"},
                 answer="A")
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as fh:
            json.dump([q], fh, ensure_ascii=False)
            path = fh.name
        try:
            _, issues = audit.audit(path)
        finally:
            os.unlink(path)
        self.assertEqual([m for _, m in issues if "mevzuat oranı" in m], [])


class KokProfiliTest(unittest.TestCase):
    def test_matematikte_kisa_formul_koku_tek_basina_uyari_degildir(self):
        qs = []
        for i in range(30):
            qs.append(soru(f"q{i}", f"x + {i} = {i + 2} ise x kaçtır?",
                           {"A": f"{i}-a", "B": f"{i}-b", "C": f"{i}-c",
                            "D": f"{i}-d", "E": f"{i}-e"}, answer="ABCDE"[i % 5],
                           ders="matematik"))
        self.assertEqual([m for _, m in sorunlar(qs) if "kök profili" in m], [])
        self.assertEqual([m for _, m in sorunlar(qs) if "sayısal mevzuat" in m], [])


if __name__ == "__main__":
    unittest.main()
