// Original pixel-art cat supporting multi-color & patterned coats, facing left by default.
// Compact 16x16 bar art and detailed 24x24 panel/roaming art share unmistakable feline anatomy:
// tall pointed triangular ears with pink inner ear, petite snout & pink nose, sparkling eyes,
// collar + gold bell, tabby/calico pattern zones, white bib/mittens, and an expressive S-curved tail.
.pragma library

// --- Compact 16x16 bar sprites (fills rows 2..14 for crisp bar readability) ---

var body = [
    "................",
    "................",
    "...O...O........",
    "..ODO.ODO.......",
    "..OPBOOPDO......",
    "..OHHDBBSO......",
    ".OOBIBBBSO......",
    ".OPMMBBBSO......",
    "..OOWCCSOOOO....",
    "...OWCYBHDDBO...",
    "....OWWBDBDBO...",
    "....OWWWOBBBO...",
    ".....OBO.OBO....",
    ".....OWO.OWO....",
    ".....OOO.OOO....",
    "................"
]

var sitCompact = [
    "................",
    "................",
    "....O...O.......",
    "...ODO.ODO......",
    "...OPBOOPDO.....",
    "...OHHDBBSO.....",
    "..OOBIBBBSO.....",
    "..OPMMBBBSO.....",
    "...OOWCCSO......",
    "....OWCYBBO.....",
    "....OWWBDDBO....",
    "....OWWBBBBO....",
    "....OBOOBBBO....",
    "....OWOOWWWO....",
    "....OOOOOOOO....",
    "................"
]

var playBowCompact = [
    "................",
    "................",
    "................",
    "................",
    "...O...O........",
    "..ODO.ODO.OOO...",
    "..OPBOOPDOHDDO..",
    "..OHHDBBSOBDBO..",
    ".OOBIBBBSOBBBO..",
    ".OPMMBBBSOBBBO..",
    "..OOWCCSWBBBO...",
    "...OWCYWWOBBO...",
    "...OOWWOO.OBO...",
    "...OOWOO..OWO...",
    "...OOOO...OOO...",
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
    "........OOOOO...",
    "..O..O.OHHDDBO..",
    ".ODO.ODOBDBDBBO.",
    ".OBBOBHBBBBBWWO.",
    "OPMIBBBBBBBWWWO.",
    ".OMMMWWBBBBWWWO.",
    "..OOWWWWWWWWOO..",
    "...OOOOOOOOOO...",
    "................"
]

// --- Detailed 24x24 popup & roaming sprites ---

var portrait = [
    "........................",
    "........................",
    "....O.....O.............",
    "...ODO...ODO............",
    "...OPBO..OPDO...........",
    "..OBPBOOOBPDO...........",
    "..OHHHDHHBBSO...........",
    "..OBBBBBBBBSO...........",
    "..OBGIBBBDSSO...........",
    ".OPMIIBBDBBSO...........",
    "..OMMMMBBBBSO...........",
    "...OOOWCCCSOO...........",
    ".....OWCYCCBOOOOOO......",
    ".....OWWWCBBHHDHDBO.....",
    "......OWWBBBDBDBDBBO....",
    "......OWWWBBDBDBDBBO....",
    "......OWWWWBBBBBBBBO....",
    ".......OWWWWWOBBBBBO....",
    ".......OBBOSO.OSOBBO....",
    ".......OBBOSO.OSOBBO....",
    ".......OWWOWO.OWOWWO....",
    ".......OOOOOO.OOOOOO....",
    "........................",
    "........................"
]

