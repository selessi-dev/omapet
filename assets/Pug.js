.pragma library
// Original pixel-art pug, facing left by default.
// Compact 16x16 bar art and detailed 24x24 panel/roaming art capture unmistakable pug anatomy:
// big round head, flat wrinkled dark mask (M), velvety dark folded button ears (D),
// wide glossy eyes (G/I), chunky cobby barrel body, short sturdy legs, red collar + gold tag,
// derpy pink tongue on happy sit, and a tight cinnamon-roll curled tail perched on top of the rump.

// --- Compact 16x16 bar sprites (fills rows 2..14 for crisp bar readability) ---

var body = [
    "................",
    "................",
    "...OOOOOO.......",
    "..OHHBBBDO......",
    "..OHDBBBDDO.....",
    ".OOGIBBBDDO.....",
    ".OIMMMBBDO......",
    "..OMMMCCOOOO....",
    "...OOWCYBHHHBO..",
    "....OWWBBBBBBBO.",
    ".....OWWBBBBBO..",
    ".....OOBBSSBBO..",
    "......OBO.OBO...",
    "......OWO.OWO...",
    "......OOO.OOO...",
    "................"
]

var sitCompact = [
    "................",
    "................",
    "....OOOOOO......",
    "...OHHBBBDO.....",
    "...OHDBBBDDO....",
    "..OOGIBBBDDO....",
    "..OIMMMBBDO.....",
    "...OMPMCCOO.....",
    "....OOWCYBBO....",
    ".....OWWBBBBO...",
    ".....OWWBBBBBO..",
    ".....OWWBBBBBO..",
    ".....OBOOBBBBO..",
    ".....OWOOWWWBO..",
    ".....OOOOOOOOO..",
    "................"
]

var playBowCompact = [
    "................",
    "................",
    "................",
    "................",
    "................",
    ".........OOOO...",
    "...OOOOOOBBBBO..",
    "..OHHBBDBHBBBBO.",
    "..OHDBBDDBBBBBO.",
    ".OOGIBBDDBBBBBO.",
    ".OIMMMBBDWBBBO..",
    "..OMMMCCWWBBO...",
    "...OOWWOOOBO....",
    "..OOWWOO.OWO....",
    "..OOOOO..OOO....",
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
    "...OOBHHBBBBO...",
    "..OHBBDDBBBBBO..",
    ".OOBBBDDBBBBBBO.",
    ".OIMIMBBBBOBBBO.",
    "..OMMMWWBBBBBO..",
    "...OOWWWWWBBO...",
    "....OOOOOOOO....",
    "................"
]

// --- Detailed 24x24 popup & roaming sprites ---

var portrait = [
    "........................",
    "........................",
    "........................",
    "........................",
    ".....OOOOOO.............",
    "....OHHHHBBDO...........",
    "...OHHDDDBBDDO..........",
    "...OBBGIBBDDDO..........",
    "..OIMMBIIBDDDO..........",
    "..OIIMMMMBBDDO..........",
    "..OOMMMMMBBDO...........",
    "...OOMMMMWBBOOOOOO......",
    ".....OOOWCCSBHHHBBO.....",
    "......OOWCYCBBBBBBBO....",
    ".......OWWCCBBBBBBBBO...",
    ".......OWWWBBBBBBBBBBO..",
    ".......OWWWWBBBBBBBBBO..",
    ".......OOWWWBBBBBBBBBO..",
    "........OOBBSSSBBBBBO...",
    "........OBBOSO.OSOBBO...",
    "........OWWOWO.OWOWWO...",
    "........OOOOOO.OOOOOO...",
    "........................",
    "........................"
]

