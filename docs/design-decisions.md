# Design decisions

Why Nova works the way it does. New decisions go here when they're made. Why themer itself
works the way it does is in [its own list](https://github.com/mrhello291/linux-themer/blob/main/docs/design-decisions.md).

| decision | in one line |
|---|---|
| [A profile of its own, generated from Graphite](#a-profile-of-its-own-generated-from-graphite) | going back is one command, and Graphite's fixes reach both |
| [Ubuntu's sage is replaced, not avoided](#ubuntus-sage-is-replaced-not-avoided) | no accent setting gives slate |
| [Each extension carries a copy of what it shares](#each-extension-carries-a-copy-of-what-it-shares) | so every part can be switched off by itself |
| [The power screen confirms, GNOME decides](#the-power-screen-confirms-gnome-decides) | apps with unsaved work still get their say |
| [One glass, and one place for its numbers](#one-glass-and-one-place-for-its-numbers) | the surfaces had drifted apart |
| [Dialogs bring their own card](#dialogs-bring-their-own-card) | Blur My Shell's left them on a nearly black screen |
| [Panels draw whole frames while they're open](#panels-draw-whole-frames-while-theyre-open) | partial redraws leave dark boxes in a live blur |
| [Widgets step back for windows](#widgets-step-back-for-windows) | some windows are see-through |
| [The weather never sends your position](#the-weather-never-sends-your-position) | it only picks which of your cities to show |
| [Old weather is better than none](#old-weather-is-better-than-none) | it says when it's from |
| [Window motion borrows GNOME's bookkeeping](#window-motion-borrows-gnomes-bookkeeping) | or windows end up half open |
| [Menus, Alt+Tab and dialogs keep GNOME's fade](#menus-alttab-and-dialogs-keep-gnomes-fade) | other things wait for it |
| [The lock screen's curtain still comes down](#the-lock-screens-curtain-still-comes-down) | locking hangs on it |
| [Unlocking fades a picture](#unlocking-fades-a-picture) | GNOME has no motion there |
| [The notch is one piece of glass](#the-notch-is-one-piece-of-glass) | shapes only melt together in one shader |
| [The glass lights up where a click would land](#the-glass-lights-up-where-a-click-would-land) | instead of a box around each button |
| [The outer parts belong to the corners](#the-outer-parts-belong-to-the-corners) | the edge is the easiest place to hit |
| [GNOME's menus stay GNOME's](#gnomes-menus-stay-gnomes) | only their opening, closing and background change |
| [A notification looks the same in both places](#a-notification-looks-the-same-in-both-places) | on the card and in the calendar |
| [The bar comes when you're close](#the-bar-comes-when-youre-close) | windows use the full height |
| [Maximised windows are never shown directly](#maximised-windows-are-never-shown-directly) | or the notch and the dock vanish over Chrome |
| [The bars in the notch step instead of glide](#the-bars-in-the-notch-step-instead-of-glide) | easing redraws at the screen's full rate |
| [The tabs are a module inside the app](#the-tabs-are-a-module-inside-the-app) | nothing outside an app can turn its tabs |
| [Hidden tabs still say where you are](#hidden-tabs-still-say-where-you-are) | a dash per tab, and a glimpse on a switch |
| [A tab stays in its window until it's put down](#a-tab-stays-in-its-window-until-its-put-down) | an interrupted drag loses nothing |
| [Joining windows takes the desktop and the app](#joining-windows-takes-the-desktop-and-the-app) | neither knows enough alone |
| [The glass in an app cuts the page out](#the-glass-in-an-app-cuts-the-page-out) | or sharp text shows under the blur |
| [An empty folder is glass too](#an-empty-folder-is-glass-too) | GNOME paints that page like a solid list |
| [The terminal part is one line you add](#the-terminal-part-is-one-line-you-add) | your shell's files are yours |
| [The wallpaper is painted by a script](#the-wallpaper-is-painted-by-a-script) | it's free to share, and leaves room for the widgets |

## A profile of its own, generated from Graphite

**Decision.** Nova extends Graphite instead of changing it, and its styling is
generated from Graphite's by `dev/build.py`, which cools the dark neutral greys and
leaves slate and light text as they are.

**Why.** Going back has to be one command. Copying the stylesheets by hand would
leave Nova behind at Graphite's next fix; this way both get it.

## Ubuntu's sage is replaced, not avoided

**Decision.** Selected text, the preview of a tiled window and the boxes you drag with the
mouse are slate in the shell, in plain GTK 4 apps and in Chrome. Graphite covers each place, and Nova
gets it from there: `accent.css` through `dev/build.py`, the GTK 4 theme as it is.

**Why.** Ubuntu turns the accent setting "slate" into its own sage green, and plain GTK 4 apps
use a theme with that sage written into it. No setting gives Nova's slate. How each place is
covered, and why that way, is in
[Graphite's README](https://github.com/mrhello291/graphite#no-sage-left-over).

**Cost.** They're copies of Ubuntu's rules, so they're generated again after a Yaru update.

## Each extension carries a copy of what it shares

**Decision.** Code several extensions use lives in `dev/shared/`, and the build
copies it into each extension that lists it in `uses-shared`.

**Why.** An extension can only import from its own folder and GNOME's. A common
extension the others depend on would break them all when it's switched off, and
every part is meant to be a switch.

## The power screen confirms, GNOME decides

**Decision.** Log out, restart and power off need a second press. That press stands
in for GNOME's countdown dialog only when no app asks to wait and no update is
waiting to be installed. Otherwise GNOME's dialog opens as always.

**Why.** Two confirmations in a row are one too many, but GNOME's dialog is the
place that lists apps with unsaved work. Skipping it then would lose that work.

## One glass, and one place for its numbers

**Decision.** The notch, menus, the dock, dialogs and Nova's panels are the same glass. Its colour,
frost and tint are written down once, in `dev/shared/glass.js`. The notch and the panels use
that file directly, and `dev/build.py` turns it into Blur My Shell's pipelines for the menus and
the dock.

**Why.** Every surface had numbers of its own, and they had drifted apart. On one wallpaper the
notch came out 27% light, the panels 12 to 17%, dialogs 10% and the dock 60%. Now they're all
between 19 and 30%, depending on what part of the wallpaper is behind them. Blur My Shell takes
colour away towards the brightest channel and the shader towards grey, so the pipelines need
slightly different numbers to look the same.

In Power Saver Blur My Shell pauses. Menus and the dock then get a flat colour about as light as
the glass, because the notch next to them keeps its own.

## Dialogs bring their own card

**Decision.** `nova-dialogs` puts GNOME's dialogs on a sheet of the glass and dims the desktop
evenly, by 42%. Blur My Shell's two layers for dialogs are off.

**Why.** Blur My Shell blurs and tints the whole screen behind a dialog and puts the dialog's own
blur below GNOME's dimming. GNOME then darkens all of it again towards the edges, and the dialog
was lost on a screen that was nearly black. If the sheet can't be made, the dialog opens anyway,
on a flat colour: it may be asking for a password.

## Panels draw whole frames while they're open

**Decision.** While a panel with a live blur is open (the shortcut sheet, the radial menu), GNOME's partial
redraws are switched off (`DISABLE_CLIPPED_REDRAWS`), and on again when the last one has closed. The blur's
strength is animated too.

**Why.** GNOME repaints only what changed, such as a button under the pointer. A live blur
reads the screen around that spot, which already holds the blurred panel, so it was blurred
and darkened again: a dark box around everything you hovered. GNOME's own screenshots repaint
everything and never show this, so check it by reading the compositor's buffer. Drawing whole
frames cost 0.2% CPU with the side deck open, when that still had a live blur, and nothing while
no panel is. The panel's opacity doesn't reach a live blur, which is why it needs an animation of
its own. The side deck, the power screen and dialogs lie on a kept picture of the wallpaper
instead, like the notch, and need none of this.

## Widgets step back for windows

**Decision.** A widget fades out while any window is over it, opaque or not.

**Why.** Graphite's Files window is see-through, and the clock showed right through
its sidebar. An extension can't tell which windows are see-through, and a clock with
a corner cut off by an opaque one isn't worth keeping either.

## The weather never sends your position

**Decision.** With GNOME's location switch on, the desktop's weather only picks which of your
cities to show. It asks for a position once per update, compares it with the cities on the
computer itself, and always asks the forecast service for the same cities.

**Why.** A forecast for where you are would send your whereabouts to someone else's server every
half hour. Asking once, instead of following, also keeps GNOME's "location in use" sign from
staying on. A city you click on stays until you're in another one: otherwise the next update
would take it away again.

## Old weather is better than none

**Decision.** The last reading stays on the desktop however old it is, and says when it's from.
All cities come in one request.

**Why.** A widget that vanishes without internet looks broken, and one that shows yesterday's
temperature as today's is wrong. With all cities in the file, clicking through them works
offline too. The profile ships without a city: any default would be wrong for nearly everyone,
and would ask a server for something nobody wanted.

## Window motion borrows GNOME's bookkeeping

**Decision.** `nova-motion` takes a window over only after GNOME has started to
animate it, and reports back when its own motion ends.

**Why.** GNOME decides which windows are animated and keeps the list of those that
are. An extension with its own idea of both would leave windows half open when the
two disagree. Switching the extension off mid-motion finishes what's under way.

## Menus, Alt+Tab and dialogs keep GNOME's fade

**Decision.** `nova-motion` moves them, and leaves fading them to GNOME, with GNOME's timing.

**Why.** Things wait for that fade to end. A menu takes no clicks before it, a dialog doesn't
count as open, and Alt+Tab's box is thrown away after it. A slower motion that held those up
would swallow the click of anyone quick. This way the last bit of settling goes on after the
fade, and nothing waits for it. A menu grows out of the point its arrow would aim at, so from
the icon or the pointer. The notch's own menus are poured by the notch and stay out of this.

## The lock screen's curtain still comes down

**Decision.** GNOME's lock screen slides down like a curtain. It still does, but it's drawn
standing still, and as opaque as it is far down. That looks like a fade.

**Why.** Locking hangs on that slide: the screen counts as locked when it ends. A fade of our
own beside it could stop half way and leave the desktop showing on a locked screen. One that
follows the curtain can't: a curtain that's down is solid. Switched off or broken, it's
GNOME's slide again.

## Unlocking fades a picture

**Decision.** When the screen is unlocked, two pictures of the lock screen are laid over the
desktop and fade away: first the one with the clock and the password, then the bare blur.

**Why.** GNOME has no motion there. The login service says the session is open, and the lock
screen is gone at once. Keeping the real one for longer would mean staying locked for the sake
of a motion. A picture takes no clicks and knows nothing about locking. The shell is busy when
the session comes back, so a long wait between two frames counts as two frames: with GNOME's
own animations that one wait was the whole fade. The pictures are above the notch and the
dock, which hides them popping up, and showing windows directly is held off meanwhile
([why](#maximised-windows-are-never-shown-directly)).

## The notch is one piece of glass

**Decision.** The top bar's three parts, their menus and the notification card are drawn by
one shader. What it draws is the wallpaper, blurred once and kept, under a tint. There is no
shadow, and no bright edge.

**Why.** Shapes only melt into each other when one shader knows all of them. A live blur is
a rectangle: it would have to be cut to shape and repainted on every frame, and it leaves
dark boxes when only a part of the screen is redrawn (see
[whole frames](#panels-draw-whole-frames-while-theyre-open)). A kept picture has neither
problem. It shows the wallpaper even over a window, as Graphite's bar does. A first version
in solid ink with a shadow and a lit lower edge looked like a sticker on top of the screen.

The wallpaper is blurred at a quarter of its size, which takes a sixteenth of the memory
and looks the same.

## The glass lights up where a click would land

**Decision.** Under the pointer the glass itself gets lighter, from the top edge down: in the
corners over the one button the pointer is on, in the notch all of it. The light slides from one
button to the next, and its text gets brighter. GNOME's box around each button is gone.

**Why.** Small boxes inside a rounded shape never line up with it, and they made the clock
and the icons look placed on the notch instead of being part of it. At first a corner lit up as
a whole too. But it holds separate things (tray icons, the clipboard, quick settings), and with
all of them lit nothing said which one a click would open. The light ends where the clicks do,
half way between two buttons, and at the end of the glass in the corner itself.

## The outer parts belong to the corners

**Decision.** The left and the right part grow out of the corners of the screen and join its
sides as well as its top. A menu that hangs there closes its small gap to the side too. The
buttons are as tall as the glass, and a click on the glass beside them goes to the nearest one.

**Why.** A narrow gap between a shape and the side of the screen looks like a mistake. And
the edge of the screen is the easiest place to hit, because the pointer stops there. The
buttons used to be 31 pixels tall in 36 pixels of glass, so the topmost rows did nothing.

## GNOME's menus stay GNOME's

**Decision.** The notch wraps how a top-bar menu opens and closes (`BoxPointer`), and clears
its background. The menu itself, its contents and its keyboard handling are untouched.

**Why.** Quick settings and tray menus come from GNOME, Ubuntu and other extensions. A copy
would have to follow every one of them. The contents only show where there is ink behind
them, so a menu is never seen without its background.

Blur My Shell has no setting to leave out just these menus. It does blur an actor with the
class `bms-popup-blur-target` in place of the menu around it, so each menu gets one that is
never shown. It only looks for one when a menu is added or first opened. After unlocking the
screen that has long happened, so the notch announces the menu to it again.

## A notification looks the same in both places

**Decision.** The card under the notch and the calendar's list show a message the same way: the
app's icon in colour beside the text, the first button filled with slate, the others quiet, and
no box around the icon or the cross. `list.js` moves the parts of GNOME's own messages into that
layout and puts them back when the extension is switched off.

**Why.** The list had a small grey icon, square buttons and a layout of its own, so the message
you had just seen looked like a different one there. Styling alone can't move the icon out of
the message's header. Building our own list would mean following GNOME's groups, keyboard
handling and screen reader support; moving the parts keeps all of that.

Apps put the answer they expect first, so that's the filled one.

The card has no countdown. A line that shrinks drew more attention than the message, and it isn't
needed: the card waits while the pointer is on it, and every message stays in the calendar.

## The bar comes when you're close

**Decision.** Nothing of the bar is on the screen until the pointer is near. On the bare
desktop 40 pixels from the edge is near enough. With a window there the centre takes a touch
of the edge, and the sides a push against it.

**Why.** Windows use the full height, so a browser's tabs lie at the very top. A pointer
going there is nearly always meant for the tabs.

`Super+T` calls all three parts out without the pointer. They stay for four seconds: long enough
to read the clock and the battery, or to get there with the pointer, which then keeps the part
it's on. A bar that stayed until the next press would be one more thing to put away.

## Maximised windows are never shown directly

**Decision.** While the notch is on, the compositor may only put a window straight on the display
(`unredirect`) when it's really full screen.

**Why.** The bar takes no room, so a maximised window covers the whole screen. When it's solid, as
Chrome is, GNOME's compositor shows it without drawing anything above it: the notch and messages
didn't appear, and the dock flickered. In plain GNOME this can't happen, because the top bar keeps
a strip for itself, so nothing is lost compared to that. See-through windows were never affected,
which is why GNOME's own apps looked fine.

A sandbox has no display to show a window on, so it never has the bug. What it can tell is whether
the compositor would try: start the shell with `MUTTER_DEBUG=render` and look for
"unredirect inhibited".

## The bars in the notch step instead of glide

**Decision.** The music bars jump to a new height every 280 ms, without easing.

**Why.** Easing redraws the top bar at the screen's full rate for as long as music
plays. Stepping keeps the shell at about 2% CPU meanwhile.

## The tabs are a module inside the app

**Decision.** Nova's vertical tabs are a small compiled module that GTK 4 loads into each app,
found through `GTK_PATH`. Both are in `apps/vertical-tabs/`, one row under Apps → Every app. It collapses the app's tab bar and lays its own list
over the pages. The app keeps its tab bar and its tabs, and every click goes through libadwaita's
public functions.

**Why.** libadwaita places tabs side by side in code, so CSS can hide the bar but not turn it.
The other ways in were worse. Replacing libadwaita's or the app's interface files breaks with an
update, and then the app doesn't start. A shell extension can't see an app's tabs. The public
functions keep working for as long as there is a libadwaita 1. GTK reads the folder in GTK 4 apps
only, unlike `LD_PRELOAD`, which reaches every program. If anything the module needs is missing,
it leaves the app alone.

**Trade-off.** It's the one part of a profile that's compiled, so the built file is in the
repository, for x86-64 only. `dev/tabs/build.sh` makes the same bytes again from the source with
the same compiler. A mistake in it would crash the file manager, so changes are tested with real
pointer events under AddressSanitizer.

## Hidden tabs still say where you are

**Decision.** The tabs hide in the middle of the window's right edge, behind a dash per tab. They
open after the pointer has been there for a moment, never while a button is held. Switching or
opening a tab from the keyboard shows them for a second, and that glimpse takes no clicks.

**Why.** The left edge is where text starts and where Files has its sidebar. The right edge has
the scrollbar, whose handle is mostly at the top in a document and at the bottom in a terminal, so
the middle is free most often. With no tab bar at all, nothing would tell which tab `Ctrl+PageDown`
went to.

Each tab reaches to the edge of the window and to the next tab, though it's drawn smaller. The
pointer is at the very edge when the list opens, and a click there has to count.

## A tab stays in its window until it's put down

**Decision.** A tab pulled out of the list hangs from the pointer as a copy. The real one stays
where it is and moves in one step when it's let go: to its own window, or to the window below the
pointer. Any part of that window takes it, not only its list.

**Why.** GNOME's tab bar takes the tab out of its window at the start of the drag. If the end of
the drag never arrived, a running terminal would be left without a window. The public functions
only offer the one step anyway.

With hidden tabs there's no bar to aim for, so the whole window is the target. Letting go over the
tab's own page makes a new window, because a maximised window has no outside.

**Two traps.** On Wayland, letting go over another app and pressing Escape arrive as the same
cancel. Only after Escape does the key's release follow, so the module waits 220 ms for it before
it opens a window. And the app only lends the view it returns from `create-window`. Releasing it
looked fine until the window was closed: Text Editor then ran in circles and wrote gigabytes of
warnings. So test a change by closing every window at the end, too.

## Joining windows takes the desktop and the app

**Decision.** `nova-join` notices the shortcut or the dragged window, and asks the window that's
to get the tabs. The tab module in the app moves them. They talk through two actions on the app's
windows, `nova-expect` and `nova-take`, over the session bus GTK already puts them on.

**Why.** An app isn't told where its window is being dragged, or which of its windows are on this
workspace. The desktop doesn't know about tabs. A window without the actions is left alone, so
each half works, or does nothing, without the other.

A window with one tab has no list, so before this its tab could never go back. The list opens for a
window held over it with the same gap as for a tab, and the window becomes the same card.

**The right edge, after a pause.** Windows are dragged over each other all the time. The tabs live at
the right edge, and 280 ms is longer than passing by. The outermost 17 pixels of the screen stay with
Ubuntu's tiling, and so does a drag with Ctrl or Alt held.

**Three traps.** No app closes a window whose last tab has moved away, so the module does. Files
switches off the tab a window showed last when that window closes, wherever the tab is by then, and the
new window loses its Back and Search with it. So the old window is closed first and the tab selected
again, from another one. It also logs three warnings for each window joined, because it never expected
to have no tab. And Escape and letting go both end a drag the same way: with Escape, the button is
still down.

## The glass in an app cuts the page out

**Decision.** Where the tab list lies, the page itself isn't drawn, only its blurred copy.

**Why.** Graphite's Files window is see-through. Drawing the blur on top left the sharp file names
showing underneath it.

## An empty folder is glass too

**Decision.** The page that says a folder is empty, or that a search found nothing, has no
background of its own, so the window's glass shows. The rule is in `dev/parts/gtk-4.0-gtk.css`.

**Why.** Files marks that page as a view, like a list or a text area, and Nova keeps those solid so
they're easy to read. A folder with files in it was glass, and an empty one was a dark block. There's
only an icon and a line of large text on it, which read well on glass.

## The terminal part is one line you add

**Decision.** Nova ships `~/.config/graphite-nova/terminal.bash` and asks you to
source it. `ls` with options stays the real `ls`.

**Why.** themer doesn't edit `.bashrc`: it's yours, and a broken one locks you out of
a terminal. eza reads some options differently (`ls -ltr` is an error there), and a
habit that stops working isn't worth the icons.

## The wallpaper is painted by a script

**Decision.** Nova has a wallpaper of its own, AI-generated: Claude wrote the program that paints it,
`dev/gen-wallpaper.py`. No photo, painting or image model goes in.

**Why.** Everything in this repository has to be free to pass on. A painting found online is its artist's, and
crediting them isn't the same as having their permission. Image services have terms of their own, and some of
their free plans don't allow it. A script also puts things where Nova needs them: the corners are dark and calm,
because that's where the clock, the weather, the song and the rings are.

**Cost.** Changing the picture means changing a program. Graphite's plain wallpaper is still there to pick.
