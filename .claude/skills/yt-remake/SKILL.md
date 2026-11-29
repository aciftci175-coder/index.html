---
name: yt-remake
description: >-
  Takes a YouTube link (or pasted transcript), scans the video, summarises it,
  and delivers a complete new video of the same shape: original angle, script,
  title and thumbnail, chapters, description, Shorts and a shoot plan. Use
  whenever the user sends a YouTube link, or says "bunu özetle", "buna benzer
  bir video yap", "yeniden kurgula".
---

# yt-remake

Kullanıcı link gönderir, sen taramayı yaparsın ve teslim edilebilir yeni bir video paketi sunarsın.
Sorulacak tek şey, bir engel varsa o engeldir. Gerisini kendin kararlaştır ve karar ver.

## Akış (sırayla, hepsini yap)

1. **Tara.** `python3 studio/remake.py "<link>"`
   - Çıkış 2 ise link okunamadı: kullanıcıdan transkripti yapıştırmasını iste (YouTube'da video
     altı, "Transkripti göster"). Dosyaya kaydet, aynı komutu dosyayla tekrar çalıştır.
   - Zamanlama `ESTIMATED` ise bunu özette söyle ve zaman kodlarını kesin gibi yazma.
2. **Oku.** `studio/jobs/<id>/analysis.json`, `source.srt`, `hook.txt`. `studio/voice.md` ve
   `~/.claude/youtube/voice.md` varsa oku, yoksa kanalın sesini tahmin etme, varsayılan sade
   Türkçeyle yaz ve bir kez bildir.
3. **Özet.** brief.md bölüm 1: tek cümle vaat; bölüm bölüm akış (zaman kodlu); en güçlü 3 an ve neden
   işlediği; zayıf yerler; hook'un puanı; izleyiciye verdiği asıl değer. Videoda geçmeyen şeyi yazma.
4. **Şekli çıkar.** Videonun yapısını kendi cümlenle adlandır: hook tipi (`../yt-script/hooks.json`),
   kaç bölüm, tempo, nerede örnek, nerede dönüş. "Benzer video" bu iskelettir, metin değil.
5. **Açı seç.** Üç açı üret, kendin biri seç ve nedenini bir cümleyle yaz. Her açıda: neyi
   koruyoruz (konu, doğrulanmış gerçekler), neyi değiştiriyoruz (bakış, örnekler, sıra, hedef
   izleyici). Kullanıcıya soru olarak bırakma, seçip ilerle; değiştirmek isterse değiştirirsin.
6. **Paket.** Seçilen açıyla, ilgili becerilerin kurallarına uyarak:
   - `/yt-script`: 5 hook, `hookscore.py` ile puanla, en iyi ikisini göster, senaryoyu yaz.
     Senaryo kaynakla aynı sürede olsun (`duration_s`), konuşma hızıyla uyumlu.
   - `/yt-package`: başlık + küçük resim, `title.py` ile denetle.
   - `/yt-chapters`: senaryodan bölümler, kurallara uygun.
   - `/yt-seo`: açıklama ve en fazla 15 etiket.
   - `/yt-shorts`: senaryodan üç Short.
   - `/yt-render`: üç Short'u `shorts/shorts.json`'a dök ve `studio/render_short.py` ile MP4 üret.
7. **Üretim notu.** Çekim listesi, gösterilecek ekran ya da B-roll, süre tahmini, kaç çekim.
   Kaydedilen transkript gelirse `/yt-edit` ile kesim listesi çıkar.
8. **Teslim.** Her şeyi `studio/jobs/<id>/brief.md` içine yaz. Sohbette önce 5 satırlık özet ve seçilen
   açıyı, sonra senaryonun tamamını ver. En sonda dosya yolunu yaz.

## Sınırlar, açıkça söyle

- Uzun video üretilmez. Teslim, çekime hazır pakettir: senaryo, görsel plan, metinler. Yalnızca Shorts için metin kartlı dikey MP4 üretilir (sessiz ya da kullanıcının sesiyle).
- Hiçbir şey yayınlanmaz. Yükleyen kullanıcıdır.
- Hook puanı sezgiseldir, sonucu garanti etmez.

## Kurallar

- Kaynağı adıyla ve linkiyle an (brief.md başında ve açıklama taslağında).
- Kaynağın cümlelerini, örneklerini sırasıyla çevirme. Aynı iskelet, farklı içerik: yeni örnekler,
  yeni sıra, yeni giriş. Kaynaktan ancak kısa, işaretli alıntı yapılır.
- Doğrulayamadığın iddiayı yeni videoya koyma, ya da "kaynakta şöyle deniyor" diye işaretle.
- Sayı, sonuç ya da kaynak uydurma. Elinde yoksa satırı sayısız yaz.
- Kullanıcıya kendi deneyimi gerektiren bir yer varsa (kişisel hikâye, gerçek sonuç) bunu uydurma,
  `[KULLANICI EKLE: ...]` diye işaretle ve sonda tek listede topla.

## Kapı

Sonda tek soru: **Yayına al mı, değiştir mi?**
