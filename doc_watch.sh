#!/bin/zsh
# Polls the "Quản trị website" Google Doc; runs Claude only when its text changed.
DOC=1-YtbhO_GgA4Acea1c5pp63m0XzPaGkM10V4KYsLiDaQ
DIR=$HOME/bin/ggweb; ST="$HOME/Library/Application Support/GGWeb"; LOG=$HOME/Library/Logs/ggweb-docwatch.log
mkdir -p "$ST"; cd $DIR || exit 1
# Heartbeat for the Google "Mac watch" script (tells Linh in the doc when this Mac is off).
curl -sfL --max-time 20 "$(cat "$ST/macwatch_url" 2>/dev/null)" >/dev/null 2>&1
# Working hours: 07:00-22:00, Monday-Saturday (Asia/Saigon). Requests outside wait for the next morning.
H24=$(TZ=Asia/Saigon date +%H); DOW=$(TZ=Asia/Saigon date +%u)
(( 10#$H24 < 7 || 10#$H24 >= 22 || DOW == 7 )) && exit 0
fetch() { curl -sfL --max-time 30 "https://docs.google.com/document/d/$DOC/export?format=txt" | shasum -a 256 | cut -c1-64; }
mkdir "$ST/lock" 2>/dev/null || { find "$ST/lock" -maxdepth 0 -mmin +45 -exec rmdir {} \; ; exit 0; }
trap 'rmdir "$ST/lock"' EXIT
H=$(fetch) || exit 0; [[ ${#H} -eq 64 ]] || exit 0
[[ "$H" == "$(cat "$ST/last_hash" 2>/dev/null)" ]] && exit 0
# Debounce: only start Claude when the doc has stopped changing (same text as the previous check),
# so a request Linh is still typing does not start several runs.
PREV=$(cat "$ST/seen_hash" 2>/dev/null); print -r -- "$H" > "$ST/seen_hash"
[[ "$H" != "$PREV" ]] && exit 0
echo "=== $(date '+%d/%m %H:%M') doc changed, running Claude" >> $LOG
git pull -q --rebase >> $LOG 2>&1   # get changes made by the cloud task
OUT=$(perl -e 'alarm 1800; exec @ARGV' $HOME/.local/bin/claude -p "$(cat doc_prompt.md)" \
  --allowedTools "mcp__claude_ai_Google_Docs__read_doc mcp__claude_ai_Google_Docs__update_doc" 2>&1)
echo "$OUT" >> $LOG
git add -A && git commit -qm "Mac: Linh's doc requests $(date '+%d/%m %H:%M')" >> $LOG 2>&1
git pull -q --rebase >> $LOG 2>&1; git push -q >> $LOG 2>&1
sleep 20; fetch > "$ST/last_hash"     # include Claude's own ✅/❓ replies so they don't retrigger
if ! print -r -- "$OUT" | grep -q "NOTHING-NEW"; then
  MSG=$(print -r -- "$OUT" | tail -3 | tr '\n"' ' ' | cut -c1-200)
  osascript -e "display notification \"$MSG\" with title \"Website: Linh's request\"" 2>/dev/null
fi
