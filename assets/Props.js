// Semantic overlay art shared by compact and detailed pet renderers.
.pragma library

function rectangles(mood, frame, dog, detailed, marking, fur, toy, trick) {
    const grid = detailed ? 24 : 16
    const props = []
    function add(color, x, y, width, height) { props.push([color, x, y, width, height]) }

    if (dog && mood === "sick") add("#aabd8b", detailed ? 4 : 3, detailed ? 12 : 7, 2, 1)
    if (mood === "dirty") {
        add("#806747", detailed ? 8 : 3, detailed ? 13 : 4, 2, 2)
        add("#806747", grid - 5, grid - 6, 2, 2)
    }
    if (mood === "sleep" || mood === "sleepy") {
        const z = dog ? marking : fur
        add(z, grid - 4, 0, 3, 1)
        add(z, grid - 3, 1, 1, 1)
        add(z, grid - 4, 2, 3, 1)
    }
    if (mood === "happy") {
        add("#e88a9d", 7, 0, 1, 1)
        add("#e88a9d", 9, 0, 1, 1)
        add("#e88a9d", 7, 1, 3, 1)
        add("#e88a9d", 8, 2, 1, 1)
    }
    if (mood === "trick") {
        if (trick === "inspect") {
            add("#e8d287", 1, detailed ? 9 : 5, 3, 1)
            add("#e8d287", 2, detailed ? 8 : 4, 1, 3)
        } else if (trick === "snuggle") {
            add("#e88a9d", detailed ? 8 : 6, detailed ? 3 : 1, 2, 1)
            add("#e88a9d", detailed ? 9 : 7, detailed ? 4 : 2, 1, 1)
        } else {
            add("#e8d287", 2, 2, 1, 1)
            add("#e8d287", grid - 3, 3, 1, 1)
            add("#e8d287", grid / 2, 1, 1, 1)
        }
    }
    if (mood === "play" || mood === "fetch" || mood === "attention") {
        const activeToy = mood === "attention" ? "ball" : (toy || "ball")
        if (activeToy === "rope") {
            const ropeX = mood === "fetch" ? [0, grid / 2 - 2, grid - 5][frame % 3] : (frame % 2 ? grid - 5 : 0)
            add("#c88959", ropeX, grid - 3, 5, 1)
            add("#f0d27a", ropeX + 1, grid - 4, 3, 1)
        } else if (activeToy === "bell") {
            const bellX = mood === "fetch" ? [0, grid / 2 - 1, grid - 3][frame % 3] : (frame % 2 ? grid - 3 : 0)
            add("#e8d287", bellX, grid - 3, 3, 3)
            add("#806747", bellX + 1, grid - 1, 1, 1)
        } else {
            const ballX = mood === "fetch" ? [0, grid / 2 - 1, grid - 3][frame % 3] : (frame % 2 ? grid - 3 : 0)
            add("#98c5be", ballX, grid - 4, 3, 3)
        }
    }
    if (mood === "eat" || mood === "hungry") {
        const bowlX = dog ? 0 : 6
        const bowlY = grid - 4
        // The light rim keeps the bowl distinct from every hearth floor palette.
        add("#f2df9b", bowlX, bowlY, 5, 3)
        add("#d97550", bowlX + 1, bowlY + 1, 3, 1)
        add("#f0d27a", bowlX + 1, bowlY, 3, 1)
    }
    return props
}
