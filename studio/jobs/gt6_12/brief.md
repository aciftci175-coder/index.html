# Tek Kurşun Sıkmadan 3 Soygun (GTA kurallarıyla oynama, yeniden kurgu paketi)

**Kaynak:** Tamer Yeşildağ, "GT6 Türkçe dublajlı tam çözüm 12. bölüm" — https://youtu.be/2Oz9u1L8bGo
**Zamanlama:** kaynak SRT'deki zaman kodları gerçek (kullanıcının yapıştırdığı transkriptten). Ama **transkriptin tamamını değil, seçilmiş 88 satırı kaydettim** (~74 dk videonun kilit anları). Bu yüzden `analysis.json` içindeki "dead air" ve otomatik bölüm listesi geçersizdir, kullanma.
**Ses profili:** `studio/voice.md` doldurulmamış, varsayılan sade Türkçe kullanıldı.

## 1. Özet (kaynak)
- **Vaat:** Oyunu hile ve kısayol olmadan, oyunun kendi kurallarıyla oynayıp görevleri tamamlamak (kaynakta: "GTA'yı GTA kurallarıyla oynuyoruz").
- **Akış (zaman kodlu):**
  - 0:10–0:57 selam, "çok önemli duyuru": YouTube'a ve beğeni sayısına dair şikâyet, beğeni isteği.
  - 0:57–1:28 önceki bölümün özeti (hırsızlık, baskın, soygun), yeni görev: araba çalmak.
  - 1:28–9:53 araba çalma, polis kovalamacısı, kendi arabasını geri alma, hava desteği.
  - 9:53–13:05 mağaza soygunu: maske, pompalı, "çatışmadan da girebiliriz", sessiz ilerleme.
  - 13:05–18:00 kaçış hazırlığı: araba boyatma, kıyafet değiştirme, ATM, para yatırma.
  - 19:08–24:00 köpek: mama verip saldırmasını önlüyor, köpek yardım ediyor; sessiz soygun "iyi sessiz ve sakin hallettik".
  - 25:16–30:16 havaalanı/helikopter planı, motorcu çetesi, "baştan sessizce almayı deneyelim".
  - 30:29–36:00 çilek teslimatı ve test sahnesi.
  - 36:26–50:00 çamur parkı, motokros yarışı: yarışı kaybediyor, yorumlarda taktik istiyor (45:33), sonra kazanıyor (49:54).
  - 51:14–58:35 monster truck, atlama, üniforma.
  - 1:01–1:13 polis baskını, kaçış, yeni görev (Vicky'nin planı), keskin nişancı, otele dönüş.
  - 1:13:36 kapanış: "beğenmeyi unutmayın, abone olun".
- **En güçlü 3 an:** (1) 11:50 "Aslında hiç kimseye çatışmadan da girebiliriz" ve 12:37 sessiz soygun: kuralı izleyiciye ilk kez açıkça gösteriyor. (2) 19:42–21:53 köpeğe mama verip saldırısını önlemesi ve köpeğin sonradan yardımcı olması: net, beklenmedik, tek cümleyle anlatılır. (3) 45:33–49:54 yarışta yenilgi, izleyiciden taktik isteme, sonunda "Easy peasy": küçük bir hikâye yayı.
- **Zayıf yerler:** (1) İlk dakika şikâyet ve beğeni isteği ile geçiyor, vaat ve merak yok. (2) Kapanış yine beğeni isteği. (3) Uzun sandbox kısımlarında hedef belirsiz, "ne yapıyoruz" tekrar tekrar soruluyor (kaynakta bölüm sınırları yok).
- **Hook puanı:** 24/100, WEAK (`hookscore.py`). En zayıf özellik BREVITY ve CURIOSITY: selam + tanıtım + duyuru, merak sorusu yok. Puan sezgiseldir.
- **Asıl değer:** Türkçe dublajlı, canlı tepkili, rahat bir oyun eşlik videosu. İzleyen oyunun içindeki küçük çözümleri (sessiz giriş, köpek, boya/kıyafet) bir arkadaşın yanında oynuyormuş gibi görüyor.

## 2. İskelet
- **Hook tipi:** yok (hookscore: Unclassified). Selam + duyuru ile açılıyor.
- **Yapı:** tek uzun bölüm yok; 7–8 mini görev, her biri "hedef → komplikasyon → kaçış".
- **Tempo:** sürekli konuşma, bölüm başına 5–10 dk.
- **Örnek / dönüş:** örnekler oyun anları. Dönüş yeri: 45:33 yarış yenilgisi ve yorum isteği.
- **Benzer video = bu iskelet:** kısa vaat → ilk görev → komplikasyon → çözüm hamlesi → ödül/sonraki görev.

## 3. Üç açı ve seçilen
1. **"Tek kurşun sıkmadan 3 soygun."** Koruyoruz: oyun, görev yapısı, sessiz giriş fikri (kaynakta 11:50, 12:37, 20:01, 23:16). Değiştiriyoruz: tek net kural, sıralama (3 soygun), kendi anlatımın.
2. **"Polis yıldızını sıfırlama testi."** Koruyoruz: kıyafet/boya değiştirme sahnesi (13:05–16:02). Değiştiriyoruz: test formatı.
3. **"Köpeği besle, çeteyi indir."** Koruyoruz: köpek sahnesi. Değiştiriyoruz: tek sahne etrafında kısa video.
**Seçilen: 1.** Nedeni: kaynakta tekrar eden tek davranış kalıbı sessiz çözüm denemesi; tek bir kural tek bir vaat veriyor ve Shorts'a bölünüyor.

## 4. Paket

### Hook (5 aday, `hookscore.py`)
| # | Hook | Puan |
|---|---|---|
| 1 | Bu oyunda sessiz soygun yapmak mümkün mü, 3 denemede öğreniyoruz. | 39 |
| 2 | Bu bölümde tek bir kural var: tek kurşun sıkmadan üç soygun yapacağım. | 34 |
| 3 | Polis peşimdeyken bile ateş etmeden bir mağazayı soymanın bir yolu var, ve ben onu buldum. | 34 |
| 4 | Bir köpeği besleyerek bir çeteyi sessizce indirdim, anlatayım. | 34 |
| 5 | Her soygunda ilk kurşunu sıkmadan önce bir şeyi deniyorum, bu sefer işe yaradı. | düşük |

Puanlayıcı İngilizce kısa videolara göre ayarlı; hepsi WEAK çıktı, ama kaynağın 24'ünden yüksek. **En iyi iki: 1 (soru, merak) ve 2 (net kural).** Ana hook olarak **2**, Short açılışlarında **1** önerilir. 3 ve 4 yalnızca gerçekten yaşarsan kullanılır: `[KULLANICI EKLE]`.

### Senaryo (iskelet)
Gameplay anlatımı canlı konuşulur; 74 dakikalık metin yazmak anlamsız olur, bu yüzden aşağıdaki yapıyı veriyorum. Kaynakla aynı süre şart değil, tahmini süre 12–20 dk.

- **0:00 Açılış (15 sn, selam yok):** "Bu bölümde tek bir kural var: tek kurşun sıkmadan üç soygun yapacağım. Olmazsa başa dönüyorum." Hemen ilk soygunun girişine kes.
- **Soygun 1 (mağaza):** hedefi söyle, maske/ekipmanı göster, sessiz ilerleme. `[KULLANICI EKLE: gerçekte ne oldu, yakalandın mı]`
- **Soygun 2 (köpekli yer):** "Köpek saldırırsa kural bozulur." Mama verme denemesi, sonuç `[KULLANICI EKLE: köpek gerçekten ne yaptı]`.
- **Soygun 3 (en zor):** daha fazla koruma, kural kırılırsa dürüstçe söyle.
- **Dönüş anı:** yenilgi ya da kural ihlali olursa kaydet, yorumlarda taktik iste (kaynak 45:33 örnekli, ama bunu sen yaşarsan).
- **Kapanış (tek cümle):** sonuç + "Sence hangisi daha zordu, yorumda yaz." Beğeni isteğini tek, kısa cümleye indir, ağlama/şikâyet kısmını koyma.

### Başlık + küçük resim (`title.py`: 100/100)
- **Başlık:** Tek Kurşun Sıkmadan 3 Soygun
- **Küçük resim yazısı:** KÖPEK NE YAPTI? (başlıkla aynı kelime yok)
- **Küçük resim görseli:** oyundan köpek ile karakter yan yana kare, sağda büyük yazı. `[KULLANICI EKLE: kendi oyun karesi]`

### Bölümler (zaman kodları çekimden sonra doldurulur, ilk satır 0:00 olmalı)
```
0:00 Kural: tek kurşun yok
[zaman] Soygun 1: Mağaza
[zaman] Soygun 2: Köpek
[zaman] Soygun 3: En zor
[zaman] Sonuç ve sorular
```

### Açıklama + etiketler
```
Bu bölümde oyunu tek kurşun sıkmadan oynamayı deniyorum: üç soygun, tek kural.
Kural bozulursa söylüyorum.

0:00 Kural: tek kurşun yok
[zaman] Soygun 1: Mağaza
[zaman] Soygun 2: Köpek
[zaman] Soygun 3: En zor
[zaman] Sonuç ve sorular

Bu videonun fikri Tamer Yeşildağ'ın "GT6 Türkçe dublajlı tam çözüm 12. bölüm" videosundan
esinlenmiştir: https://youtu.be/2Oz9u1L8bGo (anlatım ve sahneler bana aittir).

Hangi soygun daha zordu? Yorumda yaz.
```
Etiketler (≤15): GTA, GTA 6 Türkçe, Türkçe dublaj, sessiz soygun, gizlilik, oyun anlatımı, challenge, köpek, polis kaçışı, tek kurşun, oyun rehberi, gameplay, sandbox, görev, Türkçe oyun

### Shorts (3) — kaynak videodan kesit, `shorts/clips.json`
Kesitler `yt-shorts` kuralıyla seçildi: 20–55 sn, kendi başına anlaşılır, sonunda bir cümle var. Zaman kodları kaynak videonun (https://youtu.be/2Oz9u1L8bGo), yapıştırılan transkriptten.
1. **11:50–12:37 (47 sn) sessiz giriş:** "Aslında hiç kimseye çatışmadan da girebiliriz" ... "çatışmadan sakin, gizli bir şekilde soygun." Yeni ilk satır: "Çatışmadan da soygun yapılır mı?"
2. **19:05–19:45 (40 sn) köpek:** korkuyla başlıyor, "Saldırmasın diye mama veriyorum. Tamam." ile bitiyor. Yeni ilk satır: "Saldıran köpeği mamayla durdurduk".
3. **45:33–46:04 (31 sn) yarış yenilgisi:** "yorumlarda taktik verin" ... "Atmadı. Atmadı. Hey, bekleyin." Yeni ilk satır: "Yarışı kaybettim, taktik verin".
Düzen: 16:9 oyun karesi ortada, arkada bulanık kopyası (dikey 9:16), ilk 2,5 sn üstte hook yazısı, orijinal ses.
**Önemli:** Bu kesitler başkasının videosudur. Videonun sahibi sensen ya da izin aldıysan yayınla; değilse kendi kaydınla aynı sahneleri çek ve `clips.json` zamanlarını kendi videona göre değiştir.

## 5. Üretim notu
- **Çekim listesi:** oyun ekranı (1080p), mikrofon sesi, kısa kendi yüzün istenirse açılışta (isteğe bağlı).
- **Ekran/B-roll:** her soygunun giriş ve kaçış karesi, köpek sahnesi, harita ekranı.
- **Süre tahmini:** 12–20 dk. **Çekim sayısı:** 3 soygun × 1–3 deneme.
- Kaynaktan klip alınmaz, kendi oyun kaydını kullan.

## 6. Render
`python3 studio/clip_short.py studio/jobs/gt6_12 /yol/video.mp4` → `shorts/out/short1.mp4`, `short2.mp4`, `short3.mp4`. **Video dosyası gerekli, henüz yok, bu yüzden Shorts henüz üretilmedi.**

## [KULLANICI EKLE] listesi
- Gerçekte oynadığın soygunların sonuçları (yakalandın mı, köpek ne yaptı).
- Küçük resim için kendi oyun karesi.
- Gerçek bölüm zaman kodları.
- İstersen kendi sesin: `voiceover` dosyası.

## Sınırlar
Hiçbir şey yayınlanmaz. Bu paket çekime hazırdır, hazır video değil (Shorts hariç, o metin kartlıdır). Hook puanı sezgiseldir, sonucu garanti etmez.
