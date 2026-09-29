import QtQuick

Item {
    id: root
    property bool hatched: false
    implicitWidth: 32
    implicitHeight: 32
    Rectangle {
        anchors.centerIn: parent
        width: parent.width * 0.7; height: parent.height * 0.86
        radius: width / 2
        color: root.hatched ? "#f4d69b" : "#d8c7b0"
        border.color: "#705847"; border.width: Math.max(1, parent.width / 18)
    }
    Rectangle { visible: root.hatched; anchors.horizontalCenter: parent.horizontalCenter; y: parent.height * 0.48; width: parent.width * 0.36; height: 2; color: "#705847"; rotation: -25 }
    Rectangle { visible: root.hatched; anchors.horizontalCenter: parent.horizontalCenter; y: parent.height * 0.65; width: parent.width * 0.3; height: 2; color: "#705847"; rotation: 30 }
}
