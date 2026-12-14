import QtQuick
import "assets/Blob.js" as Blob
import "assets/Dog.js" as Dog
import "assets/Labrador.js" as Labrador
import "assets/Golden.js" as Golden
import "assets/Poodle.js" as Poodle
import "assets/Pug.js" as Pug
import "assets/Cat.js" as Cat
import "assets/Coat.js" as Coat
import "assets/Props.js" as Props

Canvas {
    id: root
    property string species: "dog"
    property string petName: "Biscuit"
    property string mood: "idle"
    property string toy: "ball"
    property string trick: ""
    property var appearance: null
    property color fur: "#e7b86e"
    property color ink: "#302939"
    property int frame: 0
    property bool animate: true
    property bool reducedMotion: false
    property bool facingRight: false

    readonly property bool livelyMood: mood === "walk" || mood === "fetch" || mood === "play" ||
        mood === "happy" || mood === "eat" || mood === "trick" || mood === "attention"
    readonly property int frameInterval: (mood === "sleep" || mood === "sleepy") ? 650 : (livelyMood ? 165 : 280)

    implicitWidth: 32
    implicitHeight: 32

    Accessible.role: Accessible.Graphic
    Accessible.name: petName + " (" + mood + ")"

    function spriteModule(id) {
        if (id === "labrador") return Labrador
        if (id === "golden") return Golden
        if (id === "poodle") return Poodle
        if (id === "pug") return Pug
        if (id === "cat") return Cat
        return Dog
    }

    onMoodChanged: requestPaint()
    onToyChanged: requestPaint()
    onTrickChanged: requestPaint()
    onSpeciesChanged: requestPaint()
    onAppearanceChanged: requestPaint()
    onFrameChanged: requestPaint()
    onFurChanged: requestPaint()
    onInkChanged: requestPaint()
    onWidthChanged: requestPaint()
    onHeightChanged: requestPaint()
    onFacingRightChanged: requestPaint()
    onReducedMotionChanged: {
        if (reducedMotion) frame = 0
        requestPaint()
    }

    Timer {
        interval: root.frameInterval
        running: root.visible && root.animate && !root.reducedMotion
        repeat: true
        onTriggered: root.frame = (root.frame + 1) % 12
    }

    onPaint: {
        const c = getContext("2d")
        c.reset()
        c.imageSmoothingEnabled = false
        const animal = species !== "blob"
        const detailed = animal && Math.min(width, height) >= 72
        const grid = detailed ? 24 : 16
        const available = Math.min(width, height) / grid
        const scale = available < 1 ? available : Math.floor(available)
        const artSize = grid * scale
        c.translate(Math.floor((width - artSize) / 2), Math.floor((height - artSize) / 2))
        c.scale(scale, scale)

        const palette = Coat.paletteFor(species, appearance)
        const pattern = appearance ? appearance.pattern : "classic"
        const white = palette.marking
        let lastStyle = ""
        function fill(color, x, y, w, h) {
            if (color !== lastStyle) {
                c.fillStyle = color
                lastStyle = color
            }
            c.fillRect(x, y, w, h)
        }

        if (animal) {
            const art = spriteModule(species)
            if (facingRight) {
                c.save()
                c.translate(grid, 0)
                c.scale(-1, 1)
            }
            for (const pixel of art.pixels(mood, frame, detailed, trick)) {
                const px = pixel[0]
                const py = pixel[1]
                const color = Coat.colorFor(pixel[2], Math.floor(px * 16 / grid), Math.floor(py * 16 / grid), palette, pattern, species)
                fill(color, px, py, 1, 1)
            }
            if (facingRight) {
                c.restore()
                lastStyle = ""
            }
        } else {
            c.save()
            const sleeping = mood === "sleep"
            const bob = sleeping ? (frame % 6 < 3 ? 0 : 1) : (frame % 4 < 2 ? -1 : 0)
            c.translate(0, bob)
            for (let y = 0; y < 16; y++) {
                for (let x = 0; x < 16; x++) {
                    if (Blob.body[y][x] !== "#") continue
                    let color = appearance && appearance.palette !== "classic"
                        ? Coat.colorFor("B", x, y, palette, pattern, species) : fur
                    if (mood === "sick") color = "#aabd8b"
                    fill(color, x, y, 1, 1)
                }
            }
            const blink = frame === 10 || sleeping || mood === "happy"
            fill(ink, 4, 7, blink ? 3 : 2, blink ? 1 : 2)
            fill(ink, 10, 7, blink ? 3 : 2, blink ? 1 : 2)
            if (mood === "sad" || mood === "sick") {
                fill(ink, 7, 10, 3, 1)
                fill(ink, 6, 11, 1, 1)
            } else {
                fill(ink, 7, 10, 2, mood === "eat" && frame % 2 ? 2 : 1)
            }
            fill("#d88683", 3, 9, 2, 1)
            fill("#d88683", 11, 9, 2, 1)
            c.restore()
            lastStyle = ""
        }

        // Props use canvas coordinates directly so they stay strictly within bounds.
        // Mirror directional props (bowl, ball, thermometer) when facing right, but keep sleep 'Z' upright.
        const mirrorProps = animal && facingRight && mood !== "sleep" && mood !== "sleepy"
        for (const prop of Props.rectangles(mood, frame, animal, detailed, white, fur, toy, trick)) {
            const px = mirrorProps ? (grid - prop[1] - prop[3]) : prop[1]
            fill(prop[0], px, prop[2], prop[3], prop[4])
        }

        // Rare/mythic shimmer trait: gentle twinkling starlight accent pixels
        if (animal && appearance && appearance.shimmer === true) {
            const phase = frame % 6
            if (phase === 1 || phase === 2) {
                fill("#fff6cc", detailed ? 3 : 2, detailed ? 3 : 1, 1, 1)
                if (detailed && phase === 2) fill("#ffffff", 4, 2, 1, 1)
            }
            if (phase === 4 || phase === 5) {
                fill("#fff6cc", grid - 3, detailed ? 5 : 2, 1, 1)
                if (detailed && phase === 5) fill("#ffffff", grid - 4, 4, 1, 1)
            }
        }
    }
}
