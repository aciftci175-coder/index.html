# Telefondan transkript (Android / Termux)

Kurulum (bir kez), Termux'ta:

    curl -sL https://raw.githubusercontent.com/aciftci175-coder/index.html/claude/jolly-ride-f88fxt/studio/mobile/termux-setup.sh | bash

Kullanım: YouTube uygulaması > Paylaş > Termux. Transkript telefonun kendi bağlantısından çekilir,
panoya `[0:18] metin` biçiminde kopyalanır. Claude sohbetine yapıştır; `studio/remake.py` bu biçimi
ve YouTube'un transkript panelinden kopyalanan "0:18 / metin" biçimini zamanlı okur.

Gerekenler: Termux ve Termux:API (ikisi de F-Droid'den). iPhone için bu betik çalışmaz.