var portraitSit = [
    "........................",
    "........................",
    "........................",
    "......OOOOOO............",
    ".....OHHHHBBDO..........",
    "....OHHDDDBBDDO.........",
    "....OBBGIBBDDDO.........",
    "...OIMMBIIBDDDO.........",
    "...OIIMMMMBBDDO.........",
    "...OOMMPMMBBDO..........",
    "....OOMPMWCCOO..........",
    "......OOWCYCBBO.........",
    ".......OWWCCBBBO........",
    ".......OWWWBBBBBO.......",
    ".......OWWWBBBBBBO......",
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
    "..............OOOOOO....",
    "....OOOOOO...OBHHHBO....",
    "...OHHHHBBDOOBBBBBBBO...",
    "..OHHDDDBBDDOBBBBBBBBO..",
    "..OBBGIBBDDDOBBBBBBBBO..",
    ".OIMMBIIBDDDBBBBBBBBBO..",
    ".OIIMMMMBBDDBBBBBBBBO...",
    ".OOMMMMMBBDWWBBBBBBBO...",
    "..OOMMMMWCCSWWBBBBBO....",
    "...OOOOOWCYCWWOBBBO.....",
    ".....OOOWWWWOOOBBO......",
    "....OOWWWOOOO.OBBO......",
    "...OOWWOOO....OWWO......",
    "...OOOOO......OOOO......",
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
    "........................",
    "...........OOOOOO.......",
    "....OOOOOOOBHHHBBO......",
    "...OHHHBBDBBBBBBBBO.....",
    "..OHHDDBBDDBBBBBBBBO....",
    "..OBBGIBBDDBBBBBBBBBO...",
    ".OIMMBIIBDDBBBBBBBBBO...",
    ".OIIMMMMBBWWBBBBBBBBO...",
    ".OOMMMMMBCWWBBBBBBBO....",
    "..OOMMMWCCOWBBBBBO......",
    "...OOOOOWCOWOOBBO.......",
    ".......OOBBO.OBBO.......",
    ".......OOWWO.OWWO.......",
    ".......OOOOO.OOOO.......",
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
    "......OOBBHHHHBBBBO.....",
    "....OOHBBBBBBBBBBBBO....",
    "...OOBBBDDBBBBBBBBBBO...",
    "..OOBBBDDDBBBBBBBBBBO...",
    ".OOBBBBDDDBBBBBBBOBBBO..",
    ".OIMMBBBDDDBBBBBOBOBBO..",
    ".OIIMIIBBBDBBBBBBOBBBO..",
    "..OOMMMMWWWBBBBBBWWWO...",
    "...OOWWWWWWWBBBBWWOO....",
    "....OOOOOOOOOOOOOOO.....",
    "........................",
    "........................"
]

function setCell(cells, x, y, role, size, flipX) {
    const tx = flipX ? (size - 1 - x) : x
    if (tx >= 0 && tx < size && y >= 0 && y < size) cells.push([tx, y, role])
}

