
import * as fs from "node:fs";

function parse(text: string): number | null {
    const value = text.trim();

    if (!/^[+-]?\d+$/.test(value)) {
        return null;
    }

    const number = Number(value);

    return Number.isSafeInteger(number) ? number : null;
}

const input = fs.readFileSync(0, "utf8");
const lines = input.split(/\r?\n/);

for (let i = 0; i < 2; i++) {
    const n = parse(lines[i] ?? "");

    if (n === null) {
        console.log("Not a number");
    } else {
        console.log(n * 2);
    }
}
