# Kızıl: görsel kaynakları
Oyundaki bütün görseller bu betiklerle Blender (bpy 5.3, Cycles) içinde modellenip çizildi. Oyunu çalıştırmak için gerekmez.
- `sq.py 0..5 rfcsx`: sincaplar (r yükseliş, f düşüş, c çömelme, s ateş, x çarpılma)
- `an.py r0,r1,r2,k0..2,b0..2,w0,w1,m0..2,g`: kuzgun, yalıçapkını, uçan tilki yarasası, eşekarısı, ay güvesi, kirpi
- `plat.py p`: orman basamakları ve kuru dal; `plat2.py 10,11,...,42,1d..4d`: ada, bazalt, buz, göktaşı ve kırılan basamaklar
- `spring.py mush1..4,tramp1..4`: bölgelere özgü zıplatıcılar
- `mob.py`: güçler ve eşyalar (içindeki hayvanlar artık kullanılmıyor); `bg.py 1..6`: bulut, kabuk, başlık, orman; `post.py`: gökyüzleri
- `pack.py`: atlas; `yerlestir.py`: atlası, başlığı ve simgeleri oyuna koyar (`simge.py` çizimini kullanır); en son `surum.py`
Gerekenler: `bpy pillow numpy scipy`, başlık için üst klasörde `title.ttf` (Titan One, OFL).
