import QtQuick
import "assets/Blob.js" as Blob

Canvas {
    id: root
    property string mood: "idle"
    property color fur: "#e7b86e"
    property color ink: "#302939"
    property int frame: 0
    property bool animate: true
    implicitWidth: 32
    implicitHeight: 32
    onMoodChanged: requestPaint()
    onFrameChanged: requestPaint()
    onFurChanged: requestPaint()
    onWidthChanged: requestPaint()
    onHeightChanged: requestPaint()
    Timer { interval: 350; running: root.visible && root.animate; repeat: true; onTriggered: root.frame = (root.frame + 1) % 12 }
    onPaint: {
        const c = getContext("2d")
        c.reset()
        const scale = Math.max(1, Math.floor(Math.min(width, height) / 18))
        c.translate(Math.floor((width - 16 * scale) / 2), Math.floor((height - 16 * scale) / 2))
        c.scale(scale, scale)
        const sleeping = mood === "sleep"
        const bob = sleeping ? (frame % 6 < 3 ? 0 : 1) : (frame % 4 < 2 ? -1 : 0)
        c.translate(0, bob)
        c.fillStyle = mood === "sick" ? "#aabd8b" : fur
        for (let y = 0; y < 16; y++) {
            for (let x = 0; x < 16; x++) {
                if (Blob.body[y][x] === "#") c.fillRect(x, y, 1, 1)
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
        if (mood === "dirty") {
            c.fillStyle = "#806747"; c.fillRect(3, 4, 2, 2); c.fillRect(11, 11, 2, 2)
        }
        if (mood === "sleep" || mood === "sleepy") {
            c.fillStyle = fur; c.fillRect(12, 0, 3, 1); c.fillRect(13, 1, 1, 1); c.fillRect(12, 2, 3, 1)
        }
        if (mood === "happy") {
            c.fillStyle = "#e88a9d"; c.fillRect(6, -1, 2, 1); c.fillRect(9, -1, 2, 1); c.fillRect(7, 0, 3, 1); c.fillRect(8, 1, 1, 1)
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
