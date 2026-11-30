#!/bin/sh
set -eu
tool=${1:?HMG-API mkicon.sh path required}
out=${2:?output directory required}
root=$(CDPATH= cd -- "$(dirname "$0")/.." && pwd)
for name in engineering dealer; do
    sh "$tool" "$root/assets/source/$name.svg" "$out/$name" 58
    for icon in icon icon_night icon_disabled icon_disabled_night; do
        file="$out/$name/$icon.png"
        test -s "$file"
        test "$(identify -format '%wx%h' "$file")" = 99x99
    done
done
