// Popup labels for the pet-owned toy basket. Prices live in the engine.
// Favorite-toy discovery works like treats: play/fetch with the selected toy.
.pragma library

var toys = {
    ball: { label: "Ball", price: 0 },
    rope: { label: "Rope", price: 2 },
    bell: { label: "Bell", price: 3 },
    feather: { label: "Feather Wand", price: 2 },
    squeaky: { label: "Squeaky Plush", price: 3 },
    yarn: { label: "Yarn Ball", price: 4 }
}

function infoFor(id) {
    return toys[id] || toys.ball
}
