import QtQuick
import qs.Ui as Ui
import qs.Commons

Ui.BarWidget {
    id: root
    moduleName: "local.hearth-pet"
    readonly property var petService: bar?.shell?.serviceFor(moduleName) ?? null
    readonly property var pet: petService ? petService.pet : null
    readonly property var desktopContext: petService ? petService.desktopContext : null
    readonly property var mediaService: bar?.shell?.firstPartyServiceFor("omarchy.media") ?? null
    readonly property bool musicPlaying: mediaService?.activePlayer?.isPlaying ?? false
    property bool opened: false
    implicitWidth: 46
    implicitHeight: barSize
    function open() {
        opened = true
        if (petService) petService.requestCheckIn()
    }
    function close() { opened = false }
    function toggle() { opened = !opened }

    Ui.WidgetButton {
        id: button
        anchors.fill: parent
        bar: root.bar
        fixedWidth: 46
        hasVisualContent: true
        tooltipText: root.pet ? root.pet.name + " · " + root.pet.line : "Hearth Pet is waking up"
        onPressed: b => {
            if (b === Qt.RightButton && root.petService) root.petService.care(["pet"])
            else root.toggle()
        }
        PetSprite {
            anchors.centerIn: parent
            width: Math.min(36, Math.max(16, root.barSize - 2)); height: width
            visible: root.pet?.kind !== "egg"
            species: root.pet ? root.pet.species : "dog"
            appearance: root.pet?.appearance ?? null
            toy: root.pet?.inventory?.selected ?? "ball"
            trick: root.pet?.trick ?? ""
            mood: root.pet ? root.pet.mood : "sleep"
        }
        EggSprite {
            anchors.centerIn: parent
            visible: root.pet?.kind === "egg"
            width: Math.min(30, Math.max(16, root.barSize - 4)); height: width
            hatched: root.pet?.hatched ?? false
        }
    }
    Ui.PopupCard {
        id: popup
        anchorItem: button
        bar: root.bar
        owner: root
        open: root.opened
        contentWidth: fittedContentWidth(350)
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
        musicPlaying: root.musicPlaying
    }
}
