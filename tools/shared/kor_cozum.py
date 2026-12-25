#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kör çözüm denetimi: anahtarı görmeyen iki çözücü + ayrı çözüm denetimi.

Biçim denetimleri (`audit.py`) cevabın doğru olduğunu göstermez. Bu araç soruları
çözücülere anahtar, çözüm, dayanak ve kimlik olmadan verir, sonra karşılaştırır.
Aracın kendisi soru çözmez; görev dosyalarını hazırlar ve sonuçları birleştirir.

  1. hazirla      → <gorev>/cozucu-1.json, cozucu-2.json; <gizli>/anahtar.json
                    (iki çözücüde soru ve şık sırası farklıdır)
  2. Çözücüler    → <gorev>/cevap-1.json, cevap-2.json
  3. cozum-gorevi → <gorev>/cozum-denetimi.json (yalnız iki cevap da tamamsa)
  4. Denetçi      → <gorev>/cozum-cevap.json
  5. degerlendir  → <gizli>/sonuc.json; --kayit ile inceleme kaydına ekler
  6. karar        → INCELE ve NOTLU sorular için gerekçeli son karar
  7. durum        → hangi soruların güncel onayı var; --zorunlu ile yayın kapısı

Kayıt, sorunun kullanıcıya görünen bütün içeriğinin özetini taşır: kök, şık,
anahtar, çözüm, dayanak ya da ortak veri değişince eski onay kendiliğinden düşer.
`gizli` klasörünün yolu çözücülere söylenmez.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import random
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HARF = "ABCDE"
KARARLAR = ("ONAY", "DUZELT", "UZMAN")


def yukle(ref: str | None = None) -> dict:
    """Aktif sorular, kimliğe göre. `ref` verilirse o git sürümünden okunur."""
    def oku(yol: str):
        if ref:
            ham = subprocess.run(["git", "show", f"{ref}:content/{yol}"], cwd=ROOT,
                                 check=True, capture_output=True).stdout
            return json.loads(ham)
        return json.loads((ROOT / "content" / yol).read_text(encoding="utf-8"))

    manifest = oku("v2/manifest.json")
    veri = {s["id"]: s for s in oku(manifest["stimuli"])}
    sorular = {}
    for paket in manifest["packs"]:
        for ham in oku(paket["file"]):
            if ham.get("isActive") is not False:
                soru = normallestir(ham, veri.get(ham.get("stimulusId")))
                soru["paket"] = paket["file"]
                sorular[soru["id"]] = soru
    return sorular


def normallestir(ham: dict, veri: dict | None = None) -> dict:
    soru = {
        "id": ham["id"],
        "ders": ham.get("ders") or ham.get("lessonId"),
        "kok": ham.get("stem") or ham.get("question"),
        "siklar": ham.get("options") or ham.get("choices"),
        "anahtar": ham.get("answer") or ham.get("correctAnswer"),
        "cozum": ham.get("solution") or ham.get("explanation"),
        "dayanak": (ham.get("source") or {}).get("legislationRef"),
    }
    if veri:
        soru["ortak_veri"] = {k: veri[k] for k in ("title", "bodyMarkdown", "chart", "caption")
                              if veri.get(k)}
    return soru


