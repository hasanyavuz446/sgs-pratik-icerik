#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SMMM audit.py için davranış testleri."""

import json
import importlib.util
import os
import random
import tempfile
import unittest


AUDIT_PATH = os.path.join(os.path.dirname(__file__), "..", "audit", "audit.py")
SPEC = importlib.util.spec_from_file_location("content_audit", AUDIT_PATH)
audit = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(audit)


TOKENS = [
    "ambar",
    "envanter",
    "dönüştürme",
    "finansman",
    "değerleme",
    "raporlama",
    "mutabakat",
    "sınıflandırma",
    "karşılaştırma",
    "tahakkuk",
    "dönemsellik",
    "önemlilik",
    "ölçümleme",
    "sunumlama",
    "belgelendirme",
    "doğrulama",
    "gözdengeçirme",
    "yetkilendirme",
    "ilişkilendirme",
    "çözümleme",
]


def answer_letters():
    rng = random.Random(20260717)
    values = list("ABCDE") * 4
    while True:
        rng.shuffle(values)
        seq = "".join(values)
        if not any(issue[0] == "FATAL" for issue in audit.letter_pattern(seq)):
            return values[:]


def clean_pack():
    letters = answer_letters()
    result = []
    for index, token in enumerate(TOKENS):
        choices = {
            "A": f"{token} işleminin temel koşulunu açıklar",
            "B": f"{token} işleminde farklı bir kapsamı esas alır",
            "C": f"{token} işlemine bağlı ikinci ölçütü uygular",
            "D": f"{token} için alternatif değerlendirme yolunu seçer",
            "E": f"{token} sonucunu başka raporlama dönemine aktarır",
        }
        result.append({
            "id": f"quality-{index + 1:04d}",
            "lessonId": "finansal_muhasebe",
            "topicId": "temel_kavramlar",
            "question": (
                f"{token.capitalize()} sürecinde verilen koşullar birlikte değerlendirildiğinde "
                "uygulanması gereken işlem aşağıdakilerden hangisidir?"
            ),
            "choices": choices,
            "correctAnswer": letters[index],
            "explanation": (
                f"{token.capitalize()} sürecinde doğru uygulama, soruda verilen kapsam ve "
                f"dönem koşullarının birlikte değerlendirilmesine dayanır; {token} ölçütü "
                "diğer seçeneklerdeki farklı varsayımları dışarıda bırakır."
            ),
            "source": {
                "kind": "generated",
                "legislationRef": f"TMS Kavramsal Çerçeve, {token} ilkesi",
            },
            "tags": ["Özgün Soru", "2026 Formatı", "Konu Havuzu"],
            "examPeriod": "2026 test sistemine uyumlu özgün soru",
            "legislationVersion": "2026 KGK seti",
            "sourceUpdatedAt": "2026-07-17T00:00:00Z",
        })
    return result


def run_audit(items):
    path = None
    try:
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as handle:
            json.dump(items, handle, ensure_ascii=False)
            path = handle.name
        return audit.audit(path)[2]
    finally:
        if path and os.path.exists(path):
            os.unlink(path)


