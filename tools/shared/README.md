# Ortak araçlar

Bu klasörde yalnız sınav biçiminden bağımsız yardımcılar bulunur:

- `check_scope.py`: program sahipliği dışındaki değişiklikleri reddeder.
- `manifest_merge.py`: ayrı SGS/SMMM kaynak manifestlerini çalışma zamanı
  manifestinde birleştirir.
- `kor_cozum.py`: soruları anahtarsız çözdürüp sonucu anahtarla karşılaştırır ve
  inceleme kaydı tutar.

Soru üretim mantığı, sınav kotaları veya mevzuat kararları ortak klasöre konmaz.

## Kör çözüm denetimi

`audit.py` biçimi denetler; cevabın doğruluğunu göstermez. Doğruluk için:

```bash
T=<çalışma klasörü>; G=<gizli klasör>
python3 tools/shared/kor_cozum.py hazirla --gorev $T --gizli $G --paket vergi_hukuku/kurumlar_vergisi.json
# iki bağımsız mevzuat-kalite ajanı: cozucu-N.json → cevap-N.json
python3 tools/shared/kor_cozum.py cozum-gorevi --gorev $T --gizli $G
# üçüncü ajan: cozum-denetimi.json → cozum-cevap.json
python3 tools/shared/kor_cozum.py degerlendir --gorev $T --gizli $G --kayit <kayıt>
python3 tools/shared/kor_cozum.py durum --kayit <kayıt> --paket <paket> --zorunlu
```

Ajanlara verilecek görev metinleri ve cevap biçimi: `kor_cozum_gorevleri.md`.

- Çözücü yalnız kendi görev dosyasını okur; depoya, git geçmişine ve gizli klasöre bakmaz.
- ONAY için iki çözücü de anahtarı bulmalı, ikinci savunulabilir şık ve çekince olmamalı,
  çözüm metni UYGUN çıkmalı. Oy çokluğu yoktur: cevap, ikinci şık ya da çözüm sorunu
  INCELE'dir; yalnız çekince varsa NOTLU'dur ve bu da onay sayılmaz.
- INCELE ve NOTLU hata kararı değildir. Kaynağa bakılır, `karar` komutuyla gerekçeli sonuç yazılır.
- Soru değişince eski onay düşer (`ESKI`).
- Kayıt dosyası bu depoya konmaz: düzeltilmemiş hataları herkese açık eder. Yeri özel
  uygulama deposunda `sirket/kalite/inceleme_kaydi.jsonl`.
- Ajan onayı uzman onayı değildir.