def ozet(soru: dict) -> str:
    alan = {k: soru.get(k) for k in
            ("kok", "siklar", "anahtar", "cozum", "dayanak", "ortak_veri")}
    metin = json.dumps(alan, ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(metin.encode("utf-8")).hexdigest()[:16]


def yaz(yol: Path, veri) -> None:
    yol.parent.mkdir(parents=True, exist_ok=True)
    yol.write_text(json.dumps(veri, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def oku_json(yol: Path):
    return json.loads(yol.read_text(encoding="utf-8"))


# --- 1. hazırla -----------------------------------------------------------------

def hazirla(sorular: list[dict], tohum: int) -> tuple[list[list[dict]], dict]:
    """İki çözücünün görev listesi ve gizli eşleme."""
    r = random.Random(tohum)
    kodlar = r.sample(range(1000, 10000), len(sorular))
    gorevler, gizli = [[], []], {}
    for kod, soru in zip((f"S{k}" for k in kodlar), sorular):
        assert sorted(soru["siklar"]) == list(HARF), soru["id"]
        esleme = []
        for cozucu in range(2):
            asil = list(HARF)
            r.shuffle(asil)
            esleme.append(dict(zip(HARF, asil)))  # gösterilen harf → asıl harf
            gorev = {"kod": kod, "soru": soru["kok"],
                     "siklar": {g: soru["siklar"][a] for g, a in esleme[cozucu].items()}}
            if soru.get("ortak_veri"):
                gorev["ortak_veri"] = soru["ortak_veri"]
            gorevler[cozucu].append(gorev)
        gizli[kod] = {**soru, "ozet": ozet(soru), "esleme": esleme}
    for g in gorevler:
        r.shuffle(g)
    return gorevler, gizli


# --- 2-4. cevapların okunması -----------------------------------------------------

def cevap_dizini(cevaplar: list[dict], kodlar) -> dict:
    """Kod → cevap. Bilinmeyen ya da yinelenen kod hatadır; eksik kod boş kalır."""
    dizin = {}
    for c in cevaplar:
        kod = c.get("kod")
        if kod not in kodlar:
            raise ValueError(f"bilinmeyen kod: {kod}")
        if kod in dizin:
            raise ValueError(f"yinelenen kod: {kod}")
        dizin[kod] = c
    return dizin


def asil_cevap(cevap: dict, esleme: dict) -> tuple[str | None, list[str]]:
    harf = cevap.get("cevap")
    if harf is not None and harf not in esleme:
        raise ValueError(f"geçersiz cevap: {cevap}")
    diger = cevap.get("savunulabilir") or []
    if any(d not in esleme for d in diger):
        raise ValueError(f"geçersiz savunulabilir şık: {cevap}")
    return (esleme[harf] if harf else None,
            sorted(esleme[d] for d in diger if d != harf))


def cozum_gorevi(gizli: dict) -> list[dict]:
    alanlar = ("kok", "siklar", "anahtar", "cozum", "dayanak", "ortak_veri")
    return [{"kod": kod, **{a: s[a] for a in alanlar if s.get(a)}}
            for kod, s in sorted(gizli.items())]


# --- 5. değerlendir ---------------------------------------------------------------

def degerlendir(gizli: dict, cevaplar: list[list[dict]], cozum: list[dict]) -> list[dict]:
    dizinler = [cevap_dizini(c, gizli) for c in cevaplar]
    denetim = cevap_dizini(cozum, gizli)
    sonuc = []
    for kod, soru in gizli.items():
        nedenler, cekinceler, notlar, kor = [], [], [], []
        kaynakli = False
        for i, dizin in enumerate(dizinler):
            c = dizin.get(kod)
            if c is None:
                nedenler.append(f"çözücü {i + 1}: cevap yok")
                kor.append(None)
                continue
            harf, diger = asil_cevap(c, soru["esleme"][i])
            kor.append(harf)
            kaynakli |= c.get("dogrulandi") is True
            if harf != soru["anahtar"]:
                nedenler.append(f"çözücü {i + 1}: {harf or 'doğru şık yok'} "
                                f"(anahtar {soru['anahtar']})")
            if diger:
                nedenler.append(f"çözücü {i + 1}: {', '.join(diger)} de savunulabilir")
            if c.get("cekince"):
                cekinceler.append(f"çözücü {i + 1} çekincesi: {c['cekince']}")
            notlar.append({"kim": f"çözücü {i + 1}", "gerekce": c.get("gerekce"),
                           "kaynak": c.get("kaynak")})
        d = denetim.get(kod)
        if d is None:
            nedenler.append("çözüm denetimi yok")
        else:
            if d.get("karar") != "UYGUN":
                nedenler.append(f"çözüm denetimi: {d.get('karar')}")
            if d.get("cekince"):
                cekinceler.append(f"çözüm denetçisi çekincesi: {d['cekince']}")
            kaynakli |= d.get("dogrulandi") is True
            notlar.append({"kim": "çözüm denetçisi", "gerekce": d.get("gerekce"),
                           "kaynak": d.get("kaynak")})
        # Yalnız çekince varsa NOTLU: onay sayılmaz, ama anahtar tartışmalı değildir.
        karar = "INCELE" if nedenler else "NOTLU" if cekinceler else "ONAY"
        sonuc.append({"id": soru["id"], "kod": kod, "paket": soru.get("paket"),
                      "ozet": soru["ozet"], "karar": karar,
                      "anahtar": soru["anahtar"], "kor_cevaplar": kor,
                      "kaynak_dogrulandi": kaynakli, "nedenler": nedenler + cekinceler,
                      "notlar": notlar})
    return sonuc


# --- 6-7. kayıt -------------------------------------------------------------------

def kayit_oku(yol: Path) -> dict:
    """Kimlik → en son kayıt (dosya yalnız sona eklenir)."""
    son = {}
    if yol.exists():
        for satir in yol.read_text(encoding="utf-8").splitlines():
            if satir.strip():
                k = json.loads(satir)
                son[k["id"]] = k
    return son


def kayit_ekle(yol: Path, kayitlar: list[dict]) -> None:
    yol.parent.mkdir(parents=True, exist_ok=True)
    with yol.open("a", encoding="utf-8") as f:
        for k in kayitlar:
            f.write(json.dumps(k, ensure_ascii=False) + "\n")


def durum_of(soru: dict, kayit: dict) -> str:
    k = kayit.get(soru["id"])
    if k is None:
        return "YOK"
    return k["karar"] if k["ozet"] == ozet(soru) else "ESKI"


def sec(sorular: dict, idler, paketler) -> list[dict]:
    eksik = [i for i in idler if i not in sorular]
    bilinen = {s["paket"] for s in sorular.values()}
    eksik += [p for p in paketler if p not in bilinen]
    if eksik:
        sys.exit("bulunamadı: " + ", ".join(eksik))
    return [s for s in sorular.values() if s["id"] in set(idler) or s["paket"] in set(paketler)]


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    alt = p.add_subparsers(dest="komut", required=True)

    def komut(ad, *yollar):
        a = alt.add_parser(ad)
        for y in yollar:
            a.add_argument(f"--{y}", type=Path, required=True)
        return a

    a = komut("hazirla", "gorev", "gizli")
    a.add_argument("--id", nargs="*", default=[])
    a.add_argument("--paket", nargs="*", default=[], help="manifestteki dosya adı")
    a.add_argument("--ref", help="soruları bu git sürümünden oku")
    a.add_argument("--tohum", type=int, default=int(date.today().strftime("%Y%m%d")))
    komut("cozum-gorevi", "gorev", "gizli")
    a = komut("degerlendir", "gorev", "gizli")
    a.add_argument("--kayit", type=Path)
    a = komut("karar", "kayit")
    a.add_argument("--id", required=True)
    a.add_argument("--karar", choices=KARARLAR, required=True)
    a.add_argument("--gerekce", required=True)
    a.add_argument("--kim", required=True)
    a = komut("durum", "kayit")
    a.add_argument("--id", nargs="*", default=[])
    a.add_argument("--paket", nargs="*", default=[])
    a.add_argument("--zorunlu", action="store_true",
                   help="güncel ONAY'ı olmayan soru varsa çıkış kodu 1")
    o = p.parse_args()
    bugun = date.today().isoformat()

    if o.komut == "hazirla":
        secilen = sec(yukle(o.ref), o.id, o.paket)
        if not secilen:
            sys.exit("soru seçilmedi")
        if o.gizli.resolve() == o.gorev.resolve():
            sys.exit("gizli klasör görev klasöründen ayrı olmalı")
        if (o.gizli / "anahtar.json").exists():
            sys.exit(f"{o.gizli} dolu; her tur için yeni klasör kullan")
        gorevler, gizli = hazirla(secilen, o.tohum)
        for i, g in enumerate(gorevler, 1):
            yaz(o.gorev / f"cozucu-{i}.json", g)
        yaz(o.gizli / "anahtar.json", gizli)
        print(f"{len(gizli)} soru hazır: {o.gorev}")
        return 0

    if o.komut in ("cozum-gorevi", "degerlendir"):
        gizli = oku_json(o.gizli / "anahtar.json")
        cevaplar = [oku_json(o.gorev / f"cevap-{i}.json") for i in (1, 2)]
        if o.komut == "cozum-gorevi":
            for i, c in enumerate(cevaplar, 1):
                eksik = set(gizli) - set(cevap_dizini(c, gizli))
                if eksik:
                    sys.exit(f"çözücü {i} eksik: {sorted(eksik)}")
            yaz(o.gorev / "cozum-denetimi.json", cozum_gorevi(gizli))
            print("çözüm denetimi görevi hazır")
            return 0
        sonuc = degerlendir(gizli, cevaplar, oku_json(o.gorev / "cozum-cevap.json"))
        yaz(o.gizli / "sonuc.json", sonuc)
        if o.kayit:
            kayit_ekle(o.kayit, [{**{k: s[k] for k in
                                    ("id", "ozet", "karar", "nedenler", "kaynak_dogrulandi")},
                                  "kim": "kor_cozum", "tarih": bugun} for s in sonuc])
        for s in sonuc:
            if s["karar"] != "ONAY":
                print(f"{s['karar']} {s['id']}: {' | '.join(s['nedenler'])}")
        print("TOPLAM:", dict(collections.Counter(s["karar"] for s in sonuc)),
              "| kaynağı doğrulanan:", sum(s["kaynak_dogrulandi"] for s in sonuc))
        return 0

    sorular = yukle()
    if o.komut == "karar":
        soru = sec(sorular, [o.id], [])[0]
        kayit_ekle(o.kayit, [{"id": o.id, "ozet": ozet(soru), "karar": o.karar,
                              "nedenler": [o.gerekce], "kim": o.kim, "tarih": bugun}])
        return 0

    secilen = sec(sorular, o.id, o.paket) if o.id or o.paket else list(sorular.values())
    kayit = kayit_oku(o.kayit)
    durumlar = {s["id"]: durum_of(s, kayit) for s in secilen}
    print(f"{len(secilen)} soru:", dict(collections.Counter(durumlar.values())))
    onaysiz = [i for i, d in durumlar.items() if d != "ONAY"]
    if o.zorunlu and onaysiz:
        print("Güncel onayı olmayan:", ", ".join(onaysiz[:20]),
              f"(+{len(onaysiz) - 20})" if len(onaysiz) > 20 else "")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
