# 1. How the theme reaches each toolkit

Status: accepted, not yet checked in a VM.

- **libadwaita and GTK4:** GTK reads only the user's `~/.config/gtk-4.0/gtk.css` (light) and `gtk-dark.css` (dark); libadwaita ignores the GTK theme name. The package ships both files with `@define-color` overrides of the libadwaita named colours in `/usr/share/nexonix-theme/gtk-4.0/` and links them from `/etc/skel/.config/gtk-4.0/`. The links reach every user created after the install. Existing users need the same links made by hand or by Nexonix Welcome.
- **GTK3** (GNOME Terminal and old apps): same method with the Adwaita GTK3 `theme_*` colours, dark only. GTK3 has no user `gtk-dark.css`, so these apps stay dark when the system switches to light.
- **GNOME Shell:** the stock dark stylesheet is extracted from the installed `gnome-shell-theme.gresource` at build time, its grays are remapped onto the token ramp and `-st-accent-color` is replaced by the accent. It lives in `/usr/share/themes/Nexonix/gnome-shell/` and is loaded by the User Themes extension (from `gnome-shell-extensions`), switched on by a gschema override. A Shell update can add rules the old extraction does not know about; rebuild the package after each Shell update.
- **GNOME Terminal:** the profile schema is relocatable, but a gschema override still sets its defaults: size 100x30, colours and the ANSI palette from `tokens.json`.
- **Login screen:** GDM uses its own stylesheet and is not touched.

The first three points depend on behaviour of GTK and GNOME Shell 48 that was read from the sources and not seen on a screen. Verify them in the VM and correct this file.
