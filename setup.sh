
#!/bin/bash

pkg update -y
pkg install python wget -y

pip install rich requests flask

wget -q https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-linux-arm64.tgz
tar -xzf ngrok-v3-stable-linux-arm64.tgz
mv ngrok "$PREFIX/bin/"
rm ngrok-v3-stable-linux-arm64.tgz

echo "[+] Setup completed!"
