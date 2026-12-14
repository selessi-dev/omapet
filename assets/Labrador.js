// Original pixel-art Labrador Retriever, facing left by default.
// Compact 16x16 bar art and detailed 24x24 panel/roaming art share classic retriever anatomy:
// broad friendly skull, medium triangular drop ears, sturdy deep chest with subtle white patch,
// red collar + gold tag, rich coat-colored legs, and signature thick wagging "otter tail".
.pragma library

// --- Compact 16x16 bar sprites (fills rows 2..14 for crisp bar readability) ---

var body = [
    "................",
    "................",
    "...OOOOOO.......",
    "..OHHHBBSSO.....",
    "..OBBBBBSSSO....",
    ".OOBIBBBSSO.....",
    "OIMBBBBBSO......",
    ".OOMMBCCBOOOO...",
    "..OOOBCYBHHBO...",
    "....OBWBBBBDBO..",
    "....OBBBBBBDSO..",
    ".....OBBOOBBSO..",
    ".....OBO..OBO...",
    ".....OBO..OBO...",
    ".....OOO..OOO...",
    "................"
]

var sitCompact = [
    "................",
    "....OOOOOO......",
    "...OHHHBBSSO....",
    "...OBBBBBSSSO...",
    "..OOBIBBBSSO....",
    ".OIMBBBBBSO.....",
    "..OOMPCCBOO.....",
    "...OOOCYBBO.....",
    ".....OBWBBBO....",
    ".....OBBBBDBO...",
    ".....OBBBBDSO...",
    ".....OBOOBBBO...",
    ".....OBOOBBBO...",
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
    "...OOOOOOBHHBO..",
    "..OHHHBBSSBBDBO.",
    "..OBBBBBSSBBDSO.",
    ".OOBIBBBSWBBBBO.",
    "OIMBBBBBSWBBBO..",
    ".OOMMBCCWOBBO...",
    "..OOOBBBO.OBO...",
    "..OOBBOO..OBO...",
    "..OOOOO...OOO...",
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
    "...OOBHHHHBBO...",
    "..OBBBBBBBBDBO..",
    ".OOBBSSSBBBBSBO.",
    "OIMISSSBBBBOBBO.",
    ".OOMMMWBBBBSSBO.",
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
    "...OHHBBBBSSOO..........",
    "...OBBBBBBDSSSO.........",
    "..OOBGIBBBDSSSO.........",
    ".OIIBIIBBBDSSO..........",
    ".OIIMMBBBBBBSO..........",
    "..OOMMMMBBBBO...........",
    "...OOOOOBCCBOOOOOO......",
    ".....OOBCYCCBHHHHBO.....",
    ".....OBBWWCCBBBBBBBO....",
    ".....OBBWWBBBBBBBDBBO...",
    "......OBBBBBBBBBDSBBO...",
    ".......OOBBBBBOBBSSBO...",
    ".......OBBOOSO.OSOBBO...",
    ".......OBBOOSO.OSOBBO...",
    ".......OWBOOSO.OSOWBO...",
    ".......OOOOOOO.OOOOOO...",
    "........................",
    "........................"
]

var portraitSit = [
    "........................",
    "........................",
    "......OOOOOOO...........",
    ".....OHHHHHBBO..........",
    "....OHHBBBBSSOO.........",
    "....OBBBBBBDSSSO........",
    "...OOBGIBBBDSSSO........",
    "..OIIBIIBBBDSSO.........",
    "..OIIMMBBBBBBSO.........",
    "...OOMMPBBBBBO..........",
    "....OOOPBCCBOOO.........",
    "......OBCYCCBBBO........",
    "......OBBWWCCBBBO.......",
    "......OBBWWBBBBDBO......",
    "......OBBWWBBBBBDBO.....",
    ".......OBBBBBBBBDSBO....",
    ".......OBBBBBBBBBSBO....",
    ".......OBBOOBBBBBSSBO...",
    ".......OBBOOBBBOOBBBO...",
    ".......OWBOOBBOOWBBBO...",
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
    "....OOOOOOO.OBHHHBO.....",
    "...OHHHHHBBOOBBBBBDO....",
    "..OHHBBBBSSOBBBBBBDBO...",
    "..OBBBBBBDSSBBBBBBDSO...",
    ".OOBGIBBBDSSBBBBBBBSO...",
    "OIIBIIBBBDSSWBBBBBBBO...",
    "OIIMMBBBBBBSWWBBBBBO....",
    ".OOMMMMBCCBBWWBBBBO.....",
    "..OOOOOBCYCWWOBBBO......",
    "....OOOBBBBOOOBBO.......",
    "...OOBBBOOOO.OBBO.......",
    "..OOWBBOOO...OWBO.......",
    "..OOOOOO.....OOOO.......",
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
    "..........OOOOOOOO......",
    "....OOOOOOBHHHHBBBO.....",
    "...OHHBBSSBBBBBBBDBO....",
    "..OHHBBBDSSBBBBBBDBBO...",
    "..OBBBBBDSBBBBBBBDSBO...",
    ".OOBGIBBDSWWBBBBBBSBO...",
    ".OIIBIIBBCCWWBBBBBBBO...",
    ".OIIMMMBBCYWWBBBBBBO....",
    "..OOMMMBBOCWWOBBBBO.....",
    "...OOOOOO.OBBOOBBBO.....",
    "..........OBBO.OBBO.....",
    "..........OWBO.OWBO.....",
    "..........OOOO.OOOO.....",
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
    "........OOOOOOOOOO......",
    "......OOBHHHHHHHHBOO....",
    "....OOBBHHHHBBBBBBBBO...",
    "...OOBBBBBBBBBBBBBDBBO..",
    "..OOBBBBSSBBBBBBBBDSBO..",
    ".OOBBBBDSSBBBBBBBBBBSBO.",
    "OIIBIIBDSSBBBBBBBBBOBBO.",
    "OIIMMMBBSSBWWBBBBBOOBBO.",
    ".OOMMMMBBWWBBBBBOSSSBO..",
    "..OOWBBBWWBBBBBBBBBOO...",
    "...OOOOOOOOOOOOOOOOO....",
    "........................",
    "........................"
]

