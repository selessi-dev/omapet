// Original pixel-art Golden Retriever, facing left by default.
// Compact 16x16 bar art and detailed 24x24 panel/roaming art highlight classic Golden Retriever anatomy:
// lush feathered chest ruff, wavy medium-long drop ears, gentle smiling snout, feathered belly & leg fringe,
// collar + gold tag peeking from the ruff, and a signature gracefully curved plumed tail.
.pragma library

// --- Compact 16x16 bar sprites (fills rows 2..14 for crisp bar readability) ---

var body = [
    "................",
    "................",
    "...OOOOOO.......",
    "..OHHHBBBO......",
    "..OBHBBSSO......",
    ".OOBIBBSBO......",
    "OIMMBBBSSO......",
    ".OOMMWCSSOOOO...",
    "..OOOWCWHHHBO...",
    "...OHWWBBBBBO...",
    "...OWWWBBBBBO...",
    "....OOWWOBHWO...",
    ".....OBO.OBWO...",
    ".....OHO.OHWO...",
    ".....OOO.OOOO...",
    "................"
]

var sitCompact = [
    "................",
    "................",
    "....OOOOOO......",
    "...OHHHBBBO.....",
    "...OBHBBSSO.....",
    "..OOBIBBSBO.....",
    ".OIMMBBBSSO.....",
    "..OOMPWCSSO.....",
    "...OOOWCHBO.....",
    "....OHWWBBBO....",
    "....OWWWBBBBO...",
    ".....OWWBBHWO...",
    ".....OBOOBHWO...",
    ".....OHOOHWWO...",
    ".....OOOOOOOO...",
    "................"
]

var playBowCompact = [
    "................",
    "................",
    "................",
    "................",
    ".........OOOO...",
    "...OOOOOOHHHBO..",
    "..OHHHBBSBBBBO..",
    "..OBHBBSSBBBBO..",
    ".OOBIBBSBBBBBO..",
    "OIMMBBBSWBBHWO..",
    ".OOMMWCWWBBWO...",
    "..OOOHWOOOBWO...",
    "..OOHWOO.OHWO...",
    "..OOOOO..OOOO...",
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
    "...OOHHHHHBBO...",
    "..OHHBBBBBBBBO..",
    ".OOBSSBBBBBBWWO.",
    "OIMISSBBBBBWWWO.",
    ".OOMMHWBBBBWWWO.",
    "..OOOOOOOOOOOO..",
    "................",
    "................"
]

// --- Detailed 24x24 popup & roaming sprites ---

var portrait = [
    "........................",
    "........................",
    "........................",
    "........................",
    ".....OOOOOOO............",
    "....OHHHHHBBO...........",
    "...OHHBBBBBSBO..........",
    "...OBBHBBBBSSSO.........",
    "..OOBGIBBBBSBSO.........",
    ".OIIMIIBBBBSSSO.........",
    ".OIMMMHBBBBSBSO.........",
    "..OOMMMWBBBSBSOOOO......",
    "...OOOOWCCSSSOHHHBO.....",
    ".....OOWCYCSOOBBBBBO....",
    "....OHWWCCWBBBBBBBBO....",
    "....OWWWWHBBBBBBBBBBO...",
    ".....OWWWWHBBBBBBBBBO...",
    "......OOWWWHWWOBBBBHWO..",
    ".......OBBWOSO.OSOBBWO..",
    ".......OBBWOSO.OSOBBWO..",
    ".......OHWOOHO.OHOHWOO..",
    ".......OOOOOOO.OOOOOO...",
    "........................",
    "........................"
]

