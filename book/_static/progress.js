// progress kept only in this browser (localStorage). nothing is sent anywhere.
// shortcut: ready list is hardcoded, add a module id here when its lesson ships
const BP_READY = ["00", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10"];
const BP_KEY = "bp-progress";

function bpLoad() {
  try { return JSON.parse(localStorage.getItem(BP_KEY)) || { done: [], last: null }; }
  catch { return { done: [], last: null }; }  // storage blocked or corrupt: behave as a first visit
}
// completion codes, the same scheme as blueprnt/checks.py (_code): BP-<tag>-<4 random>-<2 check chars>
const BP_ALPHA = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";
function bpFnv(text) {
  let h = 0x811c9dc5;
  for (const ch of new TextEncoder().encode(text)) h = Math.imul(h ^ ch, 0x01000193) >>> 0;
  return h;
}
function bpCodeOk(code, tag) {
  const m = String(code).trim().toUpperCase().match(/^BP-([0-9A-Z]{2})-([0-9A-Z]{4})-([0-9A-Z]{2})$/);
  if (!m || (tag && m[1] !== tag)) return false;
  const h = bpFnv(`blueprnt|${m[1]}|${m[2]}`);
  return m[3] === BP_ALPHA[h % 32] + BP_ALPHA[(h >>> 5) % 32];
}
function bpSave(p) { try { localStorage.setItem(BP_KEY, JSON.stringify(p)); } catch {} }

document.addEventListener("DOMContentLoaded", () => {
  const p = bpLoad();
  const root = document.documentElement.dataset.content_root || "./";

  // lesson or project page: remember it, wire the hand-in checklist (code + boxes, all done = finished)
  const box = document.querySelector(".progress-box[data-module]");
  if (box) {
    const id = box.dataset.module;
    const tag = id === "project" ? "PR" : id;
    p.last = id;
    p.items = p.items || {};
    p.codes = p.codes || {};
    const codeIn = box.querySelector(".code-input");
    const msg = box.querySelector(".code-msg");
    const manual = [...box.querySelectorAll("input[type=checkbox]:not([disabled])")];
    const auto = box.querySelector("input[type=checkbox][disabled]");
    const had = p.items[id] || [];
    manual.forEach((cb) => { cb.checked = had.includes(cb.dataset.item); });
    if (auto) auto.checked = had.includes(auto.dataset.item);
    if (codeIn && p.codes[id]) codeIn.value = p.codes[id];
    const update = () => {
      const typed = codeIn ? codeIn.value.trim().toUpperCase() : "";
      const codeOk = !codeIn || bpCodeOk(typed, tag);
      if (codeIn) {
        msg.textContent = !typed ? "" : codeOk ? "Code accepted." : `Not a ${id === "project" ? "project" : "Module " + id} code yet. Copy it exactly, like BP-${tag}-XXXX-XX.`;
        msg.classList.toggle("ok", codeOk && !!typed);
        if (codeOk && typed) p.codes[id] = typed; else delete p.codes[id];
      }
      p.items[id] = [...manual, auto].filter((cb) => cb && cb.checked).map((cb) => cb.dataset.item);
      const all = codeOk && (!codeIn || !!typed) && [...manual, auto].every((cb) => !cb || cb.checked);
      p.done = all ? [...new Set([...p.done, id])] : p.done.filter((m) => m !== id);
      bpSave(p);
      box.classList.toggle("complete", all);
    };
    codeIn?.addEventListener("input", update);
    manual.forEach((cb) => cb.addEventListener("change", update));
    document.addEventListener("bp-quiz", (e) => { if (auto && e.detail.allRight && !auto.checked) { auto.checked = true; update(); } });
    update();
  }

  // home: swap "Start learning" for "Continue" once someone has opened a lesson
  const order = [...BP_READY, "project"];
  const href = (id) => id === "project" ? `${root}project/brief.html` : `${root}modules/${id}/index.html`;
  const start = document.querySelector(".start-button[data-continue]");
  if (start && p.last && order.includes(p.last)) {
    // finished the last one opened? point at the next unfinished step instead
    const next = p.done.includes(p.last) ? order.find((m, i) => i > order.indexOf(p.last) && !p.done.includes(m)) : null;
    const go = next || p.last;
    start.href = href(go);
    start.textContent = go === "project" ? "Continue: the final project" : `Continue: Module ${go}`;
    if (!start.parentElement.querySelector(".secondary-link"))  // home already links back to start here
      start.insertAdjacentHTML("afterend", ` <a class="start-over" href="${root}modules/00/index.html">or start again from Module 00</a>`);
  }

  // project page: point out the modules it builds on that aren't finished here (a nudge, never a lock)
  const pre = document.querySelector(".prereq[data-needs]");
  if (pre) {
    const left = pre.dataset.needs.split(" ").filter((m) => !p.done.includes(m));
    pre.innerHTML = left.length
      ? `<strong>Before you start:</strong> on this device, you haven't finished ${left.map((m) => `<a href="${href(m)}">Module ${m}</a>`).join(", ")}.`
      : "<strong>Ready:</strong> you've finished Modules 02, 05 and 09 on this device.";
  }

  // certificate page: unlock once every module and the project have a code and a finished checklist
  const status = document.querySelector(".cert-status");
  if (status) {
    const codes = p.codes || {};
    const missing = order.filter((m) => !p.done.includes(m) || !codes[m]);
    if (missing.length) {
      const links = missing.map((m) => `<a href="${href(m)}">${m === "project" ? "the final project" : "Module " + m}</a>`);
      status.innerHTML = `Not yet. Still to finish (${missing.length}): ${links.join(", ")}. A module counts as finished when its hand-in checklist is complete, including the completion code from its lab.`;
    } else {
      status.textContent = "You've finished every module and the final project. Type your name below, then print your certificate.";
      document.querySelectorAll(".cert-locked").forEach((el) => { el.hidden = false; });
      const list = document.querySelector(".cert-codes");
      if (list) list.textContent = order.map((m) => codes[m]).join("  ");
    }
    const name = document.querySelector(".cert-name-input");
    name?.addEventListener("input", () => { document.querySelector(".cert-name").textContent = name.value.trim() || "\u00a0"; });
    const date = document.querySelector(".cert-date");
    if (date) date.textContent = new Date().toLocaleDateString(undefined, { year: "numeric", month: "long", day: "numeric" });
  }

  // counts and per-module marks (home + syllabus)
  const done = p.done.filter((m) => BP_READY.includes(m));
  document.querySelectorAll(".progress-count").forEach((el) => {
    el.textContent = done.length ? `${done.length} of ${BP_READY.length} ready modules finished on this device` : "";
  });
  document.querySelectorAll(".done-mark[data-module]").forEach((el) => {
    if (done.includes(el.dataset.module)) el.textContent = "Done";
  });

  // sidebar = course map: tick what's done, mark the first ready module not done yet
  const next = BP_READY.find((m) => !done.includes(m));
  document.querySelectorAll(".bd-sidebar-primary .toctree-l1 > a").forEach((a) => {
    const id = a.href.match(/\/modules\/(\d\d)\/index\.html/)?.[1];  // resolved url: the current page's link is "#"
    if (done.includes(id)) a.insertAdjacentHTML("beforeend", ' <span class="nav-mark done">done</span>');
    else if (id === next) a.insertAdjacentHTML("beforeend", ' <span class="nav-mark">next</span>');
  });

  // privacy page: clear everything (shared chromebooks)
  document.querySelectorAll(".reset-progress").forEach((b) => b.addEventListener("click", () => {
    try { localStorage.removeItem(BP_KEY); } catch {}
    b.textContent = "Done. This device has forgotten your progress.";
    b.disabled = true;
  }));
});
