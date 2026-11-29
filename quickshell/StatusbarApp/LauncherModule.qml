import Quickshell
import QtQuick

// Opens the application launcher with the generic launcher icon.
BarButton {
    iconSrc: "file://" + Quickshell.env("HOME") + "/.config/quickshell/shared/icons/launcher.svg"
    onClicked: {
        Quickshell.execDetached(["bash", "-c",
            Quickshell.env("HOME") + "/.config/sal1e/scripts/sal1e-launcher"])
    }
}
