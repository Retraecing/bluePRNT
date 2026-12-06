// progress kept only in this browser (localStorage). nothing is sent anywhere.
// shortcut: ready list is hardcoded, add a module id here when its lesson ships
const BP_READY = ["00", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10"];
const BP_KEY = "bp-progress";

function bpLoad() {
  try { return JSON.parse(localStorage.getItem(BP_KEY)) || { done: [], last: null }; }
  catch { return { done: [], last: null }; }  // storage blocked or corrupt: behave as a first visit
}
function bpSave(p) { try { localStorage.setItem(BP_KEY, JSON.stringify(p)); } catch {} }

document.addEventListener("DOMContentLoaded", () => {
  const p = bpLoad();
  const root = document.documentElement.dataset.content_root || "./";

  // lesson or project page: remember it, wire the hand-in checklist (all ticked = finished)
  const box = document.querySelector(".progress-box[data-module]");
  if (box) {
    const id = box.dataset.module;
    p.last = id;
    p.items = p.items || {};
    bpSave(p);
    const cbs = [...box.querySelectorAll("input[type=checkbox]")];
    const key = (cb, i) => cb.dataset.item || String(i);
    // finished before the checklist existed: show every box ticked
    const had = p.items[id] || (p.done.includes(id) ? cbs.map(key) : []);
    const sync = () => box.classList.toggle("complete", cbs.every((cb) => cb.checked));
    cbs.forEach((cb, i) => {
      cb.checked = had.includes(key(cb, i));
      cb.addEventListener("change", () => {
        p.items[id] = cbs.filter((c) => c.checked).map(key);
        const all = p.items[id].length === cbs.length;
        p.done = all ? [...new Set([...p.done, id])] : p.done.filter((m) => m !== id);
        bpSave(p);
        sync();
      });
    });
    sync();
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

  // certificate page: unlock once every module and the project are ticked off
  const status = document.querySelector(".cert-status");
  if (status) {
    const missing = order.filter((m) => !p.done.includes(m));
    if (missing.length) {
      const links = missing.map((m) => `<a href="${href(m)}">${m === "project" ? "the final project" : "Module " + m}</a>`);
      status.innerHTML = `Not yet. Still to finish (${missing.length}): ${links.join(", ")}. A module counts as finished when all three boxes of its hand-in checklist are ticked.`;
    } else {
      status.textContent = "You've finished every module and the final project. Type your name below, then print your certificate.";
      document.querySelectorAll(".cert-locked").forEach((el) => { el.hidden = false; });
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
