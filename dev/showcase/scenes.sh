# Nova's own scenes, read by linux-themer's tests/sandbox/showcase/showcase.sh:
#
#   tests/sandbox/showcase/showcase.sh shots --profile nova --docs   the pictures in images/
#   tests/sandbox/showcase/showcase.sh clips --profile nova --docs   the loops in images/
#   tests/sandbox/showcase/showcase.sh video --profile nova          the video
#
# Everything in them is made up: the song (player.py), the weather, the event, the note. The
# numbers in the rings and the side deck are the computer's own.

SCENES="$PROF/dev/showcase"
WEBP_QUALITY=94                               # less, and the dark glass comes out in bands

# --- the sandbox home -----------------------------------------------------------------------
scene_home() {
  local overlay="$HOME/.config/themer/overlay/nova"
  mkdir -p "$overlay" "$HOME/.local/share/nova" Projects/website/{css,images} Documents/Letters
  printf '%s\n' '# The Ridge' '' 'A short walk in the snow, in nine pictures.' '' '- [ ] pick the cover' \
    '- [x] write the captions' > Projects/website/notes.md
  printf '%s\n' '<!doctype html>' '<title>The Ridge</title>' '<link rel="stylesheet" href="css/site.css">' \
    '<h1>First snow on the ridge</h1>' '<p>A short walk, in nine pictures.</p>' > Projects/website/index.html
  printf '%s\n' ':root {' '  --slate: #5d7186;' '  --glass: rgb(20 24 31 / 60%);' '}' '' 'h1 {' \
    '  color: var(--slate);' '  font: 300 3rem "Mona Sans";' '}' > Projects/website/css/site.css
  # a repository of its own: the prompt shows the folder and the branch, and would otherwise find
  # the one this sandbox lies in
  git -C Projects/website init -q -b main
  git -C Projects/website add .
  git -C Projects/website -c user.name=Ada -c user.email=ada@example.org commit -qm "The first page" > /dev/null || true
  printf 'Pick the cover picture\nCall Ada about the prints\nSkis: new wax' > "$HOME/.local/share/nova/notes.txt"
  # Nova's terminal, without the greeting (it shows the computer's memory and disk)
  grep -q nova/terminal.bash "$HOME/.bashrc" ||
    printf '%s\n' 'NOVA_GREETING=0' '. ~/.config/nova/terminal.bash' >> "$HOME/.bashrc"
  event
  shell_start
  launch ptyxis --new-window               # it makes its profile the first time it runs
  sleep 2
  close_all
  themer apply nova -y > "$RUN/apply.log"
  themer cities add Oslo -y > /dev/null
  themer cities add Lisbon --apply -y > /dev/null
  shell_stop
  themer at-login > /dev/null              # what a login does: the cities are among what waited
  weather
  shell_start
}

# An event later today, in GNOME's own calendar
event() {
  local dir="$HOME/.local/share/evolution/calendar/system"
  mkdir -p "$dir"
  python3 - "$dir/calendar.ics" <<'PY'
import sys
from datetime import datetime, timedelta, timezone
now = datetime.now().astimezone()
start = (now + timedelta(hours=2)).replace(minute=0, second=0, microsecond=0)
stamp = lambda t: t.astimezone(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//showcase//EN", "BEGIN:VEVENT", "UID:showcase-1",
         f"DTSTAMP:{stamp(now)}", f"DTSTART:{stamp(start)}", f"DTEND:{stamp(start + timedelta(hours=1))}",
         "SUMMARY:Coffee with Ada", "END:VEVENT", "END:VCALENDAR", ""]
open(sys.argv[1], "w", newline="").write("\r\n".join(lines))
PY
}

