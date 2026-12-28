{
// --- the cases ---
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
}
