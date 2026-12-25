#!/usr/bin/env python3
"""A music player that plays nothing: it tells the desktop about a made-up song, so the
showcase has something to show in the notch and the music widget.

    player.py <folder for the cover> <seconds to stay>
"""
import sys
from pathlib import Path

import gi

gi.require_version("GdkPixbuf", "2.0")
from gi.repository import GdkPixbuf, Gio, GLib  # noqa: E402

COVER = """<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#141c2b"/><stop offset=".55" stop-color="#3f5673"/>
      <stop offset="1" stop-color="#c3a3a0"/>
    </linearGradient>
  </defs>
  <rect width="600" height="600" fill="url(#sky)"/>
  <circle cx="410" cy="170" r="62" fill="#f1ece4"/>
  <path d="M0 420 L150 270 L235 350 L350 215 L600 440 V600 H0Z" fill="#51677f"/>
  <path d="M350 215 L405 265 L372 285 L345 262 L312 290 L300 274Z" fill="#eef2f6"/>
  <path d="M0 505 L190 400 L330 480 L470 410 L600 480 V600 H0Z" fill="#1e2937"/>
</svg>"""

INTERFACES = """<node>
<interface name="org.mpris.MediaPlayer2">
  <property name="Identity" type="s" access="read"/><property name="CanRaise" type="b" access="read"/>
  <property name="DesktopEntry" type="s" access="read"/>
</interface>
<interface name="org.mpris.MediaPlayer2.Player">
  <method name="PlayPause"/><method name="Next"/><method name="Previous"/>
  <property name="PlaybackStatus" type="s" access="read"/><property name="Metadata" type="a{sv}" access="read"/>
  <property name="CanPlay" type="b" access="read"/><property name="CanGoNext" type="b" access="read"/>
  <property name="CanGoPrevious" type="b" access="read"/><property name="Position" type="x" access="read"/>
</interface></node>"""


def main() -> None:
    folder, seconds = Path(sys.argv[1]), int(sys.argv[2])
    svg, cover = folder / "cover.svg", folder / "cover.png"
    svg.write_text(COVER)
    GdkPixbuf.Pixbuf.new_from_file(str(svg)).savev(str(cover), "png", [], [])

    v = GLib.Variant
    values = {
        "Identity": v("s", "Music"), "CanRaise": v("b", False), "DesktopEntry": v("s", "org.gnome.Rhythmbox3"),
        "PlaybackStatus": v("s", "Playing"), "Position": v("x", 83_000_000),
        "CanPlay": v("b", True), "CanGoNext": v("b", True), "CanGoPrevious": v("b", True),
        "Metadata": v("a{sv}", {
            "xesam:title": v("s", "First Snow on the Ridge"), "xesam:artist": v("as", ["The Quiet Hours"]),
            "mpris:length": v("x", 214_000_000), "mpris:artUrl": v("s", cover.as_uri())}),
    }

    def on_bus(connection, _name):
        for interface in Gio.DBusNodeInfo.new_for_xml(INTERFACES).interfaces:
            connection.register_object("/org/mpris/MediaPlayer2", interface,
                                       lambda *call: call[-1].return_value(None),
                                       lambda _c, _s, _p, _i, key: values[key], None)

    Gio.bus_own_name(Gio.BusType.SESSION, "org.mpris.MediaPlayer2.showcase", 0, on_bus, None, None)
    loop = GLib.MainLoop()
    GLib.timeout_add_seconds(seconds, loop.quit)
    loop.run()


main()
