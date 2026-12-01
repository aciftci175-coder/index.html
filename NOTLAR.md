# Futbol Kariyer Yolu: proje notları

17 yaşından 38 yaşına futbol kariyeri simülasyonu. Tek dosyalık web uygulaması (PWA), Türkçe.
Yayın adresi: https://aciftci175-coder.github.io/index.html/nusi/ (GitHub Pages, `claude/football-career-mode-game-2ce7cc` dalı, kök klasör).

## Klasörler
- `nusi/`: yayınlanan sürüm (derlenmiş, ~1,7 MB). **Elle düzenleme.** Parçaları: `index.html`, `sw.js`, `manifest.webmanifest`, `version.json`, ikonlar, `og.jpg`.
- `kaynak/`: düzenlenecek kaynak.
  - `oyun.html`: oyunun tamamı (HTML + CSS + JS, ~500 KB, içinde kapak resmi gömülü).
  - `logos.json`: kulüp logoları (base64). `trophies.json`: kupa çizimleri (base64).
  - `build.py`: kaynağı derleyip `nusi/index.html`, `sw.js`, `version.json` ve kökteki `futbol-kariyer.html` dosyalarını üretir.
- `futbol/index.html`: eski adres, `nusi/` adresine yönlendirir (`#k=` paylaşım linklerini korur). `index.html` (kök): `nusi/` adresine yönlendirir. `index.html.txt`: eski, ilgisiz borsa sayfası (dokunma).

## Çalışma düzeni
1. `kaynak/oyun.html` dosyasını düzenle. Dosya büyük: **tamamını okuma**, `grep -n "function adı"` ile ilgili kısmı bul.
2. `python3 kaynak/build.py` çalıştır (çıktı `nusi/` klasörüne).
3. Commit ve push. Yayından sonra uygulama `version.json` ile kendini günceller (kullanıcı uygulamayı kapatıp açar).
4. Test: Playwright kurulu ortamda `file:///…/futbol-kariyer.html` açılıp kariyer baştan sona oynatılabilir. Ekran görüntüsü pahalıdır, gerekmedikçe alma.