var portraitSit = [
    "........................",
    "........................",
    "......OOOOOOO...........",
    ".....OHHHHHBBO..........",
    "....OHHBBBBBSBO.........",
    "....OBBHBBBBSSSO........",
    "...OOBGIBBBBSBSO........",
    "..OIIMIIBBBBSSSO........",
    "..OIMMMHBBBBSBSO........",
    "...OOMMPWBBBSBSO........",
    "....OOOPWCCSSOOO........",
    ".....OOHWCYCOHHBO.......",
    ".....OHWWCCWBBBBBO......",
    ".....OWWWWHBBBBBBBO.....",
    "......OWWWWHBBBBBBBO....",
    "......OWWWWBBBBBBBBBO...",
    ".......OWWWBBBBBBBBBO...",
    ".......OBBWOOWBBBBHWO...",
    ".......OBBWOOWOBBBHWO...",
    ".......OHWOOOWOHWWBWO...",
    ".......OOOOOOOOOOOOOO...",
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
    ".............OOOOOO.....",
    "....OOOOOOO.OHHHHBO.....",
    "...OHHHHHBBOOBBBBBBO....",
    "..OHHBBBBBSBOBBBBBBO....",
    "..OBBHBBBBSSOBBBBBBO....",
    ".OOBGIBBBBSBSBBBBBBBO...",
    "OIIMIIBBBBSSSBBBBBBBO...",
    "OIMMMHBBBBSBSWBBBBHWO...",
    ".OOMMMWCCSSSWWBBBBHWO...",
    "..OOOOOWCYCWWOBBBHWO....",
    "....OOHWWWWOOOBBBWO.....",
    "...OOHWWOOOO..OBBWO.....",
    "..OOHWOOO.....OHWOO.....",
    "..OOOOO.......OOOO......",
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
    "..........OOOOOOO.......",
    "....OOOOOOHHHHHBBO......",
    "...OHHBBBSSBBBBBBBO.....",
    "..OHHBBBBBSBBBBBBBBO....",
    "..OBBHBBSSBBBBBBBBBBO...",
    ".OOBBGIBSSWWBBBBBBBBO...",
    ".OIIMIIBSSWWBBBBBBHWO...",
    ".OIMMMHBSSWWBBBBBBHWO...",
    "..OOMMMWCCWOBBBBBHWO....",
    "...OOOOOWCYWOOBBBHWO....",
    ".......OOBBWO.OBBWO.....",
    ".......OOHWOO.OHWOO.....",
    ".......OOOOO..OOOO......",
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
    "......OOOHHHHHHHBO......",
    "....OOHHHBBBBBBBBBO.....",
    "...OOHBBBBBBBBBBBBBO....",
    "..OOBBSSBBBBBBBBBBBBO...",
    ".OOBBSBSBBBBBBBBBBWWWO..",
    "OIIMBBSSBBBBBBBBBWWWWWO.",
    "OIMMIISSSBBBBBBBWWWWWWWO",
    ".OOMMMHWWBBBBBBWWWWWWWO.",
    "..OOHWWWWWWBBBBWWWWWOO..",
    "...OOOOOOOOOOOOOOOOO....",
    "........................",
    "........................"
]

function setCell(cells, x, y, role, size, flipX) {
    const tx = flipX ? (size - 1 - x) : x
    if (tx >= 0 && tx < size && y >= 0 && y < size) cells.push([tx, y, role])
}

