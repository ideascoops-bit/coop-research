// Small helpers shared by the pages.
const $ = id => document.getElementById(id), usd = x => (Math.round(x) < 0 ? "-$" : "$") + Math.abs(Math.round(x)).toLocaleString("en-US");
const esc = s => String(s).replace(/[&<>"]/g, c => `&#${c.charCodeAt()};`);
const r = (x, y, w, h, f, o = "") => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${f}" ${o}/>`;
const text = (x, y, s, f, size, o = "") => `<text x="${x}" y="${y}" fill="${f}" font-family="Caprasimo,Georgia,serif" font-size="${size}" text-anchor="middle" ${o}>${s}</text>`;
const awning = (x, y, w, a, b) => { let o = ""; const n = Math.round(w / 24), k = w / n; for (let i = 0; i < n; i++) { const c = i % 2 ? b : a, p = x + i * k; o += `<path d="M${p} ${y}h${k}v30a${k / 2} 11 0 0 1-${k} 0z" fill="${c}"/>`; } return o + r(x, y, w, 7, "#2b1233", 'opacity=".25"'); };
const glass = (x, y, w, h, on) => r(x, y, w, h, on ? "#ffe9a6" : "#463050") + `<path d="M${x + w * .15} ${y + h}L${x + w * .5} ${y}h${w * .16}L${x + w * .31} ${y + h}z" fill="#fff" opacity="${on ? .45 : .07}"/>`;
const COATS = ["#cc4630", "#0b7672", "#3a1746", "#f2f2ee", "#2f6fb0", "#8a4b9b", "#e8782f"], SKIN = ["#f1c7a3", "#8d5a3b", "#c98f66", "#5c3a28", "#e3ad84"];
const body = (i, x, y) => { const h = 26 + i * 7 % 9; return `<g transform="translate(${x} ${y})">${r(-5, -9, 4, 11, "#2b1233")}${r(1, -9, 4, 11, "#2b1233")}<path d="M-8 -7v-${h - 14}a8 8 0 0 1 16 0v${h - 14}z" fill="${COATS[i * 3 % 7]}"/><circle cy="-${h + 4}" r="6.5" fill="${SKIN[i * 2 % 5]}"/><path d="M-6.500 -${h + 5}a6.500 6.500 0 0 1 13 0z" fill="${["#2b1233", "#6b3f2a", "#d9a441"][i % 3]}"/></g>`; };
const person = (i, n) => body(i, 40 + (i * 1120 / Math.max(n, 1)) + (i * 37 % 13), i % 2 ? 378 : 398);