// Signature tight cinnamon-roll pug tail perched right on top of the rump
function addTail(cells, anchorX, anchorY, phase, detailed, size, flipX) {
    const poses = detailed ? [
        // 0: perky centered cinnamon-roll curl
        [
            [0, -4, "O"], [1, -4, "O"], [2, -4, "O"],
            [-1, -3, "O"], [0, -3, "H"], [1, -3, "H"], [2, -3, "B"], [3, -3, "O"],
            [-2, -2, "O"], [-1, -2, "B"], [0, -2, "O"], [1, -2, "O"], [2, -2, "B"], [3, -2, "B"], [4, -2, "O"],
            [-2, -1, "O"], [-1, -1, "B"], [0, -1, "B"], [1, -1, "O"], [2, -1, "B"], [3, -1, "B"], [4, -1, "O"],
            [-1, 0, "O"], [0, 0, "B"], [1, 0, "B"], [2, 0, "B"], [3, 0, "O"],
            [0, 1, "B"], [1, 1, "O"]
        ],
        // 1: happy wiggle forward & up
        [
            [-1, -5, "O"], [0, -5, "O"], [1, -5, "O"],
            [-2, -4, "O"], [-1, -4, "H"], [0, -4, "H"], [1, -4, "B"], [2, -4, "O"],
            [-3, -3, "O"], [-2, -3, "B"], [-1, -3, "O"], [0, -3, "O"], [1, -3, "B"], [2, -3, "B"], [3, -3, "O"],
            [-2, -2, "O"], [-1, -2, "B"], [0, -2, "B"], [1, -2, "O"], [2, -2, "B"], [3, -2, "O"],
            [-1, -1, "O"], [0, -1, "B"], [1, -1, "B"], [2, -1, "B"], [3, -1, "O"],
            [0, 0, "B"], [1, 0, "O"]
        ],
        // 2: lively wiggle back & bouncy
        [
            [1, -4, "O"], [2, -4, "O"], [3, -4, "O"],
            [0, -3, "O"], [1, -3, "H"], [2, -3, "H"], [3, -3, "B"], [4, -3, "O"],
            [-1, -2, "O"], [0, -2, "B"], [1, -2, "O"], [2, -2, "O"], [3, -2, "B"], [4, -2, "O"],
            [-1, -1, "O"], [0, -1, "B"], [1, -1, "B"], [2, -1, "O"], [3, -1, "B"], [4, -1, "O"],
            [0, 0, "O"], [1, 0, "B"], [2, 0, "B"], [3, 0, "O"],
            [0, 1, "B"], [1, 1, "O"]
        ],
        // 3: relaxed / droopy low curl (sad or sick)
        [
            [1, -2, "O"], [2, -2, "O"], [3, -2, "O"],
            [0, -1, "O"], [1, -1, "B"], [2, -1, "B"], [3, -1, "S"], [4, -1, "O"],
            [0, 0, "O"], [1, 0, "B"], [2, 0, "O"], [3, 0, "B"], [4, 0, "O"],
            [1, 1, "O"], [2, 1, "B"], [3, 1, "S"], [4, 1, "O"],
            [2, 2, "O"], [3, 2, "O"]
        ]
    ] : [
        // Compact 16x16 tight cinnamon-roll curl
        [
            [1, -2, "O"], [2, -2, "O"],
            [0, -1, "O"], [1, -1, "H"], [2, -1, "B"], [3, -1, "O"],
            [0, 0, "B"], [1, 0, "O"], [2, 0, "B"], [3, 0, "O"]
        ],
        // Compact wiggle forward/up
        [
            [0, -2, "O"], [1, -2, "O"],
            [-1, -1, "O"], [0, -1, "H"], [1, -1, "B"], [2, -1, "O"],
            [0, 0, "B"], [1, 0, "O"], [2, 0, "B"], [3, 0, "O"]
        ],
        // Compact wiggle right
        [
            [2, -2, "O"], [3, -2, "O"],
            [1, -1, "O"], [2, -1, "H"], [3, -1, "B"], [4, -1, "O"],
            [1, 0, "B"], [2, 0, "O"], [3, 0, "B"], [4, 0, "O"]
        ],
        // Compact low relaxed curl
        [
            [1, -1, "O"], [2, -1, "O"],
            [1, 0, "B"], [2, 0, "S"], [3, 0, "O"],
            [1, 1, "O"], [2, 1, "O"]
        ]
    ]
    const list = poses[phase % poses.length]
    for (const p of list) {
        setCell(cells, anchorX + p[0], anchorY + p[1], p[2], size, flipX)
    }
}

