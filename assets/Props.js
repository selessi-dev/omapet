// Semantic overlay props shared by compact (16x16) and detailed (24x24) renderers.
// Every prop stays strictly within [0, grid) and uses contrasting, theme-friendly colors.
.pragma library

// Six-pixel miniatures shared by the pet sprites and desktop toss surface.
// Feather: mint plume on a wooden wand. Plush: Biscuit's classic coat.
// Yarn: rose heart colors, with a loose strand trailing to the right.
var miniatures = {
    feather: [
        ["#7fc4b7", 4, 0, 2, 2], ["#5a9c91", 3, 1, 2, 2],
        ["#d8f3ee", 4, 1, 1, 1], ["#7fc4b7", 2, 2, 2, 2],
        ["#a86e42", 1, 4, 2, 1], ["#a86e42", 0, 5, 2, 1]
    ],
    squeaky: [
        ["#8a532c", 0, 0, 2, 2], ["#8a532c", 4, 0, 2, 2],
        ["#c6874b", 0, 2, 6, 2], ["#e2aa6f", 1, 1, 4, 4],
        ["#241b1c", 1, 2, 1, 1], ["#241b1c", 4, 2, 1, 1],
        ["#f7efe0", 2, 3, 2, 1], ["#8a532c", 2, 4, 2, 1]
    ],
    yarn: [
        ["#e86d8a", 1, 0, 3, 5], ["#e86d8a", 0, 1, 5, 3],
        ["#ffd5df", 1, 1, 2, 1], ["#f492a8", 0, 2, 2, 1],
        ["#f492a8", 2, 3, 2, 1], ["#e86d8a", 4, 4, 2, 1]
    ]
}

