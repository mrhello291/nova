#!/usr/bin/env python3
"""Paint Nova's wallpaper: a snowy peak over a still lake, at blue hour.

    dev/gen-wallpaper.py                     → wallpapers/Nova/blue-lake.jpg (3840×2160, about a minute)
    dev/gen-wallpaper.py out.png 1280 720    a small preview

AI-generated: Claude wrote this program, and the picture is all it does. No photo, painting or
image model goes in. Needs numpy, scipy, Pillow and pycairo.

The corners are calm and dark, because that's where the clock, the weather, the song and the
rings are. The order is back to front: sky, mountains, lake, a brush over all of it, then what's
close: the cabin and the pines.
"""
import math
import sys
from pathlib import Path

import cairo
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates

HERE = Path(__file__).resolve().parent.parent
SEED = 11
HORIZON = 0.585                   # how far down
FOCAL = 0.9                       # of the width
EYE = 0.16                        # the camera's height over the lake


def rgb(hex_):
    return np.array([int(hex_[i:i + 2], 16) for i in (1, 3, 5)], dtype=np.float32) / 255


def mix(a, b, t):
    t = np.clip(t, 0, 1)
    return a + (b - a) * (t[..., None] if np.ndim(t) else t)


def step(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def ramp(t, stops):
    at = [s[0] for s in stops]
    col = np.array([rgb(s[1]) for s in stops])
    return np.stack([np.interp(t, at, col[:, i]) for i in range(3)], -1).astype(np.float32)


# --- noise ------------------------------------------------------------------------------------
TABLE = np.random.default_rng(SEED).random((256, 256), dtype=np.float32) * 2 - 1


def noise(x, y, slopes=False):
    """Smooth noise from -1 to 1; with its slopes in x and y if asked"""
    xi, yi = np.floor(x).astype(np.int32), np.floor(y).astype(np.int32)
    fx, fy = (x - xi).astype(np.float32), (y - yi).astype(np.float32)
    ux, uy = fx * fx * fx * (fx * (fx * 6 - 15) + 10), fy * fy * fy * (fy * (fy * 6 - 15) + 10)
    x0, y0, x1, y1 = xi & 255, yi & 255, (xi + 1) & 255, (yi + 1) & 255
    a, b, c, d = TABLE[y0, x0], TABLE[y0, x1], TABLE[y1, x0], TABLE[y1, x1]
    k1, k2, k3 = b - a, c - a, a - b - c + d
    n = a + k1 * ux + k2 * uy + k3 * ux * uy
    if not slopes:
        return n
    dx, dy = 30 * fx * fx * (fx * (fx - 2) + 1), 30 * fy * fy * (fy * (fy - 2) + 1)
    return n, dx * (k1 + k3 * uy), dy * (k2 + k3 * ux)


def fbm(x, y, octaves=5, gain=0.5):
    out, amp, total = 0, 1.0, 0
    for i in range(octaves):
        out = out + amp * noise(x + 17.3 * i, y - 9.1 * i)
        total += amp
        amp *= gain
        x, y = 1.6 * x + 1.2 * y, -1.2 * x + 1.6 * y
    return out / total


def eroded(x, y, octaves):
    """Noise that's smooth where it's steep already: ridges with gullies between them"""
    out, amp, sx, sy = 0, 1.0, 0, 0
    for i in range(octaves):
        n, dx, dy = noise(x + 31.7 * i, y + 12.9 * i, slopes=True)
        sx, sy = sx + dx, sy + dy
        out = out + amp * n / (1 + sx * sx + sy * sy)
        amp *= 0.5
        x, y = 1.6 * x + 1.2 * y, -1.2 * x + 1.6 * y
    return out


# --- the sky ----------------------------------------------------------------------------------
def sky(w, h):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    x, y = x / w, y / h / HORIZON                                   # y: 0 at the top, 1 at the horizon
    low = np.clip(y, 0, 1)
    glow = np.exp(-((x - 0.80) / 0.42) ** 2)                        # where the sun went down
    cold = ramp(low, [(0, "#16265c"), (0.3, "#24408a"), (0.58, "#4a62ac"), (0.78, "#7d7dbb"), (0.92, "#a98dba"), (1, "#b893b6")])
    warm = ramp(low, [(0, "#1a2a64"), (0.3, "#33498f"), (0.55, "#7a71b0"), (0.74, "#cf88ac"), (0.89, "#f7a59b"), (1, "#ffc79c")])
    img = mix(cold, warm, glow)
    # stars, only where it's dark
    rng = np.random.default_rng(SEED + 1)
    field = np.zeros((h, w), np.float32)
    for _ in range(420):
        sx, sy, size = rng.random() * w, rng.random() ** 1.5 * h * 0.36, rng.random() ** 5
        r = h / 2160 * (0.9 + 1.7 * size)
        k = int(4 * r + 2)
        ix, iy = int(sx), int(sy)
        yy, xx = np.mgrid[max(iy - k, 0):min(iy + k, h), max(ix - k, 0):min(ix + k, w)]
        field[yy, xx] += (0.5 + 0.8 * size) * np.exp(-((xx - sx) ** 2 + (yy - sy) ** 2) / (2 * r * r))
    img += (field * step(0.62, 0.05, low))[..., None] * rgb("#dfe6ff")
    # clouds lie on a flat layer, so they get narrower towards the horizon
    away = 1 / (1.06 - low)
    cx, cz = (x - 0.62) * 2.3 * away, away * 1.25
    wx, wz = fbm(cx * 0.8 + 3, cz * 0.8, 4), fbm(cx * 0.8 - 7, cz * 0.8 + 5, 4)
    def thick(ox, oz):
        return fbm(cx * 0.50 + 0.55 * wx + ox + 6.3, cz * 1.25 + 0.50 * wz + oz + 1.4, 8, 0.54)
    body = thick(0, 0)
    towards = thick(0.07, 0.10)                                     # a little nearer to the light
    cover = 0.15 * np.exp(-((x - 0.42) / 0.30) ** 2) * step(0.95, 0.45, low) - 0.10 * step(0.55, 0.0, low)  # calmer behind the widgets
    cover += 0.10 * step(0.45, 0.85, low)
    a = step(0.10, 0.42, body + cover) * step(1.02, 0.90, low)
    lit = np.clip(0.5 + 2.4 * (body - towards), 0, 1) * (0.45 + 0.55 * step(1.0, 0.15, np.abs(x - 0.75)))
    edge = np.clip(1 - np.abs(a - 0.45) / 0.45, 0, 1)
    tone = lit * 0.72 + edge * 0.30 + 0.22 * low * glow
    cloud = ramp(tone, [(0, "#22356f"), (0.3, "#3a4f92"), (0.5, "#7469a8"), (0.7, "#d6819f"), (0.88, "#ffab9c"), (1.1, "#ffd3b0")])
    img = mix(img, cloud, a * (0.90 - 0.25 * low))
    return img, glow


def moon(img, w, h):
    cx, cy, r = 0.335 * w, 0.150 * h, 0.0165 * h
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.hypot(x - cx, y - cy)
    e = np.hypot(x - cx + 0.52 * r, y - cy + 0.22 * r)
    soft = h / 1400
    crescent = step(r + soft, r - soft, d) * step(0.93 * r - soft, 0.93 * r + soft, e)
    img += (0.20 * np.exp(-d / (3.2 * r)) + 0.10 * np.exp(-d / (9 * r)))[..., None] * rgb("#bcd0ff")
    return mix(img, rgb("#fff4e2"), crescent)


# --- the land ---------------------------------------------------------------------------------
def heights(x, z, octaves):
    """How high the land is at x to the right, z away. The lake is at 0"""
    def peak(px, pz, high, wide, sharp, seed, rough):
        dx, dz = x - px, z - pz
        bend = 0.35 * fbm(dx * 0.7 + seed, dz * 0.7, 3)
        r = np.hypot(dx * (1 + 0.25 * bend), dz) / wide
        ang = np.arctan2(dz, dx)
        spurs = np.abs(noise(ang * 2.1 + seed + 1.2 * bend, r * 1.3 + seed))     # ridges run down from the top
        cone = np.exp(-sharp * r) * step(1.9, 0.6, r)
        return high * cone * (1 - 0.42 * spurs * step(0.02, 0.5, r)) + rough * step(1.6, 0.35, r) * step(-0.02, 0.16, r) * \
            eroded(dx * 1.25 + seed, dz * 1.25 - seed, octaves)
    land = peak(1.55, 10.5, 2.55, 2.7, 1.45, 3.0, 0.42)
    land = np.maximum(land, peak(3.9, 12.2, 1.45, 2.3, 1.5, 8.0, 0.36))
    land = np.maximum(land, peak(-1.2, 13.0, 1.25, 2.4, 1.5, 21.0, 0.34))
    land = np.maximum(land, peak(-5.6, 15.5, 1.75, 3.0, 1.5, 33.0, 0.40))
    land = np.maximum(land, peak(8.4, 16.0, 1.60, 3.0, 1.5, 41.0, 0.40))
    hills = 0.30 * step(6.1, 9.0, z) * (0.9 + fbm(x * 0.55 + 2, z * 0.55, 5)) + 0.02
    shore = 5.7 + 0.55 * noise(x * 0.55 + 5, z * 0 + 2) + 0.16 * noise(x * 2.3, z * 0 + 7)
    land = np.maximum(land - 0.10, hills)
    return np.where(z > shore, land * step(0, 0.9, z - shore) + 0.010, -0.02), z - shore


def land(w, h, back, glow):
    """The mountains, over the sky. Every column looks along a ray, near to far"""
    f, yh = FOCAL * w, HORIZON * h
    steps = int(h * 0.95)
    d = np.geomspace(4.6, 24, steps, dtype=np.float32)[:, None]
    u = ((np.arange(w, dtype=np.float32) - w / 2) / f)[None]
    x, z = u * d, np.broadcast_to(d, (steps, w)).astype(np.float32)
    H, inland = heights(x, z, 9 if h > 1200 else 8)
    dhdc, dhdk = np.gradient(H, axis=1), np.gradient(H, axis=0)
    nx = dhdc / (d / f)
    nz = dhdk / np.gradient(d, axis=0) - u * nx
    ln = np.sqrt(nx * nx + nz * nz + 1)
    up = 1 / ln
    sun = np.array([0.86, 0.34, -0.38]); sun /= np.linalg.norm(sun)
    light = (-nx * sun[0] + sun[1] - nz * sun[2]) / ln
    slant = H - 0.36 * x                                             # what's to the right casts a shadow
    ahead = np.maximum.accumulate(slant[:, ::-1], axis=1)[:, ::-1]
    light = light * step(0.10, 0.0, ahead - slant)
    # snow, and rock where it's too steep for it
    grain = fbm(x * 7, z * 7 + H * 9, 4)
    rock = step(0.60, 0.47, up + 0.13 * grain - 0.05 * step(0.5, 2.0, H))
    snow = ramp(light + 0.05 * grain, [(-0.5, "#2c4488"), (0, "#3f5ca6"), (0.16, "#5d74bb"), (0.34, "#a58fc6"), (0.52, "#f0a3b1"), (0.74, "#ffc5b4"), (1, "#ffe3cd")])
    stone = ramp(light + 0.10 * grain, [(-0.5, "#18244f"), (0.05, "#23326a"), (0.3, "#4c4680"), (0.6, "#a8667f"), (1, "#d98e88")])
    col = mix(snow, stone, rock * 0.93)
    # woods on the low slopes, in clumps
    cells = np.floor(x * 95), np.floor(z * 30)
    each = TABLE[cells[1].astype(int) & 255, cells[0].astype(int) & 255] * 0.5 + 0.5
    woods = step(-0.12, 0.10, fbm(x * 1.7 + 9, z * 1.7, 5) + 0.35 * step(0.55, 0.0, inland) - 0.55 * step(0.22, 0.62, H)) * step(0.0, 0.07, inland)
    across = np.abs((x * 95) % 1 - 0.5) * 2                          # every tree comes to a point
    H = H + woods * (0.030 + 0.055 * each) * (1 - 0.8 * across)
    col = mix(col, ramp(each * 0.6 + 0.4 * (1 - across), [(0, "#15224f"), (0.6, "#1f3068"), (1, "#3a4d8c")]), woods * 0.95)
    # what's far is the colour of the air, and mist lies over the lake
    air = mix(rgb("#7f86c2"), rgb("#f0a6ab"), np.broadcast_to(glow[int(yh) - 2][None], (steps, w)) * 0.75)
    col = mix(col, air, 0.80 * (1 - np.exp(-np.clip(z - 6.5, 0, None) * 0.060)))
    col = mix(col, air, 0.55 * np.exp(-np.clip(H, 0, None) * 7) * step(6.0, 9.5, z))
    # which step each pixel sees: the first one that reaches as high
    Y = np.minimum.accumulate(yh - f * (H - EYE) / d, axis=0)
    img, rows, shoreline = back.copy(), np.arange(h, dtype=np.float32), np.full(w, h, np.float32)
    for c in range(w):
        k = np.searchsorted(-Y[:, c], -rows, side="left")            # Y falls from near to far
        hit = k < steps
        img[hit, c] = col[k[hit], c]
        first = np.argmax(inland[:, c] > 0)
        shoreline[c] = yh - f * (0.010 - EYE) / d[first, 0]
    return img, gaussian_filter(shoreline, w / 900)


def lake(img, shore, w, h):
    """The water shows what's over its far edge upside down, in ripples that grow towards us"""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    below = y - shore[None]
    near = np.clip(below / (h - shore[None]), 0, 1)
    scale = 26 / (0.045 + near) / h
    wave = fbm(x * scale * 0.10, near ** 0.5 * 46, 4)
    push = (0.4 + 16 * near) * wave * h / 1080
    src = [np.clip(shore[None] - below * 1.02 + push, 0, h - 1), np.clip(x + push * 0.5, 0, w - 1)]
    mirror = np.stack([map_coordinates(gaussian_filter(img[..., i], (h / 700, h / 2600)), src, order=1) for i in range(3)], -1)
    deep = mix(rgb("#4a5fa8"), rgb("#152352"), near ** 0.7)
    water = mix(mirror * 0.90, deep, 0.20 + 0.48 * near)
    # thin ice and old snow drift in plates, and catch the sky
    plates = fbm(x / w * 5.2 / (0.25 + near), near ** 0.6 * 12 + 3, 5)
    water = mix(water, rgb("#8ea2dc"), 0.30 * step(0.16, 0.30, plates) * step(0.0, 0.10, near) * (1 - 0.5 * near))
    glint = np.exp(-((below - h / 700) / (h / 520)) ** 2)            # the bright line at the far edge
    water = mix(water, rgb("#cfc4ea"), 0.55 * glint)
    return mix(img, water, step(-0.5, 0.8, below))


# --- the brush --------------------------------------------------------------------------------
def brush(img, r):
    """Each pixel takes its colour from the calmest of eight soft patches around it (Kuwahara's
    filter), which leaves flat strokes and clean, round edges"""
    pad = int(3 * r + 3)
    big = np.pad(img, ((pad, pad), (pad, pad), (0, 0)), mode="edge")
    grey = big @ np.array([0.3, 0.59, 0.11], np.float32)
    mean = np.stack([gaussian_filter(big[..., i], r * 0.55) for i in range(3)], -1)
    g = gaussian_filter(grey, r * 0.55)
    var = np.clip(gaussian_filter(grey * grey, r * 0.55) - g * g, 0, None)
    out, total = np.zeros_like(big), np.zeros(grey.shape, np.float32)
    for k in range(8):
        shift = (int(round(r * math.sin(k * math.pi / 4))), int(round(r * math.cos(k * math.pi / 4))))
        weight = 1 / (1e-5 + np.roll(var, shift, (0, 1))) ** 3
        out += weight[..., None] * np.roll(mean, shift, (0, 1))
        total += weight
    return (out / total[..., None])[pad:-pad, pad:-pad].astype(np.float32)


# --- what's close -----------------------------------------------------------------------------
def pine(ctx, rng, x, foot, tall, dark, snowy):
    """A pine: tufts from the top down, each a drooping stroke with a ragged tip, snow on some"""
    def tuft(x0, y0, x1, y1, thick, colour, alpha=1.0):
        ctx.set_source_rgba(*np.clip(colour, 0, 1), alpha)
        mx, my = x0 + (x1 - x0) * 0.55, y0 + (y1 - y0) * 0.28          # out first, then down
        ctx.move_to(x0, y0 - thick * 0.6)
        ctx.curve_to(mx, my - thick * 0.6, mx, my - thick * 0.4, x1, y1)
        for k in range(3):                                            # needles under the branch
            a = 0.78 - 0.27 * k
            ctx.line_to(x0 + (x1 - x0) * (a + 0.07), y0 + (y1 - y0) * (a + 0.02) + thick * rng.uniform(0.9, 1.7))
            ctx.line_to(x0 + (x1 - x0) * a, y0 + (y1 - y0) * a * 0.92 + thick * 0.35)
        ctx.line_to(x0, y0 + thick)
        ctx.close_path()
        ctx.fill()
    ctx.set_source_rgb(*(dark * 0.7))
    ctx.move_to(x - tall * 0.011, foot); ctx.line_to(x, foot - tall); ctx.line_to(x + tall * 0.011, foot); ctx.fill()
    n, wide = 62, tall * rng.uniform(0.155, 0.205)
    lumps = rng.uniform(0.72, 1.15, 14)
    for i in range(n):
        t = (i + rng.random()) / n
        y = foot - tall * (1 - 0.95 * t)
        for side in (-1, 1):
            reach = wide * t ** 0.9 * lumps[int(t * 6.99) * 2 + (side > 0)] * rng.uniform(0.72, 1.08) + tall * 0.005
            tip, drop = x + side * reach, reach * rng.uniform(0.38, 0.62)
            thick = tall * 0.012 * (0.55 + 0.8 * t)
            lift = 1.16 if side > 0 else 0.90                         # the light is on the right
            tuft(x, y, tip, y + drop, thick * 1.5, dark * lift * rng.uniform(0.80, 1.20))
            if rng.random() < 0.40:
                a, b = sorted(rng.uniform(0.25, 1.0, 2))
                b = max(b, a + 0.22)
                at = lambda q: (x + side * reach * q, y + drop * (0.45 * q + 0.55 * q * q) - thick * 0.45)
                (x0, y0), (x1, y1) = at(a), at(b)
                tuft(x0, y0, x1, y1, thick * rng.uniform(0.35, 0.75), snowy * (1.0 if side > 0 else 0.66) * rng.uniform(0.85, 1.1), 0.85)


def close_up(img, shore, w, h):
    s = h / 1080
    ctx_img = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    ctx = cairo.Context(ctx_img)
    rng = np.random.default_rng(SEED + 5)
    glowing = np.zeros((h, w), np.float32)

    def bank(points, colour, top):
        """A snow bank: a soft hill with a lighter upper edge"""
        ctx.move_to(points[0][0] * w, h + 5)
        ctx.line_to(points[0][0] * w, points[0][1] * h)
        for (x0, y0), (x1, y1) in zip(points, points[1:]):
            ctx.curve_to((x0 + (x1 - x0) * 0.4) * w, y0 * h, (x0 + (x1 - x0) * 0.6) * w, y1 * h, x1 * w, y1 * h)
        ctx.line_to(points[-1][0] * w, h + 5)
        ctx.close_path()
        g = cairo.LinearGradient(0, min(p[1] for p in points) * h, 0, h)
        g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(0.35, *mix(top, colour, 0.75)); g.add_color_stop_rgb(1, *(colour * 0.62))
        ctx.set_source(g)
        ctx.fill()

    def cabin(cx, foot, size):
        body, roof, side = rgb("#2a2c55"), rgb("#a3b4ea"), rgb("#1a2148")
        wide, high = size, size * 0.46
        ctx.set_source_rgb(*body); ctx.rectangle(cx - wide / 2, foot - high, wide, high); ctx.fill()
        ctx.set_source_rgb(*side); ctx.rectangle(cx + wide / 2, foot - high, wide * 0.34, high); ctx.fill()
        peak_y = foot - high - size * 0.42
        ctx.set_source_rgb(*side); ctx.move_to(cx + wide / 2, foot - high); ctx.line_to(cx + wide * 0.67, peak_y); ctx.line_to(cx + wide * 0.84, foot - high); ctx.fill()
        snow = cairo.LinearGradient(cx - wide * 0.6, peak_y, cx + wide * 0.5, foot - high)
        snow.add_color_stop_rgb(0, *(roof * 0.80)); snow.add_color_stop_rgb(1, *(roof * 0.98))
        ctx.set_source(snow)
        ctx.move_to(cx - wide * 0.60, foot - high + size * 0.05); ctx.line_to(cx - wide * 0.42, peak_y - size * 0.03)
        ctx.line_to(cx + wide * 0.69, peak_y - size * 0.03); ctx.line_to(cx + wide * 0.53, foot - high + size * 0.05); ctx.fill()
        ctx.set_source_rgb(*(roof * 0.72)); ctx.move_to(cx + wide * 0.69, peak_y - size * 0.03); ctx.line_to(cx + wide * 0.90, foot - high + size * 0.05)
        ctx.line_to(cx + wide * 0.84, foot - high + size * 0.06); ctx.line_to(cx + wide * 0.67, peak_y + size * 0.05); ctx.fill()
        ctx.set_source_rgb(*side); ctx.rectangle(cx - wide * 0.22, peak_y - size * 0.17, size * 0.10, size * 0.22); ctx.fill()
        ctx.set_source_rgb(*roof); ctx.rectangle(cx - wide * 0.235, peak_y - size * 0.20, size * 0.13, size * 0.045); ctx.fill()
        for wx in (-0.30, 0.10):
            x0, y0, ww, hh = cx + wide * wx, foot - high * 0.74, wide * 0.17, high * 0.40
            ctx.set_source_rgb(*rgb("#ffd28a")); ctx.rectangle(x0, y0, ww, hh); ctx.fill()
            ctx.set_source_rgb(*rgb("#7a4a3c")); ctx.set_line_width(max(1, size * 0.012))
            ctx.move_to(x0 + ww / 2, y0); ctx.line_to(x0 + ww / 2, y0 + hh); ctx.stroke()
            glowing[int(y0):int(y0 + hh) + 1, int(x0):int(x0 + ww) + 1] = 1

    # a spit of land on the left, with the cabin on it, and the same upside down in the water
    water = 0.800
    ctx.move_to(-0.02 * w, 0.745 * h)
    ctx.curve_to(0.05 * w, 0.722 * h, 0.12 * w, 0.735 * h, 0.17 * w, 0.744 * h)
    ctx.curve_to(0.23 * w, 0.752 * h, 0.27 * w, 0.785 * h, 0.345 * w, 0.797 * h)
    ctx.curve_to(0.30 * w, 0.808 * h, 0.20 * w, 0.812 * h, -0.02 * w, 0.835 * h)
    ctx.close_path()
    g = cairo.LinearGradient(0.05 * w, 0.725 * h, 0.09 * w, 0.835 * h)
    for at, c in ((0, "#93a9e4"), (0.35, "#6480c8"), (0.8, "#4059a4"), (1, "#2c4186")):
        g.add_color_stop_rgb(at, *rgb(c))
    ctx.set_source(g)
    ctx.fill()
    for _ in range(26):                                               # drifts
        x0, y0 = rng.uniform(0.0, 0.24), rng.uniform(0.752, 0.795)
        long = rng.uniform(0.02, 0.06)
        ctx.set_source_rgba(*rgb(["#a9bcf0", "#4a66b4"][rng.integers(2)]), 0.22)
        ctx.move_to(x0 * w, y0 * h)
        ctx.curve_to((x0 + long * 0.3) * w, (y0 - 0.005) * h, (x0 + long * 0.7) * w, (y0 - 0.003) * h, (x0 + long) * w, (y0 + 0.003) * h)
        ctx.curve_to((x0 + long * 0.7) * w, (y0 + 0.002) * h, (x0 + long * 0.3) * w, (y0 + 0.003) * h, x0 * w, y0 * h)
        ctx.fill()
    for x, y, t in [(0.050, 0.738, 0.160), (0.090, 0.734, 0.225), (0.073, 0.740, 0.185), (0.113, 0.737, 0.150), (0.214, 0.758, 0.128), (0.232, 0.766, 0.088)]:
        pine(ctx, rng, x * w, y * h, t * h, rgb("#1c2b60"), rgb("#8b9fdc"))
    cabin(0.160 * w, 0.754 * h, 0.036 * w)
    img = over(img, ctx_img, water * h)
    lamp = gaussian_filter(glowing, 3 * s) * 0.8 + gaussian_filter(glowing, 16 * s) * 2.0 + gaussian_filter(glowing, 60 * s) * 3.2
    turned = np.clip(2 * water * h - np.arange(h), 0, h - 1).astype(int)
    lamp += step(water * h, (water + 0.045) * h, np.arange(h))[:, None] * 1.5 * gaussian_filter(glowing[turned], (34 * s, 4 * s))
    img = img + lamp[..., None] * rgb("#ff9d4d") * 0.6
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)                      # smoke from the chimney
    up = (0.697 * h - y) / (0.20 * h)
    drift = (0.1535 + 0.030 * np.clip(up, 0, 1) ** 1.6) * w + 7 * s * noise(up * 4 + 2, up * 0 + 9) * np.clip(up * 3, 0, 1)
    thin = (1.6 + 11 * np.clip(up, 0, 1)) * s
    puff = np.exp(-((x - drift) / thin) ** 2) * step(0, 0.03, up) * step(1, 0.15, up) * (0.75 + 0.5 * noise(x / (16 * s), up * 9))
    img = mix(img, rgb("#b9b4dd"), 0.36 * puff)
    # the near banks, and the tall pines that frame it
    ctx_img = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    ctx = cairo.Context(ctx_img)
    bank([(-0.02, 0.862), (0.12, 0.885), (0.27, 0.945), (0.40, 0.992), (0.50, 1.03)], rgb("#26387a"), rgb("#4d67b2"))
    bank([(0.56, 1.03), (0.70, 0.968), (0.84, 0.895), (0.94, 0.862), (1.02, 0.850)], rgb("#26387a"), rgb("#566fb9"))
    for x, y, t in [(0.965, 0.900, 0.42), (0.905, 0.915, 0.31), (0.858, 0.935, 0.20), (1.004, 0.940, 0.56), (0.936, 0.960, 0.235),
                    (0.026, 0.905, 0.30), (-0.008, 0.950, 0.47), (0.066, 0.935, 0.205)]:
        pine(ctx, rng, x * w, y * h, t * h, rgb("#121d47"), rgb("#5d76bd"))
    return over(img, ctx_img)


