---
name: yt-render
description: >-
  Turns the Shorts written in a job's brief.md into vertical MP4 files with burned-in text, locally
  with ffmpeg. Use for "shorts videosunu üret", "render et", "mp4 yap", or automatically as the last
  step of yt-remake once the Shorts are written.
---

# yt-render

Son aşama. `/yt-shorts` ve `/yt-remake` Shorts'ları yazar; bu beceri onları `studio/render_short.py`
ile 1080x1920 MP4'e çevirir. Hiçbir şey yayınlanmaz.

## İki mod

- **Kesit (varsayılan, Short = videodan kesit):** `studio/clip_short.py` + `shorts/clips.json`. Kullanıcı video dosyasını verirse gerçek kesit üretir. Dosya yoksa üretilmedi de, dosya iste.
- **Metin kartı (yalnızca kullanıcı isterse, ya da video yoksa yedek):** aşağıdaki akış.

## Ne üretir, ne üretmez

- Üretir: metin kartlı dikey video (büyük ana satır, küçük alt yazı, son kartta kaynak kredisi),
  isteğe bağlı kullanıcı arka planı (görsel/video), isteğe bağlı kullanıcı sesi ve müziği.
- Üretmez: yüz, B-roll, konuşma sesi. Ses dosyası yoksa video sessizdir, süreler metinden hesaplanır
  (~2,8 kelime/sn). Kullanıcı sesini kendi kurgu programında üstüne koyar ya da `voiceover` verir.

## Akış

1. `studio/jobs/<id>/brief.md` içindeki Shorts bölümünü oku (her Short: yeni ilk satır, ekran yazısı,
   senaryo satırları, döngü noktası).
2. `studio/jobs/<id>/shorts/shorts.json` yaz. Şema `studio/render_short.py` başındaki docstring'de.
   - Her sahne = bir düşünce. `text` en fazla ~90 karakter, `caption` en fazla ~60.
   - İlk sahnenin `text`'i hook satırı, ilk iki saniyede okunur. Son sahne döngü satırı.
   - `source` alanına kaynak videonun adı ve linki.
   - Kullanıcı arka plan/ses verdiyse yolunu `bg` / `voiceover` / `music` alanına koy. Verilmediyse
     boş bırak, uydurma dosya yolu yazma.
3. `python3 studio/render_short.py studio/jobs/<id>` çalıştır. Hata varsa mesajı oku, JSON'u düzelt,
   tekrar dene.
4. Her çıktıyı `ffprobe` ile doğrula: 1080x1920, süre 60 sn altı. Bir kareyi (`ffmpeg -ss 1 -frames:v 1`)
   görsel olarak kontrol et: yazı taşıyor mu, okunuyor mu.
5. brief.md sonuna "Render" bölümü ekle: dosya yolları, süreler, sessiz mi sesli mi.

## Sınırlar, açıkça söyle

- Bu metin kartlı bir şablon videodur, çekim yerine geçmez. Kullanıcı kendi görüntüsünü ekleyerek
  güçlendirir.
- Hiçbir şey yayınlanmaz. Yükleyen kullanıcıdır.
- Kaynaktan klip alınmaz. Arka plan olarak yalnızca kullanıcının kendi dosyası kullanılır.

## Daha ileri üretim istenirse (isteğe bağlı eklentiler)

Yüz, ses ya da gerçek görüntü üretimi için kullanıcı kendisi bir eklenti etkinleştirir: Remotion
(React ile programatik video), ManyMotions AI Video Editor, Picsart Media Studio. Bunlar dış servistir,
kullanıcı kurmadan önerme dışında bir şey yapma.

## Kapı

Sonda tek soru: **Yayına al mı, değiştir mi?**
