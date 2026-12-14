import QtQuick
import qs.Commons
import qs.Commons as Commons
import qs.Ui as Ui
import "assets/Room.js" as Room
import "assets/Toys.js" as Toys
import "assets/Furniture.js" as Furniture

Column {
    id: root
    required property var service
    readonly property var pet: service ? service.pet : null
    readonly property var roster: pet?.roster ?? []
    readonly property var house: pet?.house ?? null
    readonly property var houses: pet?.houses ?? []
    readonly property var houseRoster: pet?.house_roster ?? []
    readonly property int totalButtons: pet?.total_buttons ?? (pet?.inventory?.buttons || 0)
    readonly property bool isEgg: pet?.kind === "egg"
    readonly property bool isEmptyHouse: pet?.kind === "empty_house"
    readonly property bool isPet: !isEgg && !isEmptyHouse
    readonly property var roomStyle: Room.styleFor(pet?.room, house?.theme ?? "cottage")
    readonly property var keepsake: Room.keepsakeFor(pet?.room)
    property bool showHistory: false
    property bool showInventory: false
    property bool showTreats: false
    property bool showCodex: false
    property bool showAdopt: false
    property bool showHouses: false
    property string actionDeck: "care"

    readonly property color contentForeground: Commons.Color.popups.text
    readonly property color contentMuted: Commons.Color.muted
    readonly property color contentAccent: Commons.Color.accent
    readonly property color contentUrgent: Commons.Color.urgent
    readonly property int controlHeight: Style.space(32)

    signal closeRequested()
    spacing: Style.spacing.xl

    Commons.Translations {
        id: strings
        directory: Qt.resolvedUrl("i18n")
    }

    function switchPet(delta) {
        const list = houseRoster.length > 1 ? houseRoster : roster
        if (!service || list.length < 2 || !pet) return
        const current = list.findIndex(member => member.id === pet.id)
        const next = (current + delta + list.length) % list.length
        service.requestPetSelection(list[next].id)
    }

    function switchHouse(delta) {
        if (!service || !house) return
        const unlocked = houses.filter(h => h.unlocked)
        if (unlocked.length < 2) return
        const current = unlocked.findIndex(h => h.id === house.id)
        const next = (current + delta + unlocked.length) % unlocked.length
        service.requestHouseSelection(unlocked[next].id)
    }

    function selectDeck(deck) {
        actionDeck = deck
        if (deck !== "hearth") {
            showHistory = false
            showInventory = false
            showCodex = false
            showAdopt = false
            showHouses = false
        }
        if (deck !== "care") {
            showTreats = false
        }
    }

    function openHomeDrawer(drawer) {
        showInventory = drawer === "inventory" ? !showInventory : false
        showHistory = drawer === "history" ? !showHistory : false
        showCodex = drawer === "codex" ? !showCodex : false
        showAdopt = drawer === "adopt" ? !showAdopt : false
        showHouses = drawer === "houses" ? !showHouses : false
    }

    function runDeckAction(action) {
        if (!service) return
        if (action === "toss") { service.requestDesktopToss(); return }
        if (action === "drop_treat") { service.requestDesktopTreat(); return }
        if (action === "treats") { showTreats = !showTreats; return }
        if (action === "history" || action === "inventory" || action === "codex" || action === "adopt" || action === "houses") {
            openHomeDrawer(action)
            return
        }
        if (service.busy) return
        if (action === "roam") service.requestRoaming("toggle")
        else if (action === "roam_family") service.requestRoamFamily("toggle")
        else if (action === "quiet") service.requestNotifications(!pet?.settings?.notifications)
        else service.care([action])
    }

    function hasNeed(need) {
        return Boolean(pet && pet.calls && pet.calls.indexOf(need) >= 0)
    }

    function treatLabel(id) {
        const list = pet?.treats ?? []
        for (let i = 0; i < list.length; i++) {
            if (list[i].id === id) return list[i].label
        }
        return id
    }

    function formatMemoryTime(epochSeconds) {
        const dt = new Date(epochSeconds * 1000)
        return dt.toLocaleString(Qt.locale(Commons.I18n.formatLocale), "ddd HH:mm")
    }

    // Header bar
    Row {
        width: parent.width
        height: root.controlHeight
        spacing: Style.spacing.sm

        Ui.Button {
            iconText: "󰅁"
            width: root.controlHeight
            height: root.controlHeight
            horizontalPadding: 0
            verticalPadding: 0
            focusable: true
            enabled: root.roster.length > 1 && !root.service?.busy
            opacity: enabled ? 1.0 : 0.4
            foreground: root.contentForeground
            accent: root.contentAccent
            tooltipText: strings.t("header.prev")
            Accessible.name: strings.t("header.prev")
            onClicked: root.switchPet(-1)
        }

        Text {
            width: Math.max(0, parent.width - 3 * root.controlHeight - 3 * parent.spacing)
            height: parent.height
            text: root.pet ? root.pet.name : strings.t("header.fallback")
            textFormat: Text.PlainText
            color: root.contentForeground
            font.family: Style.font.family
            font.pixelSize: Style.font.heading
            font.bold: true
            elide: Text.ElideRight
            verticalAlignment: Text.AlignVCenter
        }

        Ui.Button {
            iconText: "󰅂"
            width: root.controlHeight
            height: root.controlHeight
            horizontalPadding: 0
            verticalPadding: 0
            focusable: true
            enabled: root.roster.length > 1 && !root.service?.busy
            opacity: enabled ? 1.0 : 0.4
            foreground: root.contentForeground
            accent: root.contentAccent
            tooltipText: strings.t("header.next")
            Accessible.name: strings.t("header.next")
            onClicked: root.switchPet(1)
        }

        Ui.Button {
            iconText: "󰅖"
            width: root.controlHeight
            height: root.controlHeight
            horizontalPadding: 0
            verticalPadding: 0
            focusable: true
            foreground: root.contentForeground
            accent: root.contentAccent
            tooltipText: strings.t("header.close")
            Accessible.name: strings.t("header.close")
            onClicked: root.closeRequested()
        }
    }

    // House switcher bar (always visible so users can cycle themed homes & unlock new ones)
    Row {
        visible: root.house !== null
        width: parent.width
        height: Style.space(26)
        spacing: Style.spacing.sm

        Ui.Button {
            readonly property int unlockedCount: root.houses.filter(h => h.unlocked).length
            iconText: "󰅁"
            width: Style.space(26)
            height: Style.space(26)
            horizontalPadding: 0
            verticalPadding: 0
            focusable: true
            visible: unlockedCount > 1
            enabled: !root.service?.busy
            foreground: root.contentMuted
            accent: root.contentAccent
            tooltipText: strings.t("house.prev")
            onClicked: root.switchHouse(-1)
        }

        Ui.Button {
            readonly property int unlockedCount: root.houses.filter(h => h.unlocked).length
            width: unlockedCount > 1
                ? Math.max(0, parent.width - 2 * Style.space(26) - 2 * parent.spacing)
                : parent.width
            height: Style.space(26)
            iconText: "󰋜"
            iconSize: Style.font.iconSmall
            text: root.house
                ? (root.house.label + " · " + Commons.I18n.formatNumber(root.house.member_count) + "/" + Commons.I18n.formatNumber(root.house.capacity))
                : ""
            fontSize: Style.font.bodySmall
            bordered: true
            focusable: true
            selected: root.showHouses
            foreground: root.contentForeground
            accent: root.contentAccent
            onClicked: {
                if (root.isPet) root.actionDeck = "hearth"
                root.openHomeDrawer("houses")
            }
        }

        Ui.Button {
            readonly property int unlockedCount: root.houses.filter(h => h.unlocked).length
            iconText: "󰅂"
            width: Style.space(26)
            height: Style.space(26)
            horizontalPadding: 0
            verticalPadding: 0
            focusable: true
            visible: unlockedCount > 1
            enabled: !root.service?.busy
            foreground: root.contentMuted
            accent: root.contentAccent
            tooltipText: strings.t("house.next")
            onClicked: root.switchHouse(1)
        }
    }

    // Room viewport + sprite
    Rectangle {
        width: parent.width
        height: Style.space(132)
        radius: Math.max(Style.cornerRadius, Style.space(8))
        color: root.roomStyle.wall
        clip: true
        Behavior on color { ColorAnimation { duration: Style.duration(180); easing.type: Easing.OutCubic } }

        Rectangle { x: 0; y: parent.height - Style.space(32); width: parent.width; height: Style.space(32); color: root.roomStyle.floor }
        Rectangle { x: 14; y: 16; width: 28; height: 32; radius: 3; color: root.roomStyle.trim; border.color: root.roomStyle.floor; border.width: 2 }
        Rectangle { x: 18; y: 20; width: 20; height: 24; color: Util.alpha(root.contentAccent, 0.24) }
        Rectangle { x: parent.width - 62; y: parent.height - 28; width: 48; height: 14; radius: 7; color: root.roomStyle.rug }
        Rectangle { x: 24; y: parent.height - 22; width: parent.width - 48; height: 2; color: root.roomStyle.trim; opacity: 0.55 }

        // Keepsake
        Item {
            x: parent.width - 50
            y: parent.height - 88
            width: 32
            height: 54
            visible: root.keepsake.label !== ""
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

        // Fixed furniture
        Item {
            visible: Boolean(root.pet?.room?.placed && root.pet.room.placed.indexOf("cushion") >= 0)
            x: 16; y: parent.height - 42; width: 40; height: 12
            Rectangle { anchors.fill: parent; radius: 6; color: root.roomStyle.rug; border.color: root.roomStyle.trim; border.width: 2 }
            Rectangle { x: 12; y: 3; width: 16; height: 2; radius: 1; color: root.roomStyle.trim; opacity: 0.7 }
        }
        Item {
            visible: Boolean(root.pet?.room?.placed && root.pet.room.placed.indexOf("shelf") >= 0)
            x: parent.width - 112; y: 16; width: 46; height: 22
            Rectangle { x: 0; y: 3; width: 46; height: 4; color: root.roomStyle.trim }
            Rectangle { x: 3; y: 7; width: 3; height: 15; color: root.roomStyle.trim }
            Rectangle { x: 40; y: 7; width: 3; height: 15; color: root.roomStyle.trim }
            Rectangle { x: 9; y: 8; width: 5; height: 10; color: "#c88959" }
            Rectangle { x: 16; y: 8; width: 5; height: 10; color: "#7182a3" }
            Rectangle { x: 23; y: 8; width: 5; height: 10; color: "#b86f65" }
        }
        Item {
            visible: Boolean(root.pet?.room?.placed && root.pet.room.placed.indexOf("stool") >= 0)
            x: parent.width - 98; y: parent.height - 43; width: 24; height: 18
            Rectangle { x: 0; y: 0; width: 24; height: 6; radius: 2; color: "#9c6b4e" }
            Rectangle { x: 3; y: 6; width: 4; height: 12; color: "#76503f" }
            Rectangle { x: 17; y: 6; width: 4; height: 12; color: "#76503f" }
        }

        // Grounded floor shadow beneath the pet
        Rectangle {
            visible: root.isPet
            anchors.horizontalCenter: parent.horizontalCenter
            y: parent.height - Style.space(22)
            width: Style.space(76)
            height: Style.space(10)
            radius: height / 2
            color: "#1b1412"
            opacity: 0.22
        }

        Item {
            id: petStage
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.bottom: parent.bottom
            anchors.bottomMargin: Style.space(4)
            visible: root.isPet
            width: 120
            height: 120
            activeFocusOnTab: true
            Accessible.role: Accessible.Button
            Accessible.name: strings.t("roaming.pet").arg(root.pet ? root.pet.name : "Biscuit")
            Keys.onReturnPressed: if (root.service && !root.service.busy) root.service.care(["pet"])
            Keys.onEnterPressed: if (root.service && !root.service.busy) root.service.care(["pet"])
            Keys.onSpacePressed: if (root.service && !root.service.busy) root.service.care(["pet"])

            Rectangle {
                anchors.fill: parent
                radius: Style.cornerRadius
                color: "transparent"
                border.width: petStage.activeFocus ? 2 : 0
                border.color: root.contentAccent
            }

            PetSprite {
                anchors.fill: parent
                petName: root.pet?.name ?? "Biscuit"
                species: root.pet?.species ?? "dog"
                appearance: root.pet?.appearance ?? null
                toy: root.pet?.inventory?.selected ?? "ball"
                trick: root.pet?.trick ?? ""
                mood: root.pet?.mood ?? "sleep"
                reducedMotion: Style.reduceMotion
            }

            MouseArea {
                anchors.fill: parent
                cursorShape: Qt.PointingHandCursor
                onClicked: {
                    petStage.forceActiveFocus()
                    if (root.service && !root.service.busy) root.service.care(["pet"])
                }
            }
        }
        EggSprite {
            anchors.centerIn: parent
            visible: root.isEgg
            width: 76
            height: 92
            hatched: Boolean(root.pet?.hatched)
        }
    }

    // Status line
    Text {
        width: parent.width
        text: root.service?.error || root.service?.feedback || root.pet?.line || strings.t("status.fallback")
        textFormat: Text.PlainText
        wrapMode: Text.WordWrap
        color: root.service?.error ? root.contentUrgent : root.contentForeground
        font.family: Style.font.family
        font.pixelSize: Style.font.subtitle
        height: Style.space(36)
    }

    // Gentle Rhythm wish strip (zero urgent alarms or sickness)
    Row {
        visible: root.isPet
        width: parent.width
        spacing: Style.spacing.md

        Repeater {
            model: [
                { need: "hunger", deck: "care", icon: "󰩰", labelKey: "needs.hunger" },
                { need: "cleanliness", deck: "care", icon: "󰦠", labelKey: "needs.cleanliness" },
                { need: "attention", deck: "play", icon: "󰏩", labelKey: "needs.attention" }
            ]
            Ui.Button {
                required property var modelData
                readonly property bool wished: root.hasNeed(modelData.need)
                width: Style.space(28)
                height: Style.space(24)
                horizontalPadding: 0
                verticalPadding: 0
                iconText: modelData.icon
                iconSize: Style.font.iconSmall
                bordered: wished
                selected: wished
                focusable: true
                foreground: wished ? root.contentAccent : root.contentMuted
                accent: root.contentAccent
                tooltipText: strings.t(modelData.labelKey)
                Accessible.name: strings.t(modelData.labelKey)
                onClicked: root.selectDeck(modelData.deck)
            }
        }

        Text {
            readonly property int openCount: root.pet?.calls ? root.pet.calls.length : 0
            anchors.verticalCenter: parent.verticalCenter
            width: Math.max(0, parent.width - 3 * Style.space(28) - 3 * parent.spacing)
            text: openCount > 0
                ? strings.tn("needs.waiting", openCount).arg(Commons.I18n.formatNumber(openCount))
                : strings.t("needs.settled")
            textFormat: Text.PlainText
            elide: Text.ElideRight
            color: openCount > 0 ? root.contentForeground : root.contentMuted
            font.family: Style.font.family
            font.pixelSize: Style.font.bodySmall
        }
    }

    // Cozy Bond & Mood strip (warm, readable, non-spreadsheet)
    Column {
        visible: root.isPet && root.pet !== null
        width: parent.width
        spacing: Style.spacing.sm

        Row {
            width: parent.width
            Text {
                width: Math.floor(parent.width * 0.65)
                text: "󰋑 " + strings.t("bond.label").arg(root.pet?.bond?.tier ?? "")
                textFormat: Text.PlainText
                elide: Text.ElideRight
                color: root.contentForeground
                font.family: Style.font.family
                font.pixelSize: Style.font.bodySmall
            }
            Text {
                width: parent.width - Math.floor(parent.width * 0.65)
                horizontalAlignment: Text.AlignRight
                text: Commons.I18n.formatNumber(Math.round(root.pet?.bond?.value ?? 0)) + "%"
                textFormat: Text.PlainText
                color: root.contentMuted
                font.family: Style.font.family
                font.pixelSize: Style.font.bodySmall
            }
        }

        Row {
            width: parent.width
            spacing: Style.spacing.md
            Repeater {
                model: [
                    { label: strings.t("meter.full"), value: Math.max(0, 100 - (root.pet?.needs?.hunger ?? 0)) },
                    { label: strings.t("meter.energy"), value: root.pet?.needs?.energy ?? 0 },
                    { label: strings.t("meter.joy"), value: root.pet?.needs?.happiness ?? 0 }
                ]
                Column {
                    required property var modelData
                    width: Math.floor((parent.width - 2 * parent.spacing) / 3)
                    spacing: 2
                    Text {
                        text: modelData.label
                        textFormat: Text.PlainText
                        color: root.contentMuted
                        font.family: Style.font.family
                        font.pixelSize: Style.font.caption
                    }
                    Rectangle {
                        width: parent.width
                        height: 4
                        radius: 2
                        color: Util.alpha(root.contentForeground, 0.14)
                        Rectangle {
                            width: Math.max(2, Math.round(parent.width * Math.max(0, Math.min(100, modelData.value)) / 100))
                            height: parent.height
                            radius: 2
                            color: root.contentAccent
                            Behavior on width { NumberAnimation { duration: Style.duration(180); easing.type: Easing.OutCubic } }
                        }
                    }
                }
            }
        }
    }

    Text {
        visible: root.roster.length > 1 && root.pet !== null
        text: root.roster.length > 0 && root.pet
            ? strings.t("roster.count")
                .arg(Commons.I18n.formatNumber(root.roster.findIndex(member => member.id === root.pet.id) + 1))
                .arg(Commons.I18n.formatNumber(root.roster.length))
            : ""
        textFormat: Text.PlainText
        color: root.contentMuted
        font.family: Style.font.family
        font.pixelSize: Style.font.bodySmall
    }

    // Egg panel
    Column {
        width: parent.width
        spacing: Style.spacing.lg
        visible: root.isEgg

        Text {
            readonly property int hatchMinutes: Math.max(1, Math.ceil((root.pet?.hatch_in || 0) / 60))
            width: parent.width
            text: Boolean(root.pet?.hatched)
                ? strings.t("egg.hatched")
                : strings.tn("egg.waiting", hatchMinutes).arg(Commons.I18n.formatNumber(hatchMinutes))
            textFormat: Text.PlainText
            wrapMode: Text.WordWrap
            color: root.contentForeground
            font.family: Style.font.family
            font.pixelSize: Style.font.body
        }

        Ui.TextField {
            id: hatchName
            visible: Boolean(root.pet?.hatched)
            width: parent.width
            placeholderText: strings.t("egg.placeholder")
            maximumLength: 40
            foreground: root.contentForeground
            accent: root.contentAccent
            Accessible.name: strings.t("egg.placeholder")
            onAccepted: if (text.trim().length > 0 && !root.service?.busy) root.service.requestHatch(text)
        }

        Ui.Button {
            visible: Boolean(root.pet?.hatched)
            width: parent.width
            height: root.controlHeight
            text: strings.t("egg.welcome")
            bordered: true
            focusable: true
            enabled: hatchName.text.trim().length > 0 && !root.service?.busy
            opacity: enabled ? 1.0 : 0.45
            foreground: root.contentForeground
            accent: root.contentAccent
            onClicked: root.service.requestHatch(hatchName.text)
        }
    }

    // Pet metadata
    Text {
        readonly property real ageDays: root.pet ? root.pet.age_days : 0
        visible: root.isPet && root.pet !== null
        text: root.pet
            ? strings.tn("meta.summary", Math.round(ageDays))
                .arg(root.pet.personality)
                .arg(root.pet.stage)
                .arg(Commons.I18n.formatNumber(ageDays, 1))
            : ""
        textFormat: Text.PlainText
        color: root.contentMuted
        font.family: Style.font.family
        font.pixelSize: Style.font.bodySmall
    }

    // Command decks
    Grid {
        visible: root.isPet
        width: parent.width
        columns: 4
        spacing: Style.spacing.md

        Repeater {
            model: [
                { id: "care", icon: "󰋑", labelKey: "deck.care" },
                { id: "play", icon: "󰏩", labelKey: "deck.play" },
                { id: "rest", icon: "󰖔", labelKey: "deck.rest" },
                { id: "hearth", icon: "󰋜", labelKey: "deck.home" }
            ]
            Ui.Button {
                required property var modelData
                width: Math.floor((root.width - 3 * parent.spacing) / 4)
                height: root.controlHeight
                iconText: modelData.icon
                text: strings.t(modelData.labelKey)
                selected: root.actionDeck === modelData.id
                bordered: true
                focusable: true
                horizontalPadding: Style.spacing.md
                foreground: root.contentForeground
                accent: root.contentAccent
                onClicked: root.selectDeck(modelData.id)
            }
        }
    }

    // Active deck actions
    Grid {
        visible: root.isPet
        width: parent.width
        columns: 3
        spacing: Style.spacing.md

        readonly property var commands: root.actionDeck === "care" ? [
            { id: "feed", icon: "󰩰", label: strings.t("action.feed") },
            { id: "treats", icon: "󰂹", label: strings.t("action.treats"), active: root.showTreats },
            { id: "clean", icon: "󰦠", label: strings.t("action.clean") }
        ] : root.actionDeck === "play" ? [
            { id: "pet", icon: "󱃱", label: strings.t("action.pet") },
            { id: "play", icon: "󰔇", label: strings.t("action.play") },
            { id: "roam", icon: "󰩄", label: root.pet?.settings?.roaming ? strings.t("action.roaming") : strings.t("action.roam"),
              active: Boolean(root.pet?.settings?.roaming) },
            { id: "toss", icon: "󰁜", label: strings.t("action.toss"), disabled: Boolean(root.pet?.sleeping) },
            { id: "drop_treat", icon: "󰂹", label: strings.t("action.drop_treat"), disabled: Boolean(root.pet?.sleeping) },
            { id: "train", icon: "󱕅", label: root.pet?.trick
                ? strings.t("action.trick_show").arg(root.pet.trick)
                : strings.t("action.trick_practice").arg(Commons.I18n.formatNumber(root.pet?.training || 0)) }
        ] : root.actionDeck === "rest" ? [
            { id: root.pet?.sleeping ? "wake" : "sleep", icon: root.pet?.sleeping ? "󰖨" : "󰤄",
              label: root.pet?.sleeping ? strings.t("action.wake") : strings.t("action.sleep") }
        ] : [
            { id: "room", icon: "󰋜", label: strings.t("action.room").arg(root.roomStyle.label) },
            { id: "inventory", icon: "󰁶", label: strings.t("action.inventory").arg(Commons.I18n.formatNumber(root.totalButtons)), active: root.showInventory },
            { id: "houses", icon: "󰋜", label: strings.t("action.houses"), active: root.showHouses },
            { id: "codex", icon: "󱉟", label: strings.t("action.codex"), active: root.showCodex },
            { id: "history", icon: "󰋚", label: strings.t("action.history"), active: root.showHistory },
            { id: "adopt", icon: "󰪰", label: strings.t("action.adopt_drawer"), active: root.showAdopt },
            { id: "quiet", icon: root.pet?.settings?.notifications ? "󰂛" : "󰂚",
              label: root.pet?.settings?.notifications ? strings.t("action.quiet") : strings.t("action.notices") },
            { id: "roam_family", icon: "󰩃", label: root.pet?.settings?.roam_family ? strings.t("action.family_roam_on") : strings.t("action.family_roam"),
              active: Boolean(root.pet?.settings?.roam_family),
              disabled: root.houseRoster.filter(m => m.kind === "pet").length < 2 }
        ]

        Repeater {
            model: parent.commands
            Ui.Button {
                required property var modelData
                width: Math.floor((root.width - 2 * parent.spacing) / 3)
                height: root.controlHeight
                iconText: modelData.icon
                text: modelData.label
                bordered: true
                focusable: true
                selected: Boolean(modelData.active)
                visible: modelData.id !== "adopt" || (root.house ? root.house.member_count < root.house.capacity : true)
                enabled: root.pet !== null && !root.service?.busy && !Boolean(modelData.disabled)
                opacity: enabled ? 1.0 : 0.45
                horizontalPadding: Style.spacing.md
                foreground: root.contentForeground
                accent: root.contentAccent
                onClicked: root.runDeckAction(modelData.id)
            }
        }
    }

    // Cozy Treat Pantry drawer
    Column {
        visible: !root.isEgg && root.actionDeck === "care" && root.showTreats
        width: parent.width
        spacing: Style.spacing.md

        Row {
            width: parent.width
            Text {
                width: Math.floor(parent.width * 0.5)
                text: strings.t("treats.title")
                textFormat: Text.PlainText
                elide: Text.ElideRight
                color: root.contentMuted
                font.family: Style.font.family
                font.pixelSize: Style.font.bodySmall
            }
            Text {
                readonly property string fav: root.pet?.preferences?.favorite_treat ?? ""
                width: parent.width - Math.floor(parent.width * 0.5)
                horizontalAlignment: Text.AlignRight
                text: fav !== "" ? strings.t("treats.hint_known").arg(root.treatLabel(fav)) : strings.t("treats.hint_unknown")
                textFormat: Text.PlainText
                elide: Text.ElideRight
                color: fav !== "" ? root.contentAccent : root.contentMuted
                font.family: Style.font.family
                font.pixelSize: Style.font.bodySmall
            }
        }

        Grid {
            width: parent.width
            columns: 3
            spacing: Style.spacing.md

            Repeater {
                model: [
                    { id: "biscuit", icon: "󰆘", shortLabel: "Biscuit" },
                    { id: "salmon",  icon: "󰩰", shortLabel: "Salmon" },
                    { id: "bone",    icon: "󰂹", shortLabel: "Bone" },
                    { id: "berry",   icon: "󰋑", shortLabel: "Berry" },
                    { id: "cheese",  icon: "󰓎", shortLabel: "Cheese" },
                    { id: "catnip",  icon: "󱕅", shortLabel: "Mint" }
                ]
                Ui.Button {
                    required property var modelData
                    readonly property bool isFavorite: Boolean(root.pet?.preferences?.favorite_treat === modelData.id)
                    width: Math.floor((root.width - 2 * parent.spacing) / 3)
                    height: Style.space(32)
                    iconText: modelData.icon
                    text: modelData.shortLabel + (isFavorite ? " ★" : "")
                    tooltipText: isFavorite ? strings.t("treats.favorite_tip") : root.treatLabel(modelData.id)
                    bordered: true
                    focusable: true
                    selected: isFavorite
                    horizontalPadding: Style.spacing.md
                    enabled: root.pet !== null && !root.service?.busy && !Boolean(root.pet?.sleeping)
                    opacity: enabled ? 1.0 : 0.45
                    foreground: root.contentForeground
                    accent: root.contentAccent
                    onClicked: root.service.requestTreat(modelData.id)
                }
            }
        }
    }

    // Inventory drawer
    Column {
        visible: !root.isEgg && root.actionDeck === "hearth" && root.showInventory
        width: parent.width
        spacing: Style.spacing.md

        Row {
            width: parent.width
            Text {
                width: Math.floor(parent.width * 0.55)
                text: strings.t("inventory.title")
                textFormat: Text.PlainText
                elide: Text.ElideRight
                color: root.contentMuted
                font.family: Style.font.family
                font.pixelSize: Style.font.bodySmall
            }
            Text {
                readonly property int buttonCount: root.pet?.inventory?.buttons || 0
                width: parent.width - Math.floor(parent.width * 0.55)
                horizontalAlignment: Text.AlignRight
                text: strings.tn("inventory.buttons", buttonCount).arg(Commons.I18n.formatNumber(buttonCount))
                textFormat: Text.PlainText
                elide: Text.ElideRight
                color: root.contentMuted
                font.family: Style.font.family
                font.pixelSize: Style.font.bodySmall
            }
        }

        Grid {
            width: parent.width
            columns: 3
            spacing: Style.spacing.md

            Repeater {
                model: [
                    { id: "ball", kind: "toy", icon: "󰔇" },
                    { id: "rope", kind: "toy", icon: "󱋿" },
                    { id: "bell", kind: "toy", icon: "󰂚" },
                    { id: "cushion", kind: "furniture", icon: "󰒹" },
                    { id: "shelf", kind: "furniture", icon: "󱉟" },
                    { id: "stool", kind: "furniture", icon: "󱥝" }
                ]
                Ui.Button {
                    required property var modelData
                    readonly property bool toy: modelData.kind === "toy"
                    readonly property var itemInfo: toy ? Toys.infoFor(modelData.id) : Furniture.infoFor(modelData.id)
                    readonly property bool owned: Boolean(toy
                        ? (root.pet?.inventory?.items && root.pet.inventory.items.indexOf(modelData.id) >= 0)
                        : (root.pet?.room?.furniture && root.pet.room.furniture.indexOf(modelData.id) >= 0))
                    readonly property bool active: Boolean(toy
                        ? root.pet?.inventory?.selected === modelData.id
                        : (root.pet?.room?.placed && root.pet.room.placed.indexOf(modelData.id) >= 0))
                    readonly property bool isFavToy: Boolean(toy && root.pet?.preferences?.favorite_toy === modelData.id)
                    width: Math.floor((root.width - 2 * parent.spacing) / 3)
                    height: Style.space(34)
                    iconText: modelData.icon
                    text: owned
                        ? (itemInfo.label + (isFavToy ? " ★" : (active ? " ✓" : "")))
                        : (itemInfo.label + " · " + Commons.I18n.formatNumber(itemInfo.price))
                    tooltipText: owned
                        ? (active ? strings.t(toy ? "inventory.equipped" : "inventory.placed") : strings.t("inventory.owned"))
                        : strings.tn("inventory.price", itemInfo.price).arg(Commons.I18n.formatNumber(itemInfo.price))
                    bordered: true
                    focusable: true
                    selected: active
                    horizontalPadding: Style.spacing.md
                    enabled: root.pet !== null && !root.service?.busy && (owned || (root.pet?.inventory?.buttons || 0) >= itemInfo.price)
                    opacity: enabled ? 1.0 : 0.45
                    foreground: root.contentForeground
                    accent: root.contentAccent
                    onClicked: root.service.care([owned ? (toy ? "select" : "place") : "buy", modelData.id])
                }
            }
        }
    }

    // Coat & Breed Codex drawer
    Column {
        visible: !root.isEgg && root.actionDeck === "hearth" && root.showCodex
        width: parent.width
        spacing: Style.spacing.sm

        Text {
            width: parent.width
            text: strings.t("codex.title")
            textFormat: Text.PlainText
            color: root.contentMuted
            font.family: Style.font.family
            font.pixelSize: Style.font.bodySmall
        }

        Text {
            readonly property var coat: root.pet?.coat ?? null
            width: parent.width
            wrapMode: Text.WordWrap
            text: coat
                ? (coat.label + " · " + coat.pattern + " · " + coat.rarity + (coat.shimmer ? " ✦" : ""))
                : ""
            textFormat: Text.PlainText
            color: root.contentForeground
            font.family: Style.font.family
            font.pixelSize: Style.font.body
            font.bold: true
        }

        Text {
            readonly property var coat: root.pet?.coat ?? null
            readonly property string carrierText: {
                if (!coat) return ""
                const parts = []
                if (coat.carrier_coat) parts.push(coat.carrier_coat)
                if (coat.carrier_pattern) parts.push(coat.carrier_pattern)
                return parts.join(" · ")
            }
            visible: carrierText !== ""
            width: parent.width
            wrapMode: Text.WordWrap
            text: strings.t("codex.carries").arg(carrierText)
            textFormat: Text.PlainText
            color: root.contentAccent
            font.family: Style.font.family
            font.pixelSize: Style.font.bodySmall
        }

        Text {
            readonly property var cx: root.pet?.codex ?? null
            width: parent.width
            wrapMode: Text.WordWrap
            text: cx
                ? strings.t("codex.progress")
                    .arg(Commons.I18n.formatNumber(cx.species.length))
                    .arg(Commons.I18n.formatNumber(cx.total_species))
                    .arg(Commons.I18n.formatNumber(cx.coats.length))
                    .arg(Commons.I18n.formatNumber(cx.patterns.length))
                    .arg(Commons.I18n.formatNumber(cx.total_patterns))
                : ""
            textFormat: Text.PlainText
            color: root.contentMuted
            font.family: Style.font.family
            font.pixelSize: Style.font.bodySmall
        }
    }

    // Themed Houses drawer (visit, unlock, or move active pet)
    Column {
        visible: root.showHouses && root.houses.length > 0
        width: parent.width
        spacing: Style.spacing.md

        Row {
            width: parent.width
            Text {
                width: Math.floor(parent.width * 0.55)
                text: strings.t("houses.title")
                textFormat: Text.PlainText
                elide: Text.ElideRight
                color: root.contentMuted
                font.family: Style.font.family
                font.pixelSize: Style.font.bodySmall
            }
            Text {
                width: parent.width - Math.floor(parent.width * 0.55)
                horizontalAlignment: Text.AlignRight
                text: strings.tn("inventory.buttons", root.totalButtons).arg(Commons.I18n.formatNumber(root.totalButtons))
                textFormat: Text.PlainText
                elide: Text.ElideRight
                color: root.contentMuted
                font.family: Style.font.family
                font.pixelSize: Style.font.bodySmall
            }
        }

        Repeater {
            model: root.houses
            Row {
                required property var modelData
                readonly property bool isCurrent: Boolean(root.house && root.house.id === modelData.id)
                readonly property bool canMoveHere: Boolean(root.isPet && modelData.unlocked && !isCurrent && modelData.member_count < modelData.capacity)
                width: parent.width
                spacing: Style.spacing.sm

                Ui.Button {
                    width: canMoveHere ? Math.floor(parent.width * 0.68) : parent.width
                    height: Style.space(30)
                    iconText: modelData.unlocked ? "󰋜" : "󰌾"
                    text: modelData.unlocked
                        ? (modelData.label + " (" + Commons.I18n.formatNumber(modelData.member_count) + "/" + Commons.I18n.formatNumber(modelData.capacity) + ")")
                        : (modelData.label + " · " + Commons.I18n.formatNumber(modelData.price))
                    bordered: true
                    focusable: true
                    selected: isCurrent
                    enabled: !root.service?.busy && (modelData.unlocked || root.totalButtons >= modelData.price)
                    opacity: enabled ? 1.0 : 0.45
                    foreground: root.contentForeground
                    accent: root.contentAccent
                    onClicked: {
                        if (modelData.unlocked) root.service.requestHouseSelection(modelData.id)
                        else root.service.requestHouseUnlock(modelData.id)
                    }
                }

                Ui.Button {
                    visible: canMoveHere
                    width: parent.width - Math.floor(parent.width * 0.68) - parent.spacing
                    height: Style.space(30)
                    text: strings.t("houses.move_here")
                    bordered: true
                    focusable: true
                    enabled: !root.service?.busy
                    foreground: root.contentForeground
                    accent: root.contentAccent
                    onClicked: root.service.requestMovePet(modelData.id)
                }
            }
        }
    }

    // Species & Mystery Egg adoption drawer (shown in Home->Adopt OR automatically in an empty house!)
    Column {
        visible: (root.isEmptyHouse && !root.showHouses) || (root.isPet && root.actionDeck === "hearth" && root.showAdopt && (root.house ? root.house.member_count < root.house.capacity : true))
        width: parent.width
        spacing: Style.spacing.md

        Row {
            width: parent.width
            Text {
                width: Math.floor(parent.width * 0.55)
                text: strings.t("adopt.title")
                textFormat: Text.PlainText
                elide: Text.ElideRight
                color: root.contentMuted
                font.family: Style.font.family
                font.pixelSize: Style.font.bodySmall
            }
            Text {
                width: parent.width - Math.floor(parent.width * 0.55)
                horizontalAlignment: Text.AlignRight
                text: strings.tn("inventory.buttons", root.totalButtons).arg(Commons.I18n.formatNumber(root.totalButtons))
                textFormat: Text.PlainText
                elide: Text.ElideRight
                color: root.contentMuted
                font.family: Style.font.family
                font.pixelSize: Style.font.bodySmall
            }
        }

        Ui.Button {
            width: parent.width
            height: root.controlHeight
            iconText: "󰪰"
            text: strings.t("adopt.mystery").arg(Commons.I18n.formatNumber(6))
            bordered: true
            focusable: true
            enabled: root.pet !== null && !root.service?.busy && root.totalButtons >= 6
            opacity: enabled ? 1.0 : 0.45
            foreground: root.contentForeground
            accent: root.contentAccent
            onClicked: root.service.requestAdoption("random")
        }

        Grid {
            width: parent.width
            columns: 3
            spacing: Style.spacing.md
            Repeater {
                model: [
                    { id: "dog", label: "Beagle" },
                    { id: "labrador", label: "Labrador" },
                    { id: "golden", label: "Golden" },
                    { id: "poodle", label: "Poodle" },
                    { id: "pug", label: "Pug" },
                    { id: "cat", label: "Cat" }
                ]
                Ui.Button {
                    required property var modelData
                    width: Math.floor((root.width - 2 * parent.spacing) / 3)
                    height: Style.space(30)
                    text: modelData.label + " · " + Commons.I18n.formatNumber(10)
                    bordered: true
                    focusable: true
                    horizontalPadding: Style.spacing.sm
                    enabled: root.pet !== null && !root.service?.busy && root.totalButtons >= 10
                    opacity: enabled ? 1.0 : 0.45
                    foreground: root.contentForeground
                    accent: root.contentAccent
                    onClicked: root.service.requestAdoption(modelData.id)
                }
            }
        }
    }

    // Recent memories
    Column {
        width: parent.width
        spacing: Style.spacing.md
        visible: !root.isEgg && root.actionDeck === "hearth" && root.showHistory

        Repeater {
            model: root.showHistory && root.pet && root.pet.history ? root.pet.history.slice(0, 4) : []
            Text {
                required property var modelData
                width: root.width
                text: root.formatMemoryTime(modelData.at) + " · " + modelData.message
                textFormat: Text.PlainText
                wrapMode: Text.WordWrap
                color: root.contentForeground
                font.family: Style.font.family
                font.pixelSize: Style.font.bodySmall
            }
        }
    }
}
