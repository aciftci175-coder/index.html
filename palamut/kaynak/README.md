# Palamut görsel kaynakları
Oyundaki bütün görseller bu betiklerle Blender (bpy 5.3, Cycles) içinde modellenip çizildi. Oyunu çalıştırmak için gerekmez.
Sıra: `hero.py h`, `plat.py p`, `mob.py a|b|c|d`, `bg.py 1..6`, sonra `post.py` (gökyüzü sahneleri) ve `pack.py` (atlas).
Gerekenler: `bpy pillow numpy scipy`, başlık için aynı üst klasörde `title.ttf` (Titan One, OFL). `ground()` bg.py içinde ayrıca çağrılır.
Yeni `atlas.json` içeriği `index.html` içindeki `const AT=` satırına konur.
