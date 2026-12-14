// Original pixel-art beagle (Biscuit), facing left by default.
// Compact 16x16 bar art and detailed 24x24 panel/roaming art share expressive beagle anatomy:
// velvety floppy ears, white muzzle/blaze, red collar + gold tag, tricolor saddle, white socks & flag tail.
.pragma library

// --- Compact 16x16 bar sprites (fills rows 2..14 for crisp bar readability) ---

var body = [
    "................",
    "................",
    "...OOOOO........",
    "..OHHBBSSO......",
    "..OBMBBSSSO.....",
    ".OOBIBBSSSO.....",
    "OIMMBBBSSSO.....",
    ".OOMMWCCSSOOOO..",
    "..OOOWCBBDDDDBO.",
    "....OWWBBDDDDBO.",
    "....OWWWBBBBBO..",
    ".....OOWWBBBO...",
    ".....OBO.OBO....",
    ".....OWO.OWO....",
    ".....OOO.OOO....",
    "................"
]

var sitCompact = [
    "................",
    "....OOOOO.......",
    "...OHHBBSSO.....",
    "...OBMBBSSSO....",
    "..OOBIBBSSSO....",
    ".OIMMBBBSSSO....",
    "..OOMPWCCSSO....",
    "...OOOWCBBBO....",
    ".....OWWDDDBO...",
    ".....OWWDDDBO...",
    ".....OWWBBBBO...",
    ".....OBOOBBBO...",
    ".....OWOOWWWO...",
    ".....OOOOOOOO...",
    "................",
    "................"
]

var playBowCompact = [
    "................",
    "................",
    "................",
    "................",
    ".........OOOO...",
    "...OOOOOODDDDO..",
    "..OHHBBSSDDDDBO.",
    "..OBMBBSSBBBBBO.",
    ".OOBIBBSSBBBBBO.",
    "OIMMBBBSSWBBBO..",
    ".OOMMWCCWWBBO...",
    "..OOOWWOOOBO....",
    "..OOWWOO.OWO....",
    "..OOOOO..OOO....",
    "................",
    "................"
]

var asleep = [
    "................",
    "................",
    "................",
    "................",
    "................",
    "................",
    "................",
    ".....OOOOOOO....",
    "...OOBDDDDDBO...",
    "..OHBDDDDDDDBO..",
    ".OOBSSBBBBBBBO..",
    "OIMISSSBBBBWWO..",
    ".OOMMMWWBBWWWO..",
    "..OOOOOOOOOOO...",
    "................",
    "................"
]

// --- Detailed 24x24 popup & roaming sprites ---

var portrait = [
    "........................",
    "........................",
    "........................",
    "........................",
    ".....OOOOOO.............",
    "....OHHHHBBBO...........",
    "...OHHBBBBBSSO..........",
    "...OBBMBBBBSSSO.........",
    "..OOBGIBBBBSSSO.........",
    ".OIIMIIBBBBSSSSO........",
    ".OIIMMMMBBBSSSSO........",
    "..OOMMMMWBBSSSSOO.......",
    "...OOOOOWCCSSSSOBBBBO...",
    "......OOWCYCOOBDDDDDBO..",
    ".......OWWCCBBDDDDDDDBO.",
    ".......OWWWBBBDDDDDDBBO.",
    ".......OWWWWBBBBBBBBBO..",
    ".......OOWWWWWBBBBBBBO..",
    ".......OBBOOSO.OSOBBO...",
    ".......OBBOOSO.OSOBBO...",
    ".......OWWOOWO.OWOWWO...",
    ".......OOOOOOO.OOOOOO...",
    "........................",
    "........................"
]

