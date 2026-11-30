# ss-arch

Active Hyprland desktop dotfiles from the SAL1E setup on this machine.

Contents mirror `~/.config`:

- `applications/`, `autostart/`, `Desktop/` — Desktop entries (including Salie Utils)
- `bin/` — User launchers that apply the SalieOS S icon in Utils and add a Hyprland focus backend for App Track
- `salieos-utils/` — User-level SalieOS branding overlay for the packaged Enigmars Utils app
- `systemd/user/` — User service overrides (App Track backend)
- `hypr/` — Hyprland config, keybinds, window rules, scripts
- `waybar/` — Waybar themes, modules and assets
- `rofi/` — Rofi launcher menus
- `kitty/` — Terminal config
- `gtk-3.0/`, `gtk-4.0/` — GTK theming
- `matugen/` — Color generation templates and hooks
- `quickshell/` — Statusbar, Update Centre, sidebar and assets
- `sal1e/scripts/` — SAL1E scripts, including the Update Centre backend
- `calamares/` — SalieOS Calamares branding, module configs and installer scripts; new users default to Hyprland and CUPS is not enabled
- `sddm/` — root-owned Breeze greeter override using the dwm-s login wallpaper; apply with `sudo bash sddm/apply-sddm-wallpaper.sh`
- `wallpapers/`, `wallpaper-cache.txt` — Wallpaper assets

This repo is the source of truth for the desktop configuration on this machine.
Do **not** sync it from `ss-dotfiles` or other projects — ML4W naming is renamed
to SAL1E here.
