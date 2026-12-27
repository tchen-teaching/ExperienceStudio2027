#!/bin/zsh
cd "${0:A:h}" || exit 1
echo 'Open http://127.0.0.1:8027/ for the course site. Press Control-C to stop.'
exec /usr/bin/python3 -m http.server 8027 --bind 127.0.0.1