# A reading that's just come in, so no forecast is asked for
weather() {
  python3 - "$(dconf read /org/gnome/shell/extensions/nova-widgets/cities)" "$HOME/.local/share/nova/weather.json" <<'PY'
import json, sys, time
from gi.repository import GLib
cities = GLib.Variant.parse(None, sys.argv[1], None, None).unpack()
now = int(time.time() * 1000)
hour, day = 3600_000, 86400_000
start = now - now % hour
def reading(temp, code, steps, high, low, offset):
    return {"fetched": now, "at": now, "offset": offset, "temp": temp, "code": code, "day": True,
            "hours": [{"at": start + i * hour, "temp": t, "code": c, "day": i < 4} for i, (t, c) in enumerate(steps)],
            "days": [{"at": now - day // 2 + i * day, "max": high, "min": low} for i in range(3)]}
made_up = [
    reading(-3, 71, [(-3, 71), (-3, 71), (-4, 73), (-4, 71), (-5, 3), (-6, 2), (-7, 0)], -2, -8, 3600),
    reading(16, 2, [(16, 2), (17, 1), (17, 0), (16, 0), (15, 2), (14, 2), (13, 0)], 17, 9, 0)]
assert len(cities) == len(made_up), cities
json.dump({"city": cities[0][0], "located": None,
           "readings": {f"{lat:.2f},{lon:.2f}": r for (_, lat, lon), r in zip(cities, made_up)}},
          open(sys.argv[2], "w"))
PY
}

# app COMMAND…: start it the way a login would: with Nova's tabs, and in a group of its own, which
# is what the side deck measures
app() {
  launch systemd-run --user --scope --quiet --collect \
    env GTK_PATH="$HOME/.local/lib/nova/gtk" GTK_A11Y=none "$@"
}


# Once per shell. The sandbox has no session manager, so the power screen would only offer Lock
# and Log out: it's told the rest is there too, and every one of them does nothing. The icon of
# GNOME's unsafe mode, which only the showcase needs, stays out of the picture.
up() {
  [[ -n "$(shell_pids)" ]] || shell_start
  stage
}

stage() {
  ev 'import("resource:///org/gnome/shell/misc/systemActions.js").then(m => {
          const actions = m.getDefault();
          actions.forceUpdate = () => {};
          for (const id of ["power-off", "restart", "suspend", "logout"])
              actions._actions.get(id).available = true;
          for (const f of ["PowerOff", "Restart", "Suspend", "Logout"])
              actions["activate" + f] = () => {};
      });
      const unsafe = Main.panel.statusArea.quickSettings._unsafeMode;
      unsafe.hide(); unsafe.connect("notify::visible", i => { if (i.visible) i.hide(); });
      // the Wi-Fi network has a name
      const walk = a => [a, ...a.get_children().flatMap(walk)];
      Main.panel.statusArea.quickSettings.menu.connect("open-state-changed", menu => {
          for (const tile of walk(menu.box).filter(a => a.title === "Wi-Fi")) tile.subtitle = null;
      }); "x"' > /dev/null
  point 900 620
  keys Escape                                 # the first key of a new shell gets lost
}

# tabs FOLDER…: more tabs in the Files window that has the focus. A window can lose its first key,
# and one that comes while a folder still opens: a tab would be missing
tabs() {
  local folder
  keys Escape
  for folder in "$@"; do
    combo Control_L t; sleep 0.9
    combo Control_L l; sleep 0.4
    typ "$HOME/$folder"; sleep 0.7
  done
}

# Where things are in a window at X Y W H that has about four tabs. The list is in the middle of the
# right edge. A row's tooltip is the folder's whole path, the sandbox's: rest beside the rows, or
# keep moving.
edge() { echo "$(($1 + $3 - 3)) $(($2 + 46 + ($4 - 46) / 2))"; }
beside() { echo "$(($1 + $3 - 130)) $(($2 + 46 + ($4 - 46) / 2 - 85))"; }
row() { echo "$(($1 + $3 - 150)) $(($2 + 46 + ($4 - 46) / 2 - 60 + 40 * $5))"; }     # 0 to 3

music() { python3 "$SCENES/player.py" "$RUN" 200 > /dev/null 2>&1 < /dev/null & MUSIC=$!; }
music_stop() { [[ -z "${MUSIC:-}" ]] || kill "$MUSIC" 2> /dev/null || true; MUSIC=; }

FILES=(400 130 860 600)

# Files with four tabs in front, Text Editor and one more app behind it
windows() {
  nautilus -q 2> /dev/null || true            # one that the bus started would count as the bus's
  app gnome-text-editor "$HOME/Projects/website/css/site.css"
  app "$@"
  app nautilus --new-window "$HOME/Projects/website"
  sleep 4.5
  place org.gnome.TextEditor 1190 80 680 560
}

files() {
  place org.gnome.Nautilus "${FILES[@]}"; sleep 1
  tabs Pictures Documents Music
  combo Control_L Page_Down                   # round to the first
  sleep 2.3                                   # and the list goes again
  clear_notifications
}

# --- the pictures ---------------------------------------------------------------------------
shots() {
  up
  shots_desktop
  shots_windows
  shell_stop
  crop nova-notification 640:400:640:0
  crop nova-quick-settings 960:600:960:0
  crop nova-calendar 1024:640:340:0
  local f
  for f in radial power; do crop "nova-$f" 960:600:480:240; done
  crop nova-dialog 640:400:640:340
  crop nova-shortcuts 1680:900:120:90
  crop nova-tabs 1088:680:350:80
  if (( DOCS )); then
    mkdir -p "$PROF/images"
    for f in desktop windows notification quick-settings calendar deck radial power shortcuts tabs dialog lock-screen; do
      webp "nova-$f" "$PROF/images/$f.webp"
    done
    webp nova-desktop "$REPO/docs/images/nova-desktop.webp"
    echo "wrote ${PROF#"$REPO/"}/images/*.webp and docs/images/nova-desktop.webp"
  fi
  echo "screenshots in $SHOTS"
}

shots_desktop() {
  music
  sleep 2.5
  combo Super_L t; sleep 1; shot nova-desktop          # with the three parts of the notch out
  combo Super_L t; sleep 0.8
  notify-send -a Files -i org.gnome.Nautilus "Copied 12 pictures" "to Pictures/Ridge"
  sleep 1.4; shot nova-notification
  clear_notifications; sleep 1
  ev 'Main.panel.statusArea.quickSettings.menu.open(); "x"' > /dev/null; sleep 1.4; shot nova-quick-settings
  ev 'Main.panel.statusArea.quickSettings.menu.close(); "x"' > /dev/null; sleep 1
  notify-send -a "Text Editor" -i org.gnome.TextEditor "Saved site.css" "~/Projects/website/css"
  notify-send -a Files -i org.gnome.Nautilus "Copied 12 pictures" "to Pictures/Ridge"
  sleep 0.5; ev 'Main.panel.statusArea.dateMenu.menu.open(); "x"' > /dev/null; sleep 1.6; shot nova-calendar
  ev 'Main.panel.statusArea.dateMenu.menu.close(); "x"' > /dev/null; sleep 0.6
  clear_notifications
  point 960 540
  combo Super_L x; sleep 0.9; keys Right Right; shot nova-radial
  keys Escape
  combo Super_L e; sleep 0.9
  keys p; sleep 0.3; shot nova-power                   # the first press only asks
  keys Escape Escape
  combo Super_L slash; sleep 1; shot nova-shortcuts
  keys Escape
  # Run, and not Log Out, which has the user's name in it
  ev 'Main.openRunDialog(); "x"' > /dev/null; sleep 1; shot nova-dialog
  keys Escape
  music_stop; sleep 1
  ev 'Main.screenShield.lock(false); "x"' > /dev/null; sleep 3
  ev 'const s = Main.screenShield; s._longLightbox.hide(); s._shortLightbox.hide(); "x"' > /dev/null
  sleep 1; inshot nova-lock-screen
  ev 'Main.screenShield.deactivate(false); "x"' > /dev/null; sleep 1.5
}

shots_windows() {
  # without the terminal: the deck counts every tab of yours too, and they aren't the sandbox's
  windows gnome-calculator
  place org.gnome.Calculator 1440 440 400 520
  place org.gnome.Nautilus "${FILES[@]}"; sleep 0.5
  combo Super_L c; sleep 9; shot nova-deck
  combo Super_L c; sleep 0.6
  close_all

  windows ptyxis --new-window -d "$HOME/Projects/website"
  place org.gnome.Ptyxis 960 540 840 420; sleep 0.4
  typ 'ls'; typ 'bat index.html'
  files
  point $(edge "${FILES[@]}"); sleep 0.4
  point $(beside "${FILES[@]}"); sleep 0.6; shot nova-tabs
  point 200 760; sleep 1
  place org.gnome.Ptyxis 960 540 840 420; sleep 0.6; shot nova-windows
  close_all
}

# --- the loops and the video ----------------------------------------------------------------
# Three takes of the whole screen. Each is a loop for the README, cut to where it happens, and all
# three are in the video. The keys can't be seen, so captions name them.
TAKES=(notch panels tabs)

takes() {
  local t
  [[ -z "${TAKEN:-}" ]] || return 0
  up
  for t in "${TAKES[@]}"; do "take_$t"; done
  shell_stop
  TAKEN=1
}

clips() {
  takes
  loop notch 1920:540:0:0 40
  loop panels 1920:1080:0:0 150              # above the dock
  loop tabs 1290:800:350:70 40
}

# film NAME: start a take. say TEXT: the caption from here on ("" for none). wrap: stop
film() {
  TAKE=$1 T0=$(date +%s.%N)
  : > "$RUN/$TAKE.said"
  SHOW_POINTER=true SHOW_BANNERS=1 rec_start "$RUN/$TAKE"
}
say() { echo "$(python3 -c "print(round($(date +%s.%N) - $T0, 2))") $1" >> "$RUN/$TAKE.said"; }
wrap() { say ""; rec_stop "$RUN/$TAKE"; }

# captions NAME SIZE BOTTOM: the ffmpeg filter that writes them
captions() {
  python3 - "$RUN/$1.said" "$(fc-match -f '%{file}' 'Ubuntu Sans:medium')" "$2" "$3" <<'PY'
import sys
from pathlib import Path
said, font, size, bottom = Path(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
lines = [line.partition(" ") for line in said.read_text().splitlines()]
out = []
for i, (at, _, text) in enumerate(lines[:-1]):
    if not text:
        continue
    file = said.with_suffix(f".{i}.txt")
    file.write_text(text)
    out.append(f"drawtext=fontfile='{font}':textfile='{file}':fontsize={size}:fontcolor=0xe6e9ee:box=1:"
               f"boxcolor=0x0d1016@0.72:boxborderw={size * 3 // 5}:x=(w-text_w)/2:y=h-{bottom}-text_h:"
               f"enable='between(t,{at},{lines[i + 1][0]})'")
print(",".join(out) or "null")
PY
}

# loop NAME W:H:X:Y BOTTOM: that part of the take as a WebP that plays by itself, 1200 wide, with
# the captions that far from its lower edge. Below a quality of 95 the encoder takes dark greys
# that are close for the same, and a window leaves its ghost on the glass that comes after it
loop() {
  local w=${2%%:*}
  ffmpeg -v error -y -i "$RUN/$1.mp4" \
    -vf "crop=$2,$(captions "$1" $((w / 48)) "$3"),fps=30,scale=1200:-2:flags=lanczos" \
    -c:v libwebp_anim -quality 95 -compression_level 5 -loop 0 "$SHOTS/nova-demo-$1.webp"
  if (( DOCS )); then mkdir -p "$PROF/images"; cp "$SHOTS/nova-demo-$1.webp" "$PROF/images/demo-$1.webp"; fi
  du -h "$SHOTS/nova-demo-$1.webp"
}

take_notch() {
  music; point 800 520; sleep 2.5
  film notch; sleep 0.5
  say "Move close to the top: the clock, and what's playing"
  point 960 24 700; sleep 1.1
  say "In the corner: network, sound, battery"
  point 1845 14 900; sleep 0.7
  say "Quick settings pour out of it"
  click; sleep 1.5; click; sleep 0.7
  say "In the other corner: your workspaces"
  point 60 14 900; sleep 0.9
  say ""
  point 700 420 700; sleep 0.5
  say "Notifications drip from the edge"
  notify-send -a Files -i org.gnome.Nautilus "Copied 12 pictures" "to Pictures/Ridge"
  sleep 1; point 960 52 600; sleep 1.3
  point 800 520 600; sleep 0.6
  wrap
  clear_notifications; music_stop
}

take_panels() {
  windows gnome-calculator
  place org.gnome.Calculator 1440 440 400 520
  place org.gnome.Nautilus "${FILES[@]}"
  point 960 540; sleep 0.6
  film panels; sleep 0.4
  say "Super+C   Side deck"
  combo Super_L c; sleep 2.6; combo Super_L c; sleep 0.5
  say "Super+X   Radial menu, around the pointer"
  combo Super_L x; sleep 0.7
  point 1118 450 350; sleep 0.4; point 1118 630 350; sleep 0.4; point 960 725 350; sleep 0.4
  keys Escape
  say "Super+E   Power screen"
  combo Super_L e; sleep 1.1
  say "The last three ask for a second press"
  keys p; sleep 0.8; keys Escape Escape
  say "Super+/   Every shortcut, as it's set now"
  combo Super_L slash; sleep 1.4
  say "Type to filter"
  keys t a b; sleep 0.8; keys Escape Escape
  wrap
  close_all
}

take_tabs() {
  nautilus -q 2> /dev/null || true
  app nautilus --new-window "$HOME/Projects/website"; sleep 4.5
  files
  app nautilus --new-window "$HOME/Projects"; sleep 2.5
  ev 'global.display.focus_window.move_resize_frame(false, 880, 380, 750, 470); "x"' > /dev/null; sleep 0.4
  front "${FILES[@]}"; point 700 600; sleep 0.6
  film tabs; sleep 0.4
  say "Tabs wait in the window's right edge"
  point $(edge "${FILES[@]}") 700; sleep 0.5
  point $(row "${FILES[@]}" 2) 350; click; sleep 0.5
  point $(row "${FILES[@]}" 1) 250; click; sleep 0.3
  point 760 560 500; sleep 0.8
  say "Super+G   The app's other windows become tabs"
  combo Super_L g; sleep 2.6
  point $(edge "${FILES[@]}") 500; sleep 0.8
  point 760 560 500; sleep 0.6
  wrap
  close_all
}

# front X Y …: raise the window that's there
front() {
  ev "global.get_window_actors().map(a => a.meta_window).find(w => {
          const r = w.get_frame_rect(); return r.x === $1 && r.y === $2; })?.activate(global.get_current_time()); 'x'" > /dev/null
}

