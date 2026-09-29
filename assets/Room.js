// Popup-only hearth palettes. The room is cosmetic state, not simulation data.
.pragma library

var styles = {
    sunny: { label: "Sunny", wall: "#f5ddb0", floor: "#bd8459", rug: "#e8a86c", trim: "#fff0c7" },
    cozy: { label: "Cozy", wall: "#d7b39b", floor: "#8d6049", rug: "#b86f65", trim: "#f0d1b4" },
    night: { label: "Night", wall: "#5d668b", floor: "#46465f", rug: "#7182a3", trim: "#b9c6df" }
}

var keepsakes = {
    none: { label: "" },
    sprig: { label: "Sprig" },
    teapot: { label: "Teapot" },
    lamp: { label: "Lamp" }
}

function styleFor(room) {
    return styles[room && room.style] || styles.sunny
}

function keepsakeFor(room) {
    return keepsakes[room && room.keepsake] || keepsakes.none
}