def over(img, surface, water=None):
    """Put a drawing on the picture; with a water line, its reflection too"""
    h, w = img.shape[:2]
    surface.flush()
    top = np.ndarray((h, w, 4), np.uint8, surface.get_data()).astype(np.float32) / 255
    if water:
        turned = 2 * water - np.arange(h)
        low = top[np.clip(turned, 0, h - 1).astype(int)] * ((turned < h) & (np.arange(h) > water))[:, None, None]
        low = np.stack([gaussian_filter(low[..., i], (h / 260, h / 700)) for i in range(4)], -1)
        fade = 0.62 * np.clip(1 - (np.arange(h) - water) / (0.24 * h), 0, 1)[:, None, None]
        img = img * (1 - low[..., 3:] * fade) + low[..., 2::-1] * fade * np.array([0.72, 0.80, 0.95], np.float32)
    return img * (1 - top[..., 3:]) + top[..., 2::-1]


def finish(img, w, h):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    bright = np.clip(img - 0.72, 0, None)
    img = img + 0.55 * np.stack([gaussian_filter(bright[..., i], h / 45) for i in range(3)], -1)
    edge = np.hypot((x / w - 0.5) * 1.15, (y / h - 0.52) * 1.0)
    img = img * (1 - 0.42 * step(0.34, 0.86, edge))[..., None]
    img = img + np.random.default_rng(SEED + 9).normal(0, 0.0042, (h, w, 1)).astype(np.float32)      # no bands
    return np.clip(img, 0, 1)


def paint(w, h):
    img, glow = sky(w, h)
    img = moon(img, w, h)
    img, shore = land(w, h, img, glow)
    img = lake(img, shore, w, h)
    img = brush(img, h / 640)
    img = close_up(img, shore, w, h)
    img = brush(img, h / 1100)
    return finish(img, w, h)


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "wallpapers/Nova/blue-lake.jpg"
    width, height = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (3840, 2160)
    picture = Image.fromarray((paint(width, height) * 255 + 0.5).astype(np.uint8))
    out.parent.mkdir(parents=True, exist_ok=True)
    picture.save(out, **({"quality": 93, "subsampling": 0, "optimize": True} if out.suffix == ".jpg" else {}))
    print(out)
