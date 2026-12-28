{
// --- the living town: each co-op is drawn from its base, so it can sit anywhere ---
const WALL = "#fff6e2", P = "#3a1746";
const leaf = (x, y, s, c, d) => `<g transform="translate(${x} ${y}) scale(${s})">${r(-3, -30, 6, 30, "#6b3f2a")}<path d="M-30-34c-8-22 10-36 22-32 6-18 32-14 32 2 18 2 20 24 6 34-10 12-50 12-60-4z" fill="${c}"/><path d="M4-64c14-4 22 6 20 12 16 2 18 20 6 30-10 8-26 6-34 2 20-8 20-28 8-44z" fill="${d}"/></g>`;
const bush = (x, y, c, dot) => `<path d="M${x - 18} ${y}c-4-14 8-20 14-16 6-10 20-6 20 4 10 0 10 10 6 12z" fill="${c}"/>` + [-8, 2, 12].map((k, i) => `<circle cx="${x + k}" cy="${y - 6 - i % 2 * 5}" r="3" fill="${dot}"/>`).join("");
const house = (x, w, h, c, roof) => r(x, -h, w, h, c) + r(x + w - 9, -h, 9, h, P, 'opacity=".2"') + `<path d="M${x - 5} ${-h}L${x + w / 2} ${-h - 30}L${x + w + 5} ${-h}z" fill="${roof}"/>` + [0, 1].map(k => glass(x + 8 + k * (w / 2 - 6), -h + 10, 15, 19, true)).join("") + r(x + w / 2 - 8, -26, 14, 26, P);
const ART = {
  homes: () => house(-88, 54, 66, "#e8782f", P) + house(-31, 58, 84, WALL, "#cc4630") + house(30, 54, 62, "#8a4b9b", P) + body(3, -60, 14) + body(8, 48, 16),
  food: () => leaf(-70, -8, 1.25, "#2f8f5b", "#1f6d47") + leaf(10, -14, 1.7, "#3da066", "#26774d") + leaf(78, -4, 1.05, "#2f8f5b", "#1f6d47") + `<path d="M-112 14c50-18 170-18 226 0" fill="none" stroke="#58b7d4" stroke-width="7" stroke-linecap="round"/>` + bush(-36, 6, "#1f6d47", "#ffc83d") + bush(48, 6, "#1f6d47", "#e8503a") + body(5, -92, 22) + body(1, 92, 24),
  care: () => r(-72, -62, 144, 62, WALL) + r(60, -62, 12, 62, P, 'opacity=".18"') + r(-80, -72, 160, 12, "#0b7672") + r(-24, -98, 48, 30, "#0b7672") + `<path d="M0-74c-16-10-13-20-6-20 4 0 6 4 6 4s2-4 6-4c7 0 10 10-6 20z" fill="#fff"/>` + glass(-60, -46, 32, 24, true) + glass(26, -46, 28, 24, true) + r(-13, -40, 26, 40, "#0b7672") + body(2, -44, 14) + body(6, 40, 16),
  street: () => r(-86, -88, 84, 88, "#0b7672") + r(0, -76, 88, 76, "#cc4630") + r(-90, -94, 92, 9, "#fff") + r(-2, -82, 94, 9, "#fff") + [-74, -48, -24].map(x => glass(x, -78, 14, 17, true)).join("") + glass(-76, -34, 38, 28, true) + r(-30, -38, 18, 38, P) + glass(10, -34, 40, 28, true) + r(60, -38, 18, 38, P) + `<g transform="translate(-82 -54) scale(.62)">${awning(0, 0, 122, "#ffc83d", "#fff")}</g><g transform="translate(4 -54) scale(.62)">${awning(0, 0, 128, P, "#fff")}</g>` + body(9, -56, 16) + body(4, 28, 18),
  savings: () => [[-58, -4], [34, 8], [70, -6], [-12, 10]].map(p => `<ellipse cx="${p[0]}" cy="${p[1]}" rx="15" ry="6" fill="#ffc83d"/><ellipse cx="${p[0]}" cy="${p[1] - 1}" rx="8" ry="3" fill="#fff3c9"/>`).join("") + `<g stroke="#1f6d47" stroke-width="4" stroke-linecap="round"><path d="M-112 2v-34M-104 4v-46M-96 4v-30M106 2v-40M114 0v-28"/></g>` + r(-107, -52, 6, 16, "#6b3f2a", 'rx="3"') + r(103, -50, 6, 16, "#6b3f2a", 'rx="3"') + `<path d="M-4-10c4-8 14-8 18-2l8-4c0 10-6 14-14 14s-14-2-12-8z" fill="#fff"/><circle cx="-4" cy="-15" r="6" fill="#fff"/><path d="M-9-15l-7 2 7 2z" fill="#e8782f"/>`,
  making: () => `<path d="M-84 0v-62l34-26v26l34-26v26l34-26v26l34-26v88z" fill="#8a4b9b"/>` + r(40, -62, 12, 62, P, 'opacity=".2"') + glass(-70, -46, 40, 26, true) + r(-14, -46, 38, 46, P) + `<g transform="translate(5 -23)"><circle r="12" fill="none" stroke="#ffc83d" stroke-width="6" stroke-dasharray="6 3.4"/><circle r="8" fill="none" stroke="#ffc83d" stroke-width="4"/></g>` + [["#0b7672", 60, 0], ["#ffc83d", 82, 0], ["#e8503a", 71, -18]].map(b => r(b[1], b[2] - 18, 20, 17, b[0], 'rx="3"')).join("") + body(7, -60, 16) + body(0, 36, 18),
  building: () => r(-66, -56, 60, 56, WALL) + glass(-54, -44, 22, 20, true) + `<g fill="none" stroke="#b9762f" stroke-width="7"><path d="M-3 0v-56h58V0M26 0v-56M-72-58L-6-92l66 34M-6-92v34"/></g><g fill="none" stroke="${P}" stroke-width="6"><path d="M84 0v-128h-88M84-112l-20-16"/><path d="M6-128v24" stroke-width="3"/></g>` + r(-12, -106, 38, 9, "#0b7672") + body(10, -80, 16) + body(12, 40, 16),
  energy: () => `<path d="M-46 0l5-120h6l5 120z" fill="#fff"/><g transform="translate(-38 -120)"><g class="spin">${[0, 120, 240].map(a => `<path d="M-3 0L0-62 5 0z" fill="#fff" transform="rotate(${a})"/>`).join("")}</g><circle r="6" fill="${P}"/></g>` + [0, 44].map(x => `<path d="M${x} -8l12-34h34l-12 34z" fill="#2f6fb0"/><path d="M${x + 6}-25h34M${x + 17}-8l12-34" stroke="#bfe3f2" stroke-width="2"/>${r(x + 15, -8, 5, 10, P)}`).join("") + body(11, -10, 12),
  learning: () => r(-74, -50, 148, 50, "#ffc83d") + r(62, -50, 12, 50, P, 'opacity=".18"') + `<path d="M-82-50h164l-18-24H-64z" fill="#cc4630"/>` + r(-16, -98, 32, 34, WALL) + `<path d="M-21-98L0-118l21 20z" fill="#cc4630"/><path d="M-6-76a6 8 0 0 1 12 0z" fill="${P}"/>` + glass(-62, -38, 34, 22, true) + glass(26, -38, 30, 22, true) + r(-12, -34, 24, 34, P) + `<g transform="translate(-46 16) scale(.75)">${body(2, 0, 0)}</g><g transform="translate(-26 18) scale(.7)">${body(5, 0, 0)}</g><g transform="translate(40 16) scale(.72)">${body(8, 0, 0)}</g>` + body(6, 62, 16),
};
const LAY = {
  wide: {w: 1200, h: 660, pond: [610, 582], font: 21,
    at: {energy: [190, 268, .95], learning: [455, 300, .9], food: [975, 288, 1], homes: [270, 428, 1], care: [830, 420, .95], building: [1075, 452, .95], street: [235, 588, 1.08], making: [955, 600, 1.08], savings: [610, 582, 1]},
    hills: ["M0 250C160 160 330 190 500 214S860 120 1200 212V660H0z", "M0 352C200 296 420 330 620 356S1000 300 1200 366V660H0z", "M0 502C240 446 420 500 640 500S1000 470 1200 520V660H0z"],
    bed: [[690, 216, 652, 246, 712, 268, 668, 316], [668, 316, 620, 368, 706, 396, 650, 452], [650, 452, 606, 496, 634, 520, 612, 572]]},
  tall: {w: 700, h: 1090, pond: [350, 990], font: 27,
    at: {energy: [165, 262, 1], food: [540, 290, 1.05], homes: [150, 470, 1.12], learning: [550, 480, 1.08], care: [150, 660, 1.12], building: [555, 680, 1.1], street: [150, 850, 1.15], making: [555, 860, 1.12], savings: [350, 990, 1.1]},
    hills: ["M0 230C160 150 330 180 420 196S600 150 700 200V1090H0z", "M0 520C200 460 420 530 700 500V1090H0z", "M0 790C240 730 460 800 700 760V1090H0z"],
    bed: [[368, 208, 330, 270, 400, 330, 352, 420], [352, 420, 300, 517, 400, 610, 352, 710], [352, 710, 312, 793, 372, 870, 350, 975]]}};
const mix = (a, b, t) => "#" + [1, 3, 5].map(i => Math.round(parseInt(a.slice(i, i + 2), 16) * (1 - t) + parseInt(b.slice(i, i + 2), 16) * t).toString(16).padStart(2, "0")).join("");
// a river that widens smoothly as it comes toward you
function river(bed, w, fill) {
  const a = [], b = [];
  bed.forEach((p, s) => { for (let i = 0; i <= 16; i++) { const t = i / 16, u = 1 - t, k = w * (.12 + .5 * (s + t) / 3), at = o => u * u * u * p[o] + 3 * u * u * t * p[o + 2] + 3 * u * t * t * p[o + 4] + t * t * t * p[o + 6]; a.push([at(0) - k, at(1)]); b.unshift([at(0) + k, at(1)]); } });
  return `<path d="M${a.concat(b).map(q => q.map(v => v.toFixed(1)).join(" ")).join("L")}z" fill="${fill}"/>`;
}
const NAME = Object.fromEntries(TOWN.nodes.map(n => [n.id, n])), ORDER = ["energy", "food", "learning", "homes", "care", "building", "street", "making", "savings"];
const narrow = matchMedia("(max-width:46rem)"), on = new Set(["street", "food", "homes"]);
let pick = "food", fresh = "", timer = 0;
const live = () => TOWN.links.filter(l => on.has(l.from) && on.has(l.to));
function draw() {
  const L = narrow.matches ? LAY.tall : LAY.wide, n = on.size, t = n / 9, pond = on.has("savings"), [px, py] = L.pond;
  let o = `<circle cx="${L.w * .8}" cy="86" r="46" fill="light-dark(#fff3c9,#f6d9f5)"/>`;
  L.hills.forEach((d, i) => o += `<path d="${d}" fill="${mix(["#d9b277", "#cda063", "#bf8f52"][i], ["#8cc26a", "#67ad5c", "#4b9a53"][i], t)}"/>`);
  o += river(L.bed, 34, "#a87a45") + (n ? river(L.bed, 7 + 21 * t, "#58b7d4") : "");
  o += `<ellipse cx="${px}" cy="${py}" rx="150" ry="36" fill="#a87a45"/>` + (pond ? `<ellipse cx="${px}" cy="${py}" rx="142" ry="31" fill="#58b7d4"/><path d="M${px - 90} ${py - 14}h60M${px + 20} ${py - 18}h50" stroke="#bfe8f3" stroke-width="4" stroke-linecap="round"/>` : `<path d="M${px - 70} ${py - 6}l30 10 24-14 30 16 34-12" fill="none" stroke="#8a6234" stroke-width="4"/>`);
  for (const l of live()) {
    const a = L.at[l.from], b = L.at[l.to], hot = l.from === pick || l.to === pick, mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2 + 46;
    o += `<path d="M${a[0]} ${a[1]}Q${mx} ${my} ${b[0]} ${b[1]}" fill="none" stroke="${hot ? "#fff" : "#fff6d8"}" stroke-width="${hot ? 7 : 4}" stroke-linecap="round" ${{real: "", elsewhere: 'stroke-dasharray="22 14"', idea: 'stroke-dasharray="3 14"'}[l.state]} opacity="${hot ? 1 : .5}"/>`;
  }
  for (const id of ORDER) {
    const [x, y, k] = L.at[id], here = on.has(id);
    o += `<g class="site" data-id="${id}" transform="translate(${x} ${y})"><title>${here ? "Remove" : "Add"} ${esc(NAME[id].name)}</title>`;
    if (id !== "savings") o += `<ellipse rx="${108 * k}" ry="${20 * k}" cy="4" fill="${here ? "#3f8a4a" : "#a87a45"}" opacity="${here ? .55 : .5}"/>`;
    o += here ? `<g transform="scale(${k})"><g class="${id === fresh ? "pop" : ""}">${ART[id]()}</g></g>` : `<circle r="19" cy="-14" fill="#fff" opacity=".9"/><path d="M-9-14h18M0-23v18" stroke="#3a1746" stroke-width="5" stroke-linecap="round"/>`;
    o += text(0, 26 * k + L.font * .8, esc(NAME[id].name), "#2b1233", L.font, `stroke="#fff6d8" stroke-width="5" stroke-linejoin="round" paint-order="stroke"`) + "</g>";
  }
  const v = $("town"); v.setAttribute("viewBox", `0 0 ${L.w} ${L.h}`); v.innerHTML = o;
  v.setAttribute("aria-label", n ? `A valley with ${[...on].map(i => NAME[i].name.toLowerCase()).join(", ")}` : "A dry, empty valley");
}
function tell() {
  const n = on.size, ls = live(), seen = ls.filter(l => l.state === "real").length, me = NAME[pick], mine = ls.filter(l => l.from === pick || l.to === pick);
  for (const b of $("chips").children) b.setAttribute("aria-pressed", on.has(b.dataset.id));
  $("tally").textContent = !n ? "A dry valley. Add something to begin." : `${n} kind${n > 1 ? "s" : ""} of co-op and ${ls.length} link${ls.length === 1 ? "" : "s"}. ${ls.length ? `${seen === ls.length ? (seen === 1 ? "It already happens" : "They all already happen") : `${seen} of those links already ${seen === 1 ? "happens" : "happen"}`} somewhere in the world.` : ""}`;
  $("pondline").textContent = on.has("savings") ? "There is a pond for dry years. In our model, a shared reserve starts to help from about eight co-ops." : n > 1 ? "There is no pond yet, so one co-op's bad year hurts its neighbors. Try adding shared savings." : "";
  $("who").textContent = n ? me.name : ""; $("what").textContent = n ? me.what : "";
  $("plan").hidden = !n; $("plan").href = `https://github.com/ideascoops-bit/coop-research/blob/main/${me.plan}`;
  $("gives").innerHTML = mine.map(l => `<li><b>${esc(NAME[l.from].name)} to ${esc(NAME[l.to].name.toLowerCase())}</b> ${esc(l.what)}. ${l.state === "idea" ? `<span class="idea">Our idea</span>` : `<span class="${l.state}">${l.state === "real" ? "Real" : "Works, but not with a co-op yet"}: <a href="${esc(l.url)}">${esc(l.where)}</a></span>`}</li>`).join("") || (n ? "<li>It stands alone for now. Add a neighbor.</li>" : "");
}
const show = () => { draw(); tell(); fresh = ""; };
const halt = () => { clearInterval(timer); timer = 0; $("grow").textContent = "Let it all grow"; };
function flip(id) { if (on.has(id)) { on.delete(id); if (pick === id) pick = [...on].pop() || id; } else { on.add(id); pick = fresh = id; } show(); }
$("chips").innerHTML = TOWN.nodes.map(n => `<button type="button" class="chip" data-id="${n.id}">${esc(n.name)}</button>`).join("");
$("chips").addEventListener("click", e => { const b = e.target.closest("button"); if (b) { halt(); flip(b.dataset.id); } });
$("town").addEventListener("click", e => { const g = e.target.closest(".site"); if (g) { halt(); flip(g.dataset.id); } });
$("grow").addEventListener("click", () => {
  if (timer) return halt();
  if (on.size === 9) on.clear();
  const next = () => { const id = TOWN.nodes.map(n => n.id).find(i => !on.has(i)); if (id) flip(id); if (on.size === 9) halt(); };
  $("grow").textContent = "Pause"; timer = setInterval(next, 1800); next();
});
$("clear").addEventListener("click", () => { halt(); on.clear(); show(); });
narrow.addEventListener("change", draw);
show();
for (const [id, k] of [["f1", "food"], ["f2", "making"], ["f3", "building"]]) $(id).innerHTML = `<rect x="-145" y="-168" width="290" height="204" fill="light-dark(#ffc83d,#5b2a63)"/><path d="M-145 2C-60-14 50-14 145 2v40h-290z" fill="#67ad5c"/>${ART[k]()}`;
// --- follow $100 ---
function flow() {
  const p = +$("keep").value / 100; let x = 100, h = "";
  for (let i = 0; i < 7; i++, x *= p) h += `<div><i style="height:${Math.max(x, 1.5)}%"></i><b>${usd(x)}</b></div>`;
  $("falls").innerHTML = h; $("keepo").textContent = `$${Math.round(p * 100)} of every $100`; $("keep").setAttribute("aria-valuetext", $("keepo").textContent);
  $("sum").textContent = `Before it is all gone, that $100 has paid for ${usd(100 / (1 - p))} of things nearby.`;
}
$("keep").addEventListener("input", flow); flow();
// --- the region ---
function region() {
  const m = MODEL[$("amt").value], y = +$("yr").value, g = m.gain[y - 1];
  $("hn").textContent = Math.round(m.homes[y - 1]); $("wn").textContent = Math.round(m.work[y - 1]);
  $("ao").textContent = m.monthly ? `$${m.monthly} a month` : "nothing"; $("amt").setAttribute("aria-valuetext", $("ao").textContent);
  $("yro").textContent = y === 1 ? "1 year" : `${y} years`; $("yr").setAttribute("aria-valuetext", $("yro").textContent);
  $("res").textContent = `By then, this ${g < 0 ? "costs" : "is worth"} about ${usd(Math.abs(g))} a year ${g < 0 ? "for" : "to"} a household in the less wealthy half` + (m.yearly ? `. Each household puts in ${usd(m.yearly)} a year, held as shares that can lose value.` : ". Growing only from their own surplus, co-ops barely spread.");
}
for (const id of ["amt", "yr"]) $(id).addEventListener("input", region);
region();
}
