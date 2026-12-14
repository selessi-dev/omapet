// Popup-only room & house theme palettes. Cosmetic presentation only.
.pragma library

var styles = {
    sunny: { label: "Sunny", wall: "#f5ddb0", floor: "#bd8459", rug: "#e8a86c", trim: "#fff0c7" },
    cozy:  { label: "Cozy",  wall: "#d7b39b", floor: "#8d6049", rug: "#b86f65", trim: "#f0d1b4" },
    night: { label: "Night", wall: "#5d668b", floor: "#46465f", rug: "#7182a3", trim: "#b9c6df" }
}

var houseThemes = {
    cottage: styles,
    cabin: {
        sunny: { label: "Sunny", wall: "#c79a6b", floor: "#784d32", rug: "#4e7a56", trim: "#f2d6b3" },
        cozy:  { label: "Cozy",  wall: "#a6764f", floor: "#5c3924", rug: "#3f6346", trim: "#e0bd95" },
        night: { label: "Night", wall: "#4f4656", floor: "#382c2c", rug: "#2e4d3b", trim: "#a89bb3" }
    },
    garden: {
        sunny: { label: "Sunny", wall: "#b8dfee", floor: "#7ab362", rug: "#e8cb74", trim: "#f5f8ec" },
        cozy:  { label: "Cozy",  wall: "#e8c49e", floor: "#669952", rug: "#d99d66", trim: "#f7e7cf" },
        night: { label: "Night", wall: "#3c5070", floor: "#3b5e41", rug: "#6c879e", trim: "#b5cde0" }
    },
    loft: {
        sunny: { label: "Sunny", wall: "#c7cfd9", floor: "#6c7382", rug: "#d98c5f", trim: "#eef2f7" },
        cozy:  { label: "Cozy",  wall: "#8c889e", floor: "#525266", rug: "#c2765b", trim: "#d8d6e3" },
        night: { label: "Night", wall: "#343a54", floor: "#282b3d", rug: "#876ea3", trim: "#9ba8c7" }
    }
}

var keepsakes = {
    none:   { label: "" },
    sprig:  { label: "Sprig" },
    teapot: { label: "Teapot" },
    lamp:   { label: "Lamp" }
}

function styleFor(room, houseTheme) {
    const theme = houseThemes[houseTheme] || houseThemes.cottage
    return theme[room && room.style] || theme.sunny
}

function keepsakeFor(room) {
    return keepsakes[room && room.keepsake] || keepsakes.none
}