var portraitSit = [
    "........................",
    ".....O.....O............",
    "....ODO...ODO...........",
    "....OPBO..OPDO..........",
    "...OBPBOOOBPDO..........",
    "...OHHHDHHBBSO..........",
    "...OBBBBBBBBSO..........",
    "...OBGIBBBDSSO..........",
    "..OPMIIBBDBBSO..........",
    "...OMMMMBBBBSO..........",
    "....OOOWCCCSO...........",
    "......OWCYCBO...........",
    "......OWWWCBBOO.........",
    "......OWWWBHDDBO........",
    "......OWWWBDBDBBO.......",
    "......OWWWBBDBDBBO......",
    "......OWWWWBBBBBBO......",
    ".......OBBOWOBBBBO......",
    ".......OBBOWOBBBBO......",
    ".......OWWOWOWWWBO......",
    ".......OOOOOOOOOOO......",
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
    ".....O.....O............",
    "....ODO...ODO...........",
    "....OPBO..OPDO.OOOO.....",
    "...OBPBOOOBPDOOHHDDO....",
    "...OHHHDHHBBSOBDBDBBO...",
    "...OBBBBBBBBSOBDBDBBO...",
    "...OBGIBBBDSSOBBBBBBO...",
    "..OPMIIBBDBBSOBBBBBBO...",
    "...OMMMMBBBBSOWWBBBO....",
    "....OOOWCCCSOOWWBBBO....",
    "......OWCYCWWWWOBBBO....",
    ".....OOWWWWWOO.OBBO.....",
    "....OOWWWOOOO..OBBO.....",
    "....OOWWOO.....OWWO.....",
    "....OOOOOO.....OOOO.....",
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
    "....O....O..............",
    "...ODO..ODO.............",
    "...OPBOOPDO.OOOOOO......",
    "..OBPBOOPBOOHHDHDBO.....",
    "..OHHHDHBBBOHDBDBBBO....",
    "..OBBBBBBBBOHDBDBBBO....",
    "..OBGIBBBBSOWWBBBBBO....",
    ".OPMIIBBBBSOWWBBBBBO....",
    "..OMMMMBBBSOWWBBBBBO....",
    "...OOOWCYCSOWWBBBBBO....",
    ".......OBBOOOOOOBBO.....",
    ".......OBBO....OBBO.....",
    ".......OWWO....OWWO.....",
    ".......OOOO....OOOO.....",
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
    "....O...OOHHHDHHBO......",
    "...ODO.ODOBDBDBDBBO.....",
    "...OPBOOPBOBDBDBBBBO....",
    "..OBPBHHBBBDBDBBBBBBO...",
    "..OBBBBBBBBDBDBBBBBBO...",
    ".OPMBIIBBBBBBBBBBWWWO...",
    "..OMMMMBBBBBBBBBWWWWO...",
    "...OOWWWWWWBBBBWWWWO....",
    "....OOWWWWWWWWWWWOO.....",
    ".....OOOOOOOOOOOOO......",
    "........................",
    "........................"
]

function setCell(cells, x, y, role, size, flipX) {
    const tx = flipX ? (size - 1 - x) : x
    if (tx >= 0 && tx < size && y >= 0 && y < size) cells.push([tx, y, role])
}

