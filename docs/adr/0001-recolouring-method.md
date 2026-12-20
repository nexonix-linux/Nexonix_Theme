# 1. How the theme reaches each toolkit

Status: accepted. Checked in a VM: Shell, terminal and the install work; the first version shipped a light `gtk.css` and apps came out light.

- **libadwaita and GTK4:** GTK 4.18 reads only the user's `~/.config/gtk-4.0/gtk.css` (a `gtk-dark.css` is read from theme directories, not from the config directory, and `prefers-color-scheme` media queries do not exist yet); libadwaita ignores the GTK theme name. The package ships one `gtk.css` with the dark `@define-color` overrides of the libadwaita named colours in `/usr/share/nexonix-theme/gtk-4.0/` and links it from `/etc/skel/.config/gtk-4.0/`. The default colour scheme is set to `prefer-dark`. Apps stay dark when the scheme is switched to light; a light variant needs GTK 4.20 media queries or a switcher that relinks the file. The links reach every user created after the install. Existing users need the same links made by hand or by Nexonix Welcome.
- **GTK3** (GNOME Terminal and old apps): same method with the Adwaita GTK3 `theme_*` colours, dark only. GTK3 has no user `gtk-dark.css`, so these apps stay dark when the system switches to light.
- **GNOME Shell:** the stock dark stylesheet is extracted from the installed `gnome-shell-theme.gresource` at build time, its grays are remapped onto the token ramp and `-st-accent-color` is replaced by the accent. It lives in `/usr/share/themes/Nexonix/gnome-shell/` and is loaded by the User Themes extension (from `gnome-shell-extensions`), switched on by a gschema override. A Shell update can add rules the old extraction does not know about; rebuild the package after each Shell update.
- **GNOME Terminal:** the profile schema is relocatable, but a gschema override still sets its defaults: size 100x30, colours and the ANSI palette from `tokens.json`.
- **Login screen:** GDM uses its own stylesheet and is not touched.


