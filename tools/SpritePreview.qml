// Development-only gallery: no service, save, or care actions.
// /usr/lib/qt6/bin/qml tools/SpritePreview.qml
// QT_QPA_PLATFORM=offscreen /usr/lib/qt6/bin/qml tools/SpritePreview.qml -- /tmp/hearth-sprites.png
import QtQuick
import QtQuick.Window
import ".."

Window {
    id: root
    visible: true
    width: 900; height: 580
    color: "#242633"
    title: "Hearth - original farm-dog sprite study"
    Item {
        id: sheet
        anchors.fill: parent
        Grid {
            anchors.centerIn: parent
            columns: 4; spacing: 12
            Repeater {
                model: [
                    ["dog", "classic", "classic", "idle"],
                    ["dog", "honey", "solid", "idle"],
                    ["dog", "cocoa", "saddle", "idle"],
                    ["dog", "silver", "speckled", "idle"],
                    ["dog", "classic", "classic", "sleep"],
                    ["dog", "honey", "saddle", "walk"],
                    ["dog", "cocoa", "speckled", "fetch"],
                    ["dog", "silver", "solid", "happy"],
                    ["dog", "honey", "solid", "sick"],
                    ["dog", "cocoa", "saddle", "hungry"],
                    ["blob", "classic", "classic", "idle"],
                    ["blob", "silver", "speckled", "idle"]
                ]
                Rectangle {
                    id: card
                    required property var modelData
                    width: 205; height: 170; radius: 8
                    color: "#343747"
                    PetSprite {
                        x: 36; y: 10; width: 108; height: 108
                        species: card.modelData[0]; mood: card.modelData[3]
                        appearance: ({ palette: card.modelData[1], pattern: card.modelData[2] })
                        animate: Qt.application.arguments.indexOf("--") < 0
                    }
                    PetSprite {
                        x: 160; y: 66; width: 32; height: 24
                        species: card.modelData[0]; mood: card.modelData[3]
                        appearance: ({ palette: card.modelData[1], pattern: card.modelData[2] })
                        animate: Qt.application.arguments.indexOf("--") < 0
                    }
                    Text {
                        anchors.bottom: parent.bottom; anchors.bottomMargin: 12
                        anchors.horizontalCenter: parent.horizontalCenter
                        text: card.modelData[1] + " / " + card.modelData[2] + "\n" + card.modelData[0] + " · " + card.modelData[3]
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
