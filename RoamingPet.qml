import QtQuick
import Quickshell
import Quickshell.Wayland
import qs.Commons
import qs.Commons as Commons
import "assets/Props.js" as Props

Item {
    id: root
    required property var pet
    required property var service
    required property var desktopContext
    property var bar: null
    property bool musicPlaying: false
    visible: false

    property double clock: Date.now() / 1000
    onPetChanged: clock = Date.now() / 1000

    readonly property bool roamSetting: Boolean(pet && pet.settings && pet.settings.roaming === true)
    readonly property bool walkActive: Boolean(pet && pet.kind === "pet" && pet.sleeping === false && (roamSetting || pet.walk_until > clock))
    readonly property bool allowed: Boolean(walkActive && desktopContext && desktopContext.available === true &&
        desktopContext.locked === false && desktopContext.fullscreen === false && desktopContext.idle === "active")
    readonly property int bottomClearance: (bar && bar.position === "bottom") ? (bar.barSize + 6) : 6

    // Queued desktop mini-moment if user triggers toss/treat while roaming is waking up
    property string pendingMoment: ""
    property string pendingToy: "ball"

    Commons.Translations {
        id: strings
        directory: Qt.resolvedUrl("i18n")
    }

    Connections {
        target: root.service
        function onDesktopToss(toy) {
            root.pendingToy = toy || "ball"
            root.pendingMoment = "toss"
        }
        function onDesktopTreat() {
            root.pendingMoment = "treat"
        }
    }

    // Only tick walk deadline when a timed walk_until is active (zero idle timers).
    Timer {
        interval: 1000
        running: Boolean(root.pet && !root.roamSetting && root.pet.walk_until > 0 && root.pet.walk_until >= root.clock)
        repeat: true
        onTriggered: root.clock = Date.now() / 1000
    }

    function screenMatches(screen) {
        return Boolean(desktopContext && desktopContext.monitor !== "" && screen && screen.name === desktopContext.monitor)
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

            // Strictly click-through everywhere except the explicit pet hitbox.
            mask: Region { item: petHit }

            // Volatile stroller state (never written to SQLite)
            property bool initialized: false
            property real posX: 240
            property real targetX: 240
            property bool facingRight: false
            property string behavior: "idle" // idle, stroll, sit, nap, happy, chase, toTreat, munch
            property int strollCount: 0

            // Interactive floor prop (tossed toy or dropped treat)
            property string propKind: ""     // "", "ball", "rope", "bell", "treat"
            property real propStartX: 0
            property real propTargetX: 0
            property real propX: 0
            property real propArcY: 0
            property real propProgress: 1.0

            readonly property int edgeMargin: 28
            readonly property real minX: edgeMargin
            readonly property real maxX: Math.max(edgeMargin, surface.width - rover.width - edgeMargin)
            readonly property bool propInFlight: propKind !== "" && propProgress < 1.0
            readonly property bool needsMotionTick: surface.visible && !Style.reduceMotion &&
                (behavior === "stroll" || behavior === "chase" || behavior === "toTreat" || propInFlight)

            readonly property string effectiveMood: {
                if (behavior === "stroll" || behavior === "toTreat") return "walk"
                if (behavior === "chase") return "fetch"
                if (behavior === "munch") return "eat"
                if (behavior === "nap") return "sleep"
                if (behavior === "happy") return "happy"
                if (behavior === "sit") return root.musicPlaying ? "happy" : "idle"
                return root.musicPlaying ? "happy" : "idle"
            }

            function clampX(val) {
                return Math.max(minX, Math.min(maxX, val))
            }

            function ensurePlaced() {
                if (surface.width <= 0) return
                if (!initialized) {
                    posX = clampX(surface.width * 0.68)
                    targetX = posX
                    initialized = true
                } else {
                    posX = clampX(posX)
                    targetX = clampX(targetX)
                }
            }

            function pickNextBehavior() {
                if (!surface.visible || Style.reduceMotion) return
                ensurePlaced()
                if (behavior === "happy" || behavior === "munch") {
                    behavior = "idle"
                    brainTimer.interval = 2200 + Math.floor(Math.random() * 1800)
                    brainTimer.restart()
                    return
                }
                if (behavior === "nap") {
                    strollCount = 0
                    startStroll()
                    return
                }
                // After resting, usually start a cozy stroll; occasionally take a short nap or sit.
                const roll = Math.random()
                if (behavior === "idle" && strollCount >= 2 && roll < 0.25 && !root.musicPlaying) {
                    behavior = "nap"
                    brainTimer.interval = 10000 + Math.floor(Math.random() * 6000)
                    brainTimer.restart()
                } else if (behavior === "idle" && roll < 0.48) {
                    behavior = "sit"
                    if (Math.random() < 0.4) facingRight = !facingRight
                    brainTimer.interval = 4000 + Math.floor(Math.random() * 3500)
                    brainTimer.restart()
                } else {
                    startStroll()
                }
            }

            function startStroll() {
                ensurePlaced()
                const span = maxX - minX
                if (span < 40) {
                    behavior = "sit"
                    brainTimer.interval = 5000
                    brainTimer.restart()
                    return
                }
                // Pick a natural cozy stroll distance (180–520px), staying cleanly within screen bounds.
                const dist = 180 + Math.random() * Math.min(340, span * 0.55)
                const goRight = (posX < minX + 120) ? true : (posX > maxX - 120) ? false : (Math.random() < 0.5)
                targetX = clampX(posX + (goRight ? dist : -dist))
                if (Math.abs(targetX - posX) < 36) {
                    targetX = clampX(posX + (goRight ? -dist : dist))
                }
                facingRight = targetX > posX
                behavior = "stroll"
                strollCount += 1
            }

            function launchMoment(kind, toyName) {
                if (!surface.visible) return
                ensurePlaced()
                const span = maxX - minX
                const dist = Math.min(span * 0.6, (kind === "treat" ? 180 : 280) + Math.random() * 220)
                const goRight = (posX < minX + span * 0.35) ? true : (posX > maxX - span * 0.35) ? false : (Math.random() < 0.5)
                const landX = clampX(posX + (goRight ? dist : -dist))

                propKind = (kind === "treat") ? "treat" : (toyName || "ball")
                propStartX = posX + (goRight ? rover.width - 10 : 10)
                propTargetX = landX + (goRight ? 36 : 16)
                propX = propStartX
                propArcY = 0
                propProgress = Style.reduceMotion ? 1.0 : 0.0

                targetX = clampX(landX)
                facingRight = targetX >= posX
                behavior = (kind === "treat") ? "toTreat" : "chase"
                brainTimer.stop()

                if (Style.reduceMotion) {
                    posX = targetX
                    propX = propTargetX
                    behavior = (kind === "treat") ? "munch" : "happy"
                }
            }

            function consumePendingMoment() {
                if (!surface.visible || root.pendingMoment === "") return
                const kind = root.pendingMoment
                const toy = root.pendingToy
                root.pendingMoment = ""
                launchMoment(kind, toy)
            }

            onVisibleChanged: {
                if (visible) {
                    ensurePlaced()
                    if (root.pendingMoment !== "") {
                        consumePendingMoment()
                    } else if (!Style.reduceMotion) {
                        behavior = "idle"
                        brainTimer.interval = 1400
                        brainTimer.restart()
                    }
                } else {
                    brainTimer.stop()
                    propKind = ""
                    propProgress = 1.0
                }
            }

            onWidthChanged: ensurePlaced()

            Connections {
                target: root
                function onPendingMomentChanged() {
                    if (root.pendingMoment !== "" && surface.visible) surface.consumePendingMoment()
                }
            }

            Timer {
                id: brainTimer
                repeat: false
                running: false
                onTriggered: surface.pickNextBehavior()
            }

            // Smooth 30 FPS glide ONLY while actively moving or prop is arcing (0 CPU when resting/hidden).
            Timer {
                id: motionTimer
                interval: 32
                repeat: true
                running: surface.needsMotionTick
                onTriggered: {
                    if (surface.propInFlight) {
                        surface.propProgress = Math.min(1.0, surface.propProgress + 0.055)
                        const t = surface.propProgress
                        surface.propX = surface.propStartX + (surface.propTargetX - surface.propStartX) * t
                        // Parabolic arc with a cheerful little landing hop
                        surface.propArcY = (t < 0.78)
                            ? Math.sin((t / 0.78) * Math.PI) * 58
                            : Math.sin(((t - 0.78) / 0.22) * Math.PI) * 14
                    }

                    if (surface.behavior === "stroll" || surface.behavior === "chase" || surface.behavior === "toTreat") {
                        const speed = surface.behavior === "chase" ? 5.0
                            : surface.behavior === "toTreat" ? 3.4
                            : 1.75
                        const delta = surface.targetX - surface.posX
                        if (Math.abs(delta) <= speed) {
                            surface.posX = surface.targetX
                            if (surface.behavior === "chase") {
                                surface.propKind = ""
                                surface.propProgress = 1.0
                                surface.behavior = "happy"
                                brainTimer.interval = 3000
                                brainTimer.restart()
                            } else if (surface.behavior === "toTreat") {
                                surface.propKind = ""
                                surface.propProgress = 1.0
                                surface.behavior = "munch"
                                brainTimer.interval = 2600
                                brainTimer.restart()
                            } else {
                                surface.behavior = "idle"
                                brainTimer.interval = 2800 + Math.floor(Math.random() * 2800)
                                brainTimer.restart()
                            }
                        } else {
                            surface.posX += (delta > 0 ? speed : -speed)
                            surface.facingRight = delta > 0
                        }
                    }
                }
            }

            // Floor prop: tossed toy or dropped biscuit treat
            Item {
                id: floorProp
                visible: surface.visible && surface.propKind !== ""
                x: Math.round(surface.propX - width / 2)
                y: Math.round(surface.height - root.bottomClearance - height - 8 - surface.propArcY)
                width: 18
                height: 18

                // Ground shadow shrinks slightly while airborne
                Rectangle {
                    visible: surface.propKind !== ""
                    anchors.horizontalCenter: parent.horizontalCenter
                    y: parent.height - 3 + surface.propArcY
                    width: Math.max(6, 14 - surface.propArcY * 0.12)
                    height: 4
                    radius: 2
                    color: "#14100d"
                    opacity: 0.3
                }

                // Ball
                Rectangle {
                    visible: surface.propKind === "ball"
                    anchors.centerIn: parent
                    width: 14; height: 14; radius: 7
                    color: "#7fc4b7"
                    border.width: 2; border.color: "#2b4d48"
                    Rectangle { x: 3; y: 3; width: 4; height: 4; radius: 2; color: "#e3f8f4" }
                }

                // Rope
                Item {
                    visible: surface.propKind === "rope"
                    anchors.centerIn: parent
                    width: 18; height: 8
                    Rectangle { x: 2; y: 2; width: 14; height: 4; radius: 2; color: "#d49b54"; border.width: 1; border.color: "#4a321c" }
                    Rectangle { x: 0; y: 1; width: 4; height: 6; radius: 2; color: "#f7efe0" }
                    Rectangle { x: 14; y: 1; width: 4; height: 6; radius: 2; color: "#f7efe0" }
                }

                // Bell
                Rectangle {
                    visible: surface.propKind === "bell"
                    anchors.centerIn: parent
                    width: 14; height: 14; radius: 7
                    color: "#f2cf5d"
                    border.width: 2; border.color: "#5c4318"
                    Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 8; width: 4; height: 4; radius: 2; color: "#5c4318" }
                }

                Canvas {
                    anchors.centerIn: parent
                    width: 18; height: 18
                    readonly property var pixels: Props.miniatures[surface.propKind] || []
                    visible: pixels.length > 0
                    onPixelsChanged: requestPaint()
                    onPaint: {
                        const ctx = getContext("2d")
                        ctx.clearRect(0, 0, width, height)
                        for (const [color, x, y, w, h] of pixels) {
                            ctx.fillStyle = color
                            ctx.fillRect(x * 3, y * 3, w * 3, h * 3)
                        }
                    }
                }

                // Cozy Biscuit Treat
                Item {
                    visible: surface.propKind === "treat"
                    anchors.centerIn: parent
                    width: 18; height: 10
                    Rectangle { x: 3; y: 2; width: 12; height: 6; radius: 2; color: "#e2aa68"; border.width: 1; border.color: "#4a2f1a" }
                    Rectangle { x: 0; y: 1; width: 5; height: 4; radius: 2; color: "#f0c68c"; border.width: 1; border.color: "#4a2f1a" }
                    Rectangle { x: 0; y: 5; width: 5; height: 4; radius: 2; color: "#e2aa68"; border.width: 1; border.color: "#4a2f1a" }
                    Rectangle { x: 13; y: 1; width: 5; height: 4; radius: 2; color: "#f0c68c"; border.width: 1; border.color: "#4a2f1a" }
                    Rectangle { x: 13; y: 5; width: 5; height: 4; radius: 2; color: "#e2aa68"; border.width: 1; border.color: "#4a2f1a" }
                }
            }

            // Family companions strolling alongside the active pet when roam_family is enabled!
            Repeater {
                model: (root.pet?.settings?.roam_family === true && root.pet?.house_roster)
                    ? root.pet.house_roster.filter(m => m.kind === "pet" && !m.sleeping && m.id !== root.pet.id).slice(0, 3)
                    : []
                Item {
                    required property var modelData
                    required property int index
                    readonly property real offset: (index + 1) * 76 * (surface.facingRight ? -1 : 1)
                    x: Math.round(Math.max(surface.minX, Math.min(surface.maxX, surface.posX + offset)))
                    y: Math.round(surface.height - height - root.bottomClearance)
                    width: 76
                    height: 80
                    Behavior on x {
                        enabled: !Style.reduceMotion
                        NumberAnimation { duration: Style.duration(280); easing.type: Easing.Bezier; easing.bezierCurve: Style.easeOut }
                    }
                    Rectangle {
                        anchors.horizontalCenter: parent.horizontalCenter
                        y: 66
                        width: 46; height: 7; radius: 4
                        color: "#14100d"; opacity: 0.26
                    }
                    PetSprite {
                        anchors.horizontalCenter: parent.horizontalCenter
                        y: 0; width: 72; height: 72
                        petName: modelData.name || "Omapet"
                        species: modelData.species || "dog"
                        appearance: modelData.appearance || null
                        toy: modelData.toy || "ball"
                        trick: modelData.trick || ""
                        mood: surface.effectiveMood
                        facingRight: surface.facingRight
                        reducedMotion: Style.reduceMotion
                    }
                }
            }

            // The roaming companion
            Item {
                id: rover
                x: Math.round(surface.posX)
                y: Math.round(surface.height - height - root.bottomClearance)
                width: 76
                height: 80

                // Soft grounded shadow along the bottom edge
                Rectangle {
                    anchors.horizontalCenter: parent.horizontalCenter
                    y: 66
                    width: surface.behavior === "nap" ? 58 : 48
                    height: 8
                    radius: 4
                    color: "#14100d"
                    opacity: 0.30
                }

                // Gentle music cue when audio is playing
                Text {
                    id: musicNote
                    visible: surface.visible && root.musicPlaying && surface.behavior !== "nap"
                    anchors.horizontalCenter: parent.horizontalCenter
                    y: -12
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
                    mood: surface.effectiveMood
                    facingRight: surface.facingRight
                    reducedMotion: Style.reduceMotion
                }

                MouseArea {
                    id: petHit
                    x: 4; y: 0; width: 68; height: 74
                    cursorShape: Qt.PointingHandCursor
                    acceptedButtons: Qt.LeftButton | Qt.RightButton
                    enabled: Boolean(surface.visible && root.service)
                    Accessible.name: strings.t("roaming.pet").arg(root.pet ? root.pet.name : "Omapet")
                    onClicked: function(mouse) {
                        if (mouse.button === Qt.RightButton) {
                            surface.launchMoment("toss", root.pet?.inventory?.selected ?? "ball")
                            return
                        }
                        surface.behavior = "happy"
                        brainTimer.interval = 3500
                        brainTimer.restart()
                        if (root.service && !root.service.busy) root.service.care(["pet"])
                    }
                }
            }
        }
    }
}
