// Development-only multi-species & randomized-coat gallery: no service, save, or care actions.
// /usr/lib/qt6/bin/qml tools/SpritePreview.qml
// QT_QPA_PLATFORM=offscreen /usr/lib/qt6/bin/qml tools/SpritePreview.qml -- /tmp/omapet-species.png
import QtQuick
import QtQuick.Window
import ".."

Window {
    id: root
    visible: true
    width: 1180; height: 820
    color: "#1a1d26"
    title: "Omapet - Multi-Species & Randomized Coat Showcase"
    Item {
        id: sheet
        anchors.fill: parent
        Grid {
            anchors.centerIn: parent
            columns: 5; spacing: 10
            Repeater {
                model: [
                    // Row 1: All 5 new breeds + Beagle in signature idle coats
                    ["dog",      "classic", "classic",  "idle",  "", "Beagle · Tricolor"],
                    ["labrador", "classic", "solid",    "idle",  "", "Labrador · Yellow"],
                    ["golden",   "classic", "solid",    "idle",  "", "Golden · Classic"],
                    ["poodle",   "classic", "solid",    "idle",  "", "Poodle · Cream"],
                    ["pug",      "classic", "classic",  "idle",  "", "Pug · Fawn Mask"],
                    // Row 2: Alternate coats & randomized coat colors across dogs
                    ["labrador", "cocoa",   "solid",    "happy", "", "Labrador · Chocolate"],
                    ["labrador", "silver",  "solid",    "walk",  "", "Labrador · Black"],
                    ["golden",   "silver",  "solid",    "happy", "", "Golden · Cream"],
                    ["poodle",   "honey",   "solid",    "play",  "", "Poodle · Apricot"],
                    ["pug",      "cocoa",   "solid",    "happy", "", "Pug · Black"],
                    // Row 3: Multi-color Cats!
                    ["cat",      "classic", "tabby",    "idle",  "", "Cat · Orange Tabby"],
                    ["cat",      "honey",   "calico",   "happy", "", "Cat · Calico"],
                    ["cat",      "cocoa",   "classic",  "play",  "", "Cat · Tuxedo"],
                    ["cat",      "silver",  "tabby",    "walk",  "", "Cat · Russian Blue"],
                    ["cat",      "siamese", "classic",  "sleep", "", "Cat · Siamese"],
                    // Row 4: Poses across species (eat, sleep, play, spin)
                    ["labrador", "honey",   "solid",    "eat",   "", "Lab · Fox-Red Eat"],
                    ["golden",   "cocoa",   "solid",    "sleep", "", "Golden · Red Sleep"],
                    ["poodle",   "silver",  "solid",    "sleep", "", "Poodle · Silver Sleep"],
                    ["pug",      "honey",   "classic",  "eat",   "", "Pug · Apricot Eat"],
                    ["cat",      "classic", "tabby",    "eat",   "", "Cat · Tabby Eat"]
                ]
                Rectangle {
                    id: card
                    required property var modelData
                    width: 222; height: 192; radius: 8
                    color: "#272b38"
                    PetSprite {
                        x: 20; y: 12; width: 120; height: 120
                        species: card.modelData[0]
                        mood: card.modelData[3]
                        trick: card.modelData[4]
                        frame: 0
                        appearance: ({ palette: card.modelData[1], pattern: card.modelData[2] })
                        animate: Qt.application.arguments.indexOf("--") < 0
                    }
                    // Navbar 16x16 dark bar preview
                    Rectangle {
                        x: 158; y: 54; width: 46; height: 26; radius: 4
                        color: "#12151d"
                        PetSprite {
                            anchors.centerIn: parent
                            width: 24; height: 24
                            species: card.modelData[0]
                            mood: card.modelData[3]
                            trick: card.modelData[4]
                            frame: 0
                            appearance: ({ palette: card.modelData[1], pattern: card.modelData[2] })
                            animate: Qt.application.arguments.indexOf("--") < 0
                        }
                    }
                    Text {
                        anchors.bottom: parent.bottom; anchors.bottomMargin: 10
                        anchors.horizontalCenter: parent.horizontalCenter
                        text: card.modelData[5] + "\n" + card.modelData[3]
                        color: "#f0e4cf"; font.pixelSize: 12; horizontalAlignment: Text.AlignHCenter
                    }
                }
            }
        }
    }
    Timer {
        interval: 700; running: Qt.application.arguments.indexOf("--") >= 0
        onTriggered: {
            const path = Qt.application.arguments[Qt.application.arguments.indexOf("--") + 1]
            sheet.grabToImage(result => { const ok = result.saveToFile(path); Qt.exit(ok ? 0 : 1) })
        }
    }
}
