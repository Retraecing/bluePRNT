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

  // lesson page: remember it, wire the "I finished this module" checkbox
  const box = document.querySelector(".progress-box[data-module]");
  if (box) {
    const id = box.dataset.module;
    p.last = id;
    bpSave(p);
    const cb = box.querySelector("input[type=checkbox]");
    cb.checked = p.done.includes(id);
    cb.addEventListener("change", () => {
      p.done = cb.checked ? [...new Set([...p.done, id])] : p.done.filter((m) => m !== id);
      bpSave(p);
    });
  }

  // home: swap "Start learning" for "Continue" once someone has opened a lesson
  const start = document.querySelector(".start-button[data-continue]");
  if (start && p.last) {
    // finished the last one opened? point at the next ready module instead
    const next = p.done.includes(p.last) ? BP_READY.find((m) => m > p.last && !p.done.includes(m)) : null;
    const go = next || p.last;
    start.href = `${root}modules/${go}/index.html`;
    start.textContent = `Continue: Module ${go}`;
    if (!start.parentElement.querySelector(".secondary-link"))  // home already links back to start here
      start.insertAdjacentHTML("afterend", ` <a class="start-over" href="${root}modules/00/index.html">or start again from Module 00</a>`);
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