## Oyunun yapısı (oyun.html)
- `LEAGUES`/`L(...)`: 58 lig, ~427 kulüp (güç, yetiştirme potansiyeli). `KITS`: ~90 kulübün forma deseni. `COLORS`: kulüp renkleri.
- `playSeason()`: sezon simülasyonu (lig, kupa, kıta, milli takım, Ballon d'Or, yeni ödüller). Zorluk burada ve `makeOffers()` içinde.
- Akış: ilk kulüp seç → her **2 sezonda bir** transfer dönemi (toplam 10, `P.windows`, `P.lastMoveAt`) → 38 yaşında veda vitrini (`renderCeremony`) → emeklilik özeti (`renderEnd`).
- Kayıt: `localStorage` (`futbol-kariyer-yolu.v1`, arşiv `…archive`). Kariyer paylaşımı: sıkıştırılmış kariyer link içinde (`#k=…`).
- Ekranlar: `renderStart`, `renderGame`, `renderOffers`, `renderEnd`, `renderArchive`.

## Kararlar (geri alınanlar dahil)
- **Anons/seslendirme tamamen kaldırıldı.** Ballon d'Or kutlaması ve veda ekranı sessiz: konfeti + görsel. Tekrar eklenmesin.
- **Maaş:** Her transfer teklifinde kulübün yıllık maaşı (`o.sal`, `salaryFor()`) bonservisin altında gösterilir. Maaş **sezonluktur**: her sezon `P.wage` kazanılır ve `seasons[].sal` olarak saklanır; sezon sonunda performansa (ort. puan, lig şampiyonluğu, kupa, güç artışı) göre ayarlanır (aynı kulüpte kalınca da; `playSeason`), hedef maaşın (`salTarget()`) %80–150'si arasında tutulur. Suudi/Katar/BAE ×1,6. Kulüp özetinde sezon sezon maaş ve toplam, "Kal" düğmesinde gelecek sezon maaşı, kariyer sonunda "Toplam kazanılan maaş" kutusu (kulüp bazında dökümle) görünür. Paylaşım linkine sezon maaşı da girer. Eski kayıtlarda maaş yoktur.
- **Radyo (arka plan müziği):** Sağ üstteki ♪ düğmesi. 4 istasyon (Derbi FM hip-hop, Tribün Dans elektronik, İndie Stadyum, Gece Vardiyası lo-fi), müzik tarayıcıda Web Audio ile üretilir (`RADIO` bloğu, `oyun.html` sonu): ses dosyası yok, telif yok, çevrimdışı çalışır. FIFA şarkıları **kullanılmaz** (lisanslı; geliştirme ortamından dış siteye erişim de yok). Varsayılan kapalı; açık bırakılırsa bir sonraki ilk dokunuşta devam eder. Anons/seslendirme kararı geçerli, sadece müzik eklendi.
- **Rastgele oyuncu adı:** Başlangıç ekranındaki ad alanı her açılışta otomatik doldurulur (`randName()`, `NAME_POOLS`/`NAT_POOL`, `oyun.html`). Uyruğa göre ~25 isim havuzu (Türk, İspanyol, Brezilyalı, Japon, Arap, Afrikalı vb.); %80 seçili uyruğun, %20 rastgele başka havuzdan. Uyruk değişince isim yenilenir; kullanıcı kendi adını yazdıysa dokunulmaz.
- **Kulüp başına ödül sayısı:** Kariyer sonu ekranında her bireysel ödülün ve kupanın altında kulüp rozeti + "Kulüp ×sayı" gösterilir (`clubCnt()`, `renderEnd`). Sadece **birden fazla kulüpte** kazanılan ödüllerde sayı yazılır; tek kulüpte yalnızca rozet görünür. Sayı `trophies[].club` alanından gelir; milli takım ödülleri (kulüp değil) hariçtir.
- **Paylaşım linki adı "nusi":** Yayın klasörü `futbol/` yerine `nusi/` (link: `.../index.html/nusi/`, `SHARE_BASE` ve `build.py` buna göre). Oyunun adı ve paylaşım önizleme başlığı "Futbol Kariyer Yolu" olarak kaldı. Kayıtlar alan adına bağlı (`localStorage`), klasör adı değişince kaybolmaz. Eski `/futbol/` linkleri yönlendirilir.
- **Sezon olayları:** İlk sezondan sonra her sezon %40 ihtimalle bir olay kartı çıkar (`EVENTS`, `eventDue()`, `renderEvent()`; 12 olay: yedek kulübesi, derbi, sponsor, zam, eski kulüp vb.). Seçim performansı/maaşı etkiler (`P.mod` → `playSeason`), sezon kaydına `ev` olarak yazılır, kulüp özetinde görünür. Bekleyen olay `P.ev` ile kaydedilir. `autoPlay` olay çıkınca durur, karardan sonra `autoPlay(true)` ile devam eder.
- **Olay kartı ekrana sığar:** Olay sorusu ve sonucu ekranın altına yapışık değil, **sezon özetinin hemen altında, aralıksız** (`evinline`, akışın içinde) durur; üstteki sezon özetini kapatmaz (`fitEv()`, `body.ev-open/ev-t2/ev-t3`): oyuncu kartı küçülür, gerekirse detay satırları gizlenir, kupa rozetleri her zaman görünür. Karar/sonuç metinleri kısa tutulur.
- **Kritik an penaltısı:** Ulaşılan her kupa finalinde (yurt içi kupa, kıta kupaları, Kulüpler Dünya Kupası, Dünya Kupası ve kıta turnuvaları) sezon sonunda tam ekran penaltı sahnesi açılır (`kritik an: penaltı sahnesi` bloğu, `oyun.html`; `PKQ`, `runPens()`, `mkCrit()`). Oyuncu ekrana dokunup yön oku verir, butonu basılı tutarak güç barını doldurur, bırakınca şut çıkar; kaleci kararını simülasyon verir (kazanılan finalde kaleci genelde yanılır, kaybedilende okur; çok sert vuruş üstten, çok zayıf vuruş kolay kurtarış, kale dışı aut). Sahnenin sonucu kupayı değiştirmez, yalnızca anlatıdır (`seasons[].crit` olarak kaydedilir). Kaleciyse sahne ters döner (rakip vurur). `autoPlay` penaltılar bitince `queueBallonDor` ve haber kartını sırayla açar. Oyuncu, kaleci ve kollar eklemli SVG iskelettir (`pkKickerBuild/Set`, `pkKeeperBuild/Set`, `pkIK`); yeni görsel eklerken `node --check` ile bloğu doğrula.
- **Gazete (sezon içi haberler):** Transfer dışında, olay sonuçlarından (`r.news`, %30 ihtimalle açılır) ve büyük sezon başarılarından (Dünya Kupası, Avrupa şampiyonu; `it.pop`, %60) ara sıra açılır; her kariyerde olması garanti değildir. Ballon d'Or sezonunda gazete açılmaz (kutlama var). Tüm haberler yine kariyer sonundaki kupür bölümüne yazılır. Düğme kimlikle değil katman içinden bağlanır (aynı anda iki katman açılabilir).
- **Başarımlar:** Kariyer sonunda 23 rozet (`achievements()`, `achHtml()`), kariyer verisinden hesaplanır (arkadaş kariyerlerinde de çalışır).
- **Gazete manşetleri:** Transferde "Spor Postası" manşeti çıkar (`transferNews`, `showNews`); sezon haberleri (`seasonNews`) `P.news`'e yazılır; kariyer sonunda "Basında kariyerin" bölümünde en önemli 6 kupür görünür. Gazete adı `PAPER` sabitinde.
- **Güncelleme güvenliği:** Sayfa yeni sürümü fark edince önbelleği silmez; önce servis çalışanını günceller (`swUpdate` in `build.py`), yeni sürüm hazır ve etkin olunca bir kez yeniler. İndirme sırasında internet kesilirse eski sürüm olduğu gibi kalır (aramada hücresel veri kapanınca "respondWith ... response is null" hatası bu yüzden vardı). `sw.js` hiçbir koşulda boş cevap dönmez; önbellek boş + internet yoksa "Bağlantı yok" sayfası (503) gösterir. `futbol/sw.js` eski /futbol/ adresindeki kayıtlı servis çalışanını temizler ve `nusi/`ya yönlendirir. Test: Playwright'ın sahte adresi SW güncelleme isteğini yakalamaz, gerçek test için betik içinde `http` sunucusu kur.
- **Çevrim dışı anında açılış:** `sw.js` (build.py üretir) önce önbellek stratejisini kullanır: oyun ağ beklemeden açılır, arka planda yenilenir; yeni sürümü sayfa `version.json` ile fark edip bir kez yeniler. Google Fonts stil dosyası sayfayı bloklamaz (`media=print` + `onload`) ve `kariyer-fontlar` önbelleğinde tutulur. İlk açılış internetle yapılmalı (servis çalışanı o zaman kurulur). Önizleme görseli/adresi (`og:`) `nusi/` yolunu gösterir; başlık `nusi/index.html` içinde kalıcıdır (build.py onu okur).
- Antrenman odağı kaldırıldı. Sezonlar transfer dönemine kadar otomatik oynanır.
- Ana ekranda üst başlık satırı (`.top`) gizli.
- Transfer ekranı tek ekrana sığar (kaydırma yok); sığmazsa yazılar küçülür (`body.tight`).
- Kulüp logoları: yaklaşık 260 Avrupa kulübü gerçek logo (luukhopman/football-logos), geri kalanı kulüp renginde çizilmiş arma.
- Kupa çizimleri: Football Trophy Silhouettes (Amr Batheeb, CC BY-NC 4.0, **ticari kullanım yasak**), renklendirilmiş. Kaynak satırı ana ekranın altında.
- Kapak resmi sanatçının eseri; kişisel kullanım. Oyun ticari/herkese açık olacaksa logo, kapak ve kupa çizimleri değiştirilmeli.
- Forma ve krampon: vektör çizim, gerçek marka/sponsor yok. Forma önden görünür; soyad ve numara altın plakada.
- Ortak sunucu (arkadaşların kariyerlerini görme) **kurulmadı**; planlanan Supabase tasarımı (grup kodu, silme anahtarı) yapılmadı. Şimdilik kariyerler link ile paylaşılıyor.

## Bilinen sınırlar
- Her telefon kendi kayıtlarını tutar; ikonu silmek kayıtları siler.
- Wikimedia/Wikipedia ve birçok site bu geliştirme ortamından engelli.

- **Gazete (kariyer sonu):** "Basında kariyerin" bölümü sayfa sayfa kaydırılan tek bir gazetedir (`clipsHtml`, `gazeteBind`, CSS `.gz-*`): kapak + en önemli 16 haber, her biri ayrı sayfa; kaydırma (scroll-snap) ve ‹ › düğmeleri.
- **Başrakip:** Her kariyerde kurgusal bir rakip yıldız (`P.rival`, `rivalNew/rivalSeason/rivalNews/rivalHtml`) çıkar. Sezon sonunda ortalama ve gol/asist üzerinden "düello" yapılır (`seasons[].duel`); rakip Ballon d'Or da alabilir. Yalnızca anlatıdır, oyun mekaniğini ve sonuçları etkilemez. Haberleri gazetede en fazla 5 sayfa (`news[].rv`), bitiş ekranında "Başrakip" kartı var.
- **Başarım koleksiyonu:** Kariyer başına başarımlar (`achievements`) bitiş ekranında görünür. Ek olarak bir başarım bir kez açılınca `localStorage` anahtarı `futbol-kariyer-yolu.ach` içinde kalıcı saklanır (`achMerge`, `achBackfill` eski arşivi tarar), başlangıç ekranındaki "Başarım koleksiyonu" düğmesi `renderAchievements` ekranını açar; yeni açılanlar bitiş ekranında YENİ etiketi alır.
- **Magazin:** `lifeNews` havuzu genişledi (sezon başına ~%50 ihtimal), gazetede en fazla 9 özel hayat sayfası.

- Araçlar: `araclar/` altında tam kariyer testi ve çevrimdışı testi var (`node araclar/kariyer-testi.js`, `node araclar/cevrimdisi-testi.js`); `.claude/settings.json` build/test/git komutlarını izinli yapar.
