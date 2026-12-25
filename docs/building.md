# Building Nova

How Nova's folder is made, for changing it. Why it's made this way is in [design decisions](design-decisions.md).

- [How the parts fit together](#how-the-parts-fit-together)
- [Working on it](#working-on-it)
- [The wallpaper](#the-wallpaper)
- [The pictures and loops](#the-pictures-and-loops)

## How the parts fit together

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 400}}}%%
flowchart LR
    G["Graphite's<br/>styling"]:::ask --> B(["The build<br/>cools the greys,<br/>adds Nova's rules"]):::eng
    P["Nova's own<br/>rules and glass"]:::src --> B
    B --> N["Nova's folder,<br/>ready to apply"]:::desk
    classDef src fill:#bfdbfe,stroke:#1d4ed8,color:#172554
    classDef eng fill:#a5f3fc,stroke:#0e7490,color:#083344
    classDef desk fill:#bbf7d0,stroke:#15803d,color:#052e16
    classDef ask fill:#e2e8f0,stroke:#475569,color:#0f172a
```

Nova isn't a copy of Graphite that has to be kept up by hand. `dev/build.py` makes its styling from Graphite's, so a fix
there reaches Nova too:

| from | what | goes into |
|---|---|---|
| Graphite | the styling of the shell and of GTK apps, and the glass | `shell/`, `gtk-3.0/`, `gtk-4.0/`, `extensions.d/` |
| `dev/parts/` | the rules only Nova has | the end of those stylesheets |
| `dev/shared/` | code several extensions use: the glass, covers, system readings | a copy in each folder of `extensions/` that uses it |

The extensions themselves, in `extensions/`, are written by hand.

## Working on it

Clone it next to Graphite, where its build looks for it. themer's own `profiles/` folder is such a place:

```console
$ cd linux-themer/profiles && git clone https://github.com/mrhello291/nova nova
$ themer apply nova          # links into the folder, so most edits show live
```

Run `dev/build.py` after changing Graphite's styling or a file in `dev/shared/`.
A file in `shell/` and `gtk-*/`, and `extensions.d/blur-my-shell-pipelines.toml`, is generated,
so an edit there is lost. How the glass looks is set at the top of `dev/shared/glass.js`.

## The wallpaper

[`dev/gen-wallpaper.py`](../dev/gen-wallpaper.py) paints it, and the picture is the same every time. Try a change small
first: the full size takes about a minute.

```console
$ dev/gen-wallpaper.py /tmp/try.png 1280 720     # a preview
$ dev/gen-wallpaper.py                           # wallpapers/Nova/blue-lake.jpg
```

## The pictures and loops

A script makes them, so they can all be made again after a change. The scenes are in
[`dev/showcase/`](../dev/showcase/scenes.sh), and linux-themer's
[showcase](https://github.com/mrhello291/linux-themer/blob/main/docs/testing.md#screenshots-and-the-demo-video) plays them:

```console
$ cd linux-themer && tests/sandbox/showcase/showcase.sh all --profile nova --docs
```
