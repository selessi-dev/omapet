.pragma library
// Original pixel-art poodle, facing left by default.
// Compact 16x16 bar art and detailed 24x24 panel/roaming art share unmistakable poodle anatomy:
// fluffy curly cloud topknot, rounded pom-pom ears, refined aristocratic snout, puffy cloud chest ruff,
// sculpted slim waist, slender legs with cute ankle pom-poms, collar + gold tag, and wagging pom-pom tail.

// --- Compact 16x16 bar sprites (fills rows 2..14 for crisp bar readability) ---

var body = [
    "................",
    "................",
    "....OOOOO.......",
    "...OHBHBHO......",
    "...OHBBBSSO.....",
    "..OOBIBBSSSO....",
    ".OIMMBBBSSSO....",
    "..OOOMCCSSSO....",
    "....OHYCBBOOO...",
    "...OHBHBHBBBBO..",
    "...OHBBHOOBBBO..",
    "....OOBO..OBO...",
    "....OHWO.OHWO...",
    ".....OBO..OBO...",
    ".....OOO..OOO...",
    "................"
]

var sitCompact = [
    "................",
    "................",
    "....OOOOO.......",
    "...OHBHBHO......",
    "...OHBBBSSO.....",
    "..OOBIBBSSSO....",
    ".OIMMBBBSSSO....",
    "..OOMPCCSSSO....",
    "....OHYCBBO.....",
    "...OHBHBHBBO....",
    "...OHBBHBBBBO...",
    "....OOBOOBBBO...",
    "....OHWOOHWBO...",
    ".....OBOOBBBO...",
    ".....OOOOOOOO...",
    "................"
]

var playBowCompact = [
    "................",
    "................",
    "................",
    "................",
    "...OOOOO........",
    "..OHBHBHO.OOO...",
    "..OHBBBSSOBBBO..",
    ".OOBIBBSSBBBBO..",
    "OIMMBBBSSBBBBO..",
    ".OOOMCCSSOBBBO..",
    "...OHBYCOOBBO...",
    "..OHBBHO..OBO...",
    "..OHWOO..OHWO...",
    ".OOBO.....OBO...",
    ".OOOO.....OOO...",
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
    "...OOOO.OOOOO...",
    "..OHBHOOHBHBHO..",
    "..OHBBSSBBBHBO..",
    ".OOBISSSBBBHWO..",
    "OIMMSSSSBBHWWO..",
    ".OOOMWHWBBBBBO..",
    "...OOOOOOOOOO...",
    "................",
    "................"
]

// --- Detailed 24x24 popup & roaming sprites ---

var portrait = [
    "........................",
    "........................",
    ".....OOOOOOO............",
    "....OHHBHBHHO...........",
    "...OHBHHBHBHHO..........",
    "...OHBHBHBBHSO..........",
    "....OOBBBBBSSOO.........",
    "...OOBBBBBSSBSSO........",
    "..OOBGIBBBBSSBSSO.......",
    ".OIMMIIBBBBSSBSSO.......",
    ".OIMMMMBBBBSSBSO........",
    "..OOOMMCCBBSSSO.........",
    ".....OOCYCCSSOO.........",
    ".....OHBHBCCBOOOOOO.....",
    "....OHBHHBHBHBBBBBBBO...",
    "....OHBBHBHBBBBBBBBBO...",
    ".....OHBHBHBBOBBBBBBO...",
    "......OOHBHSOOOBBBBBO...",
    ".......OBOOSO..OSOOBO...",
    "......OHWHOWO..OWOHWHO..",
    ".......OBOOSO..OSOOBO...",
    ".......OOOOOO..OOOOOO...",
    "........................",
    "........................"
]

