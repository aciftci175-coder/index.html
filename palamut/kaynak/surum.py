"""Yayından önce çalıştır: içerikten sürüm üretip index.html ve sw.js içine yazar."""
import hashlib,re,pathlib
R=pathlib.Path(__file__).resolve().parent.parent;h=hashlib.sha1()
norm=lambda t:re.sub(r"(\bV='|\?v=)[0-9a-f]+",r"\1",t)
for f in sorted((R/'assets').iterdir()):h.update(f.read_bytes())
for n in('index.html','sw.js','manifest.webmanifest'):h.update(norm((R/n).read_text()).encode())
v=h.hexdigest()[:10]
for n in('index.html','sw.js'):p=R/n;p.write_text(re.sub(r"(\bV='|\?v=)[0-9a-f]+",lambda m:m[1]+v,p.read_text()))
print(v)
