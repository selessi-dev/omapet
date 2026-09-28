import QtQuick
import QtQuick.Controls
import qs.Commons

Column {
    id: root
    required property var service
    readonly property var pet: service ? service.pet : null
    property bool showHistory: false
    signal closeRequested()
    spacing: 12

    Row {
        width: parent.width
        Text {
            width: parent.width - 40
            text: root.pet ? root.pet.name : "A little visitor"
            textFormat: Text.PlainText
            color: Color.foreground
            font.pixelSize: 22
            font.bold: true
            elide: Text.ElideRight
        }
        Button { text: "×"; width: 36; height: 30; Accessible.name: "Close pet controls"; onClicked: root.closeRequested() }
    }
    Rectangle {
        width: parent.width; height: 132
        radius: 12
        color: Qt.rgba(Color.accent.r, Color.accent.g, Color.accent.b, 0.08)
        Rectangle { x: 24; y: 110; width: parent.width - 48; height: 2; color: Color.muted; opacity: 0.35 }
        PetSprite {
            anchors.centerIn: parent
            width: 108; height: 108
            species: root.pet ? root.pet.species : "dog"
            appearance: root.pet?.appearance ?? null
            mood: root.pet ? root.pet.mood : "sleep"
            MouseArea { anchors.fill: parent; cursorShape: Qt.PointingHandCursor; onClicked: if (root.service) root.service.care(["pet"]) }
        }
    }
    Text {
        width: parent.width
        text: root.service?.error || root.service?.feedback || root.pet?.line || "Making a cozy corner…"
        textFormat: Text.PlainText
        wrapMode: Text.WordWrap
        color: root.service?.error ? Color.urgent : Color.foreground
        font.pixelSize: 14
        height: 42
    }
    Text {
        text: root.pet ? root.pet.personality + " · " + root.pet.stage + " · " + root.pet.age_days + " days together" : ""
        textFormat: Text.PlainText
        color: Color.muted
        font.pixelSize: 12
    }
    Grid {
        width: parent.width
        columns: 3; spacing: 6
        Repeater {
            model: [ ["feed", "Feed"], ["treat", "Treat"], ["pet", "Pet"], ["play", "Play"], ["fetch", "Fetch"], ["walk", "Walk"],
                     ["clean", "Wash"], ["medicine", "Medicine"], [root.pet?.sleeping ? "wake" : "sleep", root.pet?.sleeping ? "Wake" : "Sleep"], ["history", "Memories"] ]
            Button {
                required property var modelData
                width: (root.width - 12) / 3
                height: 36
                text: modelData[1]
                font.pixelSize: 12
                enabled: root.pet !== null && !root.service?.busy
                onClicked: {
                    if (modelData[0] === "history") root.showHistory = !root.showHistory
                    else root.service.care([modelData[0]])
                }
            }
        }
    }
    Button {
        width: parent.width
        text: root.pet?.trick ? "Show " + root.pet.trick : "Practice trick (" + (root.pet?.training || 0) + "/3)"
        enabled: root.pet !== null && !root.service?.busy
        onClicked: root.service.care(["train"])
    }
    Column {
        width: parent.width
        spacing: 8
        visible: root.showHistory
        Repeater {
            model: root.showHistory && root.pet ? root.pet.history.slice(0, 4) : []
            Text {
                required property var modelData
                width: root.width
                text: Qt.formatDateTime(new Date(modelData.at * 1000), "ddd HH:mm") + " · " + modelData.message
                textFormat: Text.PlainText
                wrapMode: Text.WordWrap
                color: Color.foreground
                font.pixelSize: 12
            }
        }
    }
    Button {
        text: root.pet?.settings.notifications ? "Quiet mode" : "Enable care notifications"
        flat: true
        enabled: root.pet !== null && !root.service?.busy
        onClicked: root.service.care(["notifications", root.pet.settings.notifications ? "off" : "on"])
    }
}
