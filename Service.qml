import QtQuick
import Quickshell
import Quickshell.Io

Item {
    id: root
    property var shell: null
    property var pet: null
    property string streamError: ""
    property string actionError: ""
    property string feedback: ""
    property string database: ""
    property bool awaitingAction: false
    property bool actionResponded: false
    readonly property string error: actionError || streamError
    readonly property bool busy: action.running
    readonly property string executable: decodeURIComponent(Qt.resolvedUrl("pet").toString().replace(/^file:\/\//, ""))
    readonly property var commandPrefix: database ? [executable, "--db", database] : [executable]

    function accept(text, actionResponse) {
        try {
            const data = JSON.parse(text)
            if (data.protocol !== 1) throw new Error("Unsupported pet protocol")
            pet = data
            if (actionResponse) actionError = ""
            else streamError = ""
        } catch (e) {
            if (actionResponse) actionError = "Could not read the pet action response."
            else streamError = "Could not read the pet service response."
        }
    }
    function care(command) {
        if (action.running) return
        awaitingAction = true
        actionResponded = false
        action.command = root.commandPrefix.concat(["--json"], command)
        action.running = true
    }
    function requestCare(actionName) {
        if (["feed", "treat", "pet", "play", "fetch", "walk", "train", "clean", "medicine", "sleep", "wake"].indexOf(actionName) < 0 || action.running)
            return false
        care([actionName])
        return true
    }
    function requestNotifications(enabled) {
        if (action.running) return false
        care(["notifications", enabled ? "on" : "off"])
        return true
    }
    IpcHandler {
        target: "hearth-pet"
        function care(actionName: string): string {
            return root.requestCare(actionName) ? "started" : "unavailable"
        }
        function notifications(enabled: bool): string {
            return root.requestNotifications(enabled) ? "started" : "unavailable"
        }
    }
    Process {
        id: stream
        command: root.commandPrefix.concat(["stream"])
        running: true
        stdout: SplitParser { onRead: data => root.accept(data) }
        stderr: StdioCollector { onStreamFinished: if (text.trim()) root.streamError = text.trim() }
        onExited: (code, status) => {
            if (code !== 0) root.streamError = "Pet service stopped. Your save has been kept."
            retry.restart()
        }
    }
    Timer { id: retry; interval: 10000; onTriggered: stream.running = true }
    Process {
        id: action
        stdout: StdioCollector {
            onStreamFinished: {
                if (!text.trim()) return
                root.actionResponded = true
                root.accept(text, true)
                if (root.pet) root.feedback = root.pet.line
                feedbackTimer.restart()
            }
        }
        stderr: StdioCollector { onStreamFinished: if (text.trim()) root.actionError = text.trim() }
        onRunningChanged: {
            if (!running && root.awaitingAction) {
                if (!root.actionResponded && !root.actionError)
                    root.actionError = "Pet action could not start. Your save has been kept."
                root.awaitingAction = false
            }
        }
        onExited: (code, status) => {
            if (code !== 0 && !root.actionError) root.actionError = "Pet action failed. Your save has been kept."
        }
    }
    Timer { id: feedbackTimer; interval: 8000; onTriggered: root.feedback = "" }
}
