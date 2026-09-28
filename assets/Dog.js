// Original floppy-eared farm puppy, facing left. Semantic coat roles, no state.
// Compact 16px bar art and hand-drawn 24px panel art share the same anatomy.
.pragma library
var body = [
    "................",
    "................",
    "................",
    "...OOOO.........",
    "..OBBSSO........",
    "..OBISSO........",
    ".IMMBSSO........",
    ".OMMMSSOBBBBO...",
    "..OOOWWBBBBBBO..",
    ".....OWBBBBBBO..",
    ".....OBBSSBBBO..",
    ".....OBS..OBS...",
    ".....OWO..OWO...",
    "................",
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
    "....OOO.OOOO....",
    "...OBSSOBBBBO...",
    "..OMISSSBBBBBO..",
    ".IMMMSSBBBBBBO..",
    "..OMMMWWBBSSO...",
    "...OOOOOOOOO....",
    "................",
    "................",
    "................"
]

var portrait = [
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
    ".....OOOOOO.............",
    "....OBBBBBSSO...........",
    "...OBBBBBSSSSO..........",
    "...OBBMBBSSSSO..........",
    "...OBIIBBSSSSO..........",
    "..OMBIIBBSSSSO..........",
    ".IIMMMBBBSSSSOBBBBBO....",
    ".IIMMMMBBSSSSBBBBBBBO...",
    "..OMMMMMBSSSBBBBBBBBBO..",
    "...OOOOOWWOBBBBBBBBBO...",
    ".......OWWWBBBBBBBBO....",
    "........OWWBBBBBBBBO....",
    "........OBBBSSBBBSSO....",
    "........OBBSO.OBBSO.....",
    "........OBBO..OBBO......",
    ".......OWWWO.OWWWO......",
    "........OOOO..OOOO......",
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
    "........................",
    ".............OOOOO......",
    ".....OOOOO.OOBBBBBO.....",
    "....OBBBSSOBBBBBBBBO....",
    "...OBBBBSSSBBBBBBBBBO...",
    "...OBSSBSSSBBBBBBBBBO...",
    "..OMMBBSSSSBBBBBBBBBO...",
    ".IIMMMMSSSSBBBBBBSSSO...",
    "..OMMMMMSSBBBBBSSWWSO...",
    "...OMMMMWWWWBBSSWWSO....",
    "....OOOOOOOOOOOOOOO.....",
    "........................",
    "........................"
]

function pixels(mood, frame, detailed) {
    const sleeping = mood === "sleep"
    const rows = detailed ? (sleeping ? portraitAsleep : portrait) : (sleeping ? asleep : body)
    const size = detailed ? 24 : 16
    const cells = []
    for (let y = 0; y < size; y++) {
        for (let x = 0; x < size; x++) {
            let role = rows[y][x]
            // A lifted pair of paws, rather than extra legs painted over the pose.
            if (!sleeping && (mood === "walk" || mood === "fetch") && y >= (detailed ? 18 : 11) && frame % 2)
                role = x > 0 ? rows[y][x - 1] : "."
            if (role !== ".") cells.push([x, y, role])
        }
    }
    if (!sleeping) {
        const tails = detailed ? [ [[19, 12], [20, 11], [21, 10], [22, 9]],
                                  [[19, 12], [20, 12], [21, 11], [22, 11]],
                                  [[19, 12], [20, 13], [21, 14], [22, 14]] ] : [ [[12, 7], [13, 6], [14, 5]],
                        [[12, 7], [13, 7], [14, 6]],
                        [[12, 7], [13, 8], [14, 8]] ]
        for (const pixel of tails[frame % 3]) {
            cells.push([pixel[0], pixel[1], "S"])
            if (detailed) cells.push([pixel[0], pixel[1] + 1, "B"])
        }
        if (frame === 10 || mood === "happy") {
            if (detailed) {
                cells.push([5, 9, "B"], [6, 9, "B"], [5, 10, "I"], [6, 10, "I"])
            } else cells.push([4, 5, "S"])
        }
    }
    return cells
}
