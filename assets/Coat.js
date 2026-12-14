// Semantic coat palettes & procedural pattern engine shared across all Omapet species.
// Designed for future arbitrary/randomized coat color generation without editing any sprite.
//
// Roles:
//   O = high-contrast outline     I = dark eyes & nose       G = eye catchlight
//   H = warm coat highlight       B = primary coat fur       S = velvety ear / leg shade
//   D = secondary / saddle / stripe / ear-tip                W = crisp light markings
//   M = muzzle / face mask (dark on pugs & siamese, soft cream on beagles/cats)
//   C = collar accent             Y = gold collar tag/bell   P = pink tongue / nose / inner ear
.pragma library

// Universal coat palettes (also used as fallback and for Beagles).
var palettes = {
    classic: {
        base: "#c6874b",
        highlight: "#e2aa6f",
        shade: "#8a532c",
        saddle: "#3c2f2f",
        marking: "#f7efe0",
        outline: "#241b1c",
        collar: "#d94f47"
    },
    honey: {
        base: "#dca45c",
        highlight: "#f3c783",
        shade: "#a66e35",
        saddle: "#6e4628",
        marking: "#faf2df",
        outline: "#2b1f18",
        collar: "#d94f47"
    },
    cocoa: {
        base: "#8e5f4a",
        highlight: "#b28067",
        shade: "#5f3b2e",
        saddle: "#332220",
        marking: "#f1e3cf",
        outline: "#1f1617",
        collar: "#d94f47"
    },
    silver: {
        base: "#9eb0bd",
        highlight: "#c6d4de",
        shade: "#667b8d",
        saddle: "#354457",
        marking: "#f3f4f0",
        outline: "#1c2430",
        collar: "#5b7fb8"
    },
    // Extended palettes ready for randomized coat selection
    obsidian: {
        base: "#33313b",
        highlight: "#514e5e",
        shade: "#222029",
        saddle: "#18161e",
        marking: "#eceae4",
        outline: "#111016",
        collar: "#d94f47"
    },
    cream: {
        base: "#efe4cd",
        highlight: "#fbf5e8",
        shade: "#c9b798",
        saddle: "#9c8767",
        marking: "#fffcf5",
        outline: "#342c24",
        collar: "#d94f47"
    },
    ginger: {
        base: "#df8b3e",
        highlight: "#f3b46b",
        shade: "#b56124",
        saddle: "#863e17",
        marking: "#faf2e4",
        outline: "#2b1912",
        collar: "#3c9a8e"
    },
    siamese: {
        base: "#efe2cb",
        highlight: "#faf3e3",
        shade: "#c9b394",
        saddle: "#4a3830",
        muzzle: "#4a3830",
        marking: "#faf5ea",
        outline: "#261d19",
        collar: "#4e86b8"
    }
}

