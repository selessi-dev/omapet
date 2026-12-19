// Popup-only room & house theme palettes with atmospheric window/sky/accent tokens.
.pragma library

var styles = {
    sunny: { label: "Sunny", wall: "#f5ddb0", wallAccent: "#ebd09c", floor: "#bd8459", floorShade: "#a16b44", rug: "#e8a86c", rugInner: "#f3c78e", trim: "#fff0c7", sky: "#8ecae6", light: "#fff4c2" },
    cozy:  { label: "Cozy",  wall: "#d7b39b", wallAccent: "#c79f85", floor: "#8d6049", floorShade: "#734b37", rug: "#b86f65", rugInner: "#d48c80", trim: "#f0d1b4", sky: "#e69f73", light: "#ffd39c" },
    night: { label: "Night", wall: "#4f587a", wallAccent: "#434b69", floor: "#3b3b52", floorShade: "#2f2f42", rug: "#6c7d9e", rugInner: "#8698b8", trim: "#b9c6df", sky: "#232a45", light: "#cfdcf5" }
}

var houseThemes = {
    cottage: styles,
    cabin: {
        sunny: { label: "Sunny", wall: "#c79a6b", wallAccent: "#b38454", floor: "#784d32", floorShade: "#5e3a23", rug: "#4e7a56", rugInner: "#6b9972", trim: "#f2d6b3", sky: "#94cde6", light: "#ffefc0" },
        cozy:  { label: "Cozy",  wall: "#a6764f", wallAccent: "#91623d", floor: "#5c3924", floorShade: "#452918", rug: "#3f6346", rugInner: "#57805e", trim: "#e0bd95", sky: "#d98c5f", light: "#ffcb8a" },
        night: { label: "Night", wall: "#483f4f", wallAccent: "#3b3342", floor: "#322727", floorShade: "#261d1d", rug: "#2e4d3b", rugInner: "#426952", trim: "#a89bb3", sky: "#1f2236", light: "#c7c0d9" }
    },
    garden: {
        sunny: { label: "Sunny", wall: "#b8dfee", wallAccent: "#a3d2e6", floor: "#7ab362", floorShade: "#63994d", rug: "#e8cb74", rugInner: "#f5df98", trim: "#f5f8ec", sky: "#99d6f2", light: "#fff8d1" },
        cozy:  { label: "Cozy",  wall: "#e8c49e", wallAccent: "#dbb186", floor: "#669952", floorShade: "#51803f", rug: "#d99d66", rugInner: "#ebb886", trim: "#f7e7cf", sky: "#f0ad7a", light: "#ffd7a3" },
        night: { label: "Night", wall: "#354866", wallAccent: "#2c3c57", floor: "#36573b", floorShade: "#29452e", rug: "#6c879e", rugInner: "#86a1b8", trim: "#b5cde0", sky: "#1c2840", light: "#c8dcf0" }
    },
    loft: {
        sunny: { label: "Sunny", wall: "#c7cfd9", wallAccent: "#b5bfcc", floor: "#6c7382", floorShade: "#565c69", rug: "#d98c5f", rugInner: "#eba87f", trim: "#eef2f7", sky: "#9cc9e8", light: "#fff5d6" },
        cozy:  { label: "Cozy",  wall: "#8c889e", wallAccent: "#7a768c", floor: "#525266", floorShade: "#404052", rug: "#c2765b", rugInner: "#d99177", trim: "#d8d6e3", sky: "#d4947a", light: "#ffd2a6" },
        night: { label: "Night", wall: "#2e344d", wallAccent: "#252a40", floor: "#242738", floorShade: "#1b1d2b", rug: "#7a6396", rugInner: "#957eb3", trim: "#9ba8c7", sky: "#171c30", light: "#cad6f2" }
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

// Local-time lighting: day 06:00-16:59, sunset 17:00-19:59, night 20:00-05:59.
function lightingForHour(hour) {
    if (hour >= 6 && hour < 17) return "sunny"
    if (hour >= 17 && hour < 20) return "cozy"
    return "night"
}

function styleForTime(date, houseTheme) {
    const theme = houseThemes[houseTheme] || houseThemes.cottage
    return theme[lightingForHour(date ? date.getHours() : 12)] || theme.sunny
}

function keepsakeFor(room) {
    return keepsakes[room && room.keepsake] || keepsakes.none
}
