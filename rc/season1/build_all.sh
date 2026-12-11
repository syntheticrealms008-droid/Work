#!/bin/bash
# Resumable: builds every Season 1 Short that is missing or older than its script. ./rc/season1/build_all.sh [first_ep] [last_ep]
cd "$(dirname "$0")/../.."
A=${1:-1}; Z=${2:-12}
for e in $(seq "$A" "$Z"); do
  EPN=$(printf %02d "$e")
  for d in rc/season1/e${EPN}s*; do
    [ -d "$d" ] || continue
    n=$(basename "$d")
    if [ -f "out/rc-$n.mp4" ] && [ "out/rc-$n.mp4" -nt "$d/script.json" ]; then continue; fi
    echo "$(date +%H:%M) building $n"
    ./rc/make_short.sh "$d" 2>&1 | tail -1 || echo "FAILED $n"
  done
done
echo "$(date +%H:%M) BUILD_ALL_DONE"
