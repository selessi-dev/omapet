import QtQuick
import "assets/Blob.js" as Blob
import "assets/Dog.js" as Dog
import "assets/Coat.js" as Coat
import "assets/Props.js" as Props

Canvas {
    id: root
    property string species: "dog"
    property string mood: "idle"
    property string toy: "ball"
    property string trick: ""
    property var appearance: null
    property color fur: "#e7b86e"
    property color ink: "#302939"
    property int frame: 0
    property bool animate: true
    implicitWidth: 32
    implicitHeight: 32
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
    Timer { interval: 350; running: root.visible && root.animate; repeat: true; onTriggered: root.frame = (root.frame + 1) % 12 }
    onPaint: {
        const c = getContext("2d")
        c.reset()
        const dog = species === "dog"
        const detailed = dog && Math.min(width, height) >= 96
        const grid = detailed ? 24 : 16
        const available = Math.min(width, height) / grid
        const scale = available < 1 ? available : Math.floor(available)
        const artSize = grid * scale
        c.translate(Math.floor((width - artSize) / 2), Math.floor((height - artSize) / 2))
        c.scale(scale, scale)
        c.save()
        const sleeping = mood === "sleep"
        const bob = sleeping ? (frame % 6 < 3 ? 0 : 1) : (frame % 4 < 2 ? -1 : 0)
        c.translate(0, bob)
        if (mood === "trick") {
            if (trick === "inspect") c.translate(0, frame % 4 < 2 ? -1 : 0)
            else if (trick === "snuggle") c.translate(0, frame % 4 < 2 ? 0 : 1)
            else c.translate([-1, 0, 1][frame % 3], 0)
        }
        if (species === "dog" && mood === "fetch") c.translate(frame % 2, 0)
        if (species === "dog" && mood === "walk") c.translate(frame % 4 < 2 ? 0 : 1, 0)
        const palette = Coat.paletteFor(species, appearance)
        const pattern = appearance ? appearance.pattern : "classic"
        const white = palette.marking
        if (dog) {
            for (const pixel of Dog.pixels(mood, frame, detailed)) {
                c.fillStyle = Coat.colorFor(pixel[2], Math.floor(pixel[0] * 16 / grid), Math.floor(pixel[1] * 16 / grid), palette, pattern, species)
                c.fillRect(pixel[0], pixel[1], 1, 1)
            }
        } else {
        for (let y = 0; y < 16; y++) {
            for (let x = 0; x < 16; x++) {
                if (Blob.body[y][x] !== "#") continue
                c.fillStyle = appearance && appearance.palette !== "classic"
                    ? Coat.colorFor("B", x, y, palette, pattern, species) : fur
                if (mood === "sick") c.fillStyle = "#aabd8b"
                c.fillRect(x, y, 1, 1)
            }
        }
        c.fillStyle = ink
        const blink = frame === 10 || sleeping || mood === "happy"
        c.fillRect(4, 7, blink ? 3 : 2, blink ? 1 : 2)
        c.fillRect(10, 7, blink ? 3 : 2, blink ? 1 : 2)
        if (mood === "sad" || mood === "sick") { c.fillRect(7, 10, 3, 1); c.fillRect(6, 11, 1, 1) }
        else { c.fillRect(7, 10, 2, mood === "eat" && frame % 2 ? 2 : 1) }
        c.fillStyle = "#d88683"
        c.fillRect(3, 9, 2, 1); c.fillRect(11, 9, 2, 1)
        }
        c.restore()
        // Props use canvas coordinates, so body bobs cannot push them out of bounds.
        for (const prop of Props.rectangles(mood, frame, dog, detailed, white, fur, toy, trick)) {
            c.fillStyle = prop[0]
            c.fillRect(prop[1], prop[2], prop[3], prop[4])
        }
    }
}