var portraitSit = [
    "........................",
    "........................",
    "......OOOOOO............",
    ".....OHHHHBBBO..........",
    "....OHHBBBBBSSO.........",
    "....OBBMBBBBSSSO........",
    "...OOBGIBBBBSSSO........",
    "..OIIMIIBBBBSSSSO.......",
    "..OIIMMMMBBBSSSSO.......",
    "...OOMMPWBBBSSSSO.......",
    "....OOOPWCCSSSSOO.......",
    "......OOWCYCOBBBO.......",
    ".......OWWCCBDDDBO......",
    ".......OWWWBDDDDDBO.....",
    ".......OWWWBDDDDDBBO....",
    ".......OWWWWBBBBBBO.....",
    ".......OWWWWBBBBBBBO....",
    ".......OBBOOWWBBBBBO....",
    ".......OBBOOWWOBBBBO....",
    ".......OWWOOWOOWWWBO....",
    ".......OOOOOOOOOOOOO....",
    "........................",
    "........................",
    "........................"
]

var portraitPlayBow = [
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
    "..............OOOOO.....",
    "....OOOOOO...ODDDDDO....",
    "...OHHHHBBBOODDDDDDBO...",
    "..OHHBBBBBSSODDDDDDBBO..",
    "..OBBMBBBBSSSDDDDDDBBO..",
    ".OOBGIBBBBSSBBBBBBBBO...",
    "OIIMIIBBBBSSBBBBBBBBO...",
    "OIIMMMMBBBSSWWBBBBBO....",
    ".OOMMMMWCCSSWWBBBBO.....",
    "..OOOOOWCYCWWOBBBO......",
    "....OOOWWWWOOOBBO.......",
    "...OOWWWOOOO.OBBO.......",
    "..OOWWOOO....OWWO.......",
    "..OOOOO......OOOO.......",
    "........................",
    "........................",
    "........................"
]

var portraitEat = [
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
    "..........OOOOOO........",
    "....OOOOOODDDDDDBO......",
    "...OHHBBSSDDDDDDDBO.....",
    "..OHHBBBSSSDDDDDDBBO....",
    "..OBBMBBSSBBBBBBBBBO....",
    ".OOBGIBBSSWWBBBBBBBO....",
    ".OIIMIIBSSWWBBBBBBBO....",
    ".OIIMMMBSSWWBBBBBO......",
    "..OOMMMWCCOWOBBBO.......",
    "...OOOOOWCOWOBBO........",
    "......OOBBO.OBBO........",
    "......OOWWO.OWWO........",
    "......OOOOO.OOOO........",
    "........................",
    "........................",
    "........................"
]

var portraitAsleep = [
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
    ".........OOOOOOOO.......",
    "......OOBDDDDDDDDBO.....",
    "....OOHBDDDDDDDDDDDBO...",
    "...OOBBBDDDDDDDDDDDBBO..",
    "..OOBBSSBDDDDDDDDDBBBO..",
    ".OOBBBSSSBDDDDDDBBBBBBO.",
    "OIIMBBSSSSBBBBBBBBWWWWO.",
    "OIIMIISSSSBBBBBBWWWWWO..",
    ".OOMMMMWWWBBBBBWWWWWO...",
    "..OOWWWWWWWBBBBWWOOO....",
    "...OOOOOOOOOOOOOOO......",
    "........................",
    "........................"
]

// Helper: stamp a 2D pixel grid into cells with optional x/y offset and horizontal flip
function addGrid(cells, rows, size, dx, dy, flipX) {
    for (let y = 0; y < size; y++) {
        const ty = y + dy
        if (ty < 0 || ty >= size) continue
        const row = rows[y]
        for (let x = 0; x < size; x++) {
            const role = row[x]
            if (role === ".") continue
            const sx = flipX ? (size - 1 - x) : x
            const tx = sx + dx
            if (tx >= 0 && tx < size) cells.push([tx, ty, role])
        }
    }
}

function setCell(cells, x, y, role, size, flipX) {
    const tx = flipX ? (size - 1 - x) : x
    if (tx >= 0 && tx < size && y >= 0 && y < size) cells.push([tx, y, role])
}

