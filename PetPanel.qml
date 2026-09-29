import QtQuick
import QtQuick.Controls
import qs.Commons
import "assets/Room.js" as Room
import "assets/Toys.js" as Toys
import "assets/Furniture.js" as Furniture

Column {
    id: root
    required property var service
    readonly property var pet: service ? service.pet : null
    readonly property var roster: pet?.roster ?? []
    readonly property bool isEgg: pet?.kind === "egg"
    readonly property var roomStyle: Room.styleFor(pet?.room)
    readonly property var keepsake: Room.keepsakeFor(pet?.room)
    property bool showHistory: false
    property bool showInventory: false
    signal closeRequested()
    spacing: 12

    function switchPet(delta) {
        if (!service || roster.length < 2) return
        const current = roster.findIndex(member => member.id === pet.id)
        const next = (current + delta + roster.length) % roster.length
        service.requestPetSelection(roster[next].id)
    }

    Row {
        width: parent.width
        Button { text: "←"; width: 30; height: 30; enabled: roster.length > 1 && !service?.busy; Accessible.name: "Previous pet"; onClicked: root.switchPet(-1) }
        Text {
            width: parent.width - 96
            text: root.pet ? root.pet.name : "A little visitor"
            textFormat: Text.PlainText
            color: Color.foreground
            font.pixelSize: 22
            font.bold: true
            elide: Text.ElideRight
        }
        Button { text: "→"; width: 30; height: 30; enabled: roster.length > 1 && !service?.busy; Accessible.name: "Next pet"; onClicked: root.switchPet(1) }
        Button { text: "×"; width: 36; height: 30; Accessible.name: "Close pet controls"; onClicked: root.closeRequested() }
    }
    Rectangle {
        width: parent.width; height: 132
        radius: 12
        color: root.roomStyle.wall
        clip: true
        Rectangle { x: 0; y: 100; width: parent.width; height: 32; color: root.roomStyle.floor }
        Rectangle { x: 14; y: 16; width: 28; height: 32; radius: 3; color: root.roomStyle.trim; border.color: root.roomStyle.floor; border.width: 2 }
        Rectangle { x: 18; y: 20; width: 20; height: 24; color: Qt.rgba(Color.accent.r, Color.accent.g, Color.accent.b, 0.24) }
        Rectangle { x: parent.width - 62; y: 104; width: 48; height: 14; radius: 7; color: root.roomStyle.rug }
        Rectangle { x: 24; y: 110; width: parent.width - 48; height: 2; color: root.roomStyle.trim; opacity: 0.55 }
        Item {
            x: parent.width - 50; y: 44; width: 32; height: 54
            visible: root.keepsake.label !== ""
            // These fixed pixel shapes are a single decorative keepsake, not placeable items.
            Rectangle { visible: root.pet?.room?.keepsake === "sprig"; x: 11; y: 35; width: 11; height: 12; radius: 2; color: root.roomStyle.trim }
            Rectangle { visible: root.pet?.room?.keepsake === "sprig"; x: 15; y: 10; width: 3; height: 28; color: "#587a4b"; rotation: -9; transformOrigin: Item.Bottom }
            Rectangle { visible: root.pet?.room?.keepsake === "sprig"; x: 6; y: 16; width: 11; height: 5; radius: 3; color: "#6c9655"; rotation: -25 }
            Rectangle { visible: root.pet?.room?.keepsake === "sprig"; x: 16; y: 23; width: 11; height: 5; radius: 3; color: "#769f5c"; rotation: 25 }
            Rectangle { visible: root.pet?.room?.keepsake === "teapot"; x: 8; y: 27; width: 18; height: 14; radius: 7; color: root.roomStyle.rug; border.color: root.roomStyle.trim; border.width: 2 }
            Rectangle { visible: root.pet?.room?.keepsake === "teapot"; x: 12; y: 23; width: 10; height: 4; radius: 2; color: root.roomStyle.rug }
            Rectangle { visible: root.pet?.room?.keepsake === "teapot"; x: 24; y: 29; width: 9; height: 4; radius: 2; color: root.roomStyle.rug; rotation: -20 }
            Rectangle { visible: root.pet?.room?.keepsake === "lamp"; x: 14; y: 25; width: 4; height: 18; color: root.roomStyle.trim }
            Rectangle { visible: root.pet?.room?.keepsake === "lamp"; x: 7; y: 11; width: 19; height: 16; radius: 3; color: "#ffd56a"; border.color: root.roomStyle.rug; border.width: 2 }
            Rectangle { visible: root.pet?.room?.keepsake === "lamp"; x: 9; y: 43; width: 15; height: 4; radius: 2; color: root.roomStyle.trim }
        }
        Item {
            visible: root.pet?.room?.placed?.indexOf("cushion") >= 0
            x: 16; y: 90; width: 40; height: 12
            Rectangle { anchors.fill: parent; radius: 6; color: root.roomStyle.rug; border.color: root.roomStyle.trim; border.width: 2 }
            Rectangle { x: 12; y: 3; width: 16; height: 2; radius: 1; color: root.roomStyle.trim; opacity: 0.7 }
        }
        Item {
            visible: root.pet?.room?.placed?.indexOf("shelf") >= 0
            x: parent.width - 112; y: 16; width: 46; height: 22
            Rectangle { x: 0; y: 3; width: 46; height: 4; color: root.roomStyle.trim }
            Rectangle { x: 3; y: 7; width: 3; height: 15; color: root.roomStyle.trim }
            Rectangle { x: 40; y: 7; width: 3; height: 15; color: root.roomStyle.trim }
            Rectangle { x: 9; y: 8; width: 5; height: 10; color: "#c88959" }
            Rectangle { x: 16; y: 8; width: 5; height: 10; color: "#7182a3" }
            Rectangle { x: 23; y: 8; width: 5; height: 10; color: "#b86f65" }
        }
        Item {
            visible: root.pet?.room?.placed?.indexOf("stool") >= 0
            x: parent.width - 98; y: 89; width: 24; height: 18
            Rectangle { x: 0; y: 0; width: 24; height: 6; radius: 2; color: "#9c6b4e" }
            Rectangle { x: 3; y: 6; width: 4; height: 12; color: "#76503f" }
            Rectangle { x: 17; y: 6; width: 4; height: 12; color: "#76503f" }
        }
        PetSprite {
            anchors.centerIn: parent
            visible: !root.isEgg
            width: 108; height: 108
            species: root.pet ? root.pet.species : "dog"
            appearance: root.pet?.appearance ?? null
            toy: root.pet?.inventory?.selected ?? "ball"
            trick: root.pet?.trick ?? ""
            mood: root.pet ? root.pet.mood : "sleep"
            MouseArea { anchors.fill: parent; cursorShape: Qt.PointingHandCursor; onClicked: if (root.service) root.service.care(["pet"]) }
        }
        EggSprite {
            anchors.centerIn: parent
            visible: root.isEgg
            width: 76; height: 92
            hatched: root.pet?.hatched ?? false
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
        visible: roster.length > 1
        text: roster.length ? (roster.findIndex(member => member.id === pet.id) + 1) + " / " + roster.length + " at the hearth" : ""
        color: Color.muted
        font.pixelSize: 12
    }
    Column {
        width: parent.width
        spacing: 8
        visible: root.isEgg
        Text {
            width: parent.width
            text: root.pet?.hatched ? "The egg has hatched. Give your new friend a name." : "This egg will hatch in about " + Math.max(1, Math.ceil((root.pet?.hatch_in || 0) / 60)) + " minutes."
            wrapMode: Text.WordWrap
            color: Color.foreground
            font.pixelSize: 14
        }
        TextField {
            id: hatchName
            visible: root.pet?.hatched
            width: parent.width
            placeholderText: "Name your new pet"
            maximumLength: 40
            Accessible.name: "New pet name"
        }
        Button {
            visible: root.pet?.hatched
            width: parent.width
            text: "Welcome home"
            enabled: hatchName.text.trim().length > 0 && !root.service?.busy
            onClicked: root.service.requestHatch(hatchName.text)
        }
    }
    Text {
        visible: !root.isEgg
        text: root.pet ? root.pet.personality + " · " + root.pet.stage + " · " + root.pet.age_days + " days together" : ""
        textFormat: Text.PlainText
        color: Color.muted
        font.pixelSize: 12
    }
    Grid {
        visible: !root.isEgg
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
        visible: !root.isEgg
        width: parent.width
        text: root.pet ? "Hearth: " + root.roomStyle.label + (root.keepsake.label ? " · " + root.keepsake.label : "") : "Hearth"
        enabled: root.pet !== null && !root.service?.busy
        onClicked: root.service.care(["room"])
    }
    Button {
        visible: !root.isEgg
        width: parent.width
        text: root.pet?.trick ? "Show " + root.pet.trick : "Practice trick (" + (root.pet?.training || 0) + "/3)"
        enabled: root.pet !== null && !root.service?.busy
        onClicked: root.service.care(["train"])
    }
    Button {
        visible: !root.isEgg
        width: parent.width
        text: root.showInventory ? "▦ Close inventory" : root.pet ? "▦ Inventory · " + root.pet.inventory.buttons + " buttons" : "▦ Inventory"
        enabled: root.pet !== null && !root.service?.busy
        onClicked: root.showInventory = !root.showInventory
    }
    Column {
        visible: !root.isEgg && root.showInventory
        width: parent.width
        spacing: 6
        Text {
            text: root.pet ? "Toy basket and hearth pieces" : "Inventory"
            textFormat: Text.PlainText
            color: Color.muted
            font.pixelSize: 12
        }
        Grid {
            width: parent.width
            columns: 3
            spacing: 6
            Repeater {
                model: [
                    { id: "ball", kind: "toy", icon: "●" }, { id: "rope", kind: "toy", icon: "⌁" }, { id: "bell", kind: "toy", icon: "♩" },
                    { id: "cushion", kind: "furniture", icon: "▰" }, { id: "shelf", kind: "furniture", icon: "▤" }, { id: "stool", kind: "furniture", icon: "┴" }
                ]
                Button {
                    required property var modelData
                    readonly property bool toy: modelData.kind === "toy"
                    readonly property var itemInfo: toy ? Toys.infoFor(modelData.id) : Furniture.infoFor(modelData.id)
                    readonly property bool owned: toy ? root.pet?.inventory?.items?.indexOf(modelData.id) >= 0 : root.pet?.room?.furniture?.indexOf(modelData.id) >= 0
                    readonly property bool active: toy ? root.pet?.inventory?.selected === modelData.id : root.pet?.room?.placed?.indexOf(modelData.id) >= 0
                    width: (root.width - 12) / 3
                    height: 50
                    enabled: root.pet !== null && !root.service?.busy && (owned || root.pet.inventory.buttons >= itemInfo.price)
                    text: modelData.icon + "\n" + (owned ? itemInfo.label + (active ? " ✓" : "") : itemInfo.label + " · " + itemInfo.price)
                    font.pixelSize: 11
                    onClicked: root.service.care([owned ? (toy ? "select" : "place") : "buy", modelData.id])
                }
            }
        }
    }
    Column {
        width: parent.width
        spacing: 8
        visible: !root.isEgg && root.showHistory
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
        visible: !root.isEgg
        text: root.pet?.settings.notifications ? "Quiet mode" : "Enable care notifications"
        flat: true
        enabled: root.pet !== null && !root.service?.busy
        onClicked: root.service.care(["notifications", root.pet.settings.notifications ? "off" : "on"])
    }
    Repeater {
        model: !root.isEgg && roster.length < 3 ? root.pet?.adoption_species ?? [] : []
        Button {
            required property var modelData
            width: root.width
            text: "Adopt " + modelData.label.toLowerCase() + " egg · " + modelData.price + " buttons"
            enabled: root.pet !== null && !root.service?.busy && root.pet.inventory.buttons >= modelData.price
            onClicked: root.service.requestAdoption(modelData.id)
        }
    }
}
