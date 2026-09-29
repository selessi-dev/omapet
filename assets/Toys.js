// Popup labels for the small pet-owned toy basket. Prices live in the engine.
.pragma library

var toys = {
    ball: { label: "Ball", price: 0 },
    rope: { label: "Rope", price: 2 },
    bell: { label: "Bell", price: 3 }
}

function infoFor(id) {
    return toys[id] || toys.ball
}