// Signature Golden Retriever plumed feathered tail: golden arched spine with hanging cream fringe
function addTail(cells, anchorX, anchorY, phase, detailed, size, flipX) {
    const poses = detailed ? [
        // 0: Graceful high sweeping plume
        [
            [2, -3, "O"], [3, -3, "O"],
            [1, -2, "O"], [2, -2, "H"], [3, -2, "B"], [4, -2, "O"],
            [0, -1, "O"], [1, -1, "H"], [2, -1, "W"], [3, -1, "W"], [4, -1, "O"],
            [0, 0, "B"], [1, 0, "W"], [2, 0, "W"], [3, 0, "O"],
            [0, 1, "B"], [1, 1, "O"], [2, 1, "O"]
        ],
        // 1: Cheerful raised feathery wag
        [
            [1, -4, "O"], [2, -4, "O"],
            [0, -3, "O"], [1, -3, "H"], [2, -3, "H"], [3, -3, "O"],
            [0, -2, "O"], [1, -2, "B"], [2, -2, "W"], [3, -2, "O"],
            [0, -1, "B"], [1, -1, "W"], [2, -1, "W"], [3, -1, "O"],
            [0, 0, "B"], [1, 0, "W"], [2, 0, "O"],
            [0, 1, "O"], [1, 1, "O"]
        ],
        // 2: Wide flowing banner plume
        [
            [1, -2, "O"], [2, -2, "O"], [3, -2, "O"],
            [0, -1, "O"], [1, -1, "H"], [2, -1, "H"], [3, -1, "B"], [4, -1, "O"],
            [0, 0, "B"], [1, 0, "B"], [2, 0, "W"], [3, 0, "W"], [4, 0, "O"],
            [0, 1, "B"], [1, 1, "W"], [2, 1, "W"], [3, 1, "O"],
            [0, 2, "O"], [1, 2, "O"], [2, 2, "O"]
        ],
        // 3: Low relaxed/sad feathered droop
        [
            [0, 0, "O"], [1, 0, "O"],
            [0, 1, "B"], [1, 1, "B"], [2, 1, "O"],
            [0, 2, "O"], [1, 2, "B"], [2, 2, "W"], [3, 2, "O"],
            [1, 3, "O"], [2, 3, "W"], [3, 3, "O"],
            [2, 4, "O"]
        ]
    ] : [
        // Compact 16x16 curved feathered plume
        [[0, 0, "B"], [1, 0, "W"], [1, -1, "H"], [2, -1, "W"], [2, -2, "H"], [3, -2, "W"]],
        [[0, 0, "B"], [1, 0, "H"], [1, 1, "W"], [2, 0, "W"], [2, -1, "H"], [3, -1, "W"]],
        [[0, -1, "B"], [1, -1, "W"], [1, -2, "H"], [2, -2, "W"], [1, -3, "W"], [2, -3, "W"]],
        [[0, 0, "B"], [1, 1, "H"], [2, 1, "W"], [1, 2, "W"]]
    ]
    const list = poses[phase % poses.length]
    for (const p of list) {
        setCell(cells, anchorX + p[0], anchorY + p[1], p[2], size, flipX)
    }
}