// Breed-authentic overrides for the core 4 coat slots so every species looks true-to-life
// while staying 100% compatible with version-1 appearance IDs.
var speciesPalettes = {
    labrador: {
        // Yellow Lab, Fox-Red Lab, Chocolate Lab, Black/Charcoal Lab
        classic: { base: "#e3c584", highlight: "#f6dfab", shade: "#ba9856", saddle: "#a58344", muzzle: "#ebd49e", marking: "#f7ecd2", outline: "#2d2419", collar: "#c94a44" },
        honey:   { base: "#c97942", highlight: "#e29a62", shade: "#995328", saddle: "#82421d", muzzle: "#d9925c", marking: "#f2dcc2", outline: "#291810", collar: "#3d8c68" },
        cocoa:   { base: "#6e4736", highlight: "#8f624e", shade: "#4d2f23", saddle: "#3d241b", muzzle: "#7c5341", marking: "#c9ae98", outline: "#1c120e", collar: "#d94f47" },
        silver:  { base: "#434752", highlight: "#686e7d", shade: "#2c3038", saddle: "#20232a", muzzle: "#525764", marking: "#b4bac4", outline: "#14161c", collar: "#4b82c4" }
    },
    golden: {
        // Classic Gold, Honey Gold, Deep Red-Golden, English Cream Golden
        classic: { base: "#dfa54d", highlight: "#f7cb79", shade: "#b3782c", saddle: "#9e6622", muzzle: "#f0cb88", marking: "#fbf0d4", outline: "#2c1f14", collar: "#c94a44" },
        honey:   { base: "#e8bb66", highlight: "#fbe09b", shade: "#be8f42", saddle: "#a67932", muzzle: "#f7dfb0", marking: "#fdf5e0", outline: "#2e2215", collar: "#3f8d7e" },
        cocoa:   { base: "#c46c35", highlight: "#e08d52", shade: "#944920", saddle: "#7b3917", muzzle: "#d99162", marking: "#f3dbc0", outline: "#28150e", collar: "#3e78a8" },
        silver:  { base: "#efe3c8", highlight: "#fcf6e6", shade: "#cab998", saddle: "#b5a280", muzzle: "#f7efe0", marking: "#fffcf4", outline: "#332c22", collar: "#c94a44" }
    },
    poodle: {
        // Classic Cream/White, Apricot, Chocolate, Silver/Charcoal Poodle
        classic: { base: "#f2ece2", highlight: "#ffffff", shade: "#ccc3b8", saddle: "#b4aaa0", muzzle: "#f7f3ec", marking: "#ffffff", outline: "#2d282c", collar: "#d95b7a" },
        honey:   { base: "#e39c62", highlight: "#f8be89", shade: "#b8723d", saddle: "#9e5c2c", muzzle: "#efb480", marking: "#fce7cf", outline: "#2c1c14", collar: "#4c89b5" },
        cocoa:   { base: "#6e4b3d", highlight: "#916958", shade: "#4d3228", saddle: "#3b251d", muzzle: "#825b4b", marking: "#b99c8c", outline: "#1c1311", collar: "#e06c88" },
        silver:  { base: "#9ba6b4", highlight: "#c4ceda", shade: "#6d7887", saddle: "#4b5563", muzzle: "#b3bdc9", marking: "#e5ebf0", outline: "#1d222b", collar: "#7c65b8" }
    },
    pug: {
        // Fawn w/ Black Mask, Apricot w/ Black Mask, Black Pug, Silver-Fawn w/ Black Mask
        classic: { base: "#dcc194", highlight: "#f2ddb7", shade: "#b39567", saddle: "#2c2427", muzzle: "#2c2427", marking: "#efe1c6", outline: "#1d171a", collar: "#d94f47" },
        honey:   { base: "#dfaa6b", highlight: "#f5c991", shade: "#b57f45", saddle: "#2b2123", muzzle: "#2b2123", marking: "#f5dfbe", outline: "#1e1618", collar: "#3d8c78" },
        cocoa:   { base: "#3f3b47", highlight: "#635e6f", shade: "#2a2732", saddle: "#1d1b24", muzzle: "#1d1b24", marking: "#6e687a", outline: "#121118", collar: "#d94f47" },
        silver:  { base: "#c8c5bc", highlight: "#e3e0d8", shade: "#99968d", saddle: "#2b262a", muzzle: "#2b262a", marking: "#eceae2", outline: "#1b181c", collar: "#4b7eb8" }
    },
    cat: {
        // Orange Tabby, Calico, Tuxedo Black & White, Russian Blue / Silver Tabby
        classic: { base: "#df8b3e", highlight: "#f3b46b", shade: "#b56124", saddle: "#863e17", muzzle: "#faf2e4", marking: "#faf2e4", outline: "#2b1912", collar: "#3c9a8e" },
        honey:   { base: "#f4e6cf", highlight: "#fff9ed", shade: "#dc8a45", saddle: "#382d32", muzzle: "#fff9ed", marking: "#ffffff", outline: "#241d22", collar: "#d94f47" },
        cocoa:   { base: "#3d3a46", highlight: "#605b6d", shade: "#282630", saddle: "#1e1c25", muzzle: "#f7f5f0", marking: "#f7f5f0", outline: "#131219", collar: "#d94f47" },
        silver:  { base: "#8e9dab", highlight: "#b8c4d0", shade: "#637282", saddle: "#404d5c", muzzle: "#eef2f5", marking: "#eef2f5", outline: "#1c232d", collar: "#7c65b8" }
    }
}

var classicBlob = {
    base: "#e7b86e",
    highlight: "#f5d393",
    shade: "#b38750",
    saddle: "#8c6239",
    marking: "#f4e4bf",
    outline: "#3a2b22",
    collar: "#d94f47"
}

