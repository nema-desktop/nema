# Maintainer: Helwan Linux
pkgname=nema-desktop
pkgver=1.0.0
pkgrel=1
pkgdesc="Nema Desktop: a lightweight, integrated X11 desktop for Helwan Linux"
arch=('any')
url="https://github.com/helwan-linux"
license=('GPL3')
depends=(
    # Window manager and Helwan applications
    'icewm' 'nemo' 'hel-terminal' 'hel-compress' 'hpi'
    # Session services
    'picom' 'dunst' 'network-manager-applet' 'volumeicon'
    'polkit-gnome' 'dbus' 'glib2' 'procps-ng'
    # Tools used by the Nema scripts
    'libnotify' 'scrot' 'i3lock' 'libpulse'
    'xorg-setxkbmap' 'xorg-xsetroot' 'xorg-xmessage'
    # Fonts
    'ttf-dejavu'
)
makedepends=('make')
optdepends=(
    'xdgmenumaker: Applications submenu (AUR)'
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