// 4-frame feathered Golden Retriever gait for detailed 24x24 (replaces static legs on walk/fetch)
function addWalkLegs24(cells, stride, flipX) {
    const legFrames = [
        // 0: extended feathered stride
        [
            [6, 17, "O"], [7, 17, "W"],
            [6, 18, "O"], [7, 18, "B"], [8, 18, "W"], [9, 18, "O"],
            [5, 19, "O"], [6, 19, "H"], [7, 19, "W"], [8, 19, "O"],
            [5, 20, "O"], [6, 20, "O"], [7, 20, "O"],
            [11, 18, "O"], [12, 18, "S"], [13, 18, "O"],
            [12, 19, "O"], [13, 19, "H"], [14, 19, "O"],
            [12, 20, "O"], [13, 20, "O"],
            [15, 18, "O"], [16, 18, "S"], [17, 18, "O"],
            [14, 19, "O"], [15, 19, "H"], [16, 19, "O"],
            [14, 20, "O"], [15, 20, "O"],
            [18, 18, "O"], [19, 18, "B"], [20, 18, "W"], [21, 18, "O"],
            [19, 19, "O"], [20, 19, "H"], [21, 19, "W"], [22, 19, "O"],
            [20, 20, "O"], [21, 20, "O"]
        ],
        // 1: contact planted (feathered legs grounded)
        [
            [7, 18, "O"], [8, 18, "B"], [9, 18, "B"], [10, 18, "W"], [11, 18, "O"],
            [7, 19, "O"], [8, 19, "B"], [9, 19, "B"], [10, 19, "W"], [11, 19, "O"],
            [7, 20, "O"], [8, 20, "H"], [9, 20, "W"], [10, 20, "O"],
            [7, 21, "O"], [8, 21, "O"], [9, 21, "O"], [10, 21, "O"],
            [12, 18, "S"], [13, 18, "O"],
            [12, 19, "S"], [13, 19, "O"],
            [11, 20, "O"], [12, 20, "H"], [13, 20, "O"],
            [11, 21, "O"], [12, 21, "O"], [13, 21, "O"],
            [15, 18, "O"], [16, 18, "S"], [17, 18, "O"],
            [15, 19, "O"], [16, 19, "S"], [17, 19, "O"],
            [15, 20, "O"], [16, 20, "H"], [17, 20, "O"],
            [15, 21, "O"], [16, 21, "O"], [17, 21, "O"],
            [18, 18, "B"], [19, 18, "B"], [20, 18, "W"], [21, 18, "O"],
            [18, 19, "B"], [19, 19, "B"], [20, 19, "W"], [21, 19, "O"],
            [18, 20, "H"], [19, 20, "W"], [20, 20, "O"],
            [18, 21, "O"], [19, 21, "O"], [20, 21, "O"]
        ],
        // 2: passing crossover
        [
            [6, 18, "O"], [7, 18, "S"], [8, 18, "O"],
            [5, 19, "O"], [6, 19, "H"], [7, 19, "O"],
            [5, 20, "O"], [6, 20, "O"],
            [9, 18, "O"], [10, 18, "B"], [11, 18, "W"], [12, 18, "O"],
            [10, 19, "O"], [11, 19, "H"], [12, 19, "W"], [13, 19, "O"],
            [11, 20, "O"], [12, 20, "O"],
            [15, 18, "O"], [16, 18, "B"], [17, 18, "W"], [18, 18, "O"],
            [14, 19, "O"], [15, 19, "H"], [16, 19, "W"], [17, 19, "O"],
            [15, 20, "O"], [16, 20, "O"],
            [19, 18, "O"], [20, 18, "S"], [21, 18, "O"],
            [20, 19, "O"], [21, 19, "H"], [22, 19, "O"],
            [20, 20, "O"], [21, 20, "O"]
        ],
        // 3: lively trot lift (bridges cleanly to -1 bobbed body)
        [
            [7, 17, "O"], [8, 17, "B"], [9, 17, "W"], [10, 17, "O"],
            [6, 18, "O"], [7, 18, "B"], [8, 18, "W"], [9, 18, "O"],
            [6, 19, "O"], [7, 19, "H"], [8, 19, "O"],
            [6, 20, "O"], [7, 20, "O"],
            [11, 17, "O"], [12, 17, "S"], [13, 17, "O"],
            [11, 18, "O"], [12, 18, "S"], [13, 18, "O"],
            [11, 19, "O"], [12, 19, "H"], [13, 19, "O"],
            [15, 17, "O"], [16, 17, "S"], [17, 17, "O"],
            [15, 18, "O"], [16, 18, "S"], [17, 18, "O"],
            [15, 19, "O"], [16, 19, "H"], [17, 19, "O"],
            [18, 17, "O"], [19, 17, "B"], [20, 17, "W"], [21, 17, "O"],
            [18, 18, "O"], [19, 18, "B"], [20, 18, "W"], [21, 18, "O"],
            [18, 19, "O"], [19, 19, "H"], [20, 19, "O"],
            [18, 20, "O"], [19, 20, "O"]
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
        const upperLimit = detailed ? 16 : 10
        for (let y = 0; y < size; y++) {
            const row = rows[y]
            // Gentle breathing lifts only the upper back; curled head, paws & tail base stay grounded
            const dy = (y <= upperLimit) ? breath : 0
            for (let x = 0; x < size; x++) {
                const role = row[x]
                if (role === ".") continue
                const ty = y + dy
                if (ty >= 0 && ty < size) cells.push([x, ty, role])
                // Bridge the seam row on inhale so the golden back never tears
                if (breath === -1 && y === upperLimit) cells.push([x, y, role])
            }
        }
        return cells
    }

    if (sitting) {
        const rows = detailed ? portraitSit : sitCompact
        // Joyful head/chest breath without lifting seated paws off the floor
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
        // Happy smiling closed eyes (`^`), warm blush, panting pink tongue, and wagging plumed tail
        if (detailed) {
            setCell(cells, 6, 6 + upperShift, "B", size, spinFlip)
            setCell(cells, 7, 6 + upperShift, "B", size, spinFlip)
            setCell(cells, 6, 7 + upperShift, "I", size, spinFlip)
            setCell(cells, 7, 7 + upperShift, "I", size, spinFlip)
            setCell(cells, 8, 8 + upperShift, "P", size, spinFlip)
            if (f % 2 === 0) setCell(cells, 7, 11 + upperShift, "P", size, spinFlip)
            addTail(cells, 19, 17, f % 3, true, size, spinFlip)
        } else {
            setCell(cells, 5, 5 + upperShift, "S", size, spinFlip)
            if (f % 2 === 0) setCell(cells, 5, 8 + upperShift, "P", size, spinFlip)
            addTail(cells, 12, 11, f % 3, false, size, spinFlip)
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
                if (bounce === -1 && y === floorLine - 1) setCell(cells, x, y, role, size, false)
            }
        }
        if (detailed) addTail(cells, 19, 10 + bounce, f % 3, true, size, false)
        else addTail(cells, 12, 6 + bounce, f % 3, false, size, false)
        return cells
    }

    if (eating && detailed) {
        const munch = f % 2
        for (let y = 0; y < size; y++) {
            const row = portraitEat[y]
            for (let x = 0; x < size; x++) {
                const role = row[x]
                if (role === ".") continue
                // Dip only the front head/ears during munch so the back outline never detaches
                const dipHead = y >= 9 && y < 18 && x < 9
                const dy = dipHead ? munch : 0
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
    // Walk/fetch has subtle 1px lift bounce; idle breathes gently while paws stay planted
    const bodyBob = moving ? (stride === 3 ? -1 : 0) : (lowMood ? 1 : (f % 6 === 3 ? -1 : 0))
    const headDrop = (lowMood || mood === "hungry" || (mood === "trick" && trick === "inspect") || (eating && !detailed && (f % 2 === 1))) ? 1 : 0

    for (let y = 0; y < size; y++) {
        // On detailed walk/fetch, skip static legs so we draw true 4-frame feathered stride legs
        if (detailed && moving && y >= 18) continue
        const row = rows[y]
        for (let x = 0; x < size; x++) {
            const role = row[x]
            if (role === ".") continue
            let dy = 0
            if (y < upperLine) {
                dy = bodyBob
                // Lower head & wavy ear slightly when sad/sick/hungry/inspecting/compact-eating
                const inHead = detailed ? ((x < 14 && y < 14) || (x === 14 && y < 11)) : (x < 9 && y < 9)
                if (headDrop && inHead) dy += 1
            } else if (!detailed && moving && (stride === 0 || stride === 2)) {
                // Compact 16x16 alternating paw stride
                const shift = stride === 0 ? -1 : 1
                const nx = x + shift
                if (nx >= 0 && nx < size) setCell(cells, nx, y, role, size, spinFlip)
                continue
            }
            const ty = y + dy
            if (ty >= 0 && ty < size) setCell(cells, x, ty, role, size, spinFlip)
            // Keep torso-to-leg seam solid on idle inhale lift
            if (!moving && bodyBob === -1 && y === upperLine - 1) setCell(cells, x, y, role, size, spinFlip)
        }
    }

    if (detailed && moving) {
        addWalkLegs24(cells, stride, spinFlip)
    }

    // Plumed tail posture reflects mood (droopy when sad/sick, lively high plume when active)
    if (detailed) {
        const tailPhase = lowMood ? 3 : (moving || mood === "trick" ? f % 3 : (f % 6 < 3 ? 0 : 1))
        addTail(cells, 19, 13 + (moving && stride === 3 ? -1 : 0), tailPhase, true, size, spinFlip)
    } else {
        const tailPhase = lowMood ? 3 : (f % 3)
        addTail(cells, 12, 8, tailPhase, false, size, spinFlip)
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
