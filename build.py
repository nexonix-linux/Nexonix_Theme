#!/usr/bin/env python3
"""Generates the GTK, GNOME Shell and Terminal theme files from tokens.json.

usage: build.py OUT_DIR STOCK_SHELL_DARK_CSS
"""
import json
import re
import sys
from pathlib import Path

here = Path(__file__).parent
tokens = json.loads((here / "tokens.json").read_text())
out = Path(sys.argv[1])
stock_shell = Path(sys.argv[2]).read_text()


def rgb(h):
    return [int(h[i:i + 2], 16) for i in (1, 3, 5)]


def hexc(c):
    return "#" + "".join(f"{round(max(0, min(255, v))):02x}" for v in c)


def mix(a, b, t):
    return hexc([x + (y - x) * t for x, y in zip(rgb(a), rgb(b))])


def alpha(h, a):
    r, g, b = rgb(h)
    return f"rgba({r},{g},{b},{a})"


def write(path, text):
    path = out / path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def adwaita(t, dark):
    shade = "rgba(0,0,0,0.36)" if dark else "rgba(0,0,0,0.07)"
    colors = {
        "accent_bg_color": t["accent-bg"],
        "accent_fg_color": t["on-accent"],
        "accent_color": t["accent"],
        "destructive_bg_color": t["danger-bg"],
        "destructive_fg_color": "#ffffff",
        "destructive_color": t["danger"],
        "success_bg_color": t["accent-bg"],
        "success_fg_color": t["on-accent"],
        "success_color": t["accent"],
        "warning_bg_color": t["warning"],
        "warning_fg_color": "#000000",
        "warning_color": t["warning"],
        "error_bg_color": t["danger-bg"],
        "error_fg_color": "#ffffff",
        "error_color": t["danger"],
        "window_bg_color": t["bg"],
        "window_fg_color": t["text"],
        "view_bg_color": t["view"],
        "view_fg_color": t["text"],
        "headerbar_bg_color": t["bg"],
        "headerbar_fg_color": t["text"],
        "headerbar_border_color": t["border"],
        "headerbar_backdrop_color": t["bg"],
        "headerbar_shade_color": shade,
        "headerbar_darker_shade_color": shade,
        "sidebar_bg_color": t["row"],
        "sidebar_fg_color": t["text"],
        "sidebar_backdrop_color": t["bg"],
        "sidebar_shade_color": shade,
        "sidebar_border_color": t["border"],
        "secondary_sidebar_bg_color": t["bg"],
        "secondary_sidebar_fg_color": t["text"],
        "secondary_sidebar_backdrop_color": t["bg"],
        "secondary_sidebar_shade_color": shade,
        "secondary_sidebar_border_color": t["border"],
        "card_bg_color": t["row"],
        "card_fg_color": t["text"],
        "card_shade_color": shade,
        "dialog_bg_color": t["row"],
        "dialog_fg_color": t["text"],
        "popover_bg_color": t["row"],
        "popover_fg_color": t["text"],
        "popover_shade_color": shade,
        "thumbnail_bg_color": t["row"],
        "thumbnail_fg_color": t["text"],
        "shade_color": shade,
        "scrollbar_outline_color": t["bg"],
    }
    return "".join(f"@define-color {k} {v};\n" for k, v in colors.items())


def gtk3(t):
    colors = {
        "theme_bg_color": t["bg"],
        "theme_fg_color": t["text"],
        "theme_base_color": t["view"],
        "theme_text_color": t["text"],
        "theme_selected_bg_color": t["accent-bg"],
        "theme_selected_fg_color": t["on-accent"],
        "theme_unfocused_bg_color": t["bg"],
        "theme_unfocused_fg_color": t["muted"],
        "theme_unfocused_base_color": t["view"],
        "theme_unfocused_text_color": t["text"],
        "theme_unfocused_selected_bg_color": t["surface"],
        "theme_unfocused_selected_fg_color": t["text"],
        "insensitive_bg_color": mix(t["bg"], t["row"], 0.5),
        "insensitive_fg_color": t["muted"],
        "insensitive_base_color": t["view"],
        "borders": t["border"],
        "unfocused_borders": t["border"],
        "warning_color": t["warning"],
        "error_color": t["danger"],
        "success_color": t["accent"],
        "link_color": t["accent"],
        "link_visited_color": t["accent"],
    }
    return "".join(f"@define-color {k} {v};\n" for k, v in colors.items())


def shell(t):
    css = stock_shell
    lo, hi = rgb(t["bg"]), rgb(t["border"])

    def gray(m):
        h = m.group(0)
        r, g, b = rgb(h)
        if max(r, g, b) - min(r, g, b) > 12 or not 0x20 <= g <= 0x60:
            return h
        k = (g - 0x22) / (0x4f - 0x22)
        return hexc([x + (y - x) * max(0, min(1, k)) for x, y in zip(lo, hi)])

    css = re.sub(r"#[0-9a-fA-F]{6}\b", gray, css)
    css = re.sub(r"(?<![-\w])color: (#ffffff|#fafafb)\b", f"color: {t['text']}", css)
    css = css.replace("-st-accent-fg-color", t["on-accent"])
    css = css.replace("-st-accent-color", t["accent-bg"])
    return css


def overrides(t):
    ansi = ", ".join(f"'{c}'" for c in tokens["ansi"])
    return f"""[org.gnome.desktop.interface]
color-scheme='prefer-dark'

[org.gnome.shell]
enabled-extensions=['user-theme@gnome-shell-extensions.gcampax.github.com']

[org.gnome.shell.extensions.user-theme]
name='Nexonix'

[org.gnome.Terminal.Legacy.Profile]
default-size-columns=100
default-size-rows=30
use-theme-colors=false
background-color='{t['bg']}'
foreground-color='{t['text']}'
bold-color-same-as-fg=true
palette=[{ansi}]
"""


dark, light = tokens["dark"], tokens["light"]
for name, t in (("dark", dark), ("light", light)):
    write(f"gtk-4.0/gtk-{name}.css", adwaita(t, name == "dark"))
    write(f"gtk-3.0/gtk-{name}.css", gtk3(t))
write("gnome-shell/gnome-shell.css", shell(dark))
write("91_nexonix-theme.gschema.override", overrides(dark))
