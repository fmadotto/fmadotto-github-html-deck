#!/usr/bin/env bash
# Screenshot slides of a deck with headless Chrome, animations disabled and steps revealed.
# Usage: shot.sh DECK.html OUTDIR SLIDE [SLIDE...]     e.g. shot.sh deck.html /tmp/shots 1 5 12
# Add PRESENTER=1 to also capture the presenter window for the first slide given.
# Writes OUTDIR/sNN-<timestamp>.png (new names every run so image viewers never show a cached shot).
set -euo pipefail
DECK=$(cd "$(dirname "$1")" && pwd)/$(basename "$1"); OUT=$2; shift 2
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"   # override with CHROME=/path/to/chrome
mkdir -p "$OUT"; TS=$(date +%H%M%S)
TMP=$(dirname "$DECK")/.shot-$TS.html   # same folder so relative assets still resolve
trap 'rm -f "$TMP" "$TMP.p.html"' EXIT
sed 's#</style>#.frame{transition:none!important}.rv,.frame.active .rv,[data-step],[data-step].pending{animation:none!important;opacity:1!important;transform:none!important}</style>#' "$DECK" > "$TMP"
for n in "$@"; do
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars --window-size=1334,750 \
    --virtual-time-budget=3000 --screenshot="$OUT/s$(printf %02d "$n")-$TS.png" "file://$TMP#$n" 2>/dev/null
  sips -Z 900 "$OUT/s$(printf %02d "$n")-$TS.png" >/dev/null
done
if [ "${PRESENTER:-}" = 1 ]; then
  # window.open is replaced by a full-page iframe so the presenter view can be captured headlessly
  INJ='<script>window.open=function(){var f=document.createElement("iframe");f.style.cssText="position:fixed;inset:0;width:100%;height:100%;border:0;z-index:99;background:#0d1117";document.body.appendChild(f);return f.contentWindow};addEventListener("load",function(){dispatchEvent(new KeyboardEvent("keydown",{key:"p"}))})</script></head>'
  sed "s|</head>|$INJ|" "$TMP" > "$TMP.p.html"
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars --window-size=1000,680 \
    --virtual-time-budget=3000 --screenshot="$OUT/presenter-$TS.png" "file://$TMP.p.html#$1" 2>/dev/null
  rm -f "$TMP.p.html"
fi
ls "$OUT"/*-"$TS".png
