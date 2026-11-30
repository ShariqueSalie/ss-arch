#!/usr/bin/env bash
set -euo pipefail

repo_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
theme_dir=/usr/share/sddm/themes/breeze

if [[ $EUID -ne 0 ]]; then
    echo "Run this with sudo: sudo bash $0" >&2
    exit 1
fi

install -d -m 755 "$theme_dir"

if [[ -f "$theme_dir/theme.conf" && ! -f "$theme_dir/theme.conf.bak" ]]; then
    cp -a "$theme_dir/theme.conf" "$theme_dir/theme.conf.bak"
fi

install -m 644 "$repo_dir/sddm/breeze/theme.conf" "$theme_dir/theme.conf"
install -m 644 "$repo_dir/sddm/breeze/dwm-s-lightdm.jpg" "$theme_dir/dwm-s-lightdm.jpg"

echo "SDDM Breeze wallpaper installed from dwm-s. Reboot to apply."
