#!/bin/sh
# Runs inside the debian:13 container so the stock Shell stylesheets match Nexonix Linux. Usage: ci.sh check|build
set -eu
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
deps="python3 libglib2.0-bin gnome-shell-common"
case "${1:-}" in
check)
	apt-get install -y -qq $deps shellcheck > /dev/null
	python3 -m py_compile build.py
	shellcheck data/nexonix-theme-sync
	for v in dark light; do
		gresource extract /usr/share/gnome-shell/gnome-shell-theme.gresource "/org/gnome/shell/theme/gnome-shell-$v.css" > "/tmp/$v.css"
	done
	python3 build.py /tmp/out /tmp/dark.css /tmp/light.css
	for f in gtk-4.0/gtk-dark.css gtk-4.0/gtk-light.css gtk-3.0/gtk-dark.css gtk-3.0/gtk-light.css themes/Nexonix/gnome-shell/gnome-shell.css themes/Nexonix-Light/gnome-shell/gnome-shell.css 91_nexonix-theme.gschema.override; do
		[ -s "/tmp/out/$f" ] || { echo "missing or empty: $f" >&2; exit 1; }
	done
	;;
build)
	apt-get install -y -qq $deps debhelper dpkg-dev > /dev/null
	version=$(sed -n '1s/.*(\(.*\)).*/\1/p' debian/changelog)
	chmod +x debian/rules
	dpkg-buildpackage -b -us -uc
	mkdir -p out
	cp "../nexonix-theme_${version}_all.deb" out/nexonix-theme.deb
	;;
*)
	echo "usage: ci.sh check|build" >&2
	exit 1
	;;
esac
