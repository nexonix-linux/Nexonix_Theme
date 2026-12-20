# Nexonix Theme

A dark-first GNOME theme for Debian, generated from a single set of colour tokens.

## Overview

`tokens.json` is the single source of colours. `build.py` turns it into the theme files, so a colour is changed in one place. The Debian package in `debian/` builds and installs them.

Dark graphite is the default: near-black neutrals with no green tint and one green accent. `accent` is for text, focus and selection; `accent-bg` is the quieter fill for buttons.

- Contrast on `bg`: text 16:1, muted 6.2:1, accent 10.9:1.
- Light variant: text 17:1, muted 5.5:1, accent 6.3:1. Light neutrals are first guesses.
- Dark values come from Nexonix Clipboard (`src/styles.css`).

Checked in a VM: libadwaita apps, Shell, Terminal and the dark/light switch. App CSS and icons are meant to use the same tokens but are not generated yet.

## Features

- `gtk-4.0/gtk-{dark,light}.css`: libadwaita named-colour overrides; `data/nexonix-theme-sync` links the one that matches the colour scheme
- `gtk-3.0/gtk-{dark,light}.css`: the same for GTK3.
- `themes/Nexonix` and `themes/Nexonix-Light`: the stock dark and light Shell stylesheets with remapped colours; `nexonix-theme-sync` picks one through the User Themes `name` key.
- `91_nexonix-theme.gschema.override`: Shell theme switch, GNOME Terminal size and colours.
- How each file reaches the apps: [docs/adr/0001-recolouring-method.md](docs/adr/0001-recolouring-method.md).
- Not touched: the GDM login screen.

## Technologies Used

- Python 3 (standard library only) for the generator.
- JSON for the tokens.
- GTK CSS, GNOME Shell CSS and GSettings overrides as output.
- Debian packaging (`debhelper`), targeting GNOME Shell 48.

## Getting Started

To get started with Nexonix Theme, follow these steps:

1. On Debian 13 (WSL2 works), install the build dependencies:

   ```sh
   sudo apt install debhelper python3 libglib2.0-bin gnome-shell-common
   ```

2. Build the package:

   ```sh
   dpkg-buildpackage -b -us -uc
   ```

Without a package, run the generator directly:

```sh
python3 build.py OUT DARK.css LIGHT.css
```

`DARK.css` and `LIGHT.css` are the stock Shell stylesheets:

```sh
for v in dark light; do gresource extract /usr/share/gnome-shell/gnome-shell-theme.gresource /org/gnome/shell/theme/gnome-shell-$v.css > $v.css; done
```

## Usage

Once the package is built, you can:

1. Install the `.deb`. It depends on `gnome-shell-extensions`, whose User Themes extension loads the Shell theme.
2. Get the GTK overrides automatically for users created after the install (links in `/etc/skel/.config/`). `nexonix-theme-sync` starts at login and keeps the links and the Shell theme in step with the colour scheme, so existing users get the theme at their next login.
3. Change a colour in `tokens.json` and rebuild. Rebuild after each GNOME Shell update too, because the stock stylesheet may gain rules the old copy does not know about.

## License & Community Guidelines

- [License](LICENSE) — project license.
- [Code of Conduct](CODE_OF_CONDUCT.md) — expected behavior for contributors.
- [Contributing Guide](CONTRIBUTING.md) — how to help the project.
- [Security Policy](SECURITY.md) — reporting security issues.
