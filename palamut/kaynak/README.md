# İrtifa: görsel kaynakları
Oyundaki bütün görseller bu betiklerle Blender (bpy 5.3, Cycles) içinde modellenip çizildi. Oyunu çalıştırmak için gerekmez.
- `kurye.py 0,1,2,3,4,5 r,r2,f,f2,c,s,x`: kahraman, altı giysi (r yükseliş, f düşüş, c çömelme, s ateş, x çarpılma); `kurye.py 0 c ikon`: simge
- `tech.py`: basamaklar (`p00`..`p42`), kırılanlar (`d0`..`d4`), dronlar (`q0..2`, `e0..2`, `mine`), zıplatıcılar, `items`, yan cepheler (`f0..4`), `ground`
- `las.py`: lazer kapısının başlığı
- `tech2.py`: Gözcü (`boss0..2`), planör, mikro dron, kalan zıplatıcılar, mermi, `city`, `towers`
- `final0.py omega0,omega1,omega2` ve `final0.py station`: son gemi Gözcü-0 ve varış istasyonu İskele Sıfır
- `bg.py 1`, `2`, `6`: bulutlar, buhar basamaklar, gezegenler; `post.py` ve `post2.py`: gökyüzleri
- `pack.py`: atlas; `yerlestir.py`: görselleri ve simgeleri oyuna koyar; en son `surum.py`
Gerekenler: `bpy pillow numpy scipy`. Arayüz yazısı Saira Condensed (OFL 1.1).
