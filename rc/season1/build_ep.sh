#!/bin/bash
# ./rc/season1/build_ep.sh 1  -> builds every Short of episode 1 that is not built yet
cd "$(dirname "$0")/../.."
EPN=$(printf %02d "$1")
for d in rc/season1/e${EPN}s*; do
  n=$(basename "$d")
  [ -f "out/rc-$n.mp4" ] && [ "out/rc-$n.mp4" -nt "$d/script.json" ] && { echo "skip $n"; continue; }
  ./rc/make_short.sh "$d" 2>&1 | tail -1 || echo "FAILED $n"
done
echo "EPISODE_$EPN_DONE"
