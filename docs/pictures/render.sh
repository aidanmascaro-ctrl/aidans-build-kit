#!/bin/sh
# Redraw the README pictures from pictures.html. Needs Node.js, Google Chrome and the internet (for the fonts).
cd "$(dirname "$0")" || exit 1
npx -y playwright --version || exit 1
for name in flow hub savings; do
  for size in wide:1660 phone:720; do
    npx -y playwright screenshot --channel chrome --viewport-size="${size#*:},100" --full-page \
      --wait-for-timeout=1000 "file://$(pwd | sed 's/ /%20/g')/pictures.html#$name" "$name-${size%:*}.png" &
  done
done
wait
