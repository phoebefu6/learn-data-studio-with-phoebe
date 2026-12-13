// Runs assets/data-studio-bench.js on materials/bench-data.json in node and prints the whole canon as JSON
// (compare with: python3 bench_ref.py --json). Used by compare-canon.py.
const path = require("path");
const E = require(path.join(__dirname, "..", "assets", "data-studio-bench.js"));
const D = require(path.join(__dirname, "bench-data.json"));
console.log(JSON.stringify(E.make(D).canon()));
