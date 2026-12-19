
const fs = require("fs");

function parse(text) {
    const value = text.trim();

    if (!/^[+-]?\d+$/.test(value)) {
        return null;
    }

    const number = Number(value);

    return Number.isSafeInteger(number) ? number : null;
}

const lines = fs.readFileSync(0, "utf8").split(/\r?\n/);

for (let i = 0; i < 2; i++) {
    const n = parse(lines[i] ?? "");

    if (n === null) {
        console.log("Not a number");
    } else {
        console.log(n * 2);
    }
}