function setCell(cells, x, y, role, size, flipX) {
    const tx = flipX ? (size - 1 - x) : x
    if (tx >= 0 && tx < size && y >= 0 && y < size) cells.push([tx, y, role])
}

// Signature thick, smoothly tapering Labrador "otter tail" (B/S/O)
function addTail(cells, anchorX, anchorY, phase, detailed, size, flipX) {
    const poses = detailed ? [
        // 0: cheerful horizontal-up otter tail
        [
            [2, -2, "O"], [3, -2, "O"],
            [1, -1, "O"], [2, -1, "B"], [3, -1, "B"], [4, -1, "O"],
            [0, 0, "B"], [1, 0, "B"], [2, 0, "B"], [3, 0, "S"], [4, 0, "O"],
            [1, 1, "O"], [2, 1, "O"], [3, 1, "O"]
        ],
        // 1: classic straight level retriever otter tail
        [
            [1, -1, "O"], [2, -1, "O"], [3, -1, "O"],
            [0, 0, "B"], [1, 0, "B"], [2, 0, "B"], [3, 0, "B"], [4, 0, "O"],
            [0, 1, "B"], [1, 1, "S"], [2, 1, "S"], [3, 1, "O"],
            [1, 2, "O"], [2, 2, "O"]
        ],
        // 2: enthusiastic high wag
        [
            [2, -3, "O"], [3, -3, "O"],
            [1, -2, "O"], [2, -2, "B"], [3, -2, "B"], [4, -2, "O"],
            [0, -1, "O"], [1, -1, "B"], [2, -1, "B"], [3, -1, "S"], [4, -1, "O"],
            [0, 0, "B"], [1, 0, "B"], [2, 0, "S"], [3, 0, "O"],
            [1, 1, "O"], [2, 1, "O"]
        ],
        // 3: low relaxed / sad droop
        [
            [0, 0, "B"], [1, 0, "O"],
            [0, 1, "B"], [1, 1, "B"], [2, 1, "O"],
            [1, 2, "S"], [2, 2, "B"], [3, 2, "O"],
            [1, 3, "O"], [2, 3, "S"], [3, 3, "O"],
            [2, 4, "O"]
        ]
    ] : [
        // Compact 16x16 thick otter tail phases
        [[0, -1, "O"], [0, 0, "B"], [1, -1, "B"], [2, -1, "S"], [1, 0, "S"]],
        [[0, 0, "B"], [1, 0, "B"], [2, 0, "S"], [1, 1, "O"]],
        [[0, -1, "B"], [1, -2, "B"], [2, -2, "S"], [1, -1, "S"]],
        [[0, 0, "B"], [1, 1, "B"], [1, 2, "S"]]
    ]
    const list = poses[phase % poses.length]
    for (const p of list) {
        setCell(cells, anchorX + p[0], anchorY + p[1], p[2], size, flipX)
    }
}

