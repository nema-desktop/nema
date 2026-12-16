# Helwan Linux Distro Product
# Maintainer        : Saeed Badreldin (sma Coding Channel)
# Project Name      : Nema Desktop
# Project Repsitory : https://github.com/nema-desktop
# Distro Repsitory  : https://github.com/helwan-linux
# Website           : https://helwan-linux.github.io/helwanlinux/
# E-mail            : helwanlinux@gmail.com

pkgname=nema-desktop
pkgver=1.1.0
pkgrel=1
pkgdesc="Nema Desktop: a lightweight, integrated X11 desktop for Helwan Linux"
arch=('any')
url="https://github.com/helwan-linux"
license=('GPL3')
depends=(
    # Window manager and Helwan applications
    'icewm' 'nemo' 'hel-terminal' 'hel-compress' 'hpi'
    # Session services
    'picom' 'dunst' 'network-manager-applet' 'volumeicon' 'xdgmenumaker'
    'polkit-gnome' 'dbus' 'glib2' 'procps-ng'
    # Nema Start
    'python' 'python-gobject' 'gtk3' 'librsvg'
    # Tools used by the Nema scripts
    'libnotify' 'scrot' 'i3lock' 'libpulse'
    'xorg-setxkbmap' 'xorg-xsetroot' 'xorg-xmessage'
    # Fonts
    'ttf-dejavu'
)
makedepends=('make')
optdepends=(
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
