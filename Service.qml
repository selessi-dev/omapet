import QtQuick
import Quickshell
import Quickshell.Io

Item {
    id: root
    property var shell: null
    property var pet: null
    property string streamError: ""
    property string actionError: ""
    property string desktopContextError: ""
    property double lastDesktopContextErrorAt: 0
    property string feedback: ""
    property string database: ""
    property var desktopContext: ({
        "protocol": 1,
        "available": false,
        "locked": false,
        "fullscreen": false,
        "idle": "unknown",
        "workspace": 0,
        "monitor": "",
        "platform": null
    })
    property bool awaitingAction: false
    property bool actionResponded: false
    signal desktopToss(string toy)
    signal desktopTreat()
    readonly property string error: actionError || streamError
    readonly property bool busy: action.running
    readonly property bool roamingNeeded: Boolean(pet && pet.kind === "pet" && !pet.sleeping && (pet.settings?.roaming === true || (pet.walk_until || 0) > Date.now() / 1000))
    readonly property string executable: decodeURIComponent(Qt.resolvedUrl("omapet").toString().replace(/^file:\/\//, ""))
    readonly property string desktopContextExecutable: decodeURIComponent(Qt.resolvedUrl("desktop-context").toString().replace(/^file:\/\//, ""))
    readonly property var commandPrefix: database ? [executable, "--db", database] : [executable]

    function accept(text, actionResponse) {
        try {
            const data = JSON.parse(text)
            if (data.protocol !== 1) throw new Error("Unsupported pet protocol")
            pet = data
            if (actionResponse) actionError = ""
            else streamError = ""
        } catch (e) {
            if (actionResponse) actionError = "Could not read the Omapet action response."
            else streamError = "Could not read the Omapet service response."
        }
    }

    function acceptDesktopContext(text) {
        try {
            const data = JSON.parse(text)
            const platform = data.platform
            if (data.protocol !== 1 || typeof data.available !== "boolean" || typeof data.locked !== "boolean" ||
                    typeof data.fullscreen !== "boolean" || ["active", "idle", "unknown"].indexOf(data.idle) < 0 ||
                    !Number.isInteger(data.workspace) || typeof data.monitor !== "string" ||
                    (platform !== null && (typeof platform !== "object" || !Number.isInteger(platform.x) ||
                    !Number.isInteger(platform.y) || !Number.isInteger(platform.width) || !Number.isInteger(platform.height) ||
                    platform.width <= 0 || platform.height <= 0)))
                throw new Error("Unsupported desktop context")
            desktopContext = data
            desktopContextError = ""
        } catch (e) {
            desktopContext = ({
                "protocol": 1,
                "available": false,
                "locked": false,
                "fullscreen": false,
                "idle": "unknown",
                "workspace": 0,
                "monitor": "",
                "platform": null
            })
            reportDesktopContextError("Desktop context is unavailable.")
        }
    }

    function reportDesktopContextError(text) {
        desktopContextError = text
        const now = Date.now()
        if (now - lastDesktopContextErrorAt >= 60000) {
            console.warn(text)
            lastDesktopContextErrorAt = now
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
        if (["feed", "treat", "pet", "play", "fetch", "walk", "train", "room", "clean", "medicine", "sleep", "wake"].indexOf(actionName) < 0 || action.running)
            return false
        care([actionName])
        return true
    }

    function requestNotifications(enabled) {
        if (action.running) return false
        care(["notifications", enabled ? "on" : "off"])
        return true
    }

    function requestTreat(snack) {
        if (action.running) return false
        care(snack ? ["treat", snack] : ["treat"])
        if (pet && pet.kind === "pet" && !pet.sleeping && pet.settings?.roaming) desktopTreat()
        return true
    }

    function requestRoaming(mode) {
        if (["on", "off", "toggle"].indexOf(mode) < 0 || action.running) return false
        care(["roam", mode])
        return true
    }

    function requestRoamFamily(mode) {
        if (["on", "off", "toggle"].indexOf(mode) < 0 || action.running) return false
        care(["roam-family", mode])
        return true
    }

    function requestHouseSelection(houseId) {
        if (action.running || !houseId) return false
        care(["select-house", houseId])
        return true
    }

    function requestHouseUnlock(houseId) {
        if (action.running || !houseId) return false
        care(["unlock-house", houseId])
        return true
    }

    function requestMovePet(houseId) {
        if (action.running || !houseId) return false
        care(["move-pet", houseId])
        return true
    }

    function requestBreed() {
        if (action.running) return false
        care(["breed"])
        return true
    }

    function requestRename(newName) {
        if (action.running || !newName || !newName.trim()) return false
        care(["name", newName.trim()])
        return true
    }

    function requestStartPet(species, startName) {
        if (action.running || !species) return false
        const finalName = (startName && startName.trim()) ? startName.trim() : "Biscuit"
        care(["start", species, finalName])
        return true
    }

    function requestDesktopToss() {
        if (!pet || pet.kind !== "pet" || pet.sleeping) return false
        if (pet.settings?.roaming && desktopContext) {
            if (desktopContext.fullscreen) {
                feedback = "Desktop strolling pauses in fullscreen."
                feedbackTimer.restart()
                return false
            }
            if (!desktopContext.available && !desktopContextStream.running) {
                feedback = "Desktop strolling is unavailable right now."
                feedbackTimer.restart()
                return false
            }
        }
        if (!pet.settings?.roaming && !action.running) care(["roam", "on"])
        desktopToss(pet.inventory?.selected ?? "ball")
        return true
    }

    function requestDesktopTreat() {
        if (!pet || pet.kind !== "pet" || pet.sleeping) return false
        if (!pet.settings?.roaming && !action.running) care(["roam", "on"])
        desktopTreat()
        return true
    }

    function requestInventory(actionName, item) {
        if (["buy", "select"].indexOf(actionName) < 0 || action.running) return false
        care([actionName, item])
        return true
    }

    function requestPetSelection(petId) {
        if (action.running) return false
        care(["select-pet", petId])
        return true
    }

    function requestAdoption(species) {
        if (action.running) return false
        care(["adopt", species])
        return true
    }

    function requestHatch(name) {
        if (action.running || !name.trim()) return false
        care(["hatch", name.trim()])
        return true
    }

    function requestCheckIn() {
        if (action.running) return false
        care(["check-in"])
        return true
    }

    IpcHandler {
        target: "omapet"
        function care(actionName: string): string {
            return root.requestCare(actionName) ? "started" : "unavailable"
        }
        function treat(snack: string): string {
            return root.requestTreat(snack) ? "started" : "unavailable"
        }
        function notifications(enabled: bool): string {
            return root.requestNotifications(enabled) ? "started" : "unavailable"
        }
        function roam(mode: string): string {
            return root.requestRoaming(mode) ? "started" : "unavailable"
        }
        function roamFamily(mode: string): string {
            return root.requestRoamFamily(mode) ? "started" : "unavailable"
        }
        function selectHouse(houseId: string): string {
            return root.requestHouseSelection(houseId) ? "started" : "unavailable"
        }
        function unlockHouse(houseId: string): string {
            return root.requestHouseUnlock(houseId) ? "started" : "unavailable"
        }
        function movePet(houseId: string): string {
            return root.requestMovePet(houseId) ? "started" : "unavailable"
        }
        function breed(): string {
            return root.requestBreed() ? "started" : "unavailable"
        }
        function rename(newName: string): string {
            return root.requestRename(newName) ? "started" : "unavailable"
        }
        function startPet(species: string, startName: string): string {
            return root.requestStartPet(species, startName) ? "started" : "unavailable"
        }
        function toss(): string {
            return root.requestDesktopToss() ? "started" : "unavailable"
        }
        function dropTreat(): string {
            return root.requestDesktopTreat() ? "started" : "unavailable"
        }
        function buy(item: string): string {
            return root.requestInventory("buy", item) ? "started" : "unavailable"
        }
        function select(item: string): string {
            return root.requestInventory("select", item) ? "started" : "unavailable"
        }
        function selectPet(petId: string): string {
            return root.requestPetSelection(petId) ? "started" : "unavailable"
        }
        function adopt(species: string): string {
            return root.requestAdoption(species) ? "started" : "unavailable"
        }
        function hatch(name: string): string {
            return root.requestHatch(name) ? "started" : "unavailable"
        }
        function checkIn(): string {
            return root.requestCheckIn() ? "started" : "unavailable"
        }
    }

    Process {
        id: stream
        command: root.commandPrefix.concat(["stream"])
        running: true
        stdout: SplitParser { onRead: data => root.accept(data, false) }
        stderr: StdioCollector { onStreamFinished: if (text.trim()) root.streamError = text.trim() }
        onExited: (code, status) => {
            if (code !== 0) root.streamError = "Omapet service stopped. Your save has been kept."
            retry.restart()
        }
    }
    Timer { id: retry; interval: 10000; onTriggered: stream.running = true }

    Process {
        id: desktopContextStream
        command: [root.desktopContextExecutable, "--stream"]
        running: root.roamingNeeded
        stdout: SplitParser { onRead: data => root.acceptDesktopContext(data) }
        stderr: SplitParser { onRead: data => root.reportDesktopContextError(data.trim()) }
        onExited: if (root.roamingNeeded) desktopContextRetry.restart()
    }
    Timer {
        id: desktopContextRetry
        interval: 10000
        onTriggered: if (root.roamingNeeded) desktopContextStream.running = true
    }
    onRoamingNeededChanged: {
        if (!roamingNeeded) desktopContextRetry.stop()
    }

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
                    root.actionError = "Omapet action could not start. Your save has been kept."
                root.awaitingAction = false
            }
        }
        onExited: (code, status) => {
            if (code !== 0 && !root.actionError) root.actionError = "Omapet action failed. Your save has been kept."
        }
    }
    Timer { id: feedbackTimer; interval: 8000; onTriggered: root.feedback = "" }
}
