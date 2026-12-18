#!/bin/bash
# Runs on the GitHub runner (motion.yml). motion/trigger.txt = "<step> <name>", work folder motion/kit/<name>.
#   voice  <name> : record what is missing of mm / rio / yui (Gemini, one speaker each), segment, transcribe -> *.wav *.json *.heard.txt
#   render <name> : merge rio+yui -> jp.wav, prep.js + build.js, render -> motion/out/<name>.mp4, play-check, transcribe jp/mm again
# Everything is logged to motion/kit/<name>/run.log, which is committed with the results.
set -o pipefail
read -r STEP NAME _ < motion/trigger.txt
K=motion/kit; W=$K/$NAME; LOG=$W/run.log
[ -d "$W" ] || { echo "no work folder $W"; exit 1; }
echo "== $STEP $NAME $(date -u)" >> "$LOG"
ok=0
case "$STEP" in
  voice)
    for k in mm rio yui; do
      if [ $k = mm ] || grep -q "\"${k^}\"" "$W/lines.json"; then node $K/voice.js "$W" $k 2>&1 | tee -a "$LOG" || ok=1; fi
    done ;;
  render)
    if [ -f $K/YE_VOICE ]; then  # Burmese narration in Ye's own voice (motion/kit/ye_voice.py)
      if [ -s "$YE_REF" ]; then python $K/ye_voice.py "$W" "$YE_REF" 2>&1 | grep -v -i -E "warn|deprecat" | tee -a "$LOG" || ok=1
      else echo "YE_VOICE is on but the YE_VOICE_REF secret is missing" | tee -a "$LOG"; ok=1; fi
    fi
    node $K/merge.js "$W" 2>&1 | tee -a "$LOG" || ok=1
    (cd "$W" && node prep.js && node build.js) 2>&1 | tee -a "$LOG" || ok=1
    mkdir -p motion/out
    [ $ok = 0 ] && { node $K/render.js "$W" "motion/out/$NAME.mp4" 2>&1 | tee -a "$LOG" || ok=1; }
    [ $ok = 0 ] && { node $K/check.js "motion/out/$NAME.mp4" 2>&1 | tee -a "$LOG" || ok=1; }
    node $K/voice.js "$W" asr 2>&1 | tee -a "$LOG" ;;
  *) echo "unknown step $STEP" | tee -a "$LOG"; ok=1 ;;
esac
echo "== exit $ok" >> "$LOG"
exit $ok