// Crisp white-tipped beagle "flag" tail
function addTail(cells, anchorX, anchorY, phase, detailed, size, flipX) {
    const poses = detailed ? [
        // High perked flag
        [[0, 0, "O"], [1, -1, "B"], [1, -2, "O"], [2, -2, "W"], [2, -3, "O"], [3, -3, "W"], [3, -2, "O"], [2, -1, "O"]],
        // Mid cheerful wag
        [[0, 0, "O"], [1, -1, "B"], [2, -1, "B"], [2, -2, "O"], [3, -2, "W"], [3, -1, "W"], [2, 0, "O"]],
        // Sweeping forward/high
        [[0, -1, "O"], [1, -2, "B"], [1, -3, "W"], [2, -3, "W"], [2, -2, "O"], [1, -1, "O"]],
        // Low relaxed wag
        [[0, 0, "O"], [1, 0, "B"], [2, 1, "W"], [3, 1, "W"], [2, 0, "O"]]
    ] : [
        [[0, 0, "B"], [1, -1, "W"], [1, -2, "W"]],
        [[0, 0, "B"], [1, 0, "W"], [2, -1, "W"]],
        [[0, -1, "B"], [0, -2, "W"], [1, -2, "W"]],
        [[0, 0, "B"], [1, 1, "W"]]
    ]
    const list = poses[phase % poses.length]
    for (const p of list) {
        setCell(cells, anchorX + p[0], anchorY + p[1], p[2], size, flipX)
    }
}

// 4-frame beagle gait legs for detailed 24x24 (replaces static legs on walk/fetch)
function addWalkLegs24(cells, stride, flipX) {
    const legFrames = [
        // 0: extended stride (front-near reaching forward seamlessly from shoulder, back-near pushing back)
        [
            [6, 17, "O"], [7, 17, "W"],
            [6, 18, "O"], [7, 18, "B"], [8, 18, "O"],
            [5, 19, "O"], [6, 19, "W"], [7, 19, "O"],
            [5, 20, "O"], [6, 20, "O"],
            [11, 18, "O"], [12, 18, "S"], [13, 18, "O"],
            [12, 19, "O"], [13, 19, "W"], [14, 19, "O"],
            [15, 18, "O"], [16, 18, "S"], [17, 18, "O"],
            [14, 19, "O"], [15, 19, "W"], [16, 19, "O"],
            [18, 18, "O"], [19, 18, "B"], [20, 18, "O"],
            [19, 19, "O"], [20, 19, "W"], [21, 19, "O"],
            [20, 20, "O"], [21, 20, "O"]
        ],
        // 1: contact planted
        [
            [7, 18, "O"], [8, 18, "B"], [9, 18, "B"], [10, 18, "O"],
            [7, 19, "O"], [8, 19, "B"], [9, 19, "B"], [10, 19, "O"],
            [7, 20, "O"], [8, 20, "W"], [9, 20, "W"], [10, 20, "O"],
            [8, 21, "O"], [9, 21, "O"],
            [11, 18, "S"], [12, 18, "O"], [11, 19, "W"], [12, 19, "O"],
            [15, 18, "O"], [16, 18, "S"], [15, 19, "O"], [16, 19, "W"],
            [17, 18, "O"], [18, 18, "B"], [19, 18, "B"], [20, 18, "O"],
            [17, 19, "O"], [18, 19, "B"], [19, 19, "B"], [20, 19, "O"],
            [17, 20, "O"], [18, 20, "W"], [19, 20, "W"], [20, 20, "O"],
            [18, 21, "O"], [19, 21, "O"]
        ],
        // 2: passing crossover (front-far forward, back-near forward)
        [
            [9, 18, "O"], [10, 18, "B"], [11, 18, "O"],
            [10, 19, "O"], [11, 19, "W"], [12, 19, "O"],
            [11, 20, "O"], [12, 20, "O"],
            [6, 18, "O"], [7, 18, "S"], [8, 18, "O"],
            [5, 19, "O"], [6, 19, "W"], [7, 19, "O"],
            [15, 18, "O"], [16, 18, "B"], [17, 18, "O"],
            [14, 19, "O"], [15, 19, "W"], [16, 19, "O"],
            [15, 20, "O"], [16, 20, "O"],
            [18, 18, "O"], [19, 18, "S"], [20, 18, "O"],
            [19, 19, "O"], [20, 19, "W"], [21, 19, "O"]
        ],
        // 3: lively trot lift
        [
            [6, 18, "O"], [7, 18, "B"], [8, 18, "O"],
            [6, 19, "O"], [7, 19, "W"], [8, 19, "O"],
            [10, 18, "O"], [11, 18, "S"], [12, 18, "O"],
            [10, 19, "O"], [11, 19, "W"], [12, 19, "O"],
            [16, 18, "O"], [17, 18, "S"], [18, 18, "O"],
            [16, 19, "O"], [17, 19, "W"], [18, 19, "O"],
            [18, 18, "O"], [19, 18, "B"], [20, 18, "O"],
            [18, 19, "O"], [19, 19, "W"], [20, 19, "O"]
        ]
    ]
    for (const p of legFrames[stride % 4]) {
        setCell(cells, p[0], p[1], p[2], 24, flipX)
    }
}

