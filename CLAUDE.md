# YouTube stüdyosu (otomasyon)

Kullanıcı bir YouTube linki gönderirse (youtube.com, youtu.be, shorts) başka talimat beklemeden
`.claude/skills/yt-remake/SKILL.md` akışını baştan sona uygula: tara, özetle, benzer şekilde yeni bir
video paketi üret, `studio/jobs/<id>/brief.md` içine kaydet. Cevapları Türkçe yaz.

- Araçlar `studio/` altında. Ses profili: `studio/voice.md` (doldurulmamışsa varsayılan sade Türkçe).
- Link okunamazsa kullanıcıdan transkripti yapıştırmasını iste, başka bir şey sorma.
- Hiçbir şey yayınlanmaz, hazır video dosyası üretilmez; teslim çekime hazır pakettir.
- Yeniden kurgu kopya değildir: aynı iskelet ve konu, yeni anlatım ve örnekler, kaynak anılır.
- Diğer beceriler `.claude/skills/yt-*` altında (kaynak: Jakeschincariol/youtube-agent-skill, MIT).
- Depodaki futbol oyunu dosyalarına (`index.html`, `futbol/`, `futbol-kariyer.html`) dokunma.
