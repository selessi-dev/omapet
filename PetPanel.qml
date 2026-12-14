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
    readonly property bool isOnboarding: pet?.kind === "onboarding"
    readonly property bool isPet: !isEgg && !isEmptyHouse && !isOnboarding
    readonly property string houseTheme: house?.theme ?? "cottage"
    readonly property string lightingStyle: pet?.room?.style ?? "sunny"
    readonly property var roomStyle: Room.styleFor(pet?.room, houseTheme)
    readonly property var keepsake: Room.keepsakeFor(pet?.room)

    // Trimmed, homey navigation: just 3 tabs (hangout, home, family)
    property string activeTab: "hangout"
    property string familySection: "houses" // houses, adopt, codex
    property bool showTreats: false
    property bool showMemories: false
    property bool editingName: false
    property string onboardingSpecies: "dog"
    readonly property Item initialFocusTarget: isOnboarding ? startNameField : root

    Keys.onEscapePressed: function(event) {
        if (root.editingName) {
            root.editingName = false
            event.accepted = true
        } else {
            root.closeRequested()
            event.accepted = true
        }
    }

    onIsOnboardingChanged: {
        if (isOnboarding) Qt.callLater(function() { startNameField.forceActiveFocus() })
    }

    readonly property color contentForeground: Commons.Color.popups.text
    readonly property color contentMuted: Commons.Color.muted
    readonly property color contentAccent: Commons.Color.accent
    readonly property color contentUrgent: Commons.Color.urgent
    readonly property int iconBtnSize: Style.space(28)
    readonly property int controlHeight: Style.space(32)

    signal closeRequested()
    spacing: Style.spacing.lg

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

    function openHouses() {
        activeTab = "family"
        familySection = "houses"
    }

    function firstWish() {
        const calls = pet?.calls ?? []
        if (calls.indexOf("hunger") >= 0) return { icon: "󰩰", label: strings.t("needs.hunger"), action: "feed" }
        if (calls.indexOf("cleanliness") >= 0) return { icon: "󰦠", label: strings.t("needs.cleanliness"), action: "clean" }
        if (calls.indexOf("attention") >= 0) return { icon: "󰏩", label: strings.t("needs.attention"), action: "play" }
        return null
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

    // 1. Clean Identity Header (merges Name, inline Rename, Roam, Quiet, and Close!)
    Row {
        width: parent.width
        spacing: Style.spacing.xs

        readonly property int rightBtnsWidth: (root.isPet ? 4 : 1) * root.iconBtnSize + (root.isPet ? 3 : 0) * spacing

        Column {
            visible: !root.editingName
            width: Math.max(0, parent.width - parent.rightBtnsWidth - parent.spacing)
            anchors.verticalCenter: parent.verticalCenter
            spacing: 1

            Text {
                width: parent.width
                text: root.pet ? root.pet.name : strings.t("header.fallback")
                textFormat: Text.PlainText
                color: root.contentForeground
                font.family: Style.font.family
                font.pixelSize: Style.font.heading
                font.bold: true
                elide: Text.ElideRight
            }

            Text {
                width: parent.width
                visible: root.isPet && root.pet !== null
                text: root.pet
                    ? strings.t("meta.subtitle")
                        .arg(root.pet.personality)
                        .arg(root.pet.stage)
                        .arg(root.pet.bond ? root.pet.bond.tier : "")
                    : ""
                textFormat: Text.PlainText
                color: root.contentMuted
                font.family: Style.font.family
                font.pixelSize: Style.font.caption
                elide: Text.ElideRight
            }
        }

        // Inline Pet Rename bar
        Row {
            visible: root.editingName && root.isPet
            width: Math.max(0, parent.width - root.iconBtnSize - parent.spacing)
            anchors.verticalCenter: parent.verticalCenter
            spacing: Style.spacing.xs

            Ui.TextField {
                id: renameField
                width: Math.max(80, parent.width - saveNameBtn.width - parent.spacing)
                placeholderText: root.pet ? root.pet.name : "Biscuit"
                maximumLength: 40
                foreground: root.contentForeground
                accent: root.contentAccent
                onAccepted: {
                    if (text.trim().length > 0 && root.service) root.service.requestRename(text)
                    root.editingName = false
                }
                Keys.onEscapePressed: function(event) {
                    root.editingName = false
                    event.accepted = true
                }
            }

            Ui.Button {
                id: saveNameBtn
                height: root.iconBtnSize
                text: strings.t("header.save")
                fontSize: Style.font.bodySmall
                bordered: true; focusable: true
                enabled: renameField.text.trim().length > 0 && !root.service?.busy
                opacity: enabled ? 1.0 : 0.45
                foreground: root.contentForeground
                accent: root.contentAccent
                onClicked: {
                    if (root.service) root.service.requestRename(renameField.text)
                    root.editingName = false
                }
            }
        }

        Ui.Button {
            visible: root.isPet && !root.editingName
            anchors.verticalCenter: parent.verticalCenter
            iconText: "󰏫"
            iconSize: Style.font.iconSmall
            width: root.iconBtnSize; height: root.iconBtnSize
            horizontalPadding: 0; verticalPadding: 0
            focusable: true
            enabled: !root.service?.busy
            foreground: root.contentMuted
            accent: root.contentAccent
            tooltipText: strings.t("header.rename_tip")
            onClicked: {
                renameField.text = root.pet ? root.pet.name : ""
                root.editingName = true
                renameField.forceActiveFocus()
            }
        }

        Ui.Button {
            visible: root.isPet && !root.editingName
            anchors.verticalCenter: parent.verticalCenter
            iconText: "󰩄"
            iconSize: Style.font.iconSmall
            width: root.iconBtnSize; height: root.iconBtnSize
            horizontalPadding: 0; verticalPadding: 0
            focusable: true
            selected: Boolean(root.pet?.settings?.roaming)
            bordered: Boolean(root.pet?.settings?.roaming)
            enabled: !root.service?.busy
            opacity: enabled ? 1.0 : 0.4
            foreground: root.pet?.settings?.roaming ? root.contentAccent : root.contentMuted
            accent: root.contentAccent
            tooltipText: strings.t("header.roam_tip")
            onClicked: if (root.service) root.service.requestRoaming("toggle")
        }

        Ui.Button {
            visible: root.isPet && !root.editingName
            anchors.verticalCenter: parent.verticalCenter
            iconText: root.pet?.settings?.notifications ? "󰂚" : "󰂛"
            iconSize: Style.font.iconSmall
            width: root.iconBtnSize; height: root.iconBtnSize
            horizontalPadding: 0; verticalPadding: 0
            focusable: true
            enabled: !root.service?.busy
            opacity: enabled ? 1.0 : 0.4
            foreground: root.contentMuted
            accent: root.contentAccent
            tooltipText: root.pet?.settings?.notifications ? strings.t("header.notices_on") : strings.t("header.notices_off")
            onClicked: if (root.service) root.service.requestNotifications(!root.pet?.settings?.notifications)
        }

        Ui.Button {
            anchors.verticalCenter: parent.verticalCenter
            iconText: "󰅖"
            iconSize: Style.font.iconSmall
            width: root.iconBtnSize; height: root.iconBtnSize
            horizontalPadding: 0; verticalPadding: 0
            focusable: true
            foreground: root.contentMuted
            accent: root.contentAccent
            tooltipText: strings.t("header.close")
            onClicked: {
                if (root.editingName) root.editingName = false
                else root.closeRequested()
            }
        }
    }

    // 2. Hero Cozy Room Viewport (rich atmospheric pet-sim home!)
    Rectangle {
        id: roomCanvas
        width: parent.width
        height: Style.space(166)
        radius: Math.max(Style.cornerRadius, Style.space(10))
        color: root.roomStyle.wall
        border.width: 1
        border.color: Util.alpha(root.contentForeground, 0.16)
        clip: true
        Behavior on color { ColorAnimation { duration: Style.duration(220); easing.type: Easing.OutCubic } }

        // Theme-specific subtle wall texture
        // Cottage: warm lower wainscoting strip
        Rectangle {
            visible: root.houseTheme === "cottage"
            x: 0; y: parent.height - 76; width: parent.width; height: 34
            color: root.roomStyle.wallAccent
            opacity: 0.75
        }
        Rectangle {
            visible: root.houseTheme === "cottage"
            x: 0; y: parent.height - 77; width: parent.width; height: 2
            color: root.roomStyle.trim
            opacity: 0.6
        }

        // Cabin: horizontal cedar timber log lines
        Repeater {
            model: root.houseTheme === "cabin" ? 5 : 0
            Rectangle {
                required property int index
                x: 0; y: 20 + index * 22; width: roomCanvas.width; height: 2
                color: root.roomStyle.wallAccent
                opacity: 0.7
            }
        }

        // Garden: cozy wooden garden fence behind the grass
        Row {
            visible: root.houseTheme === "garden"
            x: 6; y: parent.height - 64; spacing: 10
            Repeater {
                model: 16
                Rectangle { width: 12; height: 26; radius: 2; color: root.roomStyle.trim; opacity: 0.55 }
            }
        }

        // Loft: subtle architectural wall panel lines
        Repeater {
            model: root.houseTheme === "loft" ? 3 : 0
            Rectangle {
                required property int index
                x: 70 + index * 96; y: 0; width: 1; height: roomCanvas.height - 42
                color: root.roomStyle.wallAccent
                opacity: 0.55
            }
        }

        // Framed Multi-Pane Window (left wall) with real sky, sunbeam / sunset / starry night!
        Item {
            visible: root.houseTheme !== "garden"
            x: 18; y: 40; width: 46; height: 50

            // Subtle warm sunbeam / moonlight glow cast onto the room
            Rectangle {
                x: 4; y: 42; width: 64; height: 58; rotation: -14
                color: root.roomStyle.light
                opacity: root.lightingStyle === "night" ? 0.08 : 0.16
            }

            // Window frame & sky
            Rectangle {
                anchors.fill: parent
                radius: 4
                color: root.roomStyle.sky
                border.width: 3
                border.color: root.roomStyle.trim

                // Sunny golden sun corner
                Rectangle {
                    visible: root.lightingStyle === "sunny"
                    x: 28; y: 7; width: 9; height: 9; radius: 5
                    color: "#ffe680"
                }
                // Cozy warm sunset horizon
                Rectangle {
                    visible: root.lightingStyle === "cozy"
                    x: 3; y: 28; width: parent.width - 6; height: 19
                    color: "#f2b880"; opacity: 0.65
                }
                // Night moon & twinkling stars
                Rectangle {
                    visible: root.lightingStyle === "night"
                    x: 28; y: 8; width: 8; height: 8; radius: 4
                    color: "#f5ebc6"
                }
                Rectangle {
                    visible: root.lightingStyle === "night"
                    x: 31; y: 7; width: 6; height: 6; radius: 3
                    color: root.roomStyle.sky
                }
                Rectangle { visible: root.lightingStyle === "night"; x: 10; y: 12; width: 2; height: 2; color: "#ffffff" }
                Rectangle { visible: root.lightingStyle === "night"; x: 18; y: 22; width: 2; height: 2; color: "#ffe9a8" }
                Rectangle { visible: root.lightingStyle === "night"; x: 32; y: 31; width: 2; height: 2; color: "#ffffff" }

                // Cross mullions
                Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 2; width: 2; height: parent.height - 4; color: root.roomStyle.trim }
                Rectangle { anchors.verticalCenter: parent.verticalCenter; x: 2; width: parent.width - 4; height: 2; color: root.roomStyle.trim }
            }
            // Windowsill
            Rectangle { x: -3; y: parent.height - 2; width: parent.width + 6; height: 4; radius: 2; color: root.roomStyle.trim }
        }

        // Garden sky sun/moon when outdoors
        Rectangle {
            visible: root.houseTheme === "garden"
            x: 26; y: 40; width: 18; height: 18; radius: 9
            color: root.lightingStyle === "night" ? "#f5ebc6" : "#ffe680"
            opacity: 0.9
        }

        // Floor with subtle baseboard & depth shading
        Rectangle {
            x: 0; y: parent.height - 44; width: parent.width; height: 44
            color: root.roomStyle.floor
        }
        Rectangle {
            x: 0; y: parent.height - 44; width: parent.width; height: 5
            color: root.roomStyle.floorShade
            opacity: 0.65
        }
        Rectangle {
            x: 0; y: parent.height - 46; width: parent.width; height: 2
            color: root.roomStyle.trim
            opacity: 0.55
        }

        // Cozy centered woven rug beneath Biscuit!
        Rectangle {
            anchors.horizontalCenter: parent.horizontalCenter
            y: parent.height - 32
            width: 146; height: 24; radius: 12
            color: root.roomStyle.rug
            Rectangle {
                anchors.centerIn: parent
                width: parent.width - 14; height: parent.height - 8; radius: 8
                color: "transparent"
                border.width: 2
                border.color: root.roomStyle.rugInner
                opacity: 0.75
            }
        }

        // Garden flowers when in Sunlit Garden
        Row {
            visible: root.houseTheme === "garden"
            x: 24; y: parent.height - 34; spacing: 14
            Rectangle { width: 5; height: 5; radius: 3; color: "#f7e38d" }
            Rectangle { width: 5; height: 5; radius: 3; color: "#f4a3b5" }
        }

        // Keepsake (right side, with warm glow on lamp at night/cozy!)
        Item {
            x: parent.width - 52
            y: parent.height - 96
            width: 34; height: 54
            visible: root.keepsake.label !== ""
            Rectangle {
                visible: root.pet?.room?.keepsake === "lamp" && root.lightingStyle !== "sunny"
                x: -4; y: 0; width: 42; height: 42; radius: 21
                color: "#ffe48c"; opacity: 0.22
            }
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

        // Placed furniture
        Item {
            visible: Boolean(root.pet?.room?.placed && root.pet.room.placed.indexOf("cushion") >= 0)
            x: 18; y: parent.height - 50; width: 44; height: 14
            Rectangle { anchors.fill: parent; radius: 7; color: root.roomStyle.rug; border.color: root.roomStyle.trim; border.width: 2 }
            Rectangle { x: 14; y: 4; width: 16; height: 2; radius: 1; color: root.roomStyle.trim; opacity: 0.7 }
        }
        Item {
            visible: Boolean(root.pet?.room?.placed && root.pet.room.placed.indexOf("shelf") >= 0)
            x: parent.width - 122; y: 42; width: 50; height: 22
            Rectangle { x: 0; y: 3; width: 50; height: 4; color: root.roomStyle.trim }
            Rectangle { x: 3; y: 7; width: 3; height: 15; color: root.roomStyle.trim }
            Rectangle { x: 44; y: 7; width: 3; height: 15; color: root.roomStyle.trim }
            Rectangle { x: 9; y: 8; width: 5; height: 10; color: "#c88959" }
            Rectangle { x: 17; y: 8; width: 5; height: 10; color: "#7182a3" }
            Rectangle { x: 25; y: 8; width: 5; height: 10; color: "#b86f65" }
            Rectangle { x: 33; y: 10; width: 5; height: 8; color: "#6c9655" }
        }
        Item {
            visible: Boolean(root.pet?.room?.placed && root.pet.room.placed.indexOf("stool") >= 0)
            x: parent.width - 96; y: parent.height - 52; width: 26; height: 18
            Rectangle { x: 0; y: 0; width: 26; height: 6; radius: 2; color: "#9c6b4e" }
            Rectangle { x: 4; y: 6; width: 4; height: 12; color: "#76503f" }
            Rectangle { x: 18; y: 6; width: 4; height: 12; color: "#76503f" }
        }

        // Grounded floor shadow beneath the pet
        Rectangle {
            visible: root.isPet || root.isOnboarding
            anchors.horizontalCenter: parent.horizontalCenter
            y: parent.height - 26
            width: 82; height: 10; radius: 5
            color: "#1b1412"
            opacity: 0.24
        }

        // Interactive Pet Stage (click or Tab+Space/Enter to pet; also live preview during onboarding!)
        Item {
            id: petStage
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.bottom: parent.bottom
            anchors.bottomMargin: 8
            visible: root.isPet || root.isOnboarding
            width: 120; height: 120
            activeFocusOnTab: root.isPet
            Accessible.role: Accessible.Button
            Accessible.name: strings.t("roaming.pet").arg(root.pet ? root.pet.name : "Biscuit")
            Keys.onReturnPressed: if (root.isPet && root.service && !root.service.busy) { heartPop.trigger(); root.service.care(["pet"]) }
            Keys.onEnterPressed: if (root.isPet && root.service && !root.service.busy) { heartPop.trigger(); root.service.care(["pet"]) }
            Keys.onSpacePressed: if (root.isPet && root.service && !root.service.busy) { heartPop.trigger(); root.service.care(["pet"]) }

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
                species: root.isOnboarding ? root.onboardingSpecies : (root.pet?.species ?? "dog")
                appearance: root.isOnboarding ? ({ palette: "classic", pattern: "classic" }) : (root.pet?.appearance ?? null)
                toy: root.pet?.inventory?.selected ?? "ball"
                trick: root.pet?.trick ?? ""
                mood: root.isOnboarding ? "happy" : (root.pet?.mood ?? "sleep")
                reducedMotion: Style.reduceMotion
            }

            // Instant tactile floating heart pop on pet click!
            Text {
                id: heartPop
                anchors.horizontalCenter: parent.horizontalCenter
                y: 20
                opacity: 0
                text: "♥"
                textFormat: Text.PlainText
                color: "#f28ca0"
                font.family: Style.font.family
                font.pixelSize: Style.font.heading
                function trigger() {
                    if (Style.reduceMotion) return
                    heartAnim.restart()
                }
                ParallelAnimation {
                    id: heartAnim
                    NumberAnimation { target: heartPop; property: "y"; from: 26; to: 4; duration: Style.duration(280); easing.type: Easing.OutCubic }
                    SequentialAnimation {
                        NumberAnimation { target: heartPop; property: "opacity"; from: 0; to: 1; duration: Style.duration(90) }
                        NumberAnimation { target: heartPop; property: "opacity"; from: 1; to: 0; duration: Style.duration(190) }
                    }
                }
            }

            MouseArea {
                anchors.fill: parent
                cursorShape: root.isPet ? Qt.PointingHandCursor : Qt.ArrowCursor
                enabled: root.isPet
                onClicked: {
                    petStage.forceActiveFocus()
                    heartPop.trigger()
                    if (root.service && !root.service.busy) root.service.care(["pet"])
                }
            }
        }

        EggSprite {
            anchors.centerIn: parent
            visible: root.isEgg
            width: 76; height: 92
            hatched: Boolean(root.pet?.hatched)
        }

        // Subtle in-room corner buttons with native Omarchy hover & tooltips!
        Ui.Button {
            visible: !root.isOnboarding && root.house !== null
            x: 8; y: 8
            height: 24
            horizontalPadding: 8; verticalPadding: 0
            iconText: "󰋜"
            iconSize: Style.font.caption
            text: root.house
                ? (root.house.label + " · " + Commons.I18n.formatNumber(root.house.member_count) + "/" + Commons.I18n.formatNumber(root.house.capacity))
                : ""
            fontSize: Style.font.caption
            background: Qt.rgba(0.08, 0.08, 0.11, 0.56)
            foreground: "#f5efe6"
            accent: root.contentAccent
            tooltipText: strings.t("room.house_tip")
            onClicked: root.openHouses()
        }

        Row {
            visible: root.isPet
            anchors.right: parent.right
            anchors.rightMargin: 8
            y: 8
            spacing: 4

            Ui.Button {
                width: 26; height: 24
                horizontalPadding: 0; verticalPadding: 0
                iconText: root.lightingStyle === "night" ? "󰖔" : "󰖨"
                iconSize: Style.font.caption
                background: Qt.rgba(0.08, 0.08, 0.11, 0.56)
                foreground: "#f5efe6"
                accent: root.contentAccent
                enabled: !root.service?.busy
                tooltipText: strings.t("room.light_tip").arg(root.roomStyle.label)
                onClicked: if (root.service) root.service.care(["room"])
            }

            Ui.Button {
                width: 26; height: 24
                horizontalPadding: 0; verticalPadding: 0
                iconText: root.pet?.sleeping ? "󰖨" : "󰤄"
                iconSize: Style.font.caption
                background: Qt.rgba(0.08, 0.08, 0.11, 0.56)
                foreground: "#f5efe6"
                accent: root.contentAccent
                enabled: !root.service?.busy
                tooltipText: root.pet?.sleeping ? strings.t("room.wake_tip") : strings.t("room.sleep_tip")
                onClicked: if (root.service) root.service.care([root.pet?.sleeping ? "wake" : "sleep"])
            }
        }

        // Gentle floating wish pill (ONLY appears when Biscuit actually has a cozy wish!)
        Ui.Button {
            readonly property var wish: root.isPet ? root.firstWish() : null
            visible: wish !== null
            x: 8
            anchors.bottom: parent.bottom
            anchors.bottomMargin: 8
            height: 24
            horizontalPadding: 8; verticalPadding: 0
            iconText: wish ? wish.icon : ""
            iconSize: Style.font.caption
            text: wish ? wish.label : ""
            fontSize: Style.font.caption
            background: Qt.rgba(0.08, 0.08, 0.11, 0.64)
            foreground: "#f5efe6"
            accent: root.contentAccent
            enabled: !root.service?.busy
            tooltipText: wish ? wish.label : ""
            onClicked: {
                if (wish && root.service) root.service.care([wish.action])
            }
        }
    }

    // 1-Click Family Member Strip (shown only when 2+ members live in this house!)
    Row {
        visible: !root.isOnboarding && root.houseRoster.length > 1
        width: parent.width
        spacing: Style.spacing.sm

        Repeater {
            model: root.houseRoster
            Ui.Button {
                required property var modelData
                readonly property bool isCurrent: Boolean(root.pet && root.pet.id === modelData.id)
                width: Math.floor((parent.width - (root.houseRoster.length - 1) * parent.spacing) / root.houseRoster.length)
                height: Style.space(26)
                iconText: modelData.kind === "egg" ? "󰪰" : (modelData.sleeping ? "󰤄" : "󰏩")
                iconSize: Style.font.caption
                text: modelData.kind === "egg" ? (modelData.hatched ? strings.t("egg.chip_ready") : strings.t("egg.chip")) : modelData.name
                fontSize: Style.font.caption
                bordered: true; focusable: true
                selected: isCurrent
                horizontalPadding: Style.spacing.sm
                enabled: !root.service?.busy
                foreground: root.contentForeground
                accent: root.contentAccent
                onClicked: if (root.service && !isCurrent) root.service.requestPetSelection(modelData.id)
            }
        }
    }

    // 3. Warm Speech Card + Single Compact Bond / Buttons Row
    Ui.BorderSurface {
        width: parent.width
        implicitHeight: speechCol.implicitHeight + Style.spacing.lg * 2
        radius: Style.cornerRadius
        color: Style.normalFillFor(root.contentForeground, root.contentAccent)
        borderSpec: Border.flat(Util.alpha(root.contentForeground, 0.12), 1)

        Column {
            id: speechCol
            anchors.left: parent.left
            anchors.right: parent.right
            anchors.verticalCenter: parent.verticalCenter
            anchors.margins: Style.spacing.lg
            spacing: Style.spacing.md

            Text {
                width: parent.width
                text: root.service?.error || root.service?.feedback || root.pet?.line || strings.t("status.fallback")
                textFormat: Text.PlainText
                wrapMode: Text.WordWrap
                color: root.service?.error ? root.contentUrgent : root.contentForeground
                font.family: Style.font.family
                font.pixelSize: Style.font.body
            }

            // Sleek Bond bar + Button count (replaces 3-meter dashboard!)
            Row {
                visible: root.isPet && root.pet !== null
                width: parent.width
                spacing: Style.spacing.md

                Row {
                    width: Math.floor(parent.width * 0.68)
                    anchors.verticalCenter: parent.verticalCenter
                    spacing: Style.spacing.sm

                    Text {
                        text: "󰋑"
                        textFormat: Text.PlainText
                        color: root.contentAccent
                        font.family: Style.font.family
                        font.pixelSize: Style.font.caption
                    }

                    Rectangle {
                        anchors.verticalCenter: parent.verticalCenter
                        width: Math.max(40, parent.width - 22)
                        height: 5; radius: 3
                        color: Util.alpha(root.contentForeground, 0.14)
                        Rectangle {
                            width: Math.max(4, Math.round(parent.width * Math.max(0, Math.min(100, root.pet?.bond?.value ?? 0)) / 100))
                            height: parent.height; radius: 3
                            color: root.contentAccent
                            Behavior on width { NumberAnimation { duration: Style.duration(200); easing.type: Easing.OutCubic } }
                        }
                    }
                }

                Text {
                    width: parent.width - Math.floor(parent.width * 0.68) - parent.spacing
                    anchors.verticalCenter: parent.verticalCenter
                    horizontalAlignment: Text.AlignRight
                    text: "● " + strings.tn("buttons.count", root.totalButtons).arg(Commons.I18n.formatNumber(root.totalButtons))
                    textFormat: Text.PlainText
                    elide: Text.ElideRight
                    color: root.contentMuted
                    font.family: Style.font.family
                    font.pixelSize: Style.font.caption
                }
            }
        }
    }

    // First-Run Cozy Onboarding Walkthrough (shown on a brand-new save!)
    Column {
        visible: root.isOnboarding
        width: parent.width
        spacing: Style.spacing.md

        Text {
            width: parent.width
            text: strings.t("onboarding.pick_breed")
            textFormat: Text.PlainText
            color: root.contentMuted
            font.family: Style.font.family
            font.pixelSize: Style.font.bodySmall
        }

        Grid {
            width: parent.width
            columns: 3
            spacing: Style.spacing.sm
            Repeater {
                model: [
                    { id: "dog",      label: "Beagle" },
                    { id: "labrador", label: "Labrador" },
                    { id: "golden",   label: "Golden" },
                    { id: "poodle",   label: "Poodle" },
                    { id: "pug",      label: "Pug" },
                    { id: "cat",      label: "Cat" }
                ]
                Ui.Button {
                    required property var modelData
                    width: Math.floor((parent.width - 2 * parent.spacing) / 3)
                    height: Style.space(30)
                    text: modelData.label
                    fontSize: Style.font.bodySmall
                    bordered: true; focusable: true
                    selected: root.onboardingSpecies === modelData.id
                    foreground: root.contentForeground
                    accent: root.contentAccent
                    onClicked: root.onboardingSpecies = modelData.id
                }
            }
        }

        Ui.TextField {
            id: startNameField
            width: parent.width
            placeholderText: strings.t("onboarding.name_placeholder")
            maximumLength: 40
            foreground: root.contentForeground
            accent: root.contentAccent
            Accessible.name: strings.t("onboarding.name_placeholder")
            onAccepted: if (!root.service?.busy) root.service.requestStartPet(root.onboardingSpecies, text || "Biscuit")
        }

        Ui.Button {
            width: parent.width
            height: root.controlHeight
            iconText: "󰋑"
            text: strings.t("onboarding.welcome")
            bordered: true; focusable: true
            selected: true
            enabled: !root.service?.busy
            opacity: enabled ? 1.0 : 0.45
            foreground: root.contentForeground
            accent: root.contentAccent
            onClicked: root.service.requestStartPet(root.onboardingSpecies, startNameField.text || "Biscuit")
        }
    }

    // Egg panel (shown cleanly when an egg is selected)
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

    // Harmony Nest Banner (appears only when a house pair is ready to breed!)
    Ui.BorderSurface {
        readonly property var br: root.pet?.breeding ?? null
        visible: root.isPet && Boolean(br && br.ready)
        width: parent.width
        implicitHeight: harmonyRow.implicitHeight + Style.spacing.lg * 2
        radius: Style.cornerRadius
        color: Style.selectedFillFor(root.contentForeground, root.contentAccent)
        borderSpec: Border.flat(root.contentAccent, 1)

        Row {
            id: harmonyRow
            anchors.left: parent.left
            anchors.right: parent.right
            anchors.verticalCenter: parent.verticalCenter
            anchors.margins: Style.spacing.lg
            spacing: Style.spacing.md

            Text {
                readonly property var br: root.pet?.breeding ?? null
                width: Math.max(0, parent.width - welcomeNestBtn.width - parent.spacing)
                anchors.verticalCenter: parent.verticalCenter
                wrapMode: Text.WordWrap
                text: br && br.pair && br.pair.length === 2
                    ? strings.t("breeding.banner")
                        .arg(br.pair[0].name)
                        .arg(br.pair[1].name)
                        .arg(Commons.I18n.formatNumber(br.harmony))
                    : ""
                textFormat: Text.PlainText
                color: root.contentForeground
                font.family: Style.font.family
                font.pixelSize: Style.font.bodySmall
            }

            Ui.Button {
                id: welcomeNestBtn
                anchors.verticalCenter: parent.verticalCenter
                height: Style.space(28)
                iconText: "󰪰"
                text: strings.t("breeding.welcome_nest")
                bordered: true
                focusable: true
                enabled: !root.service?.busy
                foreground: root.contentForeground
                accent: root.contentAccent
                onClicked: root.service.requestBreed()
            }
        }
    }

    // 4. Just 3 Clean Tabs (Hangout · Home · Family)
    Row {
        visible: root.isPet
        width: parent.width
        spacing: Style.spacing.md

        Repeater {
            model: [
                { id: "hangout", icon: "󰏩", labelKey: "tab.hangout" },
                { id: "home",    icon: "󰁶", labelKey: "tab.home" },
                { id: "family",  icon: "󰋜", labelKey: "tab.family" }
            ]
            Ui.Button {
                required property var modelData
                width: Math.floor((parent.width - 2 * parent.spacing) / 3)
                height: root.controlHeight
                iconText: modelData.icon
                text: strings.t(modelData.labelKey)
                selected: root.activeTab === modelData.id
                bordered: true
                focusable: true
                foreground: root.contentForeground
                accent: root.contentAccent
                onClicked: {
                    root.activeTab = modelData.id
                    if (modelData.id !== "hangout") root.showTreats = false
                }
            }
        }
    }

    // --- TAB 1: HANGOUT (Everything you do 95% of the time in 1 calm view!) ---
    Column {
        visible: root.isPet && root.activeTab === "hangout"
        width: parent.width
        spacing: Style.spacing.md

        Grid {
            width: parent.width
            columns: 2
            spacing: Style.spacing.md

            Ui.Button {
                width: Math.floor((parent.width - parent.spacing) / 2)
                height: root.controlHeight
                iconText: "󰩰"
                text: strings.t("action.feed")
                bordered: true; focusable: true
                enabled: root.pet !== null && !root.service?.busy && !Boolean(root.pet?.sleeping)
                opacity: enabled ? 1.0 : 0.45
                foreground: root.contentForeground; accent: root.contentAccent
                onClicked: root.service.care(["feed"])
            }
            Ui.Button {
                width: Math.floor((parent.width - parent.spacing) / 2)
                height: root.controlHeight
                iconText: "󰂹"
                text: strings.t("action.treats")
                selected: root.showTreats
                bordered: true; focusable: true
                enabled: root.pet !== null && !Boolean(root.pet?.sleeping)
                opacity: enabled ? 1.0 : 0.45
                foreground: root.contentForeground; accent: root.contentAccent
                onClicked: root.showTreats = !root.showTreats
            }
            Ui.Button {
                width: Math.floor((parent.width - parent.spacing) / 2)
                height: root.controlHeight
                iconText: "󰔇"
                text: strings.t("action.play")
                bordered: true; focusable: true
                enabled: root.pet !== null && !root.service?.busy && !Boolean(root.pet?.sleeping)
                opacity: enabled ? 1.0 : 0.45
                foreground: root.contentForeground; accent: root.contentAccent
                onClicked: root.service.care(["play"])
            }
            Ui.Button {
                width: Math.floor((parent.width - parent.spacing) / 2)
                height: root.controlHeight
                iconText: "󰦠"
                text: strings.t("action.clean")
                bordered: true; focusable: true
                enabled: root.pet !== null && !root.service?.busy
                opacity: enabled ? 1.0 : 0.45
                foreground: root.contentForeground; accent: root.contentAccent
                onClicked: root.service.care(["clean"])
            }
            Ui.Button {
                width: Math.floor((parent.width - parent.spacing) / 2)
                height: root.controlHeight
                iconText: "󰁜"
                text: strings.t("action.toss")
                bordered: true; focusable: true
                enabled: root.pet !== null && !Boolean(root.pet?.sleeping)
                opacity: enabled ? 1.0 : 0.45
                foreground: root.contentForeground; accent: root.contentAccent
                onClicked: root.service.requestDesktopToss()
            }
            Ui.Button {
                width: Math.floor((parent.width - parent.spacing) / 2)
                height: root.controlHeight
                iconText: "󱕅"
                text: root.pet?.trick
                    ? strings.t("action.trick_show").arg(root.pet.trick)
                    : strings.t("action.trick_practice").arg(Commons.I18n.formatNumber(root.pet?.training || 0))
                bordered: true; focusable: true
                enabled: root.pet !== null && !root.service?.busy && !Boolean(root.pet?.sleeping)
                opacity: enabled ? 1.0 : 0.45
                foreground: root.contentForeground; accent: root.contentAccent
                onClicked: root.service.care(["train"])
            }
        }

        // Cozy Treat Pantry (opens cleanly right below when Treats is toggled)
        Column {
            visible: root.showTreats
            width: parent.width
            spacing: Style.spacing.sm

            Row {
                width: parent.width
                Text {
                    width: Math.floor(parent.width * 0.45)
                    text: strings.t("treats.title")
                    textFormat: Text.PlainText
                    color: root.contentMuted
                    font.family: Style.font.family
                    font.pixelSize: Style.font.caption
                }
                Text {
                    readonly property string fav: root.pet?.preferences?.favorite_treat ?? ""
                    width: parent.width - Math.floor(parent.width * 0.45)
                    horizontalAlignment: Text.AlignRight
                    text: fav !== "" ? strings.t("treats.hint_known").arg(root.treatLabel(fav)) : strings.t("treats.hint_unknown")
                    textFormat: Text.PlainText
                    elide: Text.ElideRight
                    color: fav !== "" ? root.contentAccent : root.contentMuted
                    font.family: Style.font.family
                    font.pixelSize: Style.font.caption
                }
            }

            Grid {
                width: parent.width
                columns: 3
                spacing: Style.spacing.sm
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
                        width: Math.floor((parent.width - 2 * parent.spacing) / 3)
                        height: Style.space(30)
                        iconText: modelData.icon
                        iconSize: Style.font.iconSmall
                        text: modelData.shortLabel + (isFavorite ? " ★" : "")
                        fontSize: Style.font.bodySmall
                        tooltipText: isFavorite ? strings.t("treats.favorite_tip") : root.treatLabel(modelData.id)
                        bordered: true; focusable: true
                        selected: isFavorite
                        horizontalPadding: Style.spacing.sm
                        enabled: root.pet !== null && !root.service?.busy && !Boolean(root.pet?.sleeping)
                        opacity: enabled ? 1.0 : 0.45
                        foreground: root.contentForeground; accent: root.contentAccent
                        onClicked: root.service.requestTreat(modelData.id)
                    }
                }
            }
        }
    }

    // --- TAB 2: HOME (Direct Toy & Decor Bag + Family Stroll + Memories!) ---
    Column {
        visible: root.isPet && root.activeTab === "home"
        width: parent.width
        spacing: Style.spacing.md

        Text {
            width: parent.width
            text: strings.t("inventory.title")
            textFormat: Text.PlainText
            color: root.contentMuted
            font.family: Style.font.family
            font.pixelSize: Style.font.caption
        }

        Grid {
            width: parent.width
            columns: 3
            spacing: Style.spacing.sm

            Repeater {
                model: [
                    { id: "ball",    kind: "toy",       icon: "󰔇" },
                    { id: "rope",    kind: "toy",       icon: "󱋿" },
                    { id: "bell",    kind: "toy",       icon: "󰂚" },
                    { id: "cushion", kind: "furniture", icon: "󰒹" },
                    { id: "shelf",   kind: "furniture", icon: "󱉟" },
                    { id: "stool",   kind: "furniture", icon: "󱥝" }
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
                    width: Math.floor((parent.width - 2 * parent.spacing) / 3)
                    height: Style.space(32)
                    iconText: modelData.icon
                    iconSize: Style.font.iconSmall
                    text: owned
                        ? (itemInfo.label + (isFavToy ? " ★" : (active ? " ✓" : "")))
                        : (itemInfo.label + " · " + Commons.I18n.formatNumber(itemInfo.price))
                    fontSize: Style.font.bodySmall
                    tooltipText: owned
                        ? (active ? strings.t(toy ? "inventory.equipped" : "inventory.placed") : strings.t("inventory.owned"))
                        : strings.tn("inventory.price", itemInfo.price).arg(Commons.I18n.formatNumber(itemInfo.price))
                    bordered: true; focusable: true
                    selected: active
                    horizontalPadding: Style.spacing.sm
                    enabled: root.pet !== null && !root.service?.busy && (owned || (root.pet?.inventory?.buttons || 0) >= itemInfo.price)
                    opacity: enabled ? 1.0 : 0.45
                    foreground: root.contentForeground; accent: root.contentAccent
                    onClicked: root.service.care([owned ? (toy ? "select" : "place") : "buy", modelData.id])
                }
            }
        }

        Row {
            width: parent.width
            spacing: Style.spacing.md

            Ui.Button {
                readonly property bool hasMulti: root.houseRoster.filter(m => m.kind === "pet").length >= 2
                width: Math.floor((parent.width - parent.spacing) / 2)
                height: Style.space(30)
                iconText: "󰩃"
                text: root.pet?.settings?.roam_family ? strings.t("action.family_roam_on") : strings.t("action.family_roam")
                fontSize: Style.font.bodySmall
                selected: Boolean(root.pet?.settings?.roam_family)
                bordered: true; focusable: true
                enabled: hasMulti && !root.service?.busy
                opacity: enabled ? 1.0 : 0.45
                foreground: root.contentForeground; accent: root.contentAccent
                onClicked: root.service.requestRoamFamily("toggle")
            }

            Ui.Button {
                width: Math.floor((parent.width - parent.spacing) / 2)
                height: Style.space(30)
                iconText: "󰋚"
                text: strings.t("action.memories")
                fontSize: Style.font.bodySmall
                selected: root.showMemories
                bordered: true; focusable: true
                foreground: root.contentForeground; accent: root.contentAccent
                onClicked: root.showMemories = !root.showMemories
            }
        }

        Column {
            visible: root.showMemories
            width: parent.width
            spacing: Style.spacing.xs
            Repeater {
                model: root.showMemories && root.pet && root.pet.history ? root.pet.history.slice(0, 4) : []
                Text {
                    required property var modelData
                    width: parent.width
                    text: root.formatMemoryTime(modelData.at) + " · " + modelData.message
                    textFormat: Text.PlainText
                    wrapMode: Text.WordWrap
                    color: root.contentMuted
                    font.family: Style.font.family
                    font.pixelSize: Style.font.caption
                }
            }
        }
    }

    // --- TAB 3: FAMILY (Houses · Adopt · Coat Codex & Family Tree) ---
    Column {
        visible: root.isEmptyHouse || (root.isPet && root.activeTab === "family")
        width: parent.width
        spacing: Style.spacing.md

        // Sub-navigation pills (clean 3-way switch)
        Row {
            width: parent.width
            spacing: Style.spacing.sm
            Repeater {
                model: [
                    { id: "houses", labelKey: "family.houses" },
                    { id: "adopt",  labelKey: "family.adopt" },
                    { id: "codex",  labelKey: "family.codex" }
                ]
                Ui.Button {
                    required property var modelData
                    visible: modelData.id !== "codex" || root.isPet
                    width: Math.floor((parent.width - (root.isPet ? 2 : 1) * parent.spacing) / (root.isPet ? 3 : 2))
                    height: Style.space(26)
                    text: strings.t(modelData.labelKey)
                    fontSize: Style.font.bodySmall
                    selected: root.familySection === modelData.id
                    bordered: true; focusable: true
                    foreground: root.contentForeground; accent: root.contentAccent
                    onClicked: root.familySection = modelData.id
                }
            }
        }

        // Houses list
        Column {
            visible: root.familySection === "houses"
            width: parent.width
            spacing: Style.spacing.sm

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
                        iconSize: Style.font.iconSmall
                        text: modelData.unlocked
                            ? (modelData.label + " (" + Commons.I18n.formatNumber(modelData.member_count) + "/" + Commons.I18n.formatNumber(modelData.capacity) + ")")
                            : (modelData.label + " · " + Commons.I18n.formatNumber(modelData.price))
                        fontSize: Style.font.bodySmall
                        bordered: true; focusable: true
                        selected: isCurrent
                        enabled: !root.service?.busy && (modelData.unlocked || root.totalButtons >= modelData.price)
                        opacity: enabled ? 1.0 : 0.45
                        foreground: root.contentForeground; accent: root.contentAccent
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
                        fontSize: Style.font.bodySmall
                        bordered: true; focusable: true
                        enabled: !root.service?.busy
                        foreground: root.contentForeground; accent: root.contentAccent
                        onClicked: root.service.requestMovePet(modelData.id)
                    }
                }
            }
        }

        // Adopt picker (Mystery Egg + 6 starter breeds)
        Column {
            visible: root.familySection === "adopt" || (root.isEmptyHouse && root.familySection !== "houses")
            width: parent.width
            spacing: Style.spacing.sm

            Text {
                width: parent.width
                text: strings.t("adopt.title").arg(root.house ? root.house.label : "Home")
                textFormat: Text.PlainText
                color: root.contentMuted
                font.family: Style.font.family
                font.pixelSize: Style.font.caption
            }

            Ui.Button {
                width: parent.width
                height: Style.space(30)
                iconText: "󰪰"
                iconSize: Style.font.iconSmall
                text: strings.t("adopt.mystery").arg(Commons.I18n.formatNumber(6))
                fontSize: Style.font.bodySmall
                bordered: true; focusable: true
                enabled: root.pet !== null && !root.service?.busy && root.totalButtons >= 6 && (root.house ? root.house.member_count < root.house.capacity : true)
                opacity: enabled ? 1.0 : 0.45
                foreground: root.contentForeground; accent: root.contentAccent
                onClicked: root.service.requestAdoption("random")
            }

            Grid {
                width: parent.width
                columns: 3
                spacing: Style.spacing.sm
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
                        width: Math.floor((parent.width - 2 * parent.spacing) / 3)
                        height: Style.space(28)
                        text: modelData.label + " · " + Commons.I18n.formatNumber(10)
                        fontSize: Style.font.bodySmall
                        bordered: true; focusable: true
                        horizontalPadding: Style.spacing.sm
                        enabled: root.pet !== null && !root.service?.busy && root.totalButtons >= 10 && (root.house ? root.house.member_count < root.house.capacity : true)
                        opacity: enabled ? 1.0 : 0.45
                        foreground: root.contentForeground; accent: root.contentAccent
                        onClicked: root.service.requestAdoption(modelData.id)
                    }
                }
            }
        }

        // Coat Genetics, Family Tree & House Harmony
        Column {
            visible: root.isPet && root.familySection === "codex"
            width: parent.width
            spacing: Style.spacing.xs

            Text {
                readonly property var coat: root.pet?.coat ?? null
                width: parent.width
                wrapMode: Text.WordWrap
                text: coat ? (coat.label + " · " + coat.pattern + " · " + coat.rarity + (coat.shimmer ? " ✦" : "")) : ""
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
                readonly property var lin: root.pet?.lineage ?? null
                visible: lin !== null
                width: parent.width
                wrapMode: Text.WordWrap
                text: {
                    if (!lin) return ""
                    const genText = strings.t("lineage.gen").arg(Commons.I18n.formatNumber(lin.generation)).arg(lin.birth_house)
                    if (lin.parents && lin.parents.length === 2) {
                        return genText + " · " + strings.t("lineage.parents").arg(lin.parents[0].name).arg(lin.parents[1].name)
                    }
                    return genText + " · " + strings.t("lineage.founder")
                }
                textFormat: Text.PlainText
                color: root.contentForeground
                font.family: Style.font.family
                font.pixelSize: Style.font.bodySmall
            }

            Text {
                readonly property var lin: root.pet?.lineage ?? null
                readonly property string kidsText: (lin && lin.children && lin.children.length > 0)
                    ? lin.children.map(c => c.name).join(", ") : ""
                visible: kidsText !== ""
                width: parent.width
                wrapMode: Text.WordWrap
                text: strings.t("lineage.children").arg(kidsText)
                textFormat: Text.PlainText
                color: root.contentAccent
                font.family: Style.font.family
                font.pixelSize: Style.font.bodySmall
            }

            Text {
                readonly property var br: root.pet?.breeding ?? null
                visible: br !== null
                width: parent.width
                wrapMode: Text.WordWrap
                text: {
                    if (!br) return ""
                    if (br.eligible && br.pair && br.pair.length === 2) {
                        const base = strings.t("breeding.harmony_line")
                            .arg(br.pair[0].name)
                            .arg(br.pair[1].name)
                            .arg(Commons.I18n.formatNumber(br.harmony))
                        return br.factors && br.factors.length > 0 ? (base + " · " + br.factors.join(", ")) : base
                    }
                    return br.reason || ""
                }
                textFormat: Text.PlainText
                color: root.contentMuted
                font.family: Style.font.family
                font.pixelSize: Style.font.caption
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
                font.pixelSize: Style.font.caption
            }
        }
    }
}
