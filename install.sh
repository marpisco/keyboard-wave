#!/bin/sh
# Installs the colour wave for the current user. "./install.sh undo" removes it.
set -eu
cd "$(dirname "$0")"

BIN="$HOME/.local/bin/keyboard-wave"
UNIT="$HOME/.config/systemd/user/keyboard-wave.service"
RULES=/etc/udev/rules.d/60-keyboard-wave.rules

if [ "$(id -u)" -eq 0 ]; then
    echo "Run this as your own user, not with sudo." >&2
    exit 1
fi

case "${1:-}" in
"")
    install -D -m 755 keyboard-wave "$BIN"
    install -D -m 644 keyboard-wave.service "$UNIT"
    if ./keyboard-wave --check; then
        echo "No udev rule needed right now."
    else
        echo "Adding a udev rule so your user can reach the keyboards (needs sudo)."
        sudo install -m 644 60-keyboard-wave.rules "$RULES"
        sudo udevadm control --reload-rules
        sudo udevadm trigger --subsystem-match=hidraw
    fi
    systemctl --user daemon-reload
    systemctl --user enable keyboard-wave.service
    systemctl --user restart keyboard-wave.service
    echo "Done. The wave starts at every login."
    ;;
undo)
    systemctl --user disable --now keyboard-wave.service || true
    rm -f "$BIN" "$UNIT"
    systemctl --user daemon-reload
    if [ -e "$RULES" ]; then
        sudo rm -f "$RULES"
        sudo udevadm control --reload-rules
    fi
    echo "Removed. The keyboards keep their last colours until they are changed or unplugged."
    ;;
*)
    echo "Usage: ./install.sh [undo]" >&2
    exit 2
    ;;
esac
