# YouTube stüdyosu (otomasyon)

Kullanıcı bir YouTube linki gönderirse (youtube.com, youtu.be, shorts) başka talimat beklemeden
`.claude/skills/yt-remake/SKILL.md` akışını baştan sona uygula: tara, özetle, benzer şekilde yeni bir
video paketi üret, `studio/jobs/<id>/brief.md` içine kaydet. Cevapları Türkçe yaz.

- **Shorts modu:** link + "short/shorts/klip" (ya da sadece "bundan shorts çıkar") gelirse:
  1. `python3 studio/remake.py "<link>"` (transkripti alır, `studio/jobs/<id>/` açar)
  2. `python3 studio/shorts.py studio/jobs/<id> --top 5` (adayları bulur, `shorts.json` yazar)
  3. `.claude/skills/yt-shorts/SKILL.md` kurallarıyla her aday için YENİ ilk cümle (hookscore ile
     puanla), ekran yazısı, döngü noktası ve zaman kodlu kesim yaz. Telefon için kısa yaz: aday başına
     en fazla 6 satır. Sonda ffmpeg komutları ya da kesim listesi.
  Video dosyası indirilemez (googlevideo erişimi yok); teslim zaman kodlu kesim listesidir.
  Sadece link gelirse tam yeniden kurgu akışı (yukarıdaki) çalışır ve içindeki 3 Short'u da `shorts.py` ile bul.
- Araçlar `studio/` altında. Ses profili: `studio/voice.md` (doldurulmamışsa varsayılan sade Türkçe).
- Link okunamazsa kullanıcıdan transkripti yapıştırmasını iste, başka bir şey sorma.
- Hiçbir şey yayınlanmaz, hazır video dosyası üretilmez; teslim çekime hazır pakettir.
- Yeniden kurgu kopya değildir: aynı iskelet ve konu, yeni anlatım ve örnekler, kaynak anılır.
- Diğer beceriler `.claude/skills/yt-*` altında (kaynak: Jakeschincariol/youtube-agent-skill, MIT).
- Depodaki futbol oyunu dosyalarına (`index.html`, `futbol/`, `futbol-kariyer.html`) dokunma.
