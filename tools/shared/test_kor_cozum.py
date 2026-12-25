#!/usr/bin/env python3
import json
import tempfile
import unittest
from pathlib import Path

import kor_cozum as kc


def soru(i, anahtar="B"):
    return kc.normallestir({
        "id": f"gizli-kimlik-{i}", "ders": "vergi", "stem": f"Kök {i}?",
        "options": {h: f"şık {h}{i}" for h in "ABCDE"}, "answer": anahtar,
        "solution": f"GIZLI-COZUM {i}", "source": {"legislationRef": "GIZLI-DAYANAK"},
    })


def cevapla(gizli, i, asil=None, **ek):
    """Çözücü i'nin, asıl harfi `asil` olan şıkkı işaretlediği cevaplar."""
    out = []
    for kod, s in gizli.items():
        ters = {a: g for g, a in s["esleme"][i].items()}
        out.append({"kod": kod, "cevap": ters[asil or s["anahtar"]], "dogrulandi": True, **ek})
    return out


def uygun(gizli):
    return [{"kod": k, "karar": "UYGUN"} for k in gizli]


class KorCozumTest(unittest.TestCase):
    def setUp(self):
        self.gorevler, self.gizli = kc.hazirla([soru(i) for i in range(20)], 7)

    def test_gorev_anahtari_sizdirmaz(self):
        metin = json.dumps(self.gorevler, ensure_ascii=False)
        for yasak in ("gizli-kimlik", "GIZLI", "anahtar", "ozet", "esleme", "vergi"):
            self.assertNotIn(yasak, metin)

    def test_iki_cozucude_sira_farkli_icerik_ayni(self):
        a, b = self.gorevler
        self.assertNotEqual([g["kod"] for g in a], [g["kod"] for g in b])
        b = {g["kod"]: g for g in b}
        self.assertTrue(any(g["siklar"] != b[g["kod"]]["siklar"] for g in a))
        for g in a:
            self.assertEqual(set(g["siklar"].values()), set(b[g["kod"]]["siklar"].values()))

    def karar(self, c1, c2, d):
        return kc.degerlendir(self.gizli, [c1, c2], d)

    def test_uyum_onay_verir(self):
        s = self.karar(cevapla(self.gizli, 0), cevapla(self.gizli, 1), uygun(self.gizli))
        self.assertEqual({x["karar"] for x in s}, {"ONAY"})

    def test_tek_uyusmazlik_yeter(self):
        s = self.karar(cevapla(self.gizli, 0), cevapla(self.gizli, 1, "C"), uygun(self.gizli))
        self.assertEqual({x["karar"] for x in s}, {"INCELE"})
        self.assertEqual(s[0]["kor_cevaplar"], ["B", "C"])

    def test_dogru_sik_yok_ikinci_dogru_ve_hatali_cozum_incelenir(self):
        iyi = cevapla(self.gizli, 1)
        yok = [{"kod": k, "cevap": None} for k in self.gizli]
        cift = cevapla(self.gizli, 0)
        for c in cift:
            c["savunulabilir"] = [next(h for h in "ABCDE" if h != c["cevap"])]
        hatali = [{"kod": k, "karar": "HATALI"} for k in self.gizli]
        for c1, d in ((yok, uygun(self.gizli)), (cift, uygun(self.gizli)),
                      (cevapla(self.gizli, 0), hatali)):
            self.assertEqual({x["karar"] for x in self.karar(c1, iyi, d)}, {"INCELE"})

    def test_cekince_onayi_durdurur(self):
        c1, c2, d = cevapla(self.gizli, 0), cevapla(self.gizli, 1), uygun(self.gizli)
        c1[0]["cekince"] = "E muhtarlar için doğru değil"
        d[1]["cekince"] = "Koşul eksik"
        s = {x["kod"]: x["karar"] for x in self.karar(c1, c2, d)}
        self.assertEqual([k for k in s if s[k] == "NOTLU"], [c1[0]["kod"], d[1]["kod"]])
        d[1]["karar"] = "HATALI"
        s = {x["kod"]: x["karar"] for x in self.karar(c1, c2, d)}
        self.assertEqual(s[d[1]["kod"]], "INCELE")

    def test_kendi_cevabini_savunulabilir_yazmak_sorun_degil(self):
        c = cevapla(self.gizli, 0)
        for x in c:
            x["savunulabilir"] = [x["cevap"]]
        s = self.karar(c, cevapla(self.gizli, 1), uygun(self.gizli))
        self.assertEqual({x["karar"] for x in s}, {"ONAY"})

    def test_eksik_cevap_onaylanmaz_bozuk_kod_hata_verir(self):
        s = self.karar(cevapla(self.gizli, 0)[1:], cevapla(self.gizli, 1), uygun(self.gizli)[1:])
        self.assertEqual(sum(x["karar"] == "INCELE" for x in s), 1)
        c = cevapla(self.gizli, 0)
        for bozuk in (c + [c[0]], c + [{"kod": "S1", "cevap": "A"}],
                      [{**c[0], "cevap": "F"}] + c[1:]):
            with self.assertRaises(ValueError):
                self.karar(bozuk, cevapla(self.gizli, 1), uygun(self.gizli))

    def test_kayit_son_satiri_alir_ve_degisen_soruda_duser(self):
        s = soru(1)
        with tempfile.TemporaryDirectory() as d:
            yol = Path(d) / "k.jsonl"
            self.assertEqual(kc.durum_of(s, kc.kayit_oku(yol)), "YOK")
            for karar in ("INCELE", "ONAY"):
                kc.kayit_ekle(yol, [{"id": s["id"], "ozet": kc.ozet(s), "karar": karar}])
            kayit = kc.kayit_oku(yol)
        self.assertEqual(kc.durum_of(s, kayit), "ONAY")
        for alan, yeni in (("kok", "x"), ("anahtar", "C"), ("cozum", "x"), ("dayanak", "x"),
                           ("siklar", {**s["siklar"], "E": "x"}), ("ortak_veri", {"title": "x"})):
            self.assertEqual(kc.durum_of({**s, alan: yeni}, kayit), "ESKI", alan)

    def test_butun_havuz_hazirlanabilir(self):
        sorular = kc.yukle()
        gorevler, gizli = kc.hazirla(list(sorular.values())[:9000], 1)
        self.assertEqual(len(gorevler[0]), len(gizli))


if __name__ == "__main__":
    unittest.main()
