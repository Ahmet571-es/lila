# Lila: Oku ve Süsle

Birinci sınıflar için okuma öğreten süsleme oyunu. Lila'nın saçı, elbisesi, örtüsü ve süsleri ancak **okuyunca** gelir.

**Oyna:** https://ahmet571-es.github.io/lila/

- 40 bölüm: harf (MEB Türkiye Yüzyılı Maarif Modeli sırası: a n e t, i l o k u, r ı m, ü s ö, y d z, ç b g, c ş p, h v ğ, f j) → hece → kelime → cümle → 14 hikâye
- Tahminle geçilemez: seçenekler okuma süresi dolmadan açılmaz, yanlışta heceleme durağı gelir, şıkların yeri değişir, yanlış bilinen kelime geri döner, bölüm sonu sınavı hepsi doğru olana kadar bitmez
- Aralıklı tekrar: kelimeler 1, 2, 4, 8, 16, 30 gün sonra yeniden sorulur
- Kapalı, bol kıyafetler; besmele, selam, bayram, iftar, paylaşma, doğruluk ve sabır hikâyeleri
- Reklam, üyelik, veri toplama yok. İlerleme yalnız cihazda (localStorage) durur
- Telefona yüklenir (PWA), internetsiz çalışır

## Klasörler

| Klasör | İçinde |
|---|---|
| `site/` | Oyunun kaynağı (HTML, CSS, JS, resimler `i/`, yazı tipleri `f/`, ses paketleri `p/`) |
| `icerik/` | Bütün metinler: `sozluk.py` (harf, kelime, resim), `bol1.py` (1-18), `bol2.py` (19-26), `hikaye.py` (27-40), `emir.py`, `arayuz.py`; `derle.py` denetler ve birleştirir |
| `tts/` | Ses üretimi: `uret.py` (metinler), `hece.py`, `harf.py`, `kontrol.py` (konuşma tanımayla denetim), `pak.py` (paketleme) |
| `resim/` | Resim kesme ve katman betikleri |
| `dene/` | Otomatik oyuncu: `g2.py <bölüm> <en>x<boy> <hata oranı>` bölümü baştan sona oynar |
| `kabuk/` | manifest, sw.js, simgeler, kapak, lisanslar |

Yayın `gh-pages` dalındadır; `yayin.py` ile üretilen `dist/` oraya gider.

## Bir metni değiştirince

1. `icerik/` içindeki dosyayı düzelt, `python3 derle.py` çalıştır (`hata 0` olmalı)
2. `tts/uret.py` yalnız yeni metinleri seslendirir, `tts/pak.py` paketler
3. `python3 veriyaz.py`, `surum.txt` (ve ses/resim değiştiyse `ambar.txt`) bir artırılır, `python3 yayin.py`
4. `dene/g2.py` ile ilgili bölüm oynatılır, sonra yayınlanır

Resimler ve sesler yapay zekâ ile üretildi. Hazır malzemelerin lisansları: `kabuk/lisanslar.txt`.
