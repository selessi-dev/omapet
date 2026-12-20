// Multi-species art & animation verifier (Node is a dev-only runner, not a runtime dependency).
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

const coat = asset("Coat"), props = asset("Props"), room = asset("Room"), toys = asset("Toys")
const speciesList = [
    ["dog", "Dog"],
    ["labrador", "Labrador"],
    ["golden", "Golden"],
    ["poodle", "Poodle"],
    ["pug", "Pug"],
    ["cat", "Cat"]
]

const moods = ["idle", "sleep", "sleepy", "fetch", "walk", "happy", "trick", "sick", "dirty", "hungry", "eat", "play", "attention", "sad"]
const tricks = ["", "inspect", "snuggle", "spin"]
const patterns = ["classic", "solid", "saddle", "speckled", "tabby", "calico", "tuxedo"]

for (const [speciesId, assetName] of speciesList) {
    const mod = asset(assetName)
    for (const [name, size] of [
        ["body", 16], ["sitCompact", 16], ["playBowCompact", 16], ["asleep", 16],
        ["portrait", 24], ["portraitSit", 24], ["portraitPlayBow", 24], ["portraitEat", 24], ["portraitAsleep", 24]
    ]) {
        assert.equal(mod[name].length, size, `${speciesId}.${name}`)
        mod[name].forEach((row, y) => {
            assert.equal(row.length, size, `${speciesId}.${name} row ${y}`)
            assert.match(row, /^[.OIGHBSDWMCYP]+$/, `${speciesId}.${name} row ${y}`)
        })
    }

    const paletteIds = ["classic", "honey", "cocoa", "silver", "obsidian", "cream", "ginger", "siamese"]
    for (const detailed of [false, true]) {
        const size = detailed ? 24 : 16
        for (const mood of moods) {
            const activeTricks = mood === "trick" ? tricks : [""]
            for (const trick of activeTricks) {
                for (let frame = 0; frame < 12; frame++) {
                    const pixels = mod.pixels(mood, frame, detailed, trick)
                    assert(pixels.length > 0, `empty pixels for ${speciesId}/${mood}/${frame}/${size}`)
                    for (const [x, y, role] of pixels) {
                        assert(x >= 0 && x < size && y >= 0 && y < size, `${speciesId}/${mood}/${trick}/${frame}/${size}: ${x},${y}`)
                        for (const paletteId of paletteIds) {
                            const palette = coat.paletteFor(speciesId, { palette: paletteId, pattern: "classic" })
                            for (const pattern of patterns) {
                                const hex = coat.colorFor(role, Math.floor(x * 16 / size), Math.floor(y * 16 / size), palette, pattern, speciesId)
                                assert.match(hex, /^#[0-9a-f]{6}$/, `${speciesId} ${paletteId}/${pattern} ${role} -> ${hex}`)
                            }
                        }
                    }
                }
            }
        }
    }

    // Verify dynamic arbitrary hex coat generation works for every species
    const randomPalette = coat.paletteFor(speciesId, { color: "#c26a8b", marking: "#fff5e4" })
    assert.match(coat.colorFor("B", 8, 8, randomPalette, "classic", speciesId), /^#[0-9a-f]{6}$/)
    assert.match(coat.colorFor("H", 8, 8, randomPalette, "classic", speciesId), /^#[0-9a-f]{6}$/)
    assert.match(coat.colorFor("D", 8, 8, randomPalette, "tabby", speciesId), /^#[0-9a-f]{6}$/)
    assert.equal(coat.colorFor("W", 8, 8, randomPalette, "classic", speciesId), "#fff5e4")

    // Distinct poses and real animations per species
    assert.notDeepEqual(mod.pixels("idle", 0, true), mod.pixels("sleep", 0, true), `${speciesId} sleep differs`)
    assert.notDeepEqual(mod.pixels("idle", 0, true), mod.pixels("happy", 0, true), `${speciesId} happy differs`)
    assert.notDeepEqual(mod.pixels("idle", 0, true), mod.pixels("play", 0, true), `${speciesId} play differs`)
    assert.notDeepEqual(mod.pixels("idle", 0, true), mod.pixels("eat", 0, true), `${speciesId} eat differs`)
    assert.notDeepEqual(mod.pixels("walk", 0, true), mod.pixels("walk", 1, true), `${speciesId} walk frame 0!=1`)
    assert.notDeepEqual(mod.pixels("walk", 1, true), mod.pixels("walk", 2, true), `${speciesId} walk frame 1!=2`)
    assert.notDeepEqual(mod.pixels("trick", 0, true, "spin"), mod.pixels("trick", 2, true, "spin"), `${speciesId} spin flips`)
}

// Props bounds across animal & legacy blob renderers
for (const detailed of [false, true]) {
    const size = detailed ? 24 : 16
    for (const mood of moods) {
        for (const trick of (mood === "trick" ? tricks : [""])) {
            for (let frame = 0; frame < 12; frame++) {
                for (const toy of Object.keys(toys.toys)) {
                    for (const [color, x, y, width, height] of props.rectangles(mood, frame, true, detailed, "#f7efe0", "#dca45c", toy, trick)) {
                        assert.match(color, /^#[0-9a-f]{6}$/)
                        assert(x >= 0 && y >= 0 && x + width <= size && y + height <= size,
                            `prop ${mood}/${toy}/${trick}/${frame}/${size}: ${x},${y},${width},${height}`)
                    }
                }
            }
        }
    }
}
for (const mood of moods) {
    for (let frame = 0; frame < 12; frame++) {
        for (const [color, x, y, width, height] of props.rectangles(mood, frame, false, false, "#f7efe0", "#e7b86e", "ball", "")) {
            assert.match(color, /^#[0-9a-f]{6}$/)
            assert(x >= 0 && y >= 0 && x + width <= 16 && y + height <= 16,
                `blob ${mood}/${frame}: ${x},${y},${width},${height}`)
        }
    }
}

for (const [id, price] of [["ball", 0], ["rope", 2], ["bell", 3], ["feather", 2], ["squeaky", 3], ["yarn", 4]]) {
    assert.equal(toys.infoFor(id).price, price)
    assert.equal(typeof toys.infoFor(id).label, "string")
    if (id !== "ball")
        assert.notDeepEqual(props.rectangles("play", 0, true, false, "", "", id),
            props.rectangles("play", 0, true, false, "", "", "ball"), `${id} has its own prop`)
}

function colorDistance(a, b) {
    return [1, 3, 5].reduce((total, index) => total + Math.abs(parseInt(a.slice(index, index + 2), 16) - parseInt(b.slice(index, index + 2), 16)), 0)
}
const bowl = props.rectangles("eat", 0, true, true, "#f7efe0", "#dca45c")
for (const themeName of ["cottage", "cabin", "garden", "loft"]) {
    for (const styleName of ["sunny", "cozy", "night"]) {
        const style = room.styleFor({ style: styleName }, themeName)
        assert.match(style.wall, /^#[0-9a-f]{6}$/)
        assert.match(style.floor, /^#[0-9a-f]{6}$/)
        assert.match(style.rug, /^#[0-9a-f]{6}$/)
        assert.match(style.trim, /^#[0-9a-f]{6}$/)
        assert(Math.max(colorDistance(bowl[0][0], style.floor), colorDistance(bowl[1][0], style.floor)) >= 120,
            `bowl contrasts with ${themeName}/${styleName} floor`)
    }
}

for (const [hour, expected] of [[0, "night"], [5, "night"], [6, "sunny"], [12, "sunny"], [16, "sunny"], [17, "cozy"], [19, "cozy"], [20, "night"], [23, "night"]]) {
    assert.equal(room.lightingForHour(hour), expected, `lightingForHour(${hour})`)
    assert.equal(room.styleForTime(new Date(2026, 0, 1, hour), "loft").label, expected[0].toUpperCase() + expected.slice(1), `styleForTime(${hour})`)
}
for (const themeName of ["cottage", "cabin", "garden", "loft"]) {
    assert.equal(room.styleForTime(new Date(2026, 0, 1, 9), themeName), room.styleFor({ style: "sunny" }, themeName))
    assert.equal(room.styleForTime(new Date(2026, 0, 1, 18), themeName), room.styleFor({ style: "cozy" }, themeName))
    assert.equal(room.styleForTime(new Date(2026, 0, 1, 22), themeName), room.styleFor({ style: "night" }, themeName))
}

console.log(`All ${speciesList.length} species grids, randomized coat palettes/patterns, poses, and prop bounds passed.`)
