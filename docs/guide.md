# Using Nova

The parts of [Nova](../README.md) in detail. The shortcuts are in the [README](../README.md#shortcuts).

- [The notch](#the-notch)
- [The weather](#the-weather)
- [The tabs](#the-tabs)
- [The terminal](#the-terminal)
- [What each part costs](#what-each-part-costs)

## The notch

There is no top bar any more, only three shapes of frosted glass. They come out of the top
edge and the two corners of the screen when the pointer gets close, and go again when it leaves:

| where | what |
|---|---|
| **left** | the workspaces |
| **centre** | the clock, what's playing, running timers; by itself, for a moment: volume, brightness, the charger, Bluetooth devices |
| **right** | tray icons, Wi-Fi, sound, battery. It stays out while the screen is recorded or shared |

With a window up there, touch the very edge for the centre and push against it for the
sides, so the bar stays out of the way of tabs. In the overview all three show, over a
full-screen window none. `Super+T` calls all three out for four seconds, wherever the pointer is.

Quick settings, the calendar and tray menus pour out of the part they belong to.
Notifications drip from the edge and settle below it: hover to open one up. The calendar keeps
them as the same cards. With animations switched off in GNOME's settings nothing moves:
everything fades.

## The weather

It shows nothing until it knows a city. Add yours under Widgets in `themer ui`, or here:

```console
$ themer cities add Oslo
$ themer cities add Lisbon --apply
```

themer keeps them apart from the profile, in your own overlay. In the top right corner you then get the
temperature, the sky, the day's highest and lowest, and the next five hours.

- **Several cities:** click the widget for the next one, in the order of your list. It stays on the one you left it on.
- **Location switched on** in GNOME's settings: it goes to the city you're in, when that's
  within 150 km. Switched off: the last city stays.
- **No internet:** the last reading stays, for as long as it takes. After an hour and a half it
  says when it's from.
- **Fahrenheit:** `gsettings set org.gnome.GWeather4 temperature-unit fahrenheit`

The forecast comes from [Open-Meteo](https://open-meteo.com), free and without an account. It's
asked every half hour, for all your cities at once, and gets their positions, never yours. The last
answer is kept in `~/.local/share/nova/weather.json`.

## The tabs

An app with one tab shows nothing. From the second one on, there's a short dash per tab
in the middle of the window's right edge, the brightest for the tab you're on.

| do this | to |
|---|---|
| move the pointer to the dashes | open the list: it flows out of the edge, and back when you leave |
| click, middle-click, right-click a tab | switch to it, close it, open the app's own tab menu |
| drag a tab up or down | move it |
| pull a tab out of the list and let go | give it a window of its own |
| let it go over another window of the app | move it there: that window opens its list and shows the place. Escape puts it back |
| press `Super+G` | bring the app's other windows on this workspace in as tabs, minimised ones too |
| drag a window by its title bar to another one's right edge, and wait a moment | join them: it turns into a card and the list makes room. Let go, or move on (or press Escape) and it's a window again |
| hold files over the dashes, then over a tab | drop them there, or wait and the tab opens |
| press `Ctrl+PgDn` or `Ctrl+PgUp` | go to the next or previous tab, round and round; the list shows for a second so you see where you are |
| press `Alt+1` to `Alt+9` | go straight to that tab |
| press `Ctrl+Shift+PgDn` or `Ctrl+Shift+PgUp` | move the tab down or up the list |

**No PgUp and PgDn keys?** On many laptops they're `Fn+↑` and `Fn+↓`, so the next tab is
`Ctrl+Fn+↓`. Files and Text Editor also take `Ctrl+Tab` and `Ctrl+Shift+Tab`. These are the apps' own
shortcuts, and they're on the `Super+/` sheet too.

It works in every app with libadwaita's tab bar. GNOME Terminal and gedit still use GTK 3
and keep their own tabs, and so do browsers. Apps pick it up when they start, after the
first login with Nova. `NOVA_TABS=0 nautilus` starts one without it.

Only windows of the same app can be joined, and there's no undo: pull the tabs out again. A
window with a question open, such as whether to save, stays as it is. At the very edge of the
screen a dragged window is still tiled; the place to join is just inside it.

Unlike the rest of Nova this is compiled code, for 64-bit Intel and AMD processors. Its source
is [`dev/tabs/nova-tabs.c`](../dev/tabs/nova-tabs.c). On anything else, build it with
`dev/tabs/build.sh` or switch Vertical tabs off.

## The terminal

The palette comes with `themer apply`. The rest needs one line in `~/.bashrc` or
`~/.bash_aliases`, since themer doesn't edit your shell's files:

```bash
[ -r ~/.config/nova/terminal.bash ] && . ~/.config/nova/terminal.bash
```

It uses whichever of these are installed:

```console
$ sudo apt install --no-install-recommends starship fastfetch btop bat eza
```

The icons need a [Nerd Font](https://www.nerdfonts.com).

## What each part costs

The totals are in the [README](../README.md#what-it-costs).

The notch's ink adds nothing measurable at rest or with music. While it moves, for about a
second each time, it works harder than GNOME's own fade: opening one menu after another
without a pause took 50% of one CPU core instead of 29%.

The tabs add no measurable memory to an app (42.1 MB for Ptyxis either way), and nothing
runs while the list is hidden.

The weather makes no measurable difference to memory. It fetches about 7 KB every half hour, for
three cities.

The deck reads the system only while it's open. The rings read it every four
seconds, and not while a window is over them.
