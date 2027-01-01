#!/bin/bash
# Turns the PNG files of animate.py into looping WebP files for the README.
# Needs img2webp, from the webp package. Use: encode.sh FOLDER_WITH_PNG
set -euo pipefail
src=$1; dst=$(cd "$(dirname "$0")/../.." && pwd)/images/animated

mkdir -p "$dst"

loop() {        # shot, milliseconds for each frame, quality
  img2webp -loop 0 -lossy -q "$3" -m 6 -d "$2" "$src/$1"-*.png -o "$dst/$1.webp"
}
there_and_back() {        # the files show the opening: hold, open, hold, close
  local f=("$src/$1"-*.png) n i args=()
  n=${#f[@]}
  args+=(-d 900 "${f[0]}" -d "$2")
  for ((i = 1; i < n - 1; i++)); do args+=("${f[i]}"); done
  args+=(-d 1800 "${f[n-1]}" -d "$2")
  for ((i = n - 2; i > 0; i--)); do args+=("${f[i]}"); done
  img2webp -loop 0 -lossy -q "$3" -m 6 "${args[@]}" -o "$dst/$1.webp"
}

loop duo 55 72 &
loop command 55 72 &
loop dial 55 72 &
there_and_back open-command 45 72 &
there_and_back open-78 45 72 &
wait
ls -la "$dst"
