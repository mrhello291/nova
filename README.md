# Nova

**A quiet GNOME desktop: dark glass, one slate accent, and a top bar that stays away until you reach for it.**

![Nova on GNOME 50: the notch's three parts along the top, a clock, the next event and the weather on the wallpaper, what's playing, and rings for CPU, memory and battery](images/desktop.webp)

<sub>The wallpaper is AI-generated, and comes with Nova.</sub>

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
[What's in it](#whats-in-it) · [What it costs](#what-it-costs) · [More](#more)

## See it move


https://github.com/user-attachments/assets/33f4f291-96bd-442e-9d68-262b3fd8ea50


**The notch.** No top bar: three shapes of glass that come when you're close, and menus that pour out of them.

![The pointer nears the top edge and the notch comes out with the clock and the song, then the right corner opens quick settings, the left one shows the workspaces, and a notification drips from the edge](images/demo-notch.webp)

**The panels.** One shortcut each, and the same one closes it again.

![The side deck, the radial menu around the pointer, the power screen asking for a second press, and the shortcut sheet being filtered](images/demo-panels.webp)

**The tabs.** Hidden in the window's edge, and whole windows can become one.

![Files with its tabs flowing out of the right edge, then a second window joining it as a tab](images/demo-tabs.webp)

## Why Nova

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 400}}}%%
flowchart LR
    Q["A quiet desktop:<br/>your wallpaper,<br/>a few widgets"]:::desk
    Q -->|"pointer to the top edge"| N["The notch<br/>clock, music, settings"]:::src
    Q -->|"a shortcut"| P["A panel<br/>deck, apps, power, keys"]:::src
    Q -->|"pointer to a<br/>window's right edge"| T["Its tabs"]:::src
    classDef src fill:#bfdbfe,stroke:#1d4ed8,color:#172554
    classDef desk fill:#bbf7d0,stroke:#15803d,color:#052e16
```

Move away, or press the same keys again, and it's quiet once more.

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

<sub>All of these come from a real GNOME Shell 50 running headless in themer's sandbox, with Nova applied by `themer apply nova`,
so it's what you get, the AI-generated wallpaper included. The song, the weather, the event and the notes are made up.</sub>

## Shortcuts

| keys | what appears |
|---|---|
| `Super+C` | **Side deck**: CPU and memory graphs, the apps using the most memory (with a button that asks one to quit), timers, notes, the power mode |
| `Super+X` | **Radial menu** around the pointer: your pinned apps, and inside them screenshot, record, pick a colour, stay awake, lock |
| `Super+E` | **Power screen**: lock, suspend, log out, restart, power off. The last three ask for a second press |
| `Super+T` | **Top bar**: all three parts of [the notch](docs/guide.md#the-notch) for four seconds; press again to send them away |
| `Super+G` | **Gather**: the app's other windows on this workspace become [tabs](docs/guide.md#the-tabs) of the one you're in |
| `Super+/` | **Shortcut sheet**: every shortcut as it's set on your machine; type to filter |

The same keys close each one again. So do Escape and a click beside it, except for the top bar,
which goes by itself.

## What's in it

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 400}}}%%
flowchart LR
    G["Graphite<br/>the base: styling,<br/>icons, fonts"]:::ask --> N["Nova"]:::src
    P["Nova's own parts<br/>notch, widgets, panels,<br/>tabs, motion"]:::src --> N
    N --> T(["themer apply"]):::eng --> D["Your desktop"]:::desk
    Y["What you<br/>switch off"]:::you --> T
    classDef src fill:#bfdbfe,stroke:#1d4ed8,color:#172554
    classDef you fill:#ddd6fe,stroke:#6d28d9,color:#2e1065
    classDef eng fill:#a5f3fc,stroke:#0e7490,color:#083344
    classDef desk fill:#bbf7d0,stroke:#15803d,color:#052e16
    classDef ask fill:#e2e8f0,stroke:#475569,color:#0f172a
```

Everything Graphite has, and:

| part | what |
|---|---|
| **Glass** | one frosted glass for the notch, menus, the dock, dialogs and panels, and Graphite's styling with its neutral greys turned cooler and deeper. Slate stays the one accent |
| **Notch** (`graphite-notch`) | the top bar as three shapes of frosted glass that come when you're near and move like a liquid ([more](docs/guide.md#the-notch)) |
| **Desktop** (`nova-widgets`) | a clock, the date and your next event; the weather, once you name a city ([more](docs/guide.md#the-weather)); what's playing, with its cover; CPU, memory and battery rings. Each fades out while a window is over it, and has its own switch under Widgets |
| **Wallpaper** | a snowy peak over a still lake at blue hour, AI-generated by [a script](dev/gen-wallpaper.py). Graphite's is there too: `themer pick wallpaper Graphite --apply` |
| **Panels** | `nova-deck`, `nova-radial`, `nova-power`, `nova-keys`, as above |
| **Tabs** (`vertical-tabs`) | Files, Text Editor, Ptyxis and other GTK 4 apps have their tabs in a vertical list that stays hidden in the window's right edge ([more](docs/guide.md#the-tabs)) |
| **Joining windows** (`nova-join`) | `Super+G`, or drag a window to another one's right edge, and they're one window with tabs ([more](docs/guide.md#the-tabs)) |
| **Dialogs** (`nova-dialogs`) | log out, passwords, Run and the shell's other dialogs on a card of the same glass, with the desktop lightly dimmed |
| **Motion** (`nova-motion`) | windows, dialogs and Alt+Tab come and go with one short lift, and menus grow out of the icon or the pointer they belong to. The lock screen fades in while its clock settles, and fades away when you unlock. Minimising is left alone |
| **Text Editor** | GNOME's dark syntax colours on Nova's window colour |
| **Terminal** | a slate palette for Ptyxis, and a prompt, greeting, btop, bat and `ls` to match ([more](docs/guide.md#the-terminal)) |

Nearly every part is an extension of its own: switch one off with Space in `themer ui`,
or `themer disable extensions/nova-motion@linux-themer --apply`. The widgets have a switch each
(`themer disable widgets/rings --apply`), and the tabs are under Apps, as Vertical tabs.

**Other keys?** `e` under Shortcuts in `themer ui`, or `themer shortcuts set toggle-power super+p
--apply`. Both say when something else on your computer has the keys already.

Desktop Icons is kept off while Nova is applied. Its window covers the whole
desktop and would take the clicks meant for the widgets.

## What it costs

Measured in themer's sandbox (GNOME Shell 50.1, 1920x1200), next to Graphite:

| | Graphite | Nova |
|---|---|---|
| gnome-shell's own memory, just started | 154 to 156 MB | 156 to 161 MB |
| after opening every panel once | | 159 to 171 MB |
| graphics memory | 137 MB | 127 MB |
| CPU, desktop at rest | 0.4% | 0.6% |
| CPU, music playing | 0.2% | 2.1% |

What each part adds: [the guide](docs/guide.md#what-each-part-costs).

## More

| I want to… | read |
|---|---|
| know everything the notch does | [the notch](docs/guide.md#the-notch) |
| see the weather in my cities | [the weather](docs/guide.md#the-weather): `themer cities add Oslo --apply` |
| use the tabs, and join windows | [the tabs](docs/guide.md#the-tabs) |
| have the prompt, `ls` and btop match | [the terminal](docs/guide.md#the-terminal) |
| change Nova, or make its pictures again | [building Nova](docs/building.md) |
| know why it works the way it does | [design decisions](docs/design-decisions.md) |

## License

GPL-3.0-or-later.
