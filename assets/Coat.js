// Semantic colors shared across species; each species supplies its own pixel masks.
.pragma library
var palettes = {
    classic: { base: "#9b6b4a", shade: "#704830", marking: "#eee1c7", outline: "#513b32" },
    honey: { base: "#c99759", shade: "#916039", marking: "#f4e4bf", outline: "#594331" },
    cocoa: { base: "#88604d", shade: "#583d35", marking: "#ead6bb", outline: "#382c2c" },
    silver: { base: "#a9b6bf", shade: "#697c8e", marking: "#f0eee6", outline: "#3d4b60" }
}
var classicBlob = { base: "#e7b86e", shade: "#b38750", marking: "#f4e4bf", outline: "#594331" }

function paletteFor(species, appearance) {
    const id = appearance ? appearance.palette : "classic"
    if (id === "classic" && species === "blob") return classicBlob
    return palettes[id] || palettes.classic
}

// Only fur cells are patterned; eyes, nose, outline, and muzzle remain readable.
// B = base, S = shade, W = light marking, M = muzzle, O = outline, I = face.
function colorFor(role, x, y, palette, pattern, species) {
    if (role === "I") return "#282730"
    if (role === "O") return palette.outline
    if (role === "S") return palette.shade
    if (role === "M") return palette.marking
    if (role === "W") return palette.marking
    if (pattern === "saddle" && (species === "dog" ? x >= 8 && x <= 11 && y <= 9 : y >= 4 && y <= 7))
        return palette.shade
    if (pattern === "speckled" && ((x * 3 + y * 5) % 11 < 2)) return palette.shade
    return palette.base
}
