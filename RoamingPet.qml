import QtQuick
import Quickshell
import Quickshell.Wayland

Item {
    id: root
    required property var pet
    required property var service
    required property var desktopContext
    property bool musicPlaying: false
    visible: false
    property double clock: Date.now() / 1000
    readonly property bool allowed: pet !== null && pet.kind === "pet" && pet.sleeping === false && pet.walk_until > clock && desktopContext && desktopContext.available === true &&
        desktopContext.locked === false && desktopContext.fullscreen === false && desktopContext.idle === "active"
    Timer { interval: 1000; running: true; repeat: true; onTriggered: root.clock = Date.now() / 1000 }

    function screenMatches(screen) {
        return desktopContext && desktopContext.monitor !== "" && screen && screen.name === desktopContext.monitor
    }
    function platformX(width) {
        const platform = desktopContext ? desktopContext.platform : null
        const workspaceSlot = desktopContext ? Math.abs(desktopContext.workspace) % 3 : 1
        if (platform) return Math.max(8, Math.min(width - 64, platform.x + (platform.width - 64) * (0.2 + workspaceSlot * 0.3)))
        return workspaceSlot === 0 ? Math.max(8, width * 0.18) : workspaceSlot === 1 ? Math.max(8, width * 0.48) : Math.max(8, width * 0.72)
    }
    function platformY(height) {
        const platform = desktopContext ? desktopContext.platform : null
        if (platform) return Math.max(32, Math.min(height - 80, platform.y + platform.height - 64))
        return Math.max(32, height - 108)
    }

    Variants {
        model: Quickshell.screens
        PanelWindow {
            id: surface
            required property var modelData
            screen: modelData
            visible: root.allowed && root.screenMatches(modelData)
            anchors { top: true; bottom: true; left: true; right: true }
            color: "transparent"
            exclusionMode: ExclusionMode.Ignore
            WlrLayershell.namespace: "hearth-pet-roaming"
            WlrLayershell.layer: WlrLayer.Top
            WlrLayershell.keyboardFocus: WlrKeyboardFocus.None

            // The full-output surface is click-through except for the explicit pet hit area.
            mask: Region { item: petHit }

            Item {
                id: rover
                x: root.platformX(surface.width)
                y: root.platformY(surface.height)
                width: 64
                height: 72
                Behavior on x { NumberAnimation { duration: 700; easing.type: Easing.InOutQuad } }
                Behavior on y { NumberAnimation { duration: 700; easing.type: Easing.InOutQuad } }

                Rectangle {
                    x: 8; y: 56; width: 48; height: 8; radius: 4
                    color: "#14100d"
                    opacity: 0.34
                }
                Rectangle {
                    x: 13; y: 60; width: 38; height: 3; radius: 2
                    color: "#c39462"
                    opacity: 0.8
                }
                PetSprite {
                    anchors.horizontalCenter: parent.horizontalCenter
                    y: 0; width: 60; height: 60
                    species: root.pet.species
                    appearance: root.pet.appearance
                    toy: root.pet.inventory ? root.pet.inventory.selected : "ball"
                    trick: root.pet.trick || ""
                    mood: "walk"
                }
                MouseArea {
                    id: petHit
                    x: 4; y: 0; width: 56; height: 60
                    cursorShape: Qt.PointingHandCursor
                    enabled: surface.visible && root.service && !root.service.busy
                    Accessible.name: "Pet " + (root.pet ? root.pet.name : "Hearth Pet")
                    onClicked: if (root.service) root.service.care(["pet"])
                }
            }
        }
    }
}
