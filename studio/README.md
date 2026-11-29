# Stüdyo yapısı

```
link ─► remake.py ─► yt-remake ─► yt-script · yt-package · yt-chapters · yt-seo · yt-shorts
                                         │
                                         ▼
                                    yt-render ─► render_short.py ─► jobs/<id>/shorts/out/*.mp4
```

| Yol | Ne |
|---|---|
| `remake.py` | tarama, analiz (source.srt, analysis.json, hook.txt) |
| `render_short.py` | shorts.json → 1080x1920 MP4 (ffmpeg) |
| `pipeline.py` | işlerin aşama durumu; `new <id>` yeni iş açar |
| `jobs/_template/` | brief.md iskeleti + örnek shorts.json |
| `jobs/<id>/` | bir videonun tüm çıktıları |
| `voice.md` | ses profili |

Hiçbir şey yayınlanmaz. Uzun video üretilmez.
