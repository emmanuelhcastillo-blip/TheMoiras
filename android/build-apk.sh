#!/bin/bash
# TheMoiras APK debug — aapt2 + javac + d8 + apksigner, sin Gradle.
set -euo pipefail
export JAVA_HOME="$HOME/workspace/tools/jdk17"
export PATH="$JAVA_HOME/bin:$PATH"
SDK="$HOME/workspace/tools/android-sdk"
BT="$SDK/build-tools/35.0.0"
JAR="$SDK/platforms/android-35/android.jar"
AQUI="$(cd "$(dirname "$0")" && pwd)"
SALIDA="$AQUI/../dist"
TMP="$(mktemp -d)"
mkdir -p "$SALIDA" "$TMP/clases" "$TMP/gen"

"$BT/aapt2" compile --dir "$AQUI/res" -o "$TMP/res.zip"
"$BT/aapt2" link -o "$TMP/sin-firmar.apk" -I "$JAR" \
  --manifest "$AQUI/AndroidManifest.xml" -A "$AQUI/assets" \
  --java "$TMP/gen" "$TMP/res.zip"
javac -encoding UTF-8 -source 17 -target 17 -cp "$JAR" -d "$TMP/clases" \
  $(find "$AQUI/src" "$TMP/gen" -name '*.java')
"$BT/d8" --lib "$JAR" --output "$TMP" $(find "$TMP/clases" -name '*.class')
cd "$TMP" && zip -q sin-firmar.apk classes.dex
"$BT/zipalign" -f 4 "$TMP/sin-firmar.apk" "$TMP/alineado.apk"
"$BT/apksigner" sign --ks "$SDK/debug.keystore" --ks-pass pass:android \
  --key-pass pass:android --out "$SALIDA/TheMoiras.apk" "$TMP/alineado.apk"
"$BT/apksigner" verify --verbose "$SALIDA/TheMoiras.apk"
"$BT/aapt" dump badging "$SALIDA/TheMoiras.apk" | head -5
ls -lh "$SALIDA/TheMoiras.apk"
rm -rf "$TMP"
