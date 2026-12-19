# Maintainer: Helwan Linux
pkgname=nema-desktop
pkgver=1.3.0
pkgrel=1
pkgdesc="Nema Desktop: a lightweight, integrated X11 desktop for Helwan Linux"
arch=('any')
url="https://github.com/helwan-linux"
license=('GPL3')
depends=(
    # Window manager and Helwan applications
    'icewm' 'hel-terminal' 'hel-compress' 'hpi'
    # Session services
    'picom' 'dunst' 'volumeicon' 'xdgmenumaker'
    'polkit' 'dbus' 'glib2' 'procps-ng'
    # Nema's own desktop icons, password prompt and settings (Python and GTK)
    'python-gobject' 'python-cairo' 'gtk3' 'xorg-xrandr' 'xdotool' 'wmctrl' 'networkmanager'
    # Nema components
    'nema-start' 'python'
    # Tools used by the Nema scripts
    'libnotify' 'scrot' 'i3lock' 'libpulse'
    'xorg-setxkbmap' 'xorg-xsetroot' 'xorg-xmessage'
    # Fonts
    'ttf-dejavu'
)
makedepends=('make')
optdepends=(
    'nema-panel: the Nema taskbar, started automatically and replacing the built-in taskbar'
    'nema-wallpaper: wallpaper manager, with "Change Wallpaper" in the desktop right-click menu'
    'nema-files: Nema file manager (used by the Files button when installed)'
    'xorg-xkbcomp: layout names for nema-kbd'
    'alsa-utils: volume keys on systems without PulseAudio or PipeWire'
    'xclip: copy screenshots to the clipboard'
    'blueman: Bluetooth tray icon'
    'network-manager-applet: network icon in the tray (Network settings work without it)'
)
install=nema-desktop.install

# Local project: the files are read from the directory that holds this PKGBUILD.
package() {
    cd "$startdir"
    make DESTDIR="$pkgdir" PREFIX=/usr install
}
