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
if [ -n "${SIGNING_KEY:-}" ]; then
    : "${EXPECTED_AUTHOR_UUID:?Set the approved NCPU signer UUID}"
    test "$(java -cp "$sdk/lib/hmgapi-engine.jar" hmgapi.engine.Signing uuid "$SIGNING_KEY.pub")" = "$EXPECTED_AUTHOR_UUID"
    suffix=SIGNED-INTERNAL
else
    test -z "${EXPECTED_AUTHOR_UUID:-}"
    SIGNING_KEY="$work/test.key"
    java -cp "$sdk/lib/hmgapi-engine.jar" hmgapi.engine.Signing keygen "$SIGNING_KEY"
    suffix=INTERNAL-TEST-ONLY
fi
umask 022
OUT="$work/out" sh "$sdk/bin/mkmodpkg.sh" "$work/mod" "$SIGNING_KEY"
package="$work/out/packages/engineering-dealer-menus-1.0.0.zip"
test -s "$package"
unzip -t "$package"
mkdir "$work/verify"
unzip -q "$package" -d "$work/verify"
if [ -n "${EXPECTED_AUTHOR_UUID:-}" ]; then
    java -cp "$sdk/lib/hmgapi-engine.jar" hmgapi.engine.Signing verify "$work/verify" "$EXPECTED_AUTHOR_UUID"
else
    java -cp "$sdk/lib/hmgapi-engine.jar" hmgapi.engine.Signing verify "$work/verify"
fi
cp "$package" "$out/engineering-dealer-menus-1.0.0-$suffix.zip"
(cd "$out" && sha256sum *.zip > SHA256SUMS)
