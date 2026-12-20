# 1. How the theme reaches each toolkit

Status: accepted. Checked in a VM: Shell, terminal and the install work; the first version shipped a light `gtk.css` and apps came out light.

- **libadwaita and GTK4:** GTK 4.18 reads only the user's `~/.config/gtk-4.0/gtk.css` (a `gtk-dark.css` is read from theme directories, not from the config directory, and `prefers-color-scheme` media queries do not exist yet); libadwaita ignores the GTK theme name. The package ships `gtk-dark.css` and `gtk-light.css` with the `@define-color` overrides of the libadwaita named colours in `/usr/share/nexonix-theme/gtk-4.0/`. `~/.config/gtk-4.0/gtk.css` is a symlink to one of them, first made through `/etc/skel` (dark), then kept right by the autostarted `nexonix-theme-sync`, which watches `color-scheme` with `gsettings monitor` and relinks. It leaves alone a `gtk.css` that is a regular file. Apps that are already running keep their colours until restarted. When Debian ships GTK 4.20 (`prefers-color-scheme` media queries) one `gtk.css` can replace the pair and the sync script can go. The default colour scheme is `prefer-dark`. The links reach every user created after the install. Existing users need the same links made by hand or by Nexonix Welcome.
- **GTK3** (GNOME Terminal and old apps): same method and the same symlink switch, with the Adwaita GTK3 `theme_*` colours.
- **GNOME Shell:** the stock dark stylesheet is extracted from the installed `gnome-shell-theme.gresource` at build time, its grays are remapped onto the token ramp and `-st-accent-color` is replaced by the accent. It lives in `/usr/share/themes/Nexonix/gnome-shell/` and is loaded by the User Themes extension (from `gnome-shell-extensions`), switched on by a gschema override. A Shell update can add rules the old extraction does not know about; rebuild the package after each Shell update.
- **GNOME Terminal:** the profile schema is relocatable, but a gschema override still sets its defaults: size 100x30, colours and the ANSI palette from `tokens.json`.
- **Login screen:** GDM uses its own stylesheet and is not touched.


