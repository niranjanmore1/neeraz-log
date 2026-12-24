const $ = s => document.querySelector(s);
const el = (tag, text, cls) => Object.assign(document.createElement(tag), {textContent: text, className: cls || ""});
const get = u => fetch(u).then(r => { if (!r.ok) throw r; return r.json(); });
const theme = d => document.documentElement.classList.toggle("dark", d);
try { theme(localStorage.theme === "dark"); } catch {}
$("#theme").onclick = () => { const d = !document.documentElement.classList.contains("dark"); theme(d); try { localStorage.theme = d ? "dark" : "light"; } catch {} };
setInterval(() => $("#clock").textContent = new Date().toLocaleString("en-IN", {timeZone: "Asia/Kolkata"}) + " IST", 1000);

get("/api/projects").then(list => list.forEach(p => {
  const a = el("article"), d = el("details"), link = el("a", "View on GitHub");
  link.href = p.url;
  d.append(el("summary", "Read the full story"), el("p", p.summary), link);
  a.append(el("span", p.stamp, "stamp"), el("h4", p.title), el("p", p.stack), d);
  $("#projects").append(a);
}));

get("/api/github").then(g => {
  g.repos.forEach(r => { const li = el("li"), a = el("a", r.name); a.href = r.url; li.append(a, ` (${r.language || "n/a"}, ${r.stars} stars)`); $("#wire").append(li); });
  if (g.commits.length) $("#ticker").textContent += "  |  Latest commits: " + g.commits.join("  |  ");
});

const loadNotes = () => get("/api/guestbook").then(n => $("#notes").replaceChildren(...n.map(x => el("li", `${x.name}: ${x.message}`))));
loadNotes();

document.querySelectorAll("form").forEach(f => f.onsubmit = async e => {
  e.preventDefault();
  const out = f.querySelector("output"), api = f.dataset.api;
  try {
    const r = await fetch(api, {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(Object.fromEntries(new FormData(f)))});
    const j = await r.json();
    if (!r.ok) throw new Error(typeof j.detail === "string" ? j.detail : "Check the fields and try again.");
    out.textContent = j.answer || (j.receipt ? `${j.status}, receipt #${j.receipt}` : "Note posted.");
    f.reset();
    if (api.endsWith("guestbook")) loadNotes();
  } catch (err) { out.textContent = err.message; }
});
