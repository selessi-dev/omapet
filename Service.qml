import QtQuick
import Quickshell
import Quickshell.Io

Item {
    id: root
    property var shell: null
    property var pet: null
    property string error: ""
    property string feedback: ""
    property string database: ""
    readonly property bool busy: action.running
    readonly property string executable: decodeURIComponent(Qt.resolvedUrl("pet").toString().replace(/^file:\/\//, ""))
    readonly property var commandPrefix: database ? [executable, "--db", database] : [executable]

    function accept(text) {
        try {
            const data = JSON.parse(text)
            if (data.protocol !== 1) throw new Error("Unsupported pet protocol")
            pet = data
            error = ""
        } catch (e) { error = "Could not read the pet service response." }
    }
    function care(command) {
        if (action.running) return
        action.command = root.commandPrefix.concat(["--json"], command)
        action.running = true
    }
    Process {
        id: stream
        command: root.commandPrefix.concat(["stream"])
        running: true
        stdout: SplitParser { onRead: data => root.accept(data) }
        stderr: StdioCollector { onStreamFinished: if (text.trim()) root.error = text.trim() }
        onExited: (code, status) => {
            if (code !== 0) root.error = "Pet service stopped. Your save has been kept."
            retry.restart()
        }
    }
    Timer { id: retry; interval: 10000; onTriggered: stream.running = true }
    Process {
        id: action
        stdout: StdioCollector {
            onStreamFinished: {
                if (!text.trim()) return
                root.accept(text)
                if (root.pet) root.feedback = root.pet.line
                feedbackTimer.restart()
            }
        }
        stderr: StdioCollector { onStreamFinished: if (text.trim()) root.error = text.trim() }
    }
    Timer { id: feedbackTimer; interval: 8000; onTriggered: root.feedback = "" }
}
