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
const dog = asset("Dog"), coat = asset("Coat"), props = asset("Props"), room = asset("Room"), furniture = asset("Furniture")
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
            for (const [color, x, y, width, height] of props.rectangles(mood, frame, true, detailed, "#ffffff", "#e7b86e")) {
                assert.match(color, /^#[0-9a-f]{6}$/)
                assert(x >= 0 && y >= 0 && x + width <= size && y + height <= size,
                    `${mood}/${frame}/${size}: ${x},${y},${width},${height}`)
            }
        }
    }
}
for (const mood of ["idle", "sleep", "sleepy", "fetch", "walk", "happy", "trick", "sick", "dirty", "hungry", "eat", "play", "attention", "sad"]) {
    for (let frame = 0; frame < 12; frame++) {
        for (const [color, x, y, width, height] of props.rectangles(mood, frame, false, false, "#ffffff", "#e7b86e")) {
            assert.match(color, /^#[0-9a-f]{6}$/)
            assert(x >= 0 && y >= 0 && x + width <= 16 && y + height <= 16,
                `blob ${mood}/${frame}: ${x},${y},${width},${height}`)
        }
    }
}
for (const palette of Object.values(coat.palettes)) {
    for (const pattern of ["classic", "solid", "saddle", "speckled"])
        assert.equal(coat.colorFor("W", 8, 8, palette, pattern, "dog"), palette.marking)
}
const trickProps = ["inspect", "snuggle", "spin"].map(trick =>
    props.rectangles("trick", 0, true, true, "#ffffff", "#e7b86e", "ball", trick))
assert.notDeepEqual(trickProps[0], trickProps[1])
assert.notDeepEqual(trickProps[1], trickProps[2])
for (const [id, price] of [["cushion", 2], ["shelf", 3], ["stool", 4]]) {
    assert.equal(furniture.infoFor(id).price, price)
    assert.equal(typeof furniture.infoFor(id).label, "string")
}
for (const toy of ["ball", "rope", "bell"]) {
    for (const prop of props.rectangles("fetch", 0, true, true, "#ffffff", "#e7b86e", toy, "")) {
        assert(prop[1] >= 0 && prop[2] >= 0 && prop[1] + prop[3] <= 24 && prop[2] + prop[4] <= 24,
            `${toy}: ${prop[1]},${prop[2]},${prop[3]},${prop[4]}`)
    }
}
function colorDistance(a, b) {
    return [1, 3, 5].reduce((total, index) => total + Math.abs(parseInt(a.slice(index, index + 2), 16) - parseInt(b.slice(index, index + 2), 16)), 0)
}
const bowl = props.rectangles("eat", 0, true, true, "#ffffff", "#e7b86e")
for (const style of Object.values(room.styles)) {
    assert(colorDistance(bowl[0][0], style.floor) >= 100, `bowl rim contrasts with ${style.label} floor`)
    assert(colorDistance(bowl[2][0], style.floor) >= 100, `bowl food contrasts with ${style.label} floor`)
}
assert.notDeepEqual(dog.pixels("idle", 0, true), dog.pixels("sleep", 0, true))
assert.notDeepEqual(dog.pixels("walk", 0, true), dog.pixels("walk", 1, true))
console.log("Sprite grids, palette roles, and all dog animation and overlay bounds passed.")