// 4-frame sturdy Labrador gait legs for detailed 24x24 (replaces static legs on walk/fetch)
function addWalkLegs24(cells, stride, flipX) {
    const legFrames = [
        // 0: extended stride (front-near reaching forward, back-near pushing off)
        [
            [6, 17, "O"], [7, 17, "B"], [8, 17, "B"],
            [6, 18, "O"], [7, 18, "B"], [8, 18, "B"], [9, 18, "O"],
            [5, 19, "O"], [6, 19, "W"], [7, 19, "B"], [8, 19, "O"],
            [5, 20, "O"], [6, 20, "O"], [7, 20, "O"],
            [11, 18, "O"], [12, 18, "S"], [13, 18, "O"],
            [12, 19, "O"], [13, 19, "S"], [14, 19, "O"],
            [15, 18, "O"], [16, 18, "S"], [17, 18, "O"],
            [14, 19, "O"], [15, 19, "S"], [16, 19, "O"],
            [17, 18, "O"], [18, 18, "B"], [19, 18, "B"], [20, 18, "O"],
            [18, 19, "O"], [19, 19, "W"], [20, 19, "B"], [21, 19, "O"],
            [19, 20, "O"], [20, 20, "O"], [21, 20, "O"]
        ],
        // 1: planted contact
        [
            [7, 18, "O"], [8, 18, "B"], [9, 18, "B"], [10, 18, "O"],
            [7, 19, "O"], [8, 19, "B"], [9, 19, "B"], [10, 19, "O"],
            [7, 20, "O"], [8, 20, "W"], [9, 20, "B"], [10, 20, "O"],
            [7, 21, "O"], [8, 21, "O"], [9, 21, "O"], [10, 21, "O"],
            [11, 18, "O"], [12, 18, "S"], [13, 18, "O"],
            [11, 19, "O"], [12, 19, "S"], [13, 19, "O"],
            [11, 20, "O"], [12, 20, "S"], [13, 20, "O"],
            [11, 21, "O"], [12, 21, "O"], [13, 21, "O"],
            [15, 18, "O"], [16, 18, "S"], [17, 18, "O"],
            [15, 19, "O"], [16, 19, "S"], [17, 19, "O"],
            [15, 20, "O"], [16, 20, "S"], [17, 20, "O"],
            [15, 21, "O"], [16, 21, "O"], [17, 21, "O"],
            [18, 18, "B"], [19, 18, "B"], [20, 18, "O"],
            [18, 19, "B"], [19, 19, "B"], [20, 19, "O"],
            [18, 20, "W"], [19, 20, "B"], [20, 20, "O"],
            [18, 21, "O"], [19, 21, "O"], [20, 21, "O"]
        ],
        // 2: passing crossover (front-far forward, back-near forward)
        [
            [6, 18, "O"], [7, 18, "S"], [8, 18, "O"],
            [5, 19, "O"], [6, 19, "S"], [7, 19, "O"],
            [9, 18, "O"], [10, 18, "B"], [11, 18, "B"], [12, 18, "O"],
            [10, 19, "O"], [11, 19, "W"], [12, 19, "B"], [13, 19, "O"],
            [10, 20, "O"], [11, 20, "O"], [12, 20, "O"],
            [15, 18, "O"], [16, 18, "B"], [17, 18, "B"], [18, 18, "O"],
            [14, 19, "O"], [15, 19, "W"], [16, 19, "B"], [17, 19, "O"],
            [15, 20, "O"], [16, 20, "O"], [17, 20, "O"],
            [18, 18, "O"], [19, 18, "S"], [20, 18, "O"],
            [19, 19, "O"], [20, 19, "S"], [21, 19, "O"]
        ],
        // 3: lively trot lift (torso bobbed -1, legs tucked cleanly from y=17..19)
        [
            [7, 17, "O"], [8, 17, "B"], [9, 17, "B"], [10, 17, "O"],
            [6, 18, "O"], [7, 18, "W"], [8, 18, "B"], [9, 18, "O"],
            [6, 19, "O"], [7, 19, "O"], [8, 19, "O"],
            [11, 17, "O"], [12, 17, "S"], [13, 17, "O"],
            [11, 18, "O"], [12, 18, "S"], [13, 18, "O"],
            [15, 17, "O"], [16, 17, "S"], [17, 17, "O"],
            [15, 18, "O"], [16, 18, "S"], [17, 18, "O"],
            [17, 17, "O"], [18, 17, "B"], [19, 17, "B"], [20, 17, "O"],
            [17, 18, "O"], [18, 18, "W"], [19, 18, "B"], [20, 18, "O"],
            [17, 19, "O"], [18, 19, "O"], [19, 19, "O"]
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
            for (let x = 0; x < size; x++) {
                const role = row[x]
                if (role === ".") continue
                if (y <= upperLimit) {
                    const ty = y + breath
                    if (ty >= 0 && ty < size) cells.push([x, ty, role])
                    // Fill seam row on inhale so curled back expands seamlessly with grounded base
                    if (breath === -1 && y === upperLimit) cells.push([x, y, role])
                } else {
                    cells.push([x, y, role])
                }
            }
        }
        return cells
    }

    if (sitting) {
        const rows = detailed ? portraitSit : sitCompact
        // Joyful chest/head breath without lifting seated paws off the ground
        const upperShift = (f % 4 < 2) ? 0 : -1
        const floorLine = detailed ? 17 : 11
        for (let y = 0; y < size; y++) {
            const row = rows[y]
            for (let x = 0; x < size; x++) {
                const role = row[x]
                if (role === ".") continue
                if (y < floorLine) {
                    const ty = y + upperShift
                    if (ty >= 0 && ty < size) setCell(cells, x, ty, role, size, spinFlip)
                    if (upperShift === -1 && y === floorLine - 1) setCell(cells, x, y, role, size, spinFlip)
                } else {
                    setCell(cells, x, y, role, size, spinFlip)
                }
            }
        }
        // Happy smiling closed eyes (`^`), warm blush, animated panting tongue & wagging otter tail
        if (detailed) {
            setCell(cells, 6, 6 + upperShift, "B", size, spinFlip)
            setCell(cells, 7, 6 + upperShift, "B", size, spinFlip)
            setCell(cells, 6, 7 + upperShift, "I", size, spinFlip)
            setCell(cells, 7, 7 + upperShift, "I", size, spinFlip)
            setCell(cells, 8, 8 + upperShift, "P", size, spinFlip)
            if (f % 2 === 0) setCell(cells, 7, 11 + upperShift, "P", size, spinFlip)
            addTail(cells, 19, 17, f % 3, true, size, spinFlip)
        } else {
            setCell(cells, 5, 4 + upperShift, "S", size, spinFlip)
            if (f % 2 === 0) setCell(cells, 5, 7 + upperShift, "P", size, spinFlip)
            addTail(cells, 12, 11, f % 3, false, size, spinFlip)
        }
        return cells
    }

    if (playBow) {
        const rows = detailed ? portraitPlayBow : playBowCompact
        const bounce = (f % 4 < 2) ? 0 : -1
        const floorLine = detailed ? 18 : 11
        for (let y = 0; y < size; y++) {
            const row = rows[y]
            for (let x = 0; x < size; x++) {
                const role = row[x]
                if (role === ".") continue
                if (y < floorLine) {
                    const ty = y + bounce
                    if (ty >= 0 && ty < size) setCell(cells, x, ty, role, size, false)
                    if (bounce === -1 && y === floorLine - 1) setCell(cells, x, y, role, size, false)
                } else {
                    setCell(cells, x, y, role, size, false)
                }
            }
        }
        if (detailed) addTail(cells, 19, 10 + bounce, f % 3, true, size, false)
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
                // Only dip the front head/muzzle during munch; back outline, collar, and legs stay anchored!
                const dy = (x < 9 && y >= 9 && y < 18) ? munch : 0
                const ty = y + dy
                if (ty >= 0 && ty < size) cells.push([x, ty, role])
            }
        }
        addTail(cells, 19, 12, f % 3, true, size, false)
        return cells
    }

    // Standard standing / walking / fetching / trick / expressive moods
    const rows = detailed ? portrait : body
    const upperLine = detailed ? 18 : 12
    const stride = f % 4
    // Walk/fetch has subtle 1px lift on stride 3; idle breathes gently while paws stay planted
    const bodyBob = moving ? (stride === 3 ? -1 : 0) : (lowMood ? 1 : (f % 6 === 3 ? -1 : 0))
    const headDrop = (lowMood || mood === "hungry" || (eating && !detailed && f % 2 === 1) || (mood === "trick" && trick === "inspect")) ? 1 : 0

    for (let y = 0; y < size; y++) {
        // On detailed walk/fetch, skip static legs so we draw true 4-frame stride legs
        if (detailed && moving && y >= 18) continue
        const row = rows[y]
        for (let x = 0; x < size; x++) {
            const role = row[x]
            if (role === ".") continue
            let dy = 0
            if (y < upperLine) {
                dy = bodyBob
                // Lower head slightly when sad/sick/hungry/inspecting/compact-munching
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
            // Keep leg-top connected seamlessly when breathing up while paws stay planted
            if (!moving && bodyBob === -1 && y === upperLine) {
                setCell(cells, x, y - 1, role, size, spinFlip)
            }
        }
    }

    if (detailed && moving) {
        addWalkLegs24(cells, stride, spinFlip)
    }

    // Otter tail posture reflects mood (low droop when sad/sick, lively wag when active)
    if (detailed) {
        const tailPhase = lowMood ? 3 : (moving || mood === "trick" ? f % 3 : (f % 6 < 3 ? 0 : 1))
        addTail(cells, 19, 14 + bodyBob, tailPhase, true, size, spinFlip)
    } else {
        const tailPhase = lowMood ? 3 : (f % 3)
        addTail(cells, 13, 9 + bodyBob, tailPhase, false, size, spinFlip)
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
            setCell(cells, 4, 5 + dy, "S", size, spinFlip)
        }
    }

    return cells
}