var portraitSit = [
    "........................",
    "........................",
    "......OOOOOOO...........",
    ".....OHHBHBHHO..........",
    "....OHBHHBHBHHO.........",
    "....OHBHBHBBHSO.........",
    ".....OOBBBBBSSOO........",
    "....OOBBBBBSSBSSO.......",
    "...OOBGIBBBBSSBSSO......",
    "..OIMMIIBBBBSSBSSO......",
    "..OIMMMMBBBBSSBSO.......",
    "...OOMMPCCBBSSSO........",
    ".....OOOCYCCSSOO........",
    "......OHBHBCCBO.........",
    ".....OHBHHBHBHBO........",
    ".....OHBBHBHBBBBO.......",
    ".....OHBHBHBBBBBBO......",
    "......OOHBHOBBBBBBO.....",
    ".......OBOOSOBBBBBO.....",
    "......OHWHOWOOHWHBO.....",
    ".......OBOOSOOBBBBO.....",
    ".......OOOOOOOOOOOO.....",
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
    "....OOOOOOO.............",
    "...OHHBHBHHO...OOOOO....",
    "..OHBHHBHBHHO.OBBBBBO...",
    "..OHBHBHBBHSOOBBBBBBO...",
    "...OOBBBBBSSOBBBBBBBO...",
    "..OOBBBBBSSBSBBBBBBBO...",
    ".OOBGIBBBBSSBSSBBBBBO...",
    "OIMMIIBBBBSSBSOOBBBBO...",
    "OIMMMMBBBBSSSO.OOBBBO...",
    ".OOOMMCCBBSSOO.OSOOBO...",
    "....OOCYCCSO...OSOOBO...",
    "....OHBHBHBO...OSOOBO...",
    "...OHBHHBHO....OSOOBO...",
    "..OHWHOOWO.....OWOHWHO..",
    "..OOBO.OSO.....OSOOBO...",
    "..OOOO.OOO.....OOOOOO...",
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
    "..OOOOOO................",
    ".OHBHBHHO...............",
    ".OHBHHBHO....OOOOOO.....",
    ".OHBHBHBSOOOBBBBBBO.....",
    "..OOBBBBSSBSBBBBBBBBO...",
    ".OOBGIBBSSBSBBBBBBBBO...",
    ".OIMIIBBSSBSBBBBBBBBO...",
    ".OIMMMBBSSSOHBBBBBBBO...",
    ".OIMMMBCCSSHBHBBBBBBO...",
    "..OOOMCYCCHBHBOBBBBBO...",
    ".....OOHBHBHSOOBBBBBO...",
    ".......OBOOSO..OSOOBO...",
    "......OHWHOWO..OWOHWHO..",
    ".......OBOOSO..OSOOBO...",
    ".......OOOOOO..OOOOOO...",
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
    "..........OOOOOOO.......",
    "........OOHBHBHBHOO.....",
    "...OOOOOOHBHHBHBHBHO....",
    "..OHBHBHOOHBHBHBBBBBO...",
    ".OHBHHBHBSSBBBBBBBBBO...",
    "..OOBBBBSSBSBBBBBHWHO...",
    "..OOBBBBSSBSSBBBHWHWO...",
    ".OIMMIIBBSSBSSBBHWHWO...",
    ".OIMMMMBBSSBSBBBBHWBO...",
    "..OOOMMWHWSSBBBBBBBBO...",
    "...OOWHWHWBBBBBBBBBO....",
    "....OOOOOOOOOOOOOOO.....",
    "........................",
    "........................"
]

function setCell(cells, x, y, role, size, flipX) {
    const tx = flipX ? (size - 1 - x) : x
    if (tx >= 0 && tx < size && y >= 0 && y < size) cells.push([tx, y, role])
}

