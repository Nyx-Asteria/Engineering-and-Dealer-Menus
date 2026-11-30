#!/bin/sh
set -eu
sdk=${1:?SDK dir required}
icons=${2:?rendered icons dir required}
out=${3:?output directory required}
root=$(CDPATH= cd -- "$(dirname "$0")/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
mkdir -p "$work/mod/icons" "$out"
cp "$root/engineering-dealer-menus/mod.json" "$work/mod/"
cp -r "$icons/engineering" "$icons/dealer" "$work/mod/icons/"
umask 077
java -cp "$sdk/lib/hmgapi-engine.jar" hmgapi.engine.Signing keygen "$work/test.key"
umask 022
OUT="$work/out" sh "$sdk/bin/mkmodpkg.sh" "$work/mod" "$work/test.key"
package="$work/out/packages/engineering-dealer-menus-1.0.0.zip"
test -s "$package"
unzip -t "$package"
mkdir "$work/verify"
unzip -q "$package" -d "$work/verify"
java -cp "$sdk/lib/hmgapi-engine.jar" hmgapi.engine.Signing verify "$work/verify"
cp "$package" "$out/engineering-dealer-menus-1.0.0-INTERNAL-TEST-ONLY.zip"
(cd "$out" && sha256sum *.zip > SHA256SUMS)