function clampByte(n) {
    return Math.max(0, Math.min(255, Math.round(n)))
}

function rgbToHex(r, g, b) {
    return "#" + [r, g, b].map(v => clampByte(v).toString(16).padStart(2, "0")).join("")
}

function shiftHex(hex, factor) {
    const clean = String(hex || "").replace(/^#/, "")
    if (!/^[0-9a-fA-F]{6}$/.test(clean)) return "#c6874b"
    const r = parseInt(clean.slice(0, 2), 16)
    const g = parseInt(clean.slice(2, 4), 16)
    const b = parseInt(clean.slice(4, 6), 16)
    if (factor >= 1) {
        const t = factor - 1
        return rgbToHex(r + (255 - r) * t, g + (255 - g) * t, b + (255 - b) * t)
    }
    return rgbToHex(r * factor, g * factor, b * factor)
}

// Build a full shaded coat palette from any single hex color (for randomized v2 genetic coats).
function fromHex(baseHex, markingHex, collarHex, species, paletteId) {
    const base = /^#[0-9a-fA-F]{6}$/.test(String(baseHex || "")) ? baseHex.toLowerCase() : "#c6874b"
    const marking = /^#[0-9a-fA-F]{6}$/.test(String(markingHex || "")) ? markingHex.toLowerCase() : "#f7efe0"
    const collar = /^#[0-9a-fA-F]{6}$/.test(String(collarHex || "")) ? collarHex.toLowerCase() : "#d94f47"
    const pal = {
        base: base,
        highlight: shiftHex(base, 1.28),
        shade: shiftHex(base, 0.72),
        saddle: shiftHex(base, 0.44),
        marking: marking,
        outline: shiftHex(base, 0.24),
        collar: collar
    }
    // Preserve breed-defining face masks & points even on randomized/blended coats!
    if (species === "pug") {
        pal.muzzle = "#2b2428"
        pal.saddle = "#2b2428"
    } else if (species === "cat" && paletteId === "siamese") {
        pal.muzzle = "#4a3830"
        pal.saddle = "#4a3830"
    }
    return pal
}

function paletteFor(species, appearance) {
    if (appearance && appearance.color && /^#[0-9a-fA-F]{6}$/.test(appearance.color)) {
        return fromHex(appearance.color, appearance.marking, appearance.collar, species, appearance.palette)
    }
    const id = appearance ? appearance.palette : "classic"
    if (id === "classic" && species === "blob") return classicBlob
    const bySpecies = speciesPalettes[species]
    if (bySpecies && bySpecies[id]) return bySpecies[id]
    return palettes[id] || (bySpecies && bySpecies.classic) || palettes.classic
}

// Only fur cells (B, D) are patterned; eyes, nose, outline, collar, muzzle, and markings stay readable.
function colorFor(role, x, y, palette, pattern, species) {
    if (role === "I") return "#1f1b24"
    if (role === "G") return "#ffffff"
    if (role === "O") return palette.outline
    if (role === "C") return palette.collar || "#d94f47"
    if (role === "Y") return "#f4cf5d"
    if (role === "P") return "#f28ca0"
    if (role === "M") return palette.muzzle || palette.marking
    if (role === "W") return palette.marking
    if (role === "S") return palette.shade
    if (role === "H") return palette.highlight
    if (role === "D") {
        // Keep pug's dark ears/wrinkles even on solid coats; soften dog saddles on solid coats.
        if (pattern === "solid" && species !== "pug") return palette.shade
        return palette.saddle
    }
    // Procedural fur patterns on primary coat role `B`
    if (pattern === "tuxedo" && y >= 11 && x >= 5 && x <= 11)
        return palette.marking
    if (pattern === "tabby" && ((x + (y % 2)) % 3 === 0))
        return palette.saddle
    if (pattern === "calico") {
        if (((x * 3 + y * 2) % 11) < 3) return palette.saddle
        if (((x * 5 + y * 3) % 13) < 3) return palette.shade
    }
    if (pattern === "saddle" && (species === "blob" ? (y >= 4 && y <= 7) : (x >= 8 && x <= 12 && y <= 10)))
        return palette.saddle
    if (pattern === "speckled" && ((x * 3 + y * 5) % 11 < 2))
        return palette.saddle
    return palette.base
}