function pixels(mood, frame, detailed, trick) {
    const size = detailed ? 24 : 16
    const cells = []
    const f = ((frame % 12) + 12) % 12
    const sleeping = mood === "sleep"
    const sitting = mood === "happy" || (mood === "trick" && trick === "snuggle")
    const playBow = mood === "play" || mood === "attention"
    const eating = mood === "eat"
    const moving = mood === "walk" || mood === "fetch"
    const lowMood = mood === "sad" || mood === "sick"
    const spinFlip = mood === "trick" && trick === "spin" && (f % 4 === 2 || f % 4 === 3)

    if (sleeping) {
        const rows = detailed ? portraitAsleep : asleep
        const breath = f % 6 < 3 ? 0 : -1
        for (let y = 0; y < size; y++) {
            const row = rows[y]
            // Gentle breathing only lifts the upper back; bottom paws/belly stay grounded!
            const upperLimit = detailed ? 16 : 10
            const dy = (y <= upperLimit) ? breath : 0
            for (let x = 0; x < size; x++) {
                const role = row[x]
                if (role === ".") continue
                const ty = y + dy
                if (ty >= 0 && ty < size) cells.push([x, ty, role])
            }
        }
        return cells
    }

    if (sitting) {
        const rows = detailed ? portraitSit : sitCompact
        // Joyful head/chest breath without lifting seated paws off the floor
        const upperShift = (f % 4 < 2) ? 0 : -1
        const floorLine = detailed ? 17 : 11
        for (let y = 0; y < size; y++) {
            const dy = y < floorLine ? upperShift : 0
            const row = rows[y]
            for (let x = 0; x < size; x++) {
                const role = row[x]
                if (role === ".") continue
                const ty = y + dy
                if (ty >= 0 && ty < size) setCell(cells, x, ty, role, size, spinFlip)
            }
        }
        // Happy smiling closed eyes (`^`) and wagging pink tongue
        if (detailed) {
            setCell(cells, 5, 6 + upperShift, "B", size, spinFlip)
            setCell(cells, 6, 6 + upperShift, "B", size, spinFlip)
            setCell(cells, 5, 7 + upperShift, "I", size, spinFlip)
            setCell(cells, 6, 7 + upperShift, "I", size, spinFlip)
            // Panting tongue animates up/down
            if (f % 2 === 0) setCell(cells, 6, 11 + upperShift, "P", size, spinFlip)
            addTail(cells, 18, 17, f % 3, true, size, spinFlip)
        } else {
            setCell(cells, 5, 4 + upperShift, "S", size, spinFlip)
            addTail(cells, 12, 10, f % 3, false, size, spinFlip)
        }
        return cells
    }

    if (playBow) {
        const rows = detailed ? portraitPlayBow : playBowCompact
        const bounce = (f % 4 < 2) ? 0 : -1
        const floorLine = detailed ? 18 : 11
        for (let y = 0; y < size; y++) {
            const dy = y < floorLine ? bounce : 0
            const row = rows[y]
            for (let x = 0; x < size; x++) {
                const role = row[x]
                if (role === ".") continue
                const ty = y + dy
                if (ty >= 0 && ty < size) setCell(cells, x, ty, role, size, false)
            }
        }
        if (detailed) addTail(cells, 20, 10 + bounce, f % 3, true, size, false)
        else addTail(cells, 13, 6 + bounce, f % 3, false, size, false)
        return cells
    }

    if (eating && detailed) {
        const munch = f % 2
        for (let y = 0; y < size; y++) {
            const row = portraitEat[y]
            for (let x = 0; x < size; x++) {
                const role = row[x]
                if (role === ".") continue
                // Only dip the front head/ears during munch so the back outline never detaches!
                const dy = (x < 10 && y >= 9 && y < 18) ? munch : 0
                const ty = y + dy
                if (ty >= 0 && ty < size) cells.push([x, ty, role])
            }
        }
        addTail(cells, 19, 13, f % 3, true, size, false)
        return cells
    }

    // Standard standing / walking / fetching / trick / expressive moods
    const rows = detailed ? portrait : body
    const upperLine = detailed ? 18 : 12
    const stride = f % 4
    // Walk/fetch has subtle 1px bounce on lift frames; idle breathes gently with paws planted!
    const bodyBob = moving ? (stride === 3 ? -1 : 0) : (lowMood ? 1 : (f % 6 === 3 ? -1 : 0))
    const headDrop = (lowMood || mood === "hungry" || (mood === "trick" && trick === "inspect")) ? 1 : 0

    for (let y = 0; y < size; y++) {
        // On detailed walk/fetch, skip static legs so we draw true 4-frame stride legs!
        if (detailed && moving && y >= 18) continue
        const row = rows[y]
        for (let x = 0; x < size; x++) {
            let role = row[x]
            if (role === ".") continue
            let dy = 0
            if (y < upperLine) {
                dy = bodyBob
                // Lower head slightly when sad/sick/hungry/inspecting
                if (headDrop && x < (detailed ? 14 : 9) && y < (detailed ? 14 : 9)) dy += 1
            } else if (!detailed && moving && (stride === 0 || stride === 2)) {
                // Compact 16x16 alternating paw stride
                const shift = stride === 0 ? -1 : 1
                const nx = x + shift
                if (nx >= 0 && nx < size) setCell(cells, nx, y, role, size, spinFlip)
                continue
            }
            const ty = y + dy
            if (ty >= 0 && ty < size) setCell(cells, x, ty, role, size, spinFlip)
        }
    }

    if (detailed && moving) {
        addWalkLegs24(cells, stride, spinFlip)
    }

    // Tail posture reflects mood (low & slow when sad/sick, lively high wag when active!)
    if (detailed) {
        const tailPhase = lowMood ? 3 : (moving || mood === "trick" ? f % 3 : (f % 6 < 3 ? 0 : 1))
        addTail(cells, 20, 14 + (moving && stride === 3 ? -1 : 0), tailPhase, true, size, spinFlip)
    } else {
        const tailPhase = lowMood ? 3 : (f % 3)
        addTail(cells, 13, 8, tailPhase, false, size, spinFlip)
    }

    // Natural eye blink (idle frame 10, sleepy, or sick half-closed eyes)
    const blink = f === 10 || mood === "sleepy" || mood === "sick"
    if (blink) {
        const dy = bodyBob + headDrop
        if (detailed) {
            setCell(cells, 5, 8 + dy, "B", size, spinFlip)
            setCell(cells, 6, 8 + dy, "B", size, spinFlip)
            setCell(cells, 5, 9 + dy, "I", size, spinFlip)
            setCell(cells, 6, 9 + dy, "I", size, spinFlip)
        } else {
            setCell(cells, 4, 5 + bodyBob + headDrop, "S", size, spinFlip)
        }
    }

    return cells
}