// Expressive long S-curved feline tail with tabby rings (D) and white tip (W)
function addTail(cells, anchorX, anchorY, phase, detailed, size, flipX) {
    const poses = detailed ? [
        // 0: High graceful S-curve swaying right
        [
            [0, 0, "B"], [1, 0, "O"],
            [0, -1, "O"], [1, -1, "B"], [2, -1, "D"], [3, -1, "O"],
            [1, -2, "O"], [2, -2, "B"], [3, -2, "O"],
            [0, -3, "O"], [1, -3, "D"], [2, -3, "O"],
            [0, -4, "O"], [1, -4, "B"], [2, -4, "O"],
            [0, -5, "O"], [1, -5, "D"], [2, -5, "B"], [3, -5, "O"],
            [1, -6, "O"], [2, -6, "B"], [3, -6, "O"],
            [1, -7, "O"], [2, -7, "W"], [3, -7, "W"], [4, -7, "O"],
            [2, -8, "O"], [3, -8, "O"]
        ],
        // 1: Graceful S-curve swaying inward/left
        [
            [0, 0, "B"], [1, 0, "O"],
            [0, -1, "O"], [1, -1, "B"], [2, -1, "D"], [3, -1, "O"],
            [1, -2, "O"], [2, -2, "B"], [3, -2, "O"],
            [1, -3, "O"], [2, -3, "D"], [3, -3, "O"],
            [1, -4, "O"], [2, -4, "B"], [3, -4, "O"],
            [0, -5, "O"], [1, -5, "D"], [2, -5, "O"],
            [0, -6, "O"], [1, -6, "B"], [2, -6, "O"],
            [-1, -7, "O"], [0, -7, "W"], [1, -7, "W"], [2, -7, "O"],
            [0, -8, "O"], [1, -8, "O"]
        ],
        // 2: Playful swish sweeping high right
        [
            [0, 0, "B"], [1, 0, "O"],
            [0, -1, "O"], [1, -1, "B"], [2, -1, "O"],
            [1, -2, "O"], [2, -2, "D"], [3, -2, "O"],
            [1, -3, "O"], [2, -3, "B"], [3, -3, "O"],
            [1, -4, "O"], [2, -4, "D"], [3, -4, "B"], [4, -4, "O"],
            [2, -5, "O"], [3, -5, "B"], [4, -5, "O"],
            [1, -6, "O"], [2, -6, "W"], [3, -6, "W"], [4, -6, "O"],
            [2, -7, "O"], [3, -7, "O"]
        ],
        // 3: Low drooping tail (sad / sick)
        [
            [0, -1, "O"], [1, -1, "O"],
            [0, 0, "B"], [1, 0, "D"], [2, 0, "O"],
            [0, 1, "O"], [1, 1, "O"], [2, 1, "B"], [3, 1, "O"],
            [1, 2, "O"], [2, 2, "D"], [3, 2, "W"], [4, 2, "O"],
            [2, 3, "O"], [3, 3, "W"], [4, 3, "O"],
            [3, 4, "O"]
        ]
    ] : [
        // Compact 16x16 iconic question-mark / S-curve cat tail
        [[0, 0, "B"], [1, -1, "D"], [0, -2, "B"], [1, -3, "W"]],
        [[0, 0, "B"], [1, -1, "D"], [1, -2, "B"], [0, -3, "W"]],
        [[0, 0, "B"], [1, -1, "D"], [2, -2, "B"], [2, -3, "W"]],
        [[0, 0, "B"], [1, 1, "D"], [2, 1, "W"]]
    ]
    const list = poses[phase % poses.length]
    for (const p of list) {
        setCell(cells, anchorX + p[0], anchorY + p[1], p[2], size, flipX)
    }
}

