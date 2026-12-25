# Nova

**A quiet GNOME desktop: dark glass, one slate accent, and a top bar that stays away until you reach for it.**

![Nova on GNOME 50: the notch's three parts along the top, a clock, the next event and the weather on the wallpaper, what's playing, and rings for CPU, memory and battery](images/desktop.webp)

[Graphite](https://github.com/mrhello291/graphite) taken further: the same slate accent on cooler, deeper
glass, plus a notch, desktop widgets and four panels that appear when you ask
for them. A profile for [linux-themer](https://github.com/mrhello291/linux-themer), made for Ubuntu 26.04 / GNOME 50.

```console
$ themer add https://github.com/mrhello291/nova
$ themer apply nova          # then log out and back in: it brings new extensions
$ themer apply graphite      # and back again
$ themer remove              # or back to exactly how it was before themer
```

<sub>No `themer` yet? [Install it first](https://github.com/mrhello291/linux-themer#readme): two commands. Nova builds on
Graphite, which comes with it. If themer can't find it: `themer add https://github.com/mrhello291/graphite`.</sub>

**Contents:** [See it move](#see-it-move) · [Why Nova](#why-nova) · [The look](#the-look) · [Shortcuts](#shortcuts) ·
[What's in it](#whats-in-it) · [The notch](#the-notch) · [The weather](#the-weather) · [The tabs](#the-tabs) ·
[What it costs](#what-it-costs) · [The terminal](#the-terminal) · [How it's built](#how-the-parts-fit-together)

## See it move

**The notch.** No top bar: three shapes of glass that come when you're close, and menus that pour out of them.

![The pointer nears the top edge and the notch comes out with the clock and the song, then the right corner opens quick settings, the left one shows the workspaces, and a notification drips from the edge](images/demo-notch.webp)

**The panels.** One shortcut each, and the same one closes it again.

![The side deck, the radial menu around the pointer, the power screen asking for a second press, and the shortcut sheet being filtered](images/demo-panels.webp)

**The tabs.** Hidden in the window's edge, and whole windows can become one.

![Files with its tabs flowing out of the right edge, then a second window joining it as a tab](images/demo-tabs.webp)

## Why Nova

- **The screen is yours.** No bar, no strip. The notch comes when the pointer is close, or with `Super+T`, and the
  widgets fade out while a window is over them.
- **One glass everywhere.** The notch, menus, the dock, dialogs, panels and notifications share the same frosted glass,
  and its numbers are set in one file.
- **It's light.** Two to five MB more of GNOME Shell's memory than Graphite when it has just started, and it's all [measured](#what-it-costs).
- **Take what you like.** Nearly every part is an extension of its own, with a switch in `themer ui`.
- **It comes off again.** `themer remove` puts back exactly what you had.

## The look

| Windows | Side deck |
|---|---|
| ![Files with its tabs as dashes in the right edge, Text Editor and the terminal](images/windows.webp) | ![The side deck: system graphs, the apps using the most memory, timers, notes and the power mode](images/deck.webp) |
| Files, Text Editor and the terminal in the same greys. The dashes in Files' right edge are its tabs. | `Super+C`: what the computer is doing, timers, notes and the power mode. |

| Quick settings | Calendar and notifications |
|---|---|
| ![Quick settings growing out of the notch's right part, with slate toggles](images/quick-settings.webp) | ![The calendar growing out of the notch's middle, with notifications and an event](images/calendar.webp) |
| They grow out of the right part of the notch. What's on is slate. | They grow out of the middle one, with the song on top. |

| Radial menu | Power screen |
|---|---|
| ![Pinned apps in a ring, and five quick actions inside it](images/radial.webp) | ![Lock, suspend, log out, restart, and power off in red, waiting for a second press](images/power.webp) |
| `Super+X`: your pinned apps around the pointer, quick actions inside. | `Super+E`: what would close your apps asks for a second press. |

| Tabs | Notification |
|---|---|
| ![The list of tabs open at a window's right edge](images/tabs.webp) | ![A notification that has dripped from the top edge](images/notification.webp) |
| The list opens where the dashes are, and goes when you leave. | It drips from the edge and settles below it. |

| Shortcut sheet | Dialogs |
|---|---|
| ![Every keyboard shortcut on one card](images/shortcuts.webp) | ![GNOME's Run dialog on a card of the same glass, with the desktop dimmed](images/dialog.webp) |
| `Super+/`: every shortcut as it's set on your machine. | GNOME's own dialogs, on the same glass. |

![The lock screen: a large thin clock over the blurred wallpaper](images/lock-screen.webp)

**Lock screen.** Graphite's large, thin clock. It fades in while the clock settles, and fades away when you unlock.

<sub>All of these come from a real GNOME Shell 50 running headless in themer's sandbox, with Nova applied by `themer apply nova`
and Graphite's wallpaper, which is the one you get. The song, the weather, the event and the notes are made up.</sub>

## Shortcuts

| keys | what appears |
|---|---|
| `Super+C` | **Side deck**: CPU and memory graphs, the apps using the most memory (with a button that asks one to quit), timers, notes, the power mode |
| `Super+X` | **Radial menu** around the pointer: your pinned apps, and inside them screenshot, record, pick a colour, stay awake, lock |
| `Super+E` | **Power screen**: lock, suspend, log out, restart, power off. The last three ask for a second press |
| `Super+T` | **Top bar**: all three parts of [the notch](#the-notch) for four seconds; press again to send them away |
| `Super+G` | **Gather**: the app's other windows on this workspace become [tabs](#the-tabs) of the one you're in |
| `Super+/` | **Shortcut sheet**: every shortcut as it's set on your machine; type to filter |

The same keys close each one again. So do Escape and a click beside it, except for the top bar,
which goes by itself.

## What's in it

Everything Graphite has, and:

| part | what |
|---|---|
| **Glass** | one frosted glass for the notch, menus, the dock, dialogs and panels, and Graphite's styling with its neutral greys turned cooler and deeper. Slate stays the one accent |
| **Notch** (`graphite-notch`) | the top bar as three shapes of frosted glass that come when you're near and move like a liquid ([below](#the-notch)) |
| **Desktop** (`nova-widgets`) | a clock, the date and your next event; the weather, once you name a city ([below](#the-weather)); what's playing, with its cover; CPU, memory and battery rings. Each fades out while a window is over it, and has its own switch under Widgets |
| **Panels** | `nova-deck`, `nova-radial`, `nova-power`, `nova-keys`, as above |
| **Tabs** (`vertical-tabs`) | Files, Text Editor, Ptyxis and other GTK 4 apps have their tabs in a vertical list that stays hidden in the window's right edge ([below](#the-tabs)) |
| **Joining windows** (`nova-join`) | `Super+G`, or drag a window to another one's right edge, and they're one window with tabs ([below](#the-tabs)) |
| **Dialogs** (`nova-dialogs`) | log out, passwords, Run and the shell's other dialogs on a card of the same glass, with the desktop lightly dimmed |
| **Motion** (`nova-motion`) | windows, dialogs and Alt+Tab come and go with one short lift, and menus grow out of the icon or the pointer they belong to. The lock screen fades in while its clock settles, and fades away when you unlock. Minimising is left alone |
| **Text Editor** | GNOME's dark syntax colours on Nova's window colour |
| **Terminal** | a slate palette for Ptyxis, and a prompt, greeting, btop, bat and `ls` to match ([below](#the-terminal)) |

Nearly every part is an extension of its own: switch one off with Space in `themer ui`,
or `themer disable extensions/nova-motion@linux-themer --apply`. The widgets have a switch each
(`themer disable widgets/rings --apply`), and the tabs are under Apps, as Vertical tabs.

**Other keys?** `e` under Shortcuts in `themer ui`, or `themer shortcuts set toggle-power super+p
--apply`. Both say when something else on your computer has the keys already.

Desktop Icons is kept off while Nova is applied. Its window covers the whole
desktop and would take the clicks meant for the widgets.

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

<details>
<summary>Several cities, your location, no internet, Fahrenheit, and where it comes from</summary>

- **Several cities:** click the widget for the next one, in the order of your list. It stays on the one you left it on.
- **Location switched on** in GNOME's settings: it goes to the city you're in, when that's
  within 150 km. Switched off: the last city stays.
- **No internet:** the last reading stays, for as long as it takes. After an hour and a half it
  says when it's from.
- **Fahrenheit:** `gsettings set org.gnome.GWeather4 temperature-unit fahrenheit`

The forecast comes from [Open-Meteo](https://open-meteo.com), free and without an account. It's
asked every half hour, for all your cities at once, and gets their positions, never yours. The last
answer is kept in `~/.local/share/nova/weather.json`.

</details>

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

<details>
<summary>Laptops without PgUp and PgDn, which apps it works in, and what can't be joined</summary>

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
is [`dev/tabs/nova-tabs.c`](dev/tabs/nova-tabs.c). On anything else, build it with
`dev/tabs/build.sh` or switch Vertical tabs off.

</details>

## What it costs

Measured in themer's sandbox (GNOME Shell 50.1, 1920x1200), next to Graphite:

| | Graphite | Nova |
|---|---|---|
| gnome-shell's own memory, just started | 154 to 156 MB | 156 to 161 MB |
| after opening every panel once | | 159 to 171 MB |
| graphics memory | 137 MB | 127 MB |
| CPU, desktop at rest | 0.4% | 0.6% |
| CPU, music playing | 0.2% | 2.1% |

<details>
<summary>What the notch, the tabs, the weather and the deck add</summary>

The notch's ink adds nothing measurable at rest or with music. While it moves, for about a
second each time, it works harder than GNOME's own fade: opening one menu after another
without a pause took 50% of one CPU core instead of 29%.

The tabs add no measurable memory to an app (42.1 MB for Ptyxis either way), and nothing
runs while the list is hidden.

The weather makes no measurable difference to memory. It fetches about 7 KB every half hour, for
three cities.

The deck reads the system only while it's open. The rings read it every four
seconds, and not while a window is over them.

</details>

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

## How the parts fit together

```mermaid
flowchart LR
    G["Graphite<br/>shell and GTK styling, glass"]:::base --> B["dev/build.py"]:::tool
    P["dev/parts/<br/>rules only Nova has"]:::src --> B
    S["dev/shared/<br/>the glass, covers,<br/>system readings"]:::src --> B
    B --> C["shell/, gtk-3.0/, gtk-4.0/,<br/>extensions.d/"]:::out
    B --> E["extensions/<br/>a copy of what each one uses"]:::out
    classDef base fill:#e2e8f0,stroke:#475569,color:#0f172a
    classDef src fill:#dbeafe,stroke:#1d4ed8,color:#0b1b3f
    classDef tool fill:#fef3c7,stroke:#b45309,color:#3b1d00
    classDef out fill:#bbf7d0,stroke:#15803d,color:#052e16
```

**To work on Nova,** clone it next to Graphite, where its build looks for it. themer's own
`profiles/` folder is such a place:

```console
$ cd linux-themer/profiles && git clone https://github.com/mrhello291/nova nova
$ themer apply nova          # links into the folder, so most edits show live
```

Run `dev/build.py` after changing Graphite's styling or a file in `dev/shared/`.
A file in `shell/` and `gtk-*/`, and `extensions.d/blur-my-shell-pipelines.toml`, is generated,
so an edit there is lost. How the glass looks is set at the top of `dev/shared/glass.js`. Why it works this way is in
[design decisions](docs/design-decisions.md).

**The pictures and loops** are made by a script, so they can all be made again after a change. The scenes are in
[`dev/showcase/`](dev/showcase/scenes.sh), and linux-themer's
[showcase](https://github.com/mrhello291/linux-themer/blob/main/docs/testing.md#screenshots-and-the-demo-video) plays them:

```console
$ cd linux-themer && tests/sandbox/showcase/showcase.sh all --profile nova --docs
```

## License

GPL-3.0-or-later.
