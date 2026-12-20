import QtQuick
import Quickshell.Services.Mpris
import qs.Ui as Ui
import qs.Commons
import qs.Commons as Commons

Ui.BarWidget {
    id: root
    moduleName: "selessi.omapet"
    readonly property var petService: bar?.shell?.serviceFor(moduleName) ?? null
    readonly property var pet: petService ? petService.pet : null
    readonly property var desktopContext: petService ? petService.desktopContext : null
    readonly property bool musicPlaying: {
        const list = Mpris.players ? Mpris.players.values : []
        for (let i = 0; i < list.length; i++) {
            if (list[i] && list[i].isPlaying) return true
        }
        return false
    }
    property bool opened: false
    property bool popoutSwitchClosing: false
    implicitWidth: Style.space(46)
    implicitHeight: barSize

    Commons.Translations {
        id: strings
        directory: Qt.resolvedUrl("i18n")
    }

    function open() {
        popoutSwitchClosing = false
        opened = true
        if (petService) petService.requestCheckIn()
    }
    function close() {
        popoutSwitchClosing = false
        opened = false
    }
    function closeForPopoutSwitch() {
        popoutSwitchClosing = true
        opened = false
    }
    function toggle() {
        if (opened) close()
        else open()
    }

    Ui.WidgetButton {
        id: button
        anchors.fill: parent
        bar: root.bar
        fixedWidth: root.implicitWidth
        hasVisualContent: true
        tooltipText: root.pet ? (root.pet.name + " · " + root.pet.line) : strings.t("bar.waking")
        onPressed: function(mouseButton) {
            if (mouseButton === Qt.RightButton && root.petService && root.pet?.kind === "pet") root.petService.care(["pet"])
            else if (mouseButton === Qt.MiddleButton && root.petService && root.pet?.kind === "pet") root.petService.requestRoaming("toggle")
            else root.toggle()
        }
        PetSprite {
            anchors.centerIn: parent
            width: Math.min(36, Math.max(16, root.barSize - 2))
            height: width
            visible: root.pet?.kind !== "egg" && root.pet?.kind !== "empty_house" && root.pet?.kind !== "onboarding"
            petName: root.pet?.name ?? "Biscuit"
            species: root.pet?.species ?? "dog"
            appearance: root.pet?.appearance ?? null
            toy: root.pet?.inventory?.selected ?? "ball"
            trick: root.pet?.trick ?? ""
            mood: root.pet?.mood ?? "sleep"
            reducedMotion: Style.reduceMotion
        }
        Text {
            anchors.centerIn: parent
            visible: root.pet?.kind === "empty_house" || root.pet?.kind === "onboarding"
            text: root.pet?.kind === "onboarding" ? "󰏩" : "󰋜"
            textFormat: Text.PlainText
            color: root.pet?.kind === "onboarding" ? Commons.Color.accent : (root.bar ? root.bar.barForeground : Commons.Color.foreground)
            font.family: Style.font.family
            font.pixelSize: Style.font.icon
        }
        EggSprite {
            anchors.centerIn: parent
            visible: root.pet?.kind === "egg"
            width: Math.min(30, Math.max(16, root.barSize - 4))
            height: width
            hatched: Boolean(root.pet?.hatched)
        }
    }

    Ui.KeyboardPanel {
        id: popup
        anchorItem: button
        bar: root.bar
        owner: root
        open: root.opened
        focusTarget: panel.initialFocusTarget
        contentWidth: fittedContentWidth(Style.space(356))
        contentHeight: fittedContentHeight(panel.implicitHeight)
        PetPanel {
            id: panel
            width: parent.width
            service: root.petService
            onCloseRequested: root.close()
        }
    }

    RoamingPet {
        pet: root.pet
        service: root.petService
        desktopContext: root.desktopContext
        bar: root.bar
        musicPlaying: root.musicPlaying
    }
}