// 4-frame stubby-legged pug waddle/trot gait for detailed 24x24
function addWalkLegs24(cells, stride, flipX) {
    const legFrames = [
        // 0: extended bouncy stride
        [
            [7, 18, "O"], [8, 18, "B"], [9, 18, "B"],
            [7, 19, "O"], [8, 19, "B"], [9, 19, "O"],
            [6, 20, "O"], [7, 20, "W"], [8, 20, "O"],
            [6, 21, "O"], [7, 21, "O"],
            [11, 19, "O"], [12, 19, "S"], [13, 19, "O"],
            [12, 20, "O"], [13, 20, "W"], [14, 20, "O"],
            [15, 19, "O"], [16, 19, "S"], [17, 19, "O"],
            [14, 20, "O"], [15, 20, "W"], [16, 20, "O"],
            [18, 19, "O"], [19, 19, "B"], [20, 19, "O"],
            [19, 20, "O"], [20, 20, "W"], [21, 20, "O"],
            [20, 21, "O"], [21, 21, "O"]
        ],
        // 1: sturdy contact planted
        [
            [8, 19, "O"], [9, 19, "B"], [10, 19, "B"], [11, 19, "O"],
            [8, 20, "O"], [9, 20, "W"], [10, 20, "W"], [11, 20, "O"],
            [8, 21, "O"], [9, 21, "O"], [10, 21, "O"], [11, 21, "O"],
            [12, 19, "S"], [13, 19, "O"], [12, 20, "W"], [13, 20, "O"],
            [15, 19, "O"], [16, 19, "S"], [15, 20, "O"], [16, 20, "W"],
            [17, 19, "O"], [18, 19, "B"], [19, 19, "B"], [20, 19, "O"],
            [17, 20, "O"], [18, 20, "W"], [19, 20, "W"], [20, 20, "O"],
            [17, 21, "O"], [18, 21, "O"], [19, 21, "O"], [20, 21, "O"]
        ],
        // 2: passing crossover waddle
        [
            [7, 19, "O"], [8, 19, "S"], [9, 19, "O"],
            [6, 20, "O"], [7, 20, "W"], [8, 20, "O"],
            [10, 19, "O"], [11, 19, "B"], [12, 19, "O"],
            [11, 20, "O"], [12, 20, "W"], [13, 20, "O"],
            [11, 21, "O"], [12, 21, "O"],
            [15, 19, "O"], [16, 19, "B"], [17, 19, "O"],
            [14, 20, "O"], [15, 20, "W"], [16, 20, "O"],
            [15, 21, "O"], [16, 21, "O"],
            [18, 19, "O"], [19, 19, "S"], [20, 19, "O"],
            [19, 20, "O"], [20, 20, "W"], [21, 20, "O"]
        ],
        // 3: lively lifted trot (connects cleanly to bodyBob = -1 torso at y = 17)
        [
            [8, 18, "O"], [9, 18, "B"], [10, 18, "O"],
            [8, 19, "O"], [9, 19, "W"], [10, 19, "O"],
            [8, 20, "O"], [9, 20, "O"], [10, 20, "O"],
            [11, 18, "S"], [12, 18, "O"],
            [11, 19, "W"], [12, 19, "O"],
            [15, 18, "O"], [16, 18, "S"],
            [15, 19, "O"], [16, 19, "W"],
            [17, 18, "O"], [18, 18, "B"], [19, 18, "O"],
            [17, 19, "O"], [18, 19, "W"], [19, 19, "O"],
            [17, 20, "O"], [18, 20, "O"], [19, 20, "O"]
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
        const upperLimit = detailed ? 15 : 10
        for (let y = 0; y < size; y++) {
            const row = rows[y]
            const dy = (y <= upperLimit) ? breath : 0
            for (let x = 0; x < size; x++) {
                const role = row[x]
                if (role === ".") continue
                const ty = y + dy
                if (ty >= 0 && ty < size) cells.push([x, ty, role])
                // Bridge the expanded chest row seamlessly on inhale so there is zero gap
                if (breath === -1 && y === upperLimit) cells.push([x, y, role])
            }
        }
        return cells
    }

    if (sitting) {
        const rows = detailed ? portraitSit : sitCompact
        // Joyful head/chest breath while keeping seated paws firmly grounded
        const upperShift = (f % 4 < 2) ? 0 : -1
        const floorLine = detailed ? 17 : 12
        for (let y = 0; y < size; y++) {
            const dy = y < floorLine ? upperShift : 0
            const row = rows[y]
            for (let x = 0; x < size; x++) {
                const role = row[x]
                if (role === ".") continue
                const ty = y + dy
                if (ty >= 0 && ty < size) setCell(cells, x, ty, role, size, spinFlip)
                if (upperShift === -1 && y === floorLine - 1) setCell(cells, x, y, role, size, spinFlip)
            }
        }
        // Happy smiling closed eyes (`^`), blushing cheek, panting derpy pink tongue & wiggling tail curl
        if (detailed) {
            setCell(cells, 7, 6 + upperShift, "I", size, spinFlip)
            setCell(cells, 8, 6 + upperShift, "B", size, spinFlip)
            setCell(cells, 6, 7 + upperShift, "I", size, spinFlip)
            setCell(cells, 7, 7 + upperShift, "B", size, spinFlip)
            setCell(cells, 8, 7 + upperShift, "I", size, spinFlip)
            setCell(cells, 10, 8 + upperShift, "P", size, spinFlip)
            if (f % 2 === 0) setCell(cells, 7, 11 + upperShift, "P", size, spinFlip)
            addTail(cells, 19, 16, f % 3, true, size, spinFlip)
        } else {
            setCell(cells, 4, 5 + upperShift, "B", size, spinFlip)
            setCell(cells, 5, 5 + upperShift, "I", size, spinFlip)
            if (f % 2 === 0) setCell(cells, 5, 8 + upperShift, "P", size, spinFlip)
            addTail(cells, 11, 10, f % 3, false, size, spinFlip)
        }
        return cells
    }

    if (playBow) {
        const rows = detailed ? portraitPlayBow : playBowCompact
        const bounce = (f % 4 < 2) ? 0 : -1
        const floorLine = detailed ? 18 : 12
        for (let y = 0; y < size; y++) {
            const dy = y < floorLine ? bounce : 0
            const row = rows[y]
            for (let x = 0; x < size; x++) {
                const role = row[x]
                if (role === ".") continue
                const ty = y + dy
                if (ty >= 0 && ty < size) setCell(cells, x, ty, role, size, false)
                if (bounce === -1 && y === floorLine - 1) setCell(cells, x, y, role, size, false)
            }
        }
        if (detailed) addTail(cells, 18, 7 + bounce, f % 3, true, size, false)
        else addTail(cells, 11, 5 + bounce, f % 3, false, size, false)
        return cells
    }

    if (eating && detailed) {
        const munch = f % 2
        for (let y = 0; y < size; y++) {
            const row = portraitEat[y]
            for (let x = 0; x < size; x++) {
                const role = row[x]
                if (role === ".") continue
                // Only dip the front head/ears during munch so the back outline at x >= 10 never detaches
                const dy = (x < 10 && y >= 10 && y < 19) ? munch : 0
                const ty = y + dy
                if (ty >= 0 && ty < size) cells.push([x, ty, role])
            }
        }
        addTail(cells, 17, 10, f % 3, true, size, false)
        return cells
    }

    // Standard standing / walking / fetching / trick / expressive moods (and compact eating)
    const rows = detailed ? portrait : body
    const upperLine = detailed ? 19 : 12
    const stride = f % 4
    // Walk/fetch has 1px trot lift; idle breathes gently with paws planted!
    const bodyBob = moving ? (stride === 3 ? -1 : 0) : (lowMood || eating ? 0 : (f % 6 === 3 ? -1 : 0))
    const headDrop = (lowMood || mood === "hungry" || (mood === "trick" && trick === "inspect") || (eating && !detailed && f % 2 === 1)) ? 1 : 0

    for (let y = 0; y < size; y++) {
        // On detailed walk/fetch, skip static legs so we draw true 4-frame stride legs
        if (detailed && moving && y >= 19) continue
        const row = rows[y]
        for (let x = 0; x < size; x++) {
            const role = row[x]
            if (role === ".") continue
            let dy = 0
            if (y < upperLine) {
                dy = bodyBob
                if (headDrop && x < (detailed ? 13 : 9) && y < (detailed ? 12 : 8)) dy += 1
            } else if (!detailed && moving && (stride === 0 || stride === 2)) {
                // Compact 16x16 alternating paw stride
                const shift = stride === 0 ? -1 : 1
                const nx = x + shift
                if (nx >= 0 && nx < size) setCell(cells, nx, y, role, size, spinFlip)
                continue
            }
            const ty = y + dy
            if (ty >= 0 && ty < size) setCell(cells, x, ty, role, size, spinFlip)
            // Keep torso smoothly connected to grounded legs on idle inhale
            if (!moving && bodyBob === -1 && y === upperLine - 1) setCell(cells, x, y, role, size, spinFlip)
        }
    }

    if (detailed && moving) {
        addWalkLegs24(cells, stride, spinFlip)
    }

    // Cinnamon-roll tail reflects mood (relaxed low curl when sad/sick, lively wiggling curl when active!)
    if (detailed) {
        const tailPhase = lowMood ? 3 : (moving || mood === "trick" ? f % 3 : (f % 6 < 3 ? 0 : 1))
        addTail(cells, 18, 11 + (moving && stride === 3 ? -1 : 0), tailPhase, true, size, spinFlip)
    } else {
        const tailPhase = lowMood ? 3 : (f % 3)
        addTail(cells, 11, 7, tailPhase, false, size, spinFlip)
    }

    // Natural eye blink (idle frame 10, sleepy, or sick half-closed eyes)
    const blink = f === 10 || mood === "sleepy" || mood === "sick"
    if (blink) {
        const dy = bodyBob + headDrop
        if (detailed) {
            setCell(cells, 6, 7 + dy, "B", size, spinFlip)
            setCell(cells, 7, 7 + dy, "B", size, spinFlip)
            setCell(cells, 6, 8 + dy, "I", size, spinFlip)
            setCell(cells, 7, 8 + dy, "I", size, spinFlip)
        } else {
            setCell(cells, 3, 5 + dy, "B", size, spinFlip)
            setCell(cells, 4, 5 + dy, "I", size, spinFlip)
        }
    }

    return cells
}
