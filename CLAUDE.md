# Futbol Kariyer Yolu (oyun): proje talimatları

**Bu dal (`claude/football-career-mode-game-2ce7cc`) oyunun ana dalıdır ve canlı sitenin kaynağıdır.** GitHub Pages bu daldan yayın yapar; buraya yapılan her push canlı oyunu değiştirir. Depodaki `main` dalındaki oyun kopyası eskidir, kullanma. Cevapları Türkçe yaz.

Başlamadan önce **`NOTLAR.md` dosyasını oku**: klasör yapısı, çalışma düzeni, oyunun yapısı ve alınmış kararlar (geri alınanlar dahil) orada.

## Yapı
- `kaynak/oyun.html`: oyunun tamamı (HTML + CSS + JS). Düzenlenecek tek yer burası. Çok büyük: tamamını okuma, `grep -n "function adı"` ile ilgili kısmı bul.
- `kaynak/build.py`: kaynağı derler, `nusi/index.html`, `nusi/sw.js`, `nusi/version.json` ve kökteki `futbol-kariyer.html` dosyalarını üretir.
- `nusi/`: yayınlanan sürüm. **Elle düzenleme**, her zaman derleyerek üret.
- `futbol/index.html` ve kök `index.html`: eski adresten `nusi/` adresine yönlendirir. `index.html.txt` ilgisiz, dokunma.

## Çalışma düzeni
1. `kaynak/oyun.html` dosyasını düzenle.
2. `python3 kaynak/build.py` çalıştır.
3. Test et (aşağıda), sonra commit ve push. Sürüm damgasını `build.py` günceller.
4. Yayını doğrula: `gh api repos/aciftci175-coder/index.html/actions/runs?per_page=2` ile "pages build and deployment" çalışması başarılı bitmeli.
5. Dosyayı değiştirmeden önce yayın adresini ve kayıtları (`localStorage` anahtarları) etkileyecek bir şey yapıyorsan kullanıcıya sor.

## Korunacak kurallar
- Oyun **internetsiz de açılıp oynanır** (servis çalışanı, önce önbellek). `sw.js` mantığını bozma, dışarıdan indirilen yeni kaynak ekleme. Her değişiklikten sonra çevrimdışı açılışı dene.
- Anons/seslendirme **eklenmez** (denendi, kaldırıldı). Seyirci ve düdük sesi var (`SES`, NOTLAR.md'ye bak); 🔊 ile kapatılır. Radyo varsayılan kapalı, lisanslı müzik yok, ses dosyası yok (Web Audio ile üretilir).
- Kariyer 17-38 yaş, transfer her 2 sezonda bir (toplam 10 pencere). Bu akışı sormadan değiştirme.
- Kupa çizimleri ve kapak kişisel kullanım içindir (bkz. `NOTLAR.md`).
- Mobil öncelikli: 390 px genişlikte test et.

## Kritik an penaltısı
Her kupa finalinde (yurt içi kupa, kıta kupaları, Kulüpler Dünya Kupası, Dünya Kupası, kıta turnuvaları) sezon sonunda tam ekran penaltı sahnesi açılır: ekrana dokunup yön ver, butonu basılı tutarak güç barını doldur, bırakınca şut çıkar. Kaleci kararını simülasyon verir. Sonuç kupayı değiştirmez, yalnızca anlatıdır (`seasons[].crit`).
- Kod, `oyun.html` içinde `kritik an: penaltı sahnesi` yorumuyla başlar, `kupa ve ödül simgeleri` yorumundan önce biter. CSS `.pk-*` kuralları.
- Giriş noktaları: `playSeason` (kritik an listesi `crit` ve `PKQ`), `autoPlay` (penaltı bitince Ballon d'Or kutlaması ve haber kartı açılır), `runPens()`, `mkCrit()`.
- Oyuncu, kaleci ve kollar eklemli SVG iskelettir: `pkKickerBuild/Set`, `pkKeeperBuild/Set`, `pkIK`. Görsel değiştirirsen bloğu çıkarıp `node --check` ile doğrula (kapanmamış şablon dizgesi sayfayı bozar).

## Test
- Playwright kurulu ortamda `file:///…/nusi/index.html` açılıp kariyer baştan sona oynatılabilir. Gerçek akışta olay kartı (`.evbtn`, `#evgo`), haber (`.paper button`), Ballon d'Or (`#bdoOk`), penaltı (`.pk`, `.pk-btn`, `.pk-skip`), transfer (`.sheet [data-pick]`) ve bitiş (`#toEnd`, `#again`) ekranları çıkar.
- Beklenen: kariyer 22 sezonda biter, ekranda gösterilen penaltı sayısı `seasons[].crit` toplamına eşit, sayfa hatası ve `NaN/undefined` yok.
- Çevrimdışı testi için yerel `http` sunucusu kur (`file://` servis çalışanını çalıştırmaz): sayfayı aç, servis çalışanı etkinleşince bağlantıyı kes, yenile, oyunun açıldığını doğrula.
- Zamanlamalı animasyonları kare kare incelemek için sayfanın `performance.now`, `requestAnimationFrame` ve `setTimeout` fonksiyonlarını sanal saate bağlayıp kareleri sırayla yakala.
