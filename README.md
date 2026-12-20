# Nexonix Theme

`tokens.json` is the single source of colours. `build.py` turns it into:

- `gtk-4.0/gtk.css` and `gtk-dark.css`: libadwaita named-colour overrides
- `gtk-3.0/gtk.css`: the same for GTK3 (dark only)
- `gnome-shell/gnome-shell.css`: the stock Shell stylesheet with remapped colours
- `91_nexonix-theme.gschema.override`: Shell theme switch, GNOME Terminal size and colours

How each file reaches the apps: [docs/adr/0001-recolouring-method.md](docs/adr/0001-recolouring-method.md).

Dark graphite is the default: near-black neutrals with no green tint, one green accent. `accent` is for text, focus and selection, `accent-bg` is the quieter fill for buttons. Contrast on `bg`: text 16:1, muted 6.2:1, accent 10.9:1; light variant: text 17:1, muted 5.5:1, accent 6.3:1. Light neutrals are first guesses.

## Build

On Debian 13 (WSL2 works):

    sudo apt install debhelper python3 libglib2.0-bin gnome-shell-common
    dpkg-buildpackage -b -us -uc

Without a package: `python3 build.py OUT STOCK.css`, where `STOCK.css` comes from `gresource extract /usr/share/gnome-shell/gnome-shell-theme.gresource /org/gnome/shell/theme/gnome-shell-dark.css`.
