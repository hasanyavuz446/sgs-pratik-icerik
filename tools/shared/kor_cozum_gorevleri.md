# Kör çözüm: ajan görev metinleri

`<GÖREV>`, `<CEVAP>`, `<KAYNAK>` ve `<BUGÜN>` yerlerini doldur. Tur başına en fazla
40 soru ver. Ajanlara kaç hata beklendiğini, soruların nereden geldiğini veya gizli
klasörün yolunu söyleme.

## Çözücü (iki ayrı ajan, birbirinden habersiz)

> Görev dosyan: `<GÖREV>`. Her soruyu bağımsız çöz. Bugün `<BUGÜN>`; soru başka tarih
> vermiyorsa bugün yürürlükteki mevzuatı, veriyorsa o tarihtekini uygula.
>
> - Yalnız bu görev dosyasını oku. Proje depolarını, git geçmişini ve başka çalışma
>   dosyalarını okuma, listeleme. Soru bankasını internette arama.
> - Süre, oran, tutar, istisna ve koşulu ezberden kabul etme; kanunun güncel resmî
>   metnini aç. İndirdiklerini `<KAYNAK>` klasörüne koy.
> - Ana maddeyi bulunca durma. Onu değiştiren ek ve geçici maddeleri, Cumhurbaşkanı
>   kararını, tebliği ve özel kanundaki yasak ya da istisnayı da ara.
> - Beş şıkkı ayrı ayrı tart. Doğru şık yoksa `cevap` null olsun. İkinci doğru cevap
>   olarak savunulabilecek şıkkı `savunulabilir` listesine yaz.
> - Hesabı yeniden yap.
> - Bir şık bir istisna yüzünden tam doğru değilse, bir koşul eksikse ya da bir hüküm
>   güncel değilse bunu `gerekce` içinde bırakma, `cekince` alanına yaz. Üslup notu
>   çekince değildir.
>
> `<CEVAP>` dosyasına JSON listesi yaz:
> `{"kod", "cevap": "A"|null, "savunulabilir": [], "cekince": null|"…", "dogrulandi": true|false, "kaynak": "madde ve URL", "gerekce": "en çok iki cümle"}`
> `dogrulandi` yalnız resmî metni açıp okuduysan true.

## Çözüm denetçisi (üçüncü ajan)

> Görev dosyan: `<GÖREV>` (kök, şıklar, anahtar, çözüm, dayanak). Çözüm metnindeki her
> cümle, oran, süre, tutar, hesap ve madde numarası doğru ve güncel mi; anahtarı
> destekliyor mu; diğer şıklar için söyledikleri doğru mu?
>
> - Okuma sınırı, kaynak ve çekince kuralları çözücüyle aynıdır. Cevap dosyalarını okuma.
> - HATALI: yanlış ya da eski bilgi, yanlış hesap ya da madde, anahtarla çelişki, adayı
>   yanlış öğrenmeye götüren eksik koşul. Yalnız üslup sorunu HATALI değildir.
>
> `<CEVAP>` dosyasına JSON listesi yaz:
> `{"kod", "karar": "UYGUN"|"HATALI", "cekince": null|"…", "dogrulandi", "kaynak", "gerekce"}`

## Tur sonrası

Ajanların işlem kaydından yalnız izin verilen dosyaları açtıklarını denetle. İhlal
varsa turu sayma.
