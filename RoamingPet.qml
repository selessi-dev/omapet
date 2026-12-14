import QtQuick
import Quickshell
import Quickshell.Wayland
import qs.Commons
import qs.Commons as Commons

Item {
    id: root
    required property var pet
    required property var service
    required property var desktopContext
    property bool musicPlaying: false
    visible: false

    property double clock: Date.now() / 1000
    onPetChanged: clock = Date.now() / 1000

    readonly property bool walkActive: Boolean(pet && pet.kind === "pet" && pet.sleeping === false && pet.walk_until > clock)
    readonly property bool allowed: Boolean(walkActive && desktopContext && desktopContext.available === true &&
        desktopContext.locked === false && desktopContext.fullscreen === false && desktopContext.idle === "active")

    Commons.Translations {
        id: strings
        directory: Qt.resolvedUrl("i18n")
    }

    // Idle widget starts no timers: only tick while an opt-in walk countdown is active.
    Timer {
        interval: 1000
        running: Boolean(root.pet && root.pet.walk_until > 0 && root.pet.walk_until >= root.clock)
        repeat: true
        onTriggered: root.clock = Date.now() / 1000
    }

    function screenMatches(screen) {
        return Boolean(desktopContext && desktopContext.monitor !== "" && screen && screen.name === desktopContext.monitor)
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
            WlrLayershell.namespace: "omapet-roaming"
            WlrLayershell.layer: WlrLayer.Top
            WlrLayershell.keyboardFocus: WlrKeyboardFocus.None

            // The full-output surface is click-through except for the explicit pet hit area.
            mask: Region { item: petHit }

            Item {
                id: rover
                x: root.platformX(surface.width)
                y: root.platformY(surface.height)
                width: 76
                height: 82
                Behavior on x {
                    NumberAnimation {
                        duration: Style.duration(260)
                        easing.type: Easing.Bezier
                        easing.bezierCurve: Style.easeOut
                    }
                }
                Behavior on y {
                    NumberAnimation {
                        duration: Style.duration(260)
                        easing.type: Easing.Bezier
                        easing.bezierCurve: Style.easeOut
                    }
                }

                Rectangle {
                    x: 10; y: 66; width: 56; height: 9; radius: 4
                    color: "#14100d"
                    opacity: 0.34
                }
                Rectangle {
                    x: 16; y: 70; width: 44; height: 3; radius: 2
                    color: "#c39462"
                    opacity: 0.8
                }

                Text {
                    visible: surface.visible && root.musicPlaying
                    anchors.horizontalCenter: parent.horizontalCenter
                    y: -14
                    text: "♪"
                    textFormat: Text.PlainText
                    color: Commons.Color.accent
                    font.family: Style.font.family
                    font.pixelSize: Style.font.bodySmall
                }

                PetSprite {
                    anchors.horizontalCenter: parent.horizontalCenter
                    y: 0
                    width: 72
                    height: 72
                    petName: root.pet?.name ?? "Biscuit"
                    species: root.pet?.species ?? "dog"
                    appearance: root.pet?.appearance ?? null
                    toy: root.pet?.inventory?.selected ?? "ball"
                    trick: root.pet?.trick ?? ""
                    mood: root.musicPlaying ? "happy" : "walk"
                    reducedMotion: Style.reduceMotion
                }

                MouseArea {
                    id: petHit
                    x: 4; y: 0; width: 68; height: 72
                    cursorShape: Qt.PointingHandCursor
                    enabled: Boolean(surface.visible && root.service && !root.service.busy)
                    Accessible.name: strings.t("roaming.pet").arg(root.pet ? root.pet.name : "Omapet")
                    onClicked: if (root.service) root.service.care(["pet"])
                }
            }
        }
    }
}
