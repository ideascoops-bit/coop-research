{
const $ = id => document.getElementById(id), usd = x => (Math.round(x) < 0 ? "-$" : "$") + Math.abs(Math.round(x)).toLocaleString("en-US");
// --- the street ---
const YEARS = [
  {y: 2011, n: 39, shop: "empty", t: "An idea", s: "39 neighbors start a co-op. Each puts in $1,000 and gets one vote. Buildings like this one still stand empty."},
  {y: 2012, n: 90, shop: "sold", t: "They find a building", s: "A bike shop wants to buy next door. The co-op agrees to buy this one for $80,000. It now has 90 members."},
  {y: 2013, n: 175, shop: "work", t: "Dust and noise", s: "175 members. The building work goes over budget, but the co-op gets through it."},
  {y: 2014, n: 203, shop: "open", t: "The lights come on", s: "A brewery and a bakery open, next to the bike shop. The three businesses bring more than 25 jobs."},
  {y: 2015, n: 225, shop: "open", t: "It pays its way", s: `The first full year makes a profit of ${usd(NEIC.income[2015])}. Members get their first dividends.`},
  {y: 2018, n: 281, shop: "open", t: "A mistake", s: "The co-op has fixed up a second building two miles away, and nobody will rent it. There are no dividends this year or next."},
  {y: 2019, n: 283, shop: "open", t: "A loss", s: `The co-op loses ${usd(-NEIC.income[2019])}. It learns to lower the rent sooner, and finds a tenant for the second building.`},
  {y: 2020, n: 283, shop: "open", t: "The pandemic", s: `Both buildings stay let. The co-op makes ${usd(NEIC.income[2020])}.`},
  {y: 2023, n: 277, shop: "open", t: "Quiet years", s: `A profit of ${usd(NEIC.income[2023])}. "Profitable, though unexciting," says the president. The loans are nearly gone.`},
  {y: 2025, n: 267, shop: "last", t: "The brewery closes", s: `After 11 years, the main tenant is gone. But the loans are paid off, and there is ${usd(NEIC.cash)} in the bank. The pizza kitchen takes its own lease. The neighbors still own the building.`}];
const r = (x, y, w, h, f, o = "") => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${f}" ${o}/>`;
const text = (x, y, s, f, size, o = "") => `<text x="${x}" y="${y}" fill="${f}" font-family="Caprasimo,Georgia,serif" font-size="${size}" text-anchor="middle" ${o}>${s}</text>`;
const awning = (x, y, w, a, b) => { let o = ""; const n = Math.round(w / 24), k = w / n; for (let i = 0; i < n; i++) { const c = i % 2 ? b : a, p = x + i * k; o += `<path d="M${p} ${y}h${k}v30a${k / 2} 11 0 0 1-${k} 0z" fill="${c}"/>`; } return o + r(x, y, w, 7, "#2b1233", 'opacity=".25"'); };
const glass = (x, y, w, h, on) => r(x, y, w, h, on ? "#ffe9a6" : "#463050") + `<path d="M${x + w * .15} ${y + h}L${x + w * .5} ${y}h${w * .16}L${x + w * .31} ${y + h}z" fill="#fff" opacity="${on ? .45 : .07}"/>`;
const boards = (x, y, w, h) => [0, 1, 2].map(i => `<g transform="rotate(${[-3, 2, -2][i]} ${x + w / 2} ${y + h / 2})">${r(x - 5, y + 10 + i * h / 3, w + 10, 15, ["#b98850", "#a5733f", "#c4955d"][i])}</g>`).join("");
const tree = x => r(x - 4, 285, 8, 85, "#6b3f2a") + `<path d="M${x - 44} 262c-14-34 16-54 30-50 6-30 48-26 50 0 26 0 34 34 12 52-10 24-80 24-92-2z" fill="#2f8f5b"/><path d="M${x + 6} 210c20-8 32 6 30 14 26 0 30 34 10 48-14 12-40 10-52 6 30-14 28-44 12-68z" fill="#1f6d47"/>`;
const COATS = ["#cc4630", "#0b7672", "#3a1746", "#f2f2ee", "#2f6fb0", "#8a4b9b", "#e8782f"], SKIN = ["#f1c7a3", "#8d5a3b", "#c98f66", "#5c3a28", "#e3ad84"];
function person(i, n) {
  const x = 40 + (i * 1120 / Math.max(n, 1)) + (i * 37 % 13), back = i % 2, h = 26 + i * 7 % 9, y = back ? 378 : 398;
  return `<g transform="translate(${x} ${y})">${r(-5, -9, 4, 11, "#2b1233")}${r(1, -9, 4, 11, "#2b1233")}<path d="M-8 -7v-${h - 14}a8 8 0 0 1 16 0v${h - 14}z" fill="${COATS[i * 3 % 7]}"/><circle cy="-${h + 4}" r="6.5" fill="${SKIN[i * 2 % 5]}"/><path d="M-6.500 -${h + 5}a6.500 6.500 0 0 1 13 0z" fill="${["#2b1233", "#6b3f2a", "#d9a441"][i % 3]}"/></g>`;
}
function street(k) {
  const s = YEARS[k], open = s.shop === "open", last = s.shop === "last", bike = k >= 3, dark = !open && !last;
  let o = `<g fill="var(--far)"><path d="M0 230h70v-50h60v30h50v-80h70v60h40v40h60v-90l30-22 30 22v90h70V120h60v110h80V170h90v-40h50v100h60v-60h80v-60h60v120h60v-90h80v90h30v140H0z"/></g>`;
  o += `<circle cx="1040" cy="78" r="44" fill="light-dark(#fff3c9,#f6d9f5)"/>`;
  // left: the bike shop's two floors
  o += r(150, 120, 250, 250, bike ? "#0b7672" : "#8b7f8c") + r(370, 120, 30, 250, "#2b1233", 'opacity=".22"') + r(142, 108, 266, 18, bike ? "#fff" : "#6f6472");
  for (const x of [172, 240, 308]) o += glass(x, 136, 46, 44, bike) + r(x - 4, 180, 54, 6, bike ? "#fff" : "#6f6472");
  o += glass(172, 266, 118, 84, bike) + r(312, 262, 56, 108, bike ? "#ffc83d" : "#5b4b60") + (bike ? awning(162, 232, 220, "#cc4630", "#fff") + r(212, 192, 120, 36, "#fff", 'rx="6"') + text(272, 218, "Bikes", "#0b7672", 24) + `<g fill="none" stroke="#2b1233" stroke-width="4"><circle cx="208" cy="330" r="16"/><circle cx="252" cy="330" r="16"/><path d="M208 330l14-24h22l8 24M222 306l10 24"/></g>` : boards(172, 262, 118, 84));
  // middle: the co-op's building
  const front = dark ? "#a3949c" : "#cc4630";
  o += r(420, 160, 400, 210, front) + r(785, 160, 35, 210, "#2b1233", 'opacity=".2"') + r(410, 144, 420, 22, dark ? "#7f717b" : "#fff");
  if (!dark) for (let y = 176; y < 226; y += 12) for (let x = 424 + (y % 24 ? 0 : 14); x < 780; x += 42) o += r(x, y, 22, 4, "#a93422");
  const brew = open, bake = open || last;
  o += glass(440, 262, 130, 88, brew) + r(584, 256, 50, 114, dark ? "#5b4b60" : "#3a1746") + glass(592, 268, 34, 50, brew) + glass(650, 262, 100, 88, bake) + r(762, 256, 40, 114, dark ? "#5b4b60" : "#0b7672");
  if (dark) o += boards(440, 258, 130, 88) + boards(650, 258, 100, 88);
  else {
    o += awning(434, 230, 202, "#3a1746", "#ffc83d") + awning(646, 230, 162, "#0b7672", "#fff") + r(470, 176, 130, 42, "#3a1746", 'rx="6"') + text(535, 205, last ? "To let" : "Brewery", "#ffc83d", 24) + r(670, 176, 114, 42, "#fff", 'rx="6"') + text(727, 205, last ? "Pizza" : "Bakery", "#3a1746", 24);
    if (open) o += [462, 492, 522].map(x => `<path d="M${x} 312h16l-2 34h-12z" fill="#e8942f"/><rect x="${x - 1}" y="306" width="18" height="8" rx="4" fill="#fff"/>`).join("") + r(664, 330, 72, 5, "#6b3f2a") + [672, 694, 716].map(x => `<ellipse cx="${x + 5}" cy="323" rx="10" ry="7" fill="#c9803a"/>`).join("");
    else o += `<circle cx="700" cy="318" r="19" fill="#e8a33c"/><circle cx="700" cy="318" r="14" fill="#cc4630"/><circle cx="694" cy="314" r="3" fill="#fff3c9"/><circle cx="705" cy="322" r="3" fill="#fff3c9"/>`;
  }
  if (s.shop === "empty") o += r(520, 190, 200, 40, "#fff") + text(620, 218, "For sale", "#cc4630", 26);
  if (s.shop === "sold") o += `<g transform="rotate(-4 620 210)">${r(500, 184, 240, 50, "#ffc83d")}${text(620, 219, "Sold to us!", "#3a1746", 30)}</g>`;
  if (s.shop === "work") { for (const x of [430, 530, 630, 730, 806]) o += r(x, 130, 7, 240, "#e8782f"); for (const y of [180, 250, 316]) o += r(424, y, 394, 8, "#d9a441"); o += `<path d="M640 180l0-30 26 0" stroke="#2b1233" stroke-width="5" fill="none"/>` + text(620, 225, "Work in progress", "#fff", 24); }
  // right: another building on the street
  o += r(842, 96, 220, 274, "#8a4b9b") + r(1030, 96, 32, 274, "#2b1233", 'opacity=".22"') + `<path d="M834 98l118-44 118 44z" fill="#3a1746"/>`;
  for (const y of [122, 196]) for (const x of [866, 930, 990]) o += glass(x, y, 36, 50, (x + y + k) % 3 !== 0);
  o += glass(866, 280, 90, 72, true) + r(976, 272, 44, 98, "#3a1746");
  o += tree(92) + tree(1120) + r(0, 370, 1200, 60, "#d8cbd9") + r(0, 414, 1200, 16, "#3a1746");
  const n = Math.round(s.n / 5); for (let i = 0; i < n; i++) o += i % 2 ? person(i, n) : ""; for (let i = 0; i < n; i++) o += i % 2 ? "" : person(i, n);
  $("scene").innerHTML = o;
  $("scene").setAttribute("aria-label", `Illustration of the street in ${s.y}. ${s.t}.`);
  $("yo").textContent = s.y; $("year").setAttribute("aria-valuetext", s.y);
  $("say").innerHTML = `<b></b><span></span><small style="display:block;margin-top:.5rem">Each figure on the pavement stands for about five members.</small>`;
  $("say").children[0].textContent = s.t; $("say").children[1].textContent = s.s;
}
let timer = 0;
const stop = () => { clearInterval(timer); timer = 0; $("play").textContent = "Play the story"; };
$("year").addEventListener("input", () => { stop(); street(+$("year").value); });
$("play").addEventListener("click", () => {
  if (timer) return stop();
  $("play").textContent = "Pause"; $("year").value = 0; street(0);
  timer = setInterval(() => { const k = +$("year").value + 1; $("year").value = k; street(k); if (k >= YEARS.length - 1) stop(); }, 4500);
});
street(3);
// --- where the money came from ---
const PARTS = [["Neighbors and their co-op", NEIC.own, "#cc4630"], ["Local bank", NEIC.bank, "#0b7672"], ["City loan at 2%", NEIC.city, "#8a4b9b"], ["Neighborhood group", NEIC.hood, "#e8782f"]];
$("bar").innerHTML = PARTS.map(p => `<i style="width:${100 * p[1] / NEIC.cost}%;background:${p[2]}"></i>`).join("");
$("key").innerHTML = PARTS.map(p => `<div><b>${usd(p[1])}</b><span style="background:${p[2]}"></span>${p[0]}</div>`).join("");
// --- the calculator ---
function calc() {
  const v = id => Math.max(0, +$(id).value || 0), price = v("price"), own = v("own") / 100;
  if (own + v("soft") / 100 > 1) $("soft").value = Math.round(100 - own * 100);
  const soft = v("soft") / 100, left = v("rent") * .9 - v("costs"), a = building({price, left, neighbors: own, soft});
  $("owno").textContent = `${Math.round(own * 100)}%`; $("softo").textContent = `${Math.round(soft * 100)}%`;
  const good = a.yearly >= 0;
  $("answer").innerHTML = `<p><span class="big">${good ? "" : "-"}${usd(Math.abs(a.yearly))} a year</span>${good ? "left over after costs and loan payments." : "short after costs and loan payments."}</p>
  <p><b>${price ? Math.ceil(a.own / 1000).toLocaleString("en-US") : 0} neighbors</b> would each need to put in $1,000. The rest is ${usd(a.loan)} from a bank${a.zero ? ` and ${usd(a.zero)} at 0%` : ""}.</p>
  ${left > 0 ? `<p>Once the loans are repaid, the building would have <b>${usd(left)}</b> a year in today's money for lower rents, repairs or the next building.</p>` : ""}
  <p>${left <= 0 ? "The rent does not cover the running costs. No loan can fix that." : good ? "It passes this first check. Next, get real quotes and a survey." : "It does not work like this. You need a lower price, cheaper money, more from neighbors, or a different building."}</p>`;
}
for (const id of ["price", "rent", "costs", "own", "soft"]) $(id).addEventListener("input", calc);
calc();
// --- the cases ---
const esc = s => String(s).replace(/[&<>"]/g, c => `&#${c.charCodeAt()};`);
let all = false;
$("kind").innerHTML += [...new Set(CASES.map(c => c.kind))].map(k => `<option>${esc(k)}</option>`).join("");
$("state").innerHTML += Object.entries(STATES).map(([k, v]) => `<option value="${k}">${v}</option>`).join("");
$("count").textContent = `${CASES.length} real cases, from new homes in Kenya to an island in Scotland. ${CASES.filter(c => c.state === "closed" || c.state === "struggling").length} of them closed or got into trouble, and those may teach the most.`;
function list() {
  const hit = CASES.filter(c => (!$("kind").value || c.kind === $("kind").value) && (!$("state").value || c.state === $("state").value)), cut = all ? hit : hit.slice(0, 6);
  $("list").innerHTML = cut.map(c => `<article class="case"><div><h3>${esc(c.name)}</h3><small>${esc(c.place)}</small></div><p>${esc(c.what)}.</p><div><span class="state ${c.state}">${STATES[c.state]}</span><p>${esc(c.result)}. <a href="${esc(c.url)}">${WHOSE[c.whose]}</a></p></div></article>`).join("") || "<p>No cases match yet. Do you know one?</p>";
  $("more").hidden = all || hit.length <= 6; $("more").textContent = `Show all ${hit.length}`;
}
for (const id of ["kind", "state"]) $(id).addEventListener("change", list);
$("more").addEventListener("click", () => { all = true; list(); });
list();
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
