#!/bin/zsh
# Plugged in during working hours (07-22 Mon-Sat) -> Mac stays awake even with the lid closed (website watcher keeps running).
# On battery -> normal sleep; if the lid is already closed, sleep now (never awake in a bag).
ST="$HOME/Library/Application Support/GGWeb"; mkdir -p "$ST"
H24=$(TZ=Asia/Saigon date +%H); DOW=$(TZ=Asia/Saigon date +%u)
if pmset -g batt | head -1 | grep -q "AC Power" && (( 10#$H24 >= 7 && 10#$H24 < 22 && DOW != 7 )); then want=1; else want=0; fi
cur=$(pmset -g | awk '/SleepDisabled/{print $2}'); cur=${cur:-0}
if [[ "$cur" != "$want" ]]; then
  sudo -n /usr/bin/pmset -a disablesleep $want && echo "$(date '+%d/%m %H:%M') disablesleep=$want" >> $HOME/Library/Logs/ggweb-awake.log
fi
# lid closed + not allowed to stay awake (battery, night, Sunday) -> sleep
# (not when an external monitor is connected: then the user may be working with the lid closed)
# external = online displays minus the built-in one (the Gigabyte reports no "Connection Type" line, so never test for that)
has_external() {
  local info=$(system_profiler SPDisplaysDataType 2>/dev/null)
  local all=$(grep -c "Online: Yes" <<< "$info") internal=$(grep -c "Connection Type: Internal" <<< "$info")
  (( all > internal ))
}
lid_closed() { ioreg -r -k AppleClamshellState -d 1 | grep -q '"AppleClamshellState" = Yes'; }
if [[ $want == 0 ]] && lid_closed && ! has_external; then
  sleep 5   # screens may still be switching right after the lid closes: check again
  if lid_closed && ! has_external; then
    sudo -n /usr/bin/pmset sleepnow >/dev/null 2>&1 || pmset sleepnow >/dev/null 2>&1
  fi
fi
