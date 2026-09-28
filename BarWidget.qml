import QtQuick
import qs.Ui as Ui
import qs.Commons

Ui.BarWidget {
    id: root
    moduleName: "local.hearth-pet"
    readonly property var petService: bar?.shell?.serviceFor(moduleName) ?? null
    readonly property var pet: petService ? petService.pet : null
    property bool opened: false
    implicitWidth: 46
    implicitHeight: barSize
    function open() { opened = true }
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
            species: root.pet ? root.pet.species : "dog"
            appearance: root.pet?.appearance ?? null
            mood: root.pet ? root.pet.mood : "sleep"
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
}
