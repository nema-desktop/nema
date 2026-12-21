# Maintainer: Helwan Linux
pkgname=nema-desktop
pkgver=1.7.0
pkgrel=1
pkgdesc="Nema Desktop: a lightweight, integrated X11 desktop for Helwan Linux"
arch=('any')
url="https://github.com/helwan-linux"
license=('GPL3')
depends=(
    # Window manager and Helwan applications
    'icewm' 'nema-files' 'hel-terminal' 'hel-compress' 'hpi'
    # Session services
    'picom' 'dunst' 'network-manager-applet' 'volumeicon' 'xdgmenumaker'
    'polkit' 'polkit-gnome' 'dbus' 'glib2' 'procps-ng'
    # Nema components
    'nema-start' 'python' 'python-gobject' 'python-cairo' 'libxss'
    # Tools used by the Nema scripts
    'libnotify' 'scrot' 'i3lock' 'libpulse'
    'xorg-setxkbmap' 'xorg-xsetroot' 'xorg-xset' 'xorg-xprop' 'xorg-xrandr' 'xdotool'
    # Fonts
    'ttf-dejavu'
)
makedepends=('make')
optdepends=(
    'nema-session: clean logout that closes applications (the Start menu and the panel use it when installed)'
    'nema-settings: the settings application'
    'feh: first-login wallpaper when Nema Wallpaper is not installed'
    'nema-panel: the Nema taskbar, started automatically and replacing the IceWM taskbar'
    'nema-wallpaper: wallpaper manager, with "Change Wallpaper" in the desktop right-click menu'
    'xorg-xkbcomp: layout names for nema-kbd'
    'wireplumber: volume keys on PipeWire (wpctl)'
    'brightnessctl: brightness keys'
    'playerctl: media keys'
    'xorg-xmessage: fallback power dialog when GTK is unavailable'
    'alsa-utils: volume keys on systems without PulseAudio or PipeWire'
    'xclip: copy screenshots to the clipboard'
    'blueman: Bluetooth tray icon'
)
install=nema-desktop.install

# Local project: the files are read from the directory that holds this PKGBUILD.
package() {
    cd "$startdir"
    make DESTDIR="$pkgdir" PREFIX=/usr install
}
