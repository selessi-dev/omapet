// Optional art check, using Node only as a development JS runner (not a dependency).
const assert = require("node:assert/strict")
const fs = require("node:fs")
const vm = require("node:vm")
const path = require("node:path")
function asset(name) {
    const context = vm.createContext({})
    vm.runInContext(fs.readFileSync(path.join(__dirname, "../assets", name + ".js"), "utf8")
        .replace(/^\.pragma library$/m, ""), context)
    return context
}
const dog = asset("Dog"), coat = asset("Coat")
for (const [name, size] of [["body", 16], ["asleep", 16], ["portrait", 24], ["portraitAsleep", 24]]) {
    assert.equal(dog[name].length, size, name)
    dog[name].forEach((row, y) => {
        assert.equal(row.length, size, `${name} row ${y}`)
        assert.match(row, /^[.BSWMOI]+$/)
    })
}
for (const detailed of [false, true]) {
    const size = detailed ? 24 : 16
    for (const mood of ["idle", "sleep", "sleepy", "fetch", "walk", "happy", "trick", "sick", "dirty", "hungry", "eat", "play", "attention", "sad"]) {
        for (let frame = 0; frame < 12; frame++) {
            const dx = mood === "trick" ? [-1, 0, 1][frame % 3]
                : mood === "fetch" ? frame % 2 : mood === "walk" && frame % 4 >= 2 ? 1 : 0
            const dy = mood === "sleep" ? (frame % 6 < 3 ? 0 : 1) : (frame % 4 < 2 ? -1 : 0)
            for (const [x, y, role] of dog.pixels(mood, frame, detailed)) {
                assert(x + dx >= 0 && x + dx < size && y + dy >= 0 && y + dy < size, `${mood}/${frame}/${size}: ${x},${y}`)
                for (const palette of Object.values(coat.palettes)) {
                    for (const pattern of ["classic", "solid", "saddle", "speckled"]) {
                        assert.match(coat.colorFor(role, x, y, palette, pattern, "dog"), /^#[0-9a-f]{6}$/)
                    }
                }
            }
        }
    }
}
for (const palette of Object.values(coat.palettes)) {
    for (const pattern of ["classic", "solid", "saddle", "speckled"])
        assert.equal(coat.colorFor("W", 8, 8, palette, pattern, "dog"), palette.marking)
}
assert.notDeepEqual(dog.pixels("idle", 0, true), dog.pixels("sleep", 0, true))
assert.notDeepEqual(dog.pixels("walk", 0, true), dog.pixels("walk", 1, true))
console.log("Sprite grids, palette roles, and all dog animation-frame bounds passed.")