class AuditTest(unittest.TestCase):
    def test_yazimi_farkli_esit_sayisal_siklar_fataldir(self):
        es = audit.es_degerli_siklar
        self.assertEqual(es({"A": "2,00", "B": "1,75", "C": "1,50", "D": "1,5", "E": "1,25"}),
                         [("C", "D")])
        self.assertEqual(es({"A": "1.500 ₺", "B": "1500 TL", "C": "%6", "D": "6%", "E": "-3"}),
                         [("A", "B"), ("C", "D")])
        # Birim, yüzde ve işaret farkı ile sayı dışı metin eş değer sayılmaz.
        self.assertEqual(es({"A": "6", "B": "%6", "C": "6 gün", "D": "6 ay", "E": "-6"}), [])
        self.assertEqual(es({"A": "2 ve 1,5", "B": "2 ve 1,50", "C": "I", "D": "II", "E": "Yok"}), [])

    def test_split_source_manifest_resolves_content_packages(self):
        with tempfile.TemporaryDirectory() as root:
            content = os.path.join(root, "content")
            package_dir = os.path.join(content, "yeterlilik")
            manifest_dir = os.path.join(content, "v2", "manifests")
            os.makedirs(package_dir)
            os.makedirs(manifest_dir)

            package_path = os.path.join(package_dir, "questions.json")
            with open(package_path, "w", encoding="utf-8") as handle:
                json.dump([], handle)

            manifest_path = os.path.join(manifest_dir, "smmm.json")
            with open(manifest_path, "w", encoding="utf-8") as handle:
                json.dump({
                    "packs": [{
                        "file": "yeterlilik/questions.json",
                        "programIds": ["yeterlilik"],
                    }],
                }, handle)

            self.assertEqual(
                audit.manifest_paths(manifest_path),
                [package_path],
            )

    def test_manifest_rejects_missing_package(self):
        with tempfile.TemporaryDirectory() as root:
            manifest_path = os.path.join(root, "smmm.json")
            with open(manifest_path, "w", encoding="utf-8") as handle:
                json.dump({
                    "packs": [{
                        "file": "yeterlilik/missing.json",
                        "programIds": ["yeterlilik"],
                    }],
                }, handle)

            with self.assertRaisesRegex(FileNotFoundError, "missing.json"):
                audit.manifest_paths(manifest_path)

    def test_clean_pack_has_no_fatal(self):
        issues = run_audit(clean_pack())
        self.assertFalse([issue for issue in issues if issue[0] == "FATAL"], issues)

    def test_systematic_short_correct_answer_is_fatal(self):
        items = clean_pack()
        for item in items:
            answer = item["correctAnswer"]
            item["choices"][answer] = "Kısa doğru ifade"
            for key in "ABCDE":
                if key != answer:
                    item["choices"][key] += " ve adayın değerlendirmesi gereken ek ayrıntılı koşulları içerir"
        issues = run_audit(items)
        self.assertTrue(
            any(level == "FATAL" and code == "cevap-uzunluk" for level, code, _ in issues),
            issues,
        )

    def test_punctuation_tell_is_warning(self):
        items = clean_pack()
        answer = items[0]["correctAnswer"]
        for key in "ABCDE":
            text = items[0]["choices"][key].rstrip(".")
            items[0]["choices"][key] = text if key == answer else text + "."
        issues = run_audit(items)
        self.assertTrue(any(code == "şık-noktalama" for _, code, _ in issues), issues)
        self.assertFalse(any(code == "şık-noktalama" for _, code, _ in run_audit(clean_pack())))

    def test_repeated_solution_is_fatal(self):
        items = clean_pack()
        items[1]["explanation"] = items[0]["explanation"]
        issues = run_audit(items)
        self.assertTrue(
            any(level == "FATAL" and code == "çözüm-tekrarı" for level, code, _ in issues),
            issues,
        )

    def test_number_only_question_variant_is_fatal(self):
        items = clean_pack()
        items[0]["question"] = "Bir işletmede 100 birim stok varsa dönem sonu ölçümü hangisidir?"
        items[1]["question"] = "Bir işletmede 250 birim stok varsa dönem sonu ölçümü hangisidir?"
        items[0]["choices"] = {
            "A": "100 birim üzerinden ölçülür",
            "B": "90 birim üzerinden ölçülür",
            "C": "80 birim üzerinden ölçülür",
            "D": "70 birim üzerinden ölçülür",
            "E": "60 birim üzerinden ölçülür",
        }
        items[1]["choices"] = {
            "A": "250 birim üzerinden ölçülür",
            "B": "225 birim üzerinden ölçülür",
            "C": "200 birim üzerinden ölçülür",
            "D": "175 birim üzerinden ölçülür",
            "E": "150 birim üzerinden ölçülür",
        }
        issues = run_audit(items)
        self.assertTrue(
            any(level == "FATAL" and code == "soru-şablonu" for level, code, _ in issues),
            issues,
        )

    def test_visible_demo_text_is_fatal(self):
        items = clean_pack()
        items[0]["question"] = "Demo Soru: " + items[0]["question"]
        issues = run_audit(items)
        self.assertTrue(
            any(level == "FATAL" and code == "görünür-demo" for level, code, _ in issues),
            issues,
        )

    def test_periodic_answer_key_is_fatal(self):
        items = clean_pack()
        for index, item in enumerate(items):
            item["correctAnswer"] = "ABCDE"[index % 5]
        issues = run_audit(items)
        self.assertTrue(
            any(level == "FATAL" and code == "harf-örüntü" for level, code, _ in issues),
            issues,
        )

    def test_absolute_language_in_distractors_is_fatal(self):
        items = clean_pack()
        for item in items:
            for key in "ABCDE":
                if key != item["correctAnswer"]:
                    item["choices"][key] += " ve hiçbir hâlde değiştirilemez"
        issues = run_audit(items)
        codes = {code for level, code, _ in issues if level == "FATAL"}
        self.assertIn("eleme-işareti", codes, issues)
        self.assertIn("kör-öğrenci", codes, issues)

    def test_law_section_without_citation_or_negative_stem_is_fatal(self):
        items = clean_pack()
        for item in items:
            item["lessonId"] = "is_hukuku"
        issues = run_audit(items)
        messages = [m for level, code, m in issues if level == "FATAL" and code == "sınav-sadakati"]
        self.assertTrue(any("atfı" in m for m in messages), issues)

    def test_law_section_matching_exam_profile_passes(self):
        items = clean_pack()
        for index, item in enumerate(items):
            item["lessonId"] = "is_hukuku"
            ending = "biri değildir?" if index % 5 < 2 else "hangisidir?"
            item["question"] = (
                f"4857 sayılı İş Kanunu’na göre, {TOKENS[index]} sürecinde işverenin uyması "
                f"gereken usul bakımından aşağıdakilerden {ending}"
            )
        issues = run_audit(items)
        self.assertFalse(
            [issue for issue in issues if issue[0] == "FATAL" and issue[1] == "sınav-sadakati"],
            issues,
        )

    def test_section_profile_uses_real_exam_bands(self):
        items = clean_pack()
        for item in items:
            item["lessonId"] = "vergi_usul_kanunu"
        path = None
        try:
            with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as handle:
                json.dump(items, handle, ensure_ascii=False)
                path = handle.name
            issues = audit.bolum_sadakati([path])
        finally:
            if path and os.path.exists(path):
                os.unlink(path)
        self.assertTrue(any(level == "FATAL" and "Vergi" in m for level, _, m in issues), issues)

    def test_standard_citation_with_consonant_softening_counts(self):
        # Gerçek kitapçık: "Türkiye Denetim Standartları, Kalite Yönetim Standardı 1’e göre"
        for stem in ("Kalite Yönetim Standardı 2’ye (KYS 2) göre, aşağıdakilerden hangisi yanlıştır?",
                     "KYS 1’e göre kalite yönetim sisteminin unsurlarından hangisi değildir?",
                     "Bağımsız Denetçiler İçin Etik Kurallar’a göre denetçi ne yapmalıdır?"):
            self.assertTrue(audit.profil.olc(stem, {"A": "x"})["atif"], stem)
        self.assertFalse(audit.profil.olc("Aşağıdakilerden hangisi doğrudur?", {"A": "x"})["atif"])

    def test_constitution_citation_counts(self):
        # Vergi hukuku ilkeleri: "Türkiye Cumhuriyeti Anayasası’na göre" mevzuat atfıdır.
        self.assertTrue(audit.profil.olc("Türkiye Cumhuriyeti Anayasası’na göre, vergilendirmeye ilişkin "
                                         "aşağıdakilerden hangisi doğrudur?", {"A": "x"})["atif"])

    def test_same_stem_in_two_files_is_fatal(self):
        left = clean_pack()
        right = clean_pack()
        for index, item in enumerate(right):
            item["id"] = f"other-{index:04d}"
            for key in item["choices"]:
                item["choices"][key] = item["choices"][key] + " (farklı şık)"
            item["explanation"] = item["explanation"] + " Ayrı paket açıklaması."
        paths = []
        try:
            for items in (left, right):
                with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as handle:
                    json.dump(items, handle, ensure_ascii=False)
                    paths.append(handle.name)
            issues = audit.cross_file_issues(paths)
        finally:
            for path in paths:
                os.unlink(path)
        self.assertTrue(any(code == "dosyalar-arası-kök" for _, code, _ in issues), issues)


if __name__ == "__main__":
    unittest.main()
