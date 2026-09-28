import QtQuick
import "assets/Blob.js" as Blob
import "assets/Dog.js" as Dog

Canvas {
    id: root
    property string species: "dog"
    property string mood: "idle"
    property color fur: "#e7b86e"
    property color ink: "#302939"
    property int frame: 0
    property bool animate: true
    implicitWidth: 32
    implicitHeight: 32
    onMoodChanged: requestPaint()
    onSpeciesChanged: requestPaint()
    onFrameChanged: requestPaint()
    onFurChanged: requestPaint()
    onWidthChanged: requestPaint()
    onHeightChanged: requestPaint()
    Timer { interval: 350; running: root.visible && root.animate; repeat: true; onTriggered: root.frame = (root.frame + 1) % 12 }
    onPaint: {
        const c = getContext("2d")
        c.reset()
        const scale = Math.max(1, Math.floor(Math.min(width, height) / 16))
        const artSize = 16 * scale
        c.translate(Math.floor((width - artSize) / 2), Math.floor((height - artSize) / 2))
        c.scale(scale, scale)
        const sleeping = mood === "sleep"
        const bob = sleeping ? (frame % 6 < 3 ? 0 : 1) : (frame % 4 < 2 ? -1 : 0)
        c.translate(0, bob)
        if (mood === "trick") c.translate([-1, 0, 1][frame % 3], 0)
        if (species === "dog" && mood === "fetch") c.translate(frame % 2, 0)
        if (species === "dog" && mood === "walk") c.translate(frame % 4 < 2 ? 0 : 1, 0)
        const dog = species === "dog"
        const coat = mood === "sick" ? "#aabd8b" : "#9b6b4a"
        const white = mood === "sick" ? "#d5dfc4" : "#eee1c7"
        c.fillStyle = dog ? coat : (mood === "sick" ? "#aabd8b" : fur)
        for (let y = 0; y < 16; y++) {
            for (let x = 0; x < 16; x++) {
                const pixel = dog ? Dog.body[y][x] : Blob.body[y][x]
                if (pixel === "#" || pixel === "B") c.fillRect(x, y, 1, 1)
                else if (pixel === "W") { c.fillStyle = white; c.fillRect(x, y, 1, 1); c.fillStyle = coat }
            }
        }
        if (dog) {
            c.fillStyle = ink
            if (!sleeping) c.fillRect(5, 4, 1, 1)
            c.fillRect(1, 5, 1, 1)
            c.fillStyle = coat
            const tail = sleeping ? [[11, 8], [12, 8], [13, 8], [12, 9]] : [
                [[12, 7], [13, 6], [13, 7], [14, 5]],
                [[12, 7], [13, 7], [14, 7], [13, 8]],
                [[12, 7], [13, 8], [13, 9], [14, 9]]
            ][frame % 3]
            for (const pixel of tail) c.fillRect(pixel[0], pixel[1], 1, 1)
            if (!sleeping && frame % 6 === 0) c.fillRect(5, 1, 1, 1)
            if (mood === "fetch") {
                c.fillRect(frame % 2 ? 4 : 10, 11, 2, 2)
                c.fillStyle = white
                c.fillRect(frame % 2 ? 4 : 10, 13, 2, 1)
            }
            if (mood === "walk") {
                c.fillStyle = coat
                c.fillRect(frame % 2 ? 6 : 11, 12, 2, 1)
            }
        } else c.fillStyle = ink
        if (!dog) {
        const blink = frame === 10 || sleeping || mood === "happy"
        c.fillRect(4, 7, blink ? 3 : 2, blink ? 1 : 2)
        c.fillRect(10, 7, blink ? 3 : 2, blink ? 1 : 2)
        if (mood === "sad" || mood === "sick") { c.fillRect(7, 10, 3, 1); c.fillRect(6, 11, 1, 1) }
        else { c.fillRect(7, 10, 2, mood === "eat" && frame % 2 ? 2 : 1) }
        c.fillStyle = "#d88683"
        c.fillRect(3, 9, 2, 1); c.fillRect(11, 9, 2, 1)
        }
        if (mood === "dirty") {
            c.fillStyle = "#806747"; c.fillRect(3, 4, 2, 2); c.fillRect(11, 10, 2, 2)
        }
        if (mood === "sleep" || mood === "sleepy") {
            c.fillStyle = dog ? white : fur; c.fillRect(12, 0, 3, 1); c.fillRect(13, 1, 1, 1); c.fillRect(12, 2, 3, 1)
        }
        if (mood === "happy") {
            c.fillStyle = "#e88a9d"; c.fillRect(6, -1, 2, 1); c.fillRect(9, -1, 2, 1); c.fillRect(7, 0, 3, 1); c.fillRect(8, 1, 1, 1)
        }
        if (mood === "trick") {
            c.fillStyle = "#e8d287"; c.fillRect(2, 2, 1, 1); c.fillRect(13, 3, 1, 1)
        }
        if (mood === "play" || mood === "fetch" || mood === "attention") {
            c.fillStyle = "#98c5be"
            const ballX = mood === "fetch" ? [0, 7, 13][frame % 3] : (frame % 2 ? 13 : 0)
            c.fillRect(ballX, 12, 3, 3)
        }
        if (mood === "eat" || mood === "hungry") {
            c.fillStyle = "#bc8257"; c.fillRect(6, 12, 5, 2)
        }
    }
}