// Signature poodle pom-pom tail: upright slender stem topped with a round curly puff ball
function addTail(cells, anchorX, anchorY, phase, detailed, size, flipX) {
    const poses = detailed ? [
        // 0: Upright proud pom-pom
        [
            [0, 0, "B"], [1, 0, "O"], [0, -1, "B"], [-1, -1, "O"], [1, -1, "O"],
            [-1, -2, "O"], [0, -2, "B"], [1, -2, "O"],
            [-2, -3, "O"], [-1, -3, "H"], [0, -3, "B"], [1, -3, "H"], [2, -3, "O"],
            [-2, -4, "O"], [-1, -4, "W"], [0, -4, "H"], [1, -4, "W"], [2, -4, "O"],
            [-2, -5, "O"], [-1, -5, "H"], [0, -5, "W"], [1, -5, "H"], [2, -5, "O"],
            [-1, -6, "O"], [0, -6, "O"], [1, -6, "O"]
        ],
        // 1: Cheerful wag right
        [
            [0, 0, "B"], [1, 0, "O"], [1, -1, "B"], [0, -1, "O"], [2, -1, "O"],
            [0, -2, "O"], [1, -2, "B"], [2, -2, "O"],
            [-1, -3, "O"], [0, -3, "H"], [1, -3, "B"], [2, -3, "H"], [3, -3, "O"],
            [-1, -4, "O"], [0, -4, "W"], [1, -4, "H"], [2, -4, "W"], [3, -4, "O"],
            [-1, -5, "O"], [0, -5, "H"], [1, -5, "W"], [2, -5, "H"], [3, -5, "O"],
            [0, -6, "O"], [1, -6, "O"], [2, -6, "O"]
        ],
        // 2: Perked forward wag
        [
            [0, 0, "B"], [1, 0, "O"], [-1, -1, "B"], [-2, -1, "O"], [0, -1, "O"],
            [-2, -2, "O"], [-1, -2, "B"], [0, -2, "O"],
            [-3, -3, "O"], [-2, -3, "H"], [-1, -3, "B"], [0, -3, "H"], [1, -3, "O"],
            [-3, -4, "O"], [-2, -4, "W"], [-1, -4, "H"], [0, -4, "W"], [1, -4, "O"],
            [-3, -5, "O"], [-2, -5, "H"], [-1, -5, "W"], [0, -5, "H"], [1, -5, "O"],
            [-2, -6, "O"], [-1, -6, "O"], [0, -6, "O"]
        ],
        // 3: Low relaxed / sad droop
        [
            [0, 0, "B"], [1, 0, "O"], [1, 1, "B"], [0, 1, "O"], [2, 1, "O"],
            [0, 2, "O"], [1, 2, "H"], [2, 2, "W"], [3, 2, "O"],
            [0, 3, "O"], [1, 3, "W"], [2, 3, "B"], [3, 3, "O"],
            [1, 4, "O"], [2, 4, "O"]
        ]
    ] : [
        // Compact 16x16 upright pom-pom
        [[0, 0, "B"], [0, -1, "B"], [0, -2, "H"], [1, -2, "W"], [0, -3, "W"], [1, -3, "H"]],
        // Wag right
        [[0, 0, "B"], [1, -1, "B"], [1, -2, "H"], [2, -2, "W"], [1, -3, "W"], [2, -3, "H"]],
        // Wag forward
        [[0, 0, "B"], [0, -1, "B"], [-1, -2, "H"], [0, -2, "W"], [-1, -3, "W"], [0, -3, "H"]],
        // Low droop
        [[0, 0, "B"], [1, 1, "H"], [2, 1, "W"], [1, 2, "W"], [2, 2, "H"]]
    ]
    const list = poses[phase % poses.length]
    for (const p of list) {
        setCell(cells, anchorX + p[0], anchorY + p[1], p[2], size, flipX)
    }
}