// 4-frame graceful feline gait for detailed 24x24 (replaces static legs on walk/fetch)
function addWalkLegs24(cells, stride, flipX) {
    const legFrames = [
        // 0: extended feline stride (front-near reaching forward, hind-near pushing back)
        [
            [7, 18, "O"], [8, 18, "B"], [9, 18, "O"],
            [6, 19, "O"], [7, 19, "B"], [8, 19, "O"],
            [5, 20, "O"], [6, 20, "W"], [7, 20, "O"],
            [5, 21, "O"], [6, 21, "O"],
            [10, 18, "O"], [11, 18, "S"], [12, 18, "O"],
            [11, 19, "O"], [12, 19, "W"], [13, 19, "O"],
            [11, 20, "O"], [12, 20, "O"],
            [14, 18, "O"], [15, 18, "S"], [16, 18, "O"],
            [13, 19, "O"], [14, 19, "W"], [15, 19, "O"],
            [13, 20, "O"], [14, 20, "O"],
            [17, 18, "O"], [18, 18, "B"], [19, 18, "O"],
            [18, 19, "O"], [19, 19, "B"], [20, 19, "O"],
            [19, 20, "O"], [20, 20, "W"], [21, 20, "O"],
            [19, 21, "O"], [20, 21, "O"]
        ],
        // 1: neat contact planted
        [
            [7, 18, "O"], [8, 18, "B"], [9, 18, "B"], [10, 18, "O"],
            [7, 19, "O"], [8, 19, "B"], [9, 19, "B"], [10, 19, "O"],
            [7, 20, "O"], [8, 20, "W"], [9, 20, "W"], [10, 20, "O"],
            [7, 21, "O"], [8, 21, "O"], [9, 21, "O"], [10, 21, "O"],
            [11, 18, "S"], [12, 18, "O"], [11, 19, "S"], [12, 19, "O"],
            [11, 20, "W"], [12, 20, "O"], [11, 21, "O"], [12, 21, "O"],
            [14, 18, "O"], [15, 18, "S"], [14, 19, "O"], [15, 19, "S"],
            [14, 20, "O"], [15, 20, "W"], [14, 21, "O"], [15, 21, "O"],
            [16, 18, "O"], [17, 18, "B"], [18, 18, "B"], [19, 18, "O"],
            [16, 19, "O"], [17, 19, "B"], [18, 19, "B"], [19, 19, "O"],
            [16, 20, "O"], [17, 20, "W"], [18, 20, "W"], [19, 20, "O"],
            [16, 21, "O"], [17, 21, "O"], [18, 21, "O"], [19, 21, "O"]
        ],
        // 2: passing crossover (front-far forward, hind-near forward)
        [
            [6, 18, "O"], [7, 18, "S"], [8, 18, "O"],
            [5, 19, "O"], [6, 19, "W"], [7, 19, "O"],
            [5, 20, "O"], [6, 20, "O"],
            [9, 18, "O"], [10, 18, "B"], [11, 18, "O"],
            [10, 19, "O"], [11, 19, "B"], [12, 19, "O"],
            [10, 20, "O"], [11, 20, "W"], [12, 20, "O"],
            [10, 21, "O"], [11, 21, "O"],
            [15, 18, "O"], [16, 18, "B"], [17, 18, "O"],
            [14, 19, "O"], [15, 19, "B"], [16, 19, "O"],
            [14, 20, "O"], [15, 20, "W"], [16, 20, "O"],
            [14, 21, "O"], [15, 21, "O"],
            [18, 18, "O"], [19, 18, "S"], [20, 18, "O"],
            [19, 19, "O"], [20, 19, "W"], [21, 19, "O"],
            [19, 20, "O"], [20, 20, "O"]
        ],
        // 3: nimble feline trot lift (connects cleanly at y=17 when body bobs -1)
        [
            [7, 17, "O"], [8, 17, "B"], [9, 17, "O"],
            [6, 18, "O"], [7, 18, "B"], [8, 18, "O"],
            [6, 19, "O"], [7, 19, "W"], [8, 19, "O"],
            [6, 20, "O"], [7, 20, "O"],
            [10, 17, "O"], [11, 17, "S"], [12, 17, "O"],
            [10, 18, "O"], [11, 18, "W"], [12, 18, "O"],
            [10, 19, "O"], [11, 19, "O"],
            [14, 17, "O"], [15, 17, "S"], [16, 17, "O"],
            [14, 18, "O"], [15, 18, "W"], [16, 18, "O"],
            [14, 19, "O"], [15, 19, "O"],
            [17, 17, "O"], [18, 17, "B"], [19, 17, "O"],
            [18, 18, "O"], [19, 18, "B"], [20, 18, "O"],
            [18, 19, "O"], [19, 19, "W"], [20, 19, "O"],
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
            // Gentle breathing expands only the curled back; bottom paws/tail stay grounded!
            const dy = (y <= upperLimit) ? breath : 0
            for (let x = 0; x < size; x++) {
                const role = row[x]
                if (role === ".") continue
                const ty = y + dy
                if (ty >= 0 && ty < size) cells.push([x, ty, role])
                // Fill the 1px inhale seam smoothly so the curled loaf never splits
                if (breath === -1 && y === upperLimit) cells.push([x, y, role])
            }
        }
        return cells
    }

    if (sitting) {
        const rows = detailed ? portraitSit : sitCompact
        // Contented purring chest breath without lifting seated paws off the floor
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
        // Happy smiling cat eyes (`^`), rosy purring blush, and graceful wagging S-tail
        if (detailed) {
            setCell(cells, 5, 7 + upperShift, "B", size, spinFlip)
            setCell(cells, 6, 7 + upperShift, "I", size, spinFlip)
            setCell(cells, 7, 7 + upperShift, "B", size, spinFlip)
            setCell(cells, 5, 8 + upperShift, "I", size, spinFlip)
            setCell(cells, 6, 8 + upperShift, "B", size, spinFlip)
            setCell(cells, 7, 8 + upperShift, "I", size, spinFlip)
            // Rosy purr blush + animated cute pink mouth/tongue tucked inside cheek
            setCell(cells, 7, 9 + upperShift, "P", size, spinFlip)
            if (f % 2 === 0) setCell(cells, 4, 9 + upperShift, "P", size, spinFlip)
            addTail(cells, 17, 17, f % 3, true, size, spinFlip)
        } else {
            setCell(cells, 5, 6 + upperShift, "S", size, spinFlip)
            if (f % 2 === 0) setCell(cells, 6, 7 + upperShift, "P", size, spinFlip)
            addTail(cells, 11, 11, f % 3, false, size, spinFlip)
        }
        return cells
    }

    if (playBow) {
        const rows = detailed ? portraitPlayBow : playBowCompact
        // Playful pounce-crouch wiggle with front & hind paws planted ready to spring!
        const bounce = (f % 4 < 2) ? 0 : -1
        const floorLine = detailed ? 17 : 12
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
                // Only dip head/ears on munch frames so the back outline stays seamlessly attached
                const dy = (x <= 10 && y >= 7 && y <= 15) ? munch : 0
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
    // Walk/fetch has subtle 1px lift on stride 3; idle breathes gently with paws planted!
    const bodyBob = moving ? (stride === 3 ? -1 : 0) : (lowMood ? 1 : (f % 6 === 3 ? -1 : 0))
    const headDrop = (lowMood || mood === "hungry" || (mood === "trick" && trick === "inspect") || (eating && !detailed && f % 2 === 1)) ? 1 : 0

    for (let y = 0; y < size; y++) {
        // On detailed walk/fetch, skip static legs so we draw true 4-frame stride legs!
        if (detailed && moving && y >= 18) continue
        const row = rows[y]
        for (let x = 0; x < size; x++) {
            const role = row[x]
            if (role === ".") continue
            let dy = 0
            if (y < upperLine) {
                dy = bodyBob
                if (headDrop && x < (detailed ? 13 : 9) && y < (detailed ? 11 : 8)) dy += 1
            } else if (!detailed && moving && (stride === 0 || stride === 2)) {
                // Compact 16x16 alternating paw stride
                const shift = stride === 0 ? -1 : 1
                const nx = x + shift
                if (nx >= 0 && nx < size) setCell(cells, nx, y, role, size, spinFlip)
                continue
            }
            const ty = y + dy
            if (ty >= 0 && ty < size) setCell(cells, x, ty, role, size, spinFlip)
            // Keep torso-to-leg seam solid on gentle idle inhale lift
            if (!moving && bodyBob === -1 && y === upperLine - 1) setCell(cells, x, y, role, size, spinFlip)
        }
    }

    if (detailed && moving) {
        addWalkLegs24(cells, stride, spinFlip)
    }

    // Expressive feline tail reflects mood (drooping low when sad/sick, high graceful sway otherwise!)
    if (detailed) {
        const tailPhase = lowMood ? 3 : (moving || mood === "trick" ? f % 3 : (f % 6 < 3 ? 0 : 1))
        const tailY = 14 + (moving && stride === 3 ? -1 : (lowMood ? 1 : 0))
        addTail(cells, 19, tailY, tailPhase, true, size, spinFlip)
    } else {
        const tailPhase = lowMood ? 3 : (f % 3)
        addTail(cells, 12, 9 + (lowMood ? 1 : 0), tailPhase, false, size, spinFlip)
    }

    // Natural eye blink (idle frame 10, sleepy, or sick half-closed eyes)
    const blink = f === 10 || mood === "sleepy" || mood === "sick"
    if (blink) {
        const dy = bodyBob + headDrop
        if (detailed) {
            setCell(cells, 4, 8 + dy, "B", size, spinFlip)
            setCell(cells, 5, 8 + dy, "B", size, spinFlip)
            setCell(cells, 4, 9 + dy, "I", size, spinFlip)
            setCell(cells, 5, 9 + dy, "I", size, spinFlip)
        } else {
            setCell(cells, 4, 6 + dy, "S", size, spinFlip)
        }
    }

    return cells
}