function rectangles(mood, frame, dog, detailed, marking, fur, toy, trick) {
    const grid = detailed ? 24 : 16
    const f = ((frame % 12) + 12) % 12
    const props = []
    function add(color, x, y, width, height) { props.push([color, x, y, width, height]) }

    // Sick: gentle forehead compress + thermometer cue (clear, readable, never covers the face)
    if (dog && mood === "sick") {
        if (detailed) {
            // Cool blue-white forehead compress tucked neatly over the brow
            add("#d9eef7", 5, 5, 5, 2)
            add("#88c4df", 6, 5, 3, 1)
            // Small red-tipped thermometer peeking from the muzzle
            add("#f4f6f8", 0, 12, 3, 1)
            add("#d94f47", 0, 12, 1, 1)
        } else {
            add("#d9eef7", 3, 2, 4, 1)
            add("#d94f47", 0, 7, 2, 1)
        }
    }

    // Dirty: mud specks + floating dust/soap cues
    if (mood === "dirty") {
        add("#7a5c3e", detailed ? 9 : 5, detailed ? 18 : 11, 2, 2)
        add("#7a5c3e", detailed ? 16 : 10, detailed ? 16 : 10, 2, 1)
        const lift = f % 4 < 2 ? 0 : -1
        add("#a7d8de", grid - 4, 2 + lift, 2, 2)
        add("#ffffff", grid - 4, 2 + lift, 1, 1)
    }

    // Sleep / sleepy: proper diagonal Z (never an 'I'!) drifting gently upward
    if (mood === "sleep" || mood === "sleepy") {
        const zColor = dog ? marking : fur
        const drift = f % 6 < 3 ? 0 : -1
        const zx = grid - 5
        const zy = detailed ? (4 + drift) : (1 + drift)
        add(zColor, zx, zy, 4, 1)
        add(zColor, zx + 2, zy + 1, 1, 1)
        add(zColor, zx + 1, zy + 2, 1, 1)
        add(zColor, zx, zy + 3, 4, 1)
        if (detailed && f % 6 >= 2) {
            // Second smaller rising 'z'
            const sx = grid - 9
            const sy = 8 + drift
            add(zColor, sx, sy, 3, 1)
            add(zColor, sx + 1, sy + 1, 1, 1)
            add(zColor, sx, sy + 2, 3, 1)
        }
    }

    // Happy: rising shaded pink heart
    if (mood === "happy") {
        const lift = f % 4 < 2 ? 0 : -1
        const hx = detailed ? 14 : 10
        const hy = 1 + lift
        add("#e86d8a", hx, hy, 2, 1)
        add("#e86d8a", hx + 3, hy, 2, 1)
        add("#f492a8", hx, hy + 1, 5, 1)
        add("#e86d8a", hx + 1, hy + 2, 3, 1)
        add("#e86d8a", hx + 2, hy + 3, 1, 1)
        if (detailed) add("#ffd5df", hx + 1, hy + 1, 1, 1)
    }

    // Walk: subtle animated grass blades beneath Biscuit's paws
    if (dog && mood === "walk") {
        const gx1 = (grid - 4 - (f % 4) * 2 + grid) % (grid - 3)
        const gx2 = (gx1 + (detailed ? 9 : 6)) % (grid - 2)
        add("#5f9449", gx1, grid - 2, 1, 2)
        add("#7eb863", gx1 + 1, grid - 1, 1, 1)
        add("#5f9449", gx2, grid - 2, 1, 2)
    }

    // Trick effects
    if (mood === "trick") {
        const pulse = f % 2
        if (trick === "inspect") {
            add("#f4d678", 1, detailed ? 10 : 5, 3, 1)
            add("#f4d678", 2, detailed ? 9 : 4, 1, 3)
            if (pulse) add("#ffffff", 2, detailed ? 10 : 5, 1, 1)
        } else if (trick === "snuggle") {
            const hy = (detailed ? 3 : 1) + (pulse ? -1 : 0)
            add("#f28ca0", detailed ? 14 : 9, hy, 2, 1)
            add("#f28ca0", detailed ? 17 : 12, hy, 2, 1)
            add("#f28ca0", detailed ? 15 : 10, hy + 1, 3, 1)
            add("#f28ca0", detailed ? 16 : 11, hy + 2, 1, 1)
        } else {
            // Spin celebration sparkles
            const offset = f % 3
            add("#f4d678", 2 + offset, 2, 1, 1)
            add("#ffffff", grid - 3 - offset, 3, 1, 1)
            add("#f4d678", Math.floor(grid / 2), 1 + (pulse ? 1 : 0), 1, 1)
        }
    }

    // Toys: shaded round ball with bounce arc, twisted rope, shiny jingling bell
    if (mood === "play" || mood === "fetch" || mood === "attention") {
        const activeToy = mood === "attention" ? "ball" : (toy || "ball")
        if (activeToy === "rope") {
            const rx = mood === "fetch" ? [1, Math.floor(grid / 2) - 2, grid - 6][f % 3] : (f % 2 ? 1 : 2)
            const ry = grid - 3 - (mood === "fetch" && f % 3 === 1 ? 2 : 0)
            add("#a86e42", rx, ry, 5, 2)
            add("#f2d57c", rx + 1, ry, 3, 1)
            add("#f7efe0", rx, ry, 1, 1)
            add("#f7efe0", rx + 4, ry + 1, 1, 1)
        } else if (activeToy === "bell") {
            const bx = mood === "fetch" ? [1, Math.floor(grid / 2) - 1, grid - 4][f % 3] : (f % 2 ? 1 : 2)
            const by = grid - 4 - (f % 2)
            add("#d9ab3f", bx, by + 1, 3, 2)
            add("#f7df81", bx + 1, by, 1, 2)
            add("#7a5c3e", bx + 1, by + 3, 1, 1)
        } else if (miniatures[activeToy]) {
            const x = mood === "fetch" ? [0, Math.floor(grid / 2) - 3, grid - 6][f % 3] : f % 2
            const y = grid - 6 - (mood === "fetch" && f % 3 === 1 ? 2 : 0)
            for (const [color, dx, dy, width, height] of miniatures[activeToy])
                add(color, x + dx, y + dy, width, height)
        } else {
            // Shaded round tennis/play ball bouncing cleanly in front of Biscuit!
            const bx = mood === "fetch" ? [0, 3, 1][f % 3] : (f % 2 ? 0 : 1)
            const bounce = [0, 3, 1, 0][f % 4]
            const by = grid - 4 - bounce
            add("#5a9c91", bx, by + 1, 4, 2)
            add("#7fc4b7", bx + 1, by, 2, 4)
            add("#d8f3ee", bx + 1, by + 1, 1, 1)
        }
    }

    // Eat / Hungry: shaded pet bowl with crisp rim (full kibble mound on eat, empty on hungry)
    if (mood === "eat" || mood === "hungry") {
        const bowlX = dog ? 0 : 5
        const bowlY = grid - 4
        // Contrasting rim + bowl body (keeps strong contrast against sunny/cozy/night hearth floors)
        add("#2c2530", bowlX, bowlY + 1, 6, 3)
        add("#f2df9b", bowlX + 1, bowlY + 1, 4, 2)
        add("#d97550", bowlX + 1, bowlY + 2, 4, 1)
        if (mood === "eat") {
            // Kibble mound + tiny animated flying crumb!
            add("#8c5230", bowlX + 1, bowlY, 4, 1)
            add("#f0d27a", bowlX + 2, bowlY, 2, 1)
            if (f % 2 === 1) add("#f0d27a", bowlX + 2, bowlY - 2, 1, 1)
        } else {
            // Empty bowl interior + subtle hungry attention dot above
            add("#5b4a42", bowlX + 1, bowlY + 1, 4, 1)
            if (f % 4 < 2) add("#f2df9b", bowlX + 2, bowlY - 2, 1, 1)
        }
    }

    return props
}