// 4-frame graceful poodle prance/trot legs with fluffy ankle pom-poms (detailed 24x24)
function addWalkLegs24(cells, stride, flipX) {
    const legFrames = [
        // 0: Extended stride (near front reaching forward, near hind pushing back)
        [
            [7, 18, "O"], [8, 18, "B"], [9, 18, "O"],
            [5, 19, "O"], [6, 19, "H"], [7, 19, "W"], [8, 19, "H"], [9, 19, "O"],
            [6, 20, "O"], [7, 20, "B"], [8, 20, "O"],
            [6, 21, "O"], [7, 21, "O"], [8, 21, "O"],
            [10, 18, "O"], [11, 18, "S"], [12, 18, "O"],
            [11, 19, "O"], [12, 19, "W"], [13, 19, "O"],
            [12, 20, "O"], [13, 20, "S"], [14, 20, "O"],
            [15, 18, "O"], [16, 18, "S"], [17, 18, "O"],
            [14, 19, "O"], [15, 19, "W"], [16, 19, "O"],
            [14, 20, "O"], [15, 20, "S"], [16, 20, "O"],
            [18, 18, "O"], [19, 18, "B"], [20, 18, "O"],
            [18, 19, "O"], [19, 19, "H"], [20, 19, "W"], [21, 19, "H"], [22, 19, "O"],
            [19, 20, "O"], [20, 20, "B"], [21, 20, "O"],
            [19, 21, "O"], [20, 21, "O"], [21, 21, "O"]
        ],
        // 1: Poised contact planted
        [
            [7, 18, "O"], [8, 18, "B"], [9, 18, "O"], [10, 18, "O"], [11, 18, "S"], [12, 18, "O"],
            [6, 19, "O"], [7, 19, "H"], [8, 19, "W"], [9, 19, "H"], [10, 19, "O"], [11, 19, "W"], [12, 19, "O"],
            [7, 20, "O"], [8, 20, "B"], [9, 20, "O"], [10, 20, "O"], [11, 20, "S"], [12, 20, "O"],
            [7, 21, "O"], [8, 21, "O"], [9, 21, "O"], [10, 21, "O"], [11, 21, "O"], [12, 21, "O"],
            [15, 18, "O"], [16, 18, "S"], [17, 18, "O"], [18, 18, "O"], [19, 18, "B"], [20, 18, "O"],
            [15, 19, "O"], [16, 19, "W"], [17, 19, "O"], [18, 19, "H"], [19, 19, "W"], [20, 19, "H"], [21, 19, "O"],
            [15, 20, "O"], [16, 20, "S"], [17, 20, "O"], [18, 20, "O"], [19, 20, "B"], [20, 20, "O"],
            [15, 21, "O"], [16, 21, "O"], [17, 21, "O"], [18, 21, "O"], [19, 21, "O"], [20, 21, "O"]
        ],
        // 2: Passing crossover (far front forward, near hind stepping forward)
        [
            [6, 18, "O"], [7, 18, "S"], [8, 18, "O"],
            [5, 19, "O"], [6, 19, "W"], [7, 19, "O"],
            [5, 20, "O"], [6, 20, "S"], [7, 20, "O"],
            [8, 18, "O"], [9, 18, "B"], [10, 18, "O"],
            [8, 19, "O"], [9, 19, "H"], [10, 19, "W"], [11, 19, "H"], [12, 19, "O"],
            [9, 20, "O"], [10, 20, "B"], [11, 20, "O"],
            [9, 21, "O"], [10, 21, "O"], [11, 21, "O"],
            [16, 18, "O"], [17, 18, "B"], [18, 18, "O"],
            [15, 19, "O"], [16, 19, "H"], [17, 19, "W"], [18, 19, "H"], [19, 19, "O"],
            [16, 20, "O"], [17, 20, "B"], [18, 20, "O"],
            [16, 21, "O"], [17, 21, "O"], [18, 21, "O"],
            [19, 18, "O"], [20, 18, "S"], [21, 18, "O"],
            [20, 19, "O"], [21, 19, "W"], [22, 19, "O"],
            [20, 20, "O"], [21, 20, "S"], [22, 20, "O"]
        ],
        // 3: Lively poodle prance lift (connects seamlessly to -1 lifted body)
        [
            [7, 17, "O"], [8, 17, "B"], [9, 17, "O"],
            [5, 18, "O"], [6, 18, "H"], [7, 18, "W"], [8, 18, "H"], [9, 18, "O"],
            [6, 19, "O"], [7, 19, "B"], [8, 19, "O"],
            [6, 20, "O"], [7, 20, "O"], [8, 20, "O"],
            [10, 17, "O"], [11, 17, "S"], [12, 17, "O"],
            [10, 18, "O"], [11, 18, "W"], [12, 18, "O"],
            [10, 19, "O"], [11, 19, "S"], [12, 19, "O"],
            [10, 20, "O"], [11, 20, "O"], [12, 20, "O"],
            [15, 17, "O"], [16, 17, "S"], [17, 17, "O"],
            [15, 18, "O"], [16, 18, "W"], [17, 18, "O"],
            [15, 19, "O"], [16, 19, "S"], [17, 19, "O"],
            [15, 20, "O"], [16, 20, "O"], [17, 20, "O"],
            [18, 17, "O"], [19, 17, "B"], [20, 17, "O"],
            [17, 18, "O"], [18, 18, "H"], [19, 18, "W"], [20, 18, "H"], [21, 18, "O"],
            [18, 19, "O"], [19, 19, "B"], [20, 19, "O"],
            [18, 20, "O"], [19, 20, "O"], [20, 20, "O"]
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
        const upperLimit = detailed ? 15 : 9
        for (let y = 0; y < size; y++) {
            const row = rows[y]
            const dy = (y <= upperLimit) ? breath : 0
            for (let x = 0; x < size; x++) {
                const role = row[x]
                if (role === ".") continue
                const ty = y + dy
                if (ty >= 0 && ty < size) cells.push([x, ty, role])
                // Keep seamless chest bridge when upper back lifts by 1px
                if (breath === -1 && y === upperLimit) cells.push([x, y, role])
            }
        }
        return cells
    }

    if (sitting) {
        const rows = detailed ? portraitSit : sitCompact
        const upperShift = (f % 4 < 2) ? 0 : -1
        const floorLine = detailed ? 19 : 12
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
        // Happy smiling eyes (`^`), blush, panting pink tongue, and wagging pom-pom tail
        if (detailed) {
            setCell(cells, 6, 8 + upperShift, "I", size, spinFlip)
            setCell(cells, 7, 8 + upperShift, "B", size, spinFlip)
            setCell(cells, 5, 9 + upperShift, "I", size, spinFlip)
            setCell(cells, 6, 9 + upperShift, "B", size, spinFlip)
            setCell(cells, 7, 9 + upperShift, "I", size, spinFlip)
            setCell(cells, 8, 10 + upperShift, "P", size, spinFlip)
            if (f % 2 === 0) setCell(cells, 7, 12 + upperShift, "P", size, spinFlip)
            addTail(cells, 18, 18, f % 3, true, size, spinFlip)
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
        const floorLine = detailed ? 19 : 12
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
                // Dip only the front topknot/face/snout during munch so the back outline never detaches
                const dy = (x < 9 && y >= 7 && y < 17) ? munch : 0
                const ty = y + dy
                if (ty >= 0 && ty < size) cells.push([x, ty, role])
            }
        }
        addTail(cells, 20, 14, f % 3, true, size, false)
        return cells
    }

    // Standard standing / walking / fetching / trick / expressive moods
    const rows = detailed ? portrait : body
    const upperLine = detailed ? 18 : 12
    const stride = f % 4
    // Walk/fetch has a buoyant prance lift on frame 3; idle breathes gently with paws planted
    const bodyBob = moving ? (stride === 3 ? -1 : 0) : (lowMood ? 1 : (f % 6 === 3 ? -1 : 0))
    const headDrop = (lowMood || mood === "hungry" || (mood === "trick" && trick === "inspect")) ? 1 : 0

    for (let y = 0; y < size; y++) {
        // On detailed walk/fetch, replace static legs with the true 4-frame poodle stride
        if (detailed && moving && y >= 18) continue
        const row = rows[y]
        for (let x = 0; x < size; x++) {
            const role = row[x]
            if (role === ".") continue
            let dy = 0
            if (y < upperLine) {
                dy = bodyBob
                if (headDrop && x < (detailed ? 17 : 11) && y < (detailed ? 13 : 8)) dy += 1
            } else if (!detailed && moving && (stride === 0 || stride === 2)) {
                // Compact 16x16 alternating paw stride
                const shift = stride === 0 ? -1 : 1
                const nx = x + shift
                if (nx >= 0 && nx < size) setCell(cells, nx, y, role, size, spinFlip)
                continue
            }
            const ty = y + dy
            if (ty >= 0 && ty < size) setCell(cells, x, ty, role, size, spinFlip)
            // Keep slender leg shafts connected cleanly during idle -1 inhale breath
            if (!moving && bodyBob === -1 && y === upperLine) {
                setCell(cells, x, y - 1, role, size, spinFlip)
            }
        }
    }

    if (detailed && moving) {
        addWalkLegs24(cells, stride, spinFlip)
    }

    // Pom-pom tail reflects mood (drooped when sad/sick, lively wag when active)
    if (detailed) {
        const tailPhase = lowMood ? 3 : (moving || mood === "trick" ? f % 3 : (f % 6 < 3 ? 0 : 1))
        addTail(cells, 20, 14 + (moving && stride === 3 ? -1 : 0), tailPhase, true, size, spinFlip)
    } else {
        const tailPhase = lowMood ? 3 : (f % 3)
        addTail(cells, 13, 9, tailPhase, false, size, spinFlip)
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
            setCell(cells, 5, 5 + dy, "S", size, spinFlip)
        }
    }

    return cells
}