# A card, the three takes, a card with how to get it
video() {
  local font txt="$RUN/txt" t in=() parts="" list="" i=0 end
  takes
  font=$(fc-match -f '%{file}' 'Ubuntu Sans:medium')
  mkdir -p "$txt"
  printf '%s' "Nova" > "$txt/a1"
  printf '%s' "a look for GNOME 50, from one folder" > "$txt/a2"
  printf '%s' "themer apply nova" > "$txt/e1"
  printf '%s' "github.com/mrhello291/nova" > "$txt/e2"
  mid() { echo "drawtext=fontfile='$font':textfile='$txt/$1':fontsize=$2:fontcolor=$3:x=(w-text_w)/2:y=$4"; }
  card() { echo "color=c=0x12151b:s=1920x1080:r=30:d=$1,$(mid "$2" 84 white 430),$(mid "$3" 38 0xa0a6b0 560),fade=in:d=0.4,fade=out:st=$(echo "$1 - 0.4" | bc):d=0.4,format=yuv420p"; }
  for t in "${TAKES[@]}"; do
    in+=(-i "$RUN/$t.mp4")
    end=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$RUN/$t.mp4")
    parts+="[$i:v]fps=30,trim=0:$end,setpts=PTS-STARTPTS,$(captions "$t" 38 150),fade=in:d=0.3,fade=out:st=$(echo "$end - 0.3" | bc):d=0.3,format=yuv420p[t$i];"
    list+="[t$i]"; i=$((i + 1))
  done
  ffmpeg -v error -y "${in[@]}" -filter_complex \
    "$parts$(card 2.4 a1 a2)[a];$(card 3.2 e1 e2)[e];[a]$list[e]concat=n=$((i + 2)):v=1:a=0[v]" \
    -map "[v]" -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -movflags +faststart "$SHOTS/nova-demo.mp4"
  echo "video: $SHOTS/nova-demo.mp4"
}
