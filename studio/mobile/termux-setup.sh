#!/data/data/com.termux/files/usr/bin/bash
# One-time setup. In Termux:  curl -sL <raw url of this file> | bash
set -e
B="https://raw.githubusercontent.com/aciftci175-coder/index.html/claude/jolly-ride-f88fxt/studio/mobile"
pkg update -y
pkg install -y python curl termux-api
pip install -U yt-dlp
mkdir -p "$HOME/bin" "$HOME/yt-studio"
curl -sL "$B/yt2txt.py" -o "$HOME/yt-studio/yt2txt.py"
curl -sL "$B/termux-url-opener" -o "$HOME/bin/termux-url-opener"
chmod +x "$HOME/bin/termux-url-opener"
echo
echo "Kurulum bitti. YouTube uygulamasında: Paylaş -> Termux."
echo "Pano için Termux:API uygulaması da yüklü olmalı (F-Droid)."
