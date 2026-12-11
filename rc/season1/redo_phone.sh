#!/bin/bash
# after the main batch finishes: rebuild the Shorts that were rendered before the phone-text fit (e05s01, e05s02)
cd "$(dirname "$0")/../.."
until grep -q BUILD_ALL_DONE rc/season1/build_all.log 2>/dev/null; do sleep 30; done
touch rc/season1/e05s01/script.json rc/season1/e05s02/script.json
./rc/season1/build_all.sh 5 5 > rc/season1/redo_phone.log 2>&1
echo REDO_PHONE_DONE >> rc/season1/redo_phone.log
