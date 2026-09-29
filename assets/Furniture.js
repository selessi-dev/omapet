// Popup labels for room decoration. Prices live in the engine catalog.
.pragma library

var furniture = {
    cushion: { label: "Cushion", price: 2 },
    shelf: { label: "Shelf", price: 3 },
    stool: { label: "Stool", price: 4 }
}

function infoFor(id) {
    return furniture[id] || furniture.cushion
}
