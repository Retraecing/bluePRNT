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
// hand-in code: the lab code plus 2 check chars over it, added once check yourself is all right, e.g. BP-03-XXXX-XX-QQ
function bpHandin(code) {
  const h = bpFnv(`blueprnt|quiz|${code}`);
  return `${code}-${BP_ALPHA[h % 32]}${BP_ALPHA[(h >>> 5) % 32]}`;
}
// ret "both" (lab and quiz), "lab" (an older lab-only code) or "" (not genuine)
function bpCheckCode(code) {
  const c = String(code).trim().toUpperCase();
  const lab = c.slice(0, 13);
  if (!bpCodeOk(lab)) return "";
  if (c.length === 13) return "lab";
  return c.length === 16 && bpHandin(lab) === c ? "both" : "";
}
// type text into an element a character at a time (instant with reduced motion)
function bpType(el, text, ms = 35) {
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) { el.textContent = text; return; }
  let i = 0;
  el.textContent = "";
  el.classList.add("typing");
  const t = setInterval(() => {
    el.textContent = text.slice(0, ++i);
    if (i >= text.length) { clearInterval(t); el.classList.remove("typing"); }
  }, ms);
}
// progress code (move.html): every part's hand-in code and ticks, short enough to copy by hand. per part, in course order:
// the code's 4 random + 2 check characters (or "-" for none), then one character for the ticks (1 saved, 2 quiz, 4 handed in)
const BP_ORDER = [...BP_READY, "project"];
function bpExport(p) {
  return "P1 " + BP_ORDER.map((id) => {
    const it = (p.items || {})[id] || [], c = (p.codes || {})[id];
    const f = (it.includes("built") ? 1 : 0) | (it.includes("quiz") ? 2 : 0) | (it.includes("handed") ? 4 : 0);
    return (c ? c.slice(6, 10) + c.slice(11, 13) : "-") + BP_ALPHA[f];
  }).join(" ");
}
// ret {codes, items} from a progress code, or null if it isn't one (typo, made up, or cut short)
function bpImport(text) {
  const s = String(text).toUpperCase().replace(/\s+/g, "");
  if (!s.startsWith("P1")) return null;
  let i = 2;
  const out = { codes: {}, items: {} };
  for (const id of BP_ORDER) {
    const tag = id === "project" ? "PR" : id;
    if (s[i] === "-") i += 1;
    else {
      const code = `BP-${tag}-${s.slice(i, i + 4)}-${s.slice(i + 4, i + 6)}`;
      if (!bpCodeOk(code, tag)) return null;
      out.codes[id] = code;
      i += 6;
    }
    const f = BP_ALPHA.indexOf(s[i++]);
    if (f < 0 || f > 7) return null;
    out.items[id] = [f & 1 && "built", f & 2 && "quiz", f & 4 && "handed"].filter(Boolean);
  }
  return i === s.length ? out : null;
}
// fold imported progress into this device's: nothing here is lost, each part keeps whatever is further along
function bpMerge(p, add) {
  p.codes = p.codes || {};
  p.items = p.items || {};
  for (const id of BP_ORDER) {
    if (add.codes[id] && !p.codes[id]) p.codes[id] = add.codes[id];
    p.items[id] = [...new Set([...(p.items[id] || []), ...(add.items[id] || [])])];
    const need = id === "project" ? ["handed"] : ["built", "quiz"];
    if (p.codes[id] && need.every((k) => p.items[id].includes(k))) p.done = [...new Set([...p.done, id])];
  }
  return p;
}
// bluePRNT("..."): put ")" after the measured text; fit trims the call's width to it (the certificate's name)
function bpPlaceCall(svg, fit) {
  const t = svg.querySelector("text"), w = t.textContent ? t.getComputedTextLength() : 0;
  svg.querySelector(".rp").setAttribute("transform", `translate(${30 + w + 12})`);
  if (fit) svg.setAttribute("viewBox", `0 0 ${30 + w + 34} ${svg.viewBox.baseVal.height}`);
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
      // one code for the teacher: the lab code, extended once the quiz is all right
      const hand = box.querySelector(".handin-code");
      if (hand) {
        const show = !!p.codes[id] && p.items[id].includes("quiz");
        const code = hand.querySelector("code");
        if (show && hand.hidden && loaded) bpType(code, bpHandin(p.codes[id]));  // earned just now: it types itself out
        else if (show) code.textContent = bpHandin(p.codes[id]);
        hand.hidden = !show;
      }
      // the step rail under the module title: tick the steps the checklist proves
      document.querySelectorAll(".step-rail li[data-step]").forEach((li) => {
        const step = li.dataset.step;
        const on = step === "lab" ? !!p.codes[id] : step === "quiz" ? p.items[id].includes("quiz") : all;
        if (on && loaded && !li.classList.contains("done")) {  // done just now: the tick lands
          li.classList.add("just-done");
          setTimeout(() => li.classList.remove("just-done"), 400);
        }
        li.classList.toggle("done", on);
        let note = li.querySelector(".visually-hidden");
        if (!note) { li.querySelector("a").insertAdjacentHTML("beforeend", '<span class="visually-hidden"></span>'); note = li.querySelector(".visually-hidden"); }
        note.textContent = on ? " (done)" : "";
      });
    };
    let loaded = false;  // the first update draws the saved state; only later changes animate
    codeIn?.addEventListener("input", update);
    manual.forEach((cb) => cb.addEventListener("change", update));
    document.addEventListener("bp-quiz", (e) => { if (auto && e.detail.allRight && !auto.checked) { auto.checked = true; update(); } });
    update();
    loaded = true;
  }

  // home: swap "Start learning" for "Continue" once someone has opened a lesson
  const order = [...BP_READY, "project"];
  const href = (id) => id === "project" ? `${root}project/brief.html` : `${root}modules/${id}/index.html`;
  const start = document.querySelector(".start-button[data-continue]");
  const first = order.find((m) => !p.done.includes(m));  // the one rule for "next": the course map and sidebar use it too
  if (start && p.last && order.includes(p.last)) {
    if (!first) {
      start.href = `${root}certificate.html`;
      start.textContent = "You've finished: get your certificate";
    } else {
      start.href = href(first);
      start.textContent = first === "project" ? "Continue: the final project" : `Continue: Module ${first}`;
      // reading ahead (or behind)? a quiet way back to the page they were on
      if (p.last !== first && !p.done.includes(p.last)) {
        const back = p.last === "project" ? "the final project" : `Module ${p.last}`;
        start.insertAdjacentHTML("afterend", ` <a class="start-over" href="${href(p.last)}">or go back to ${back}</a>`);
      }
    }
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
      if (list) list.textContent = order.map((m) => m === "project" ? codes[m] : bpHandin(codes[m])).join("  ");
    }
    const name = document.querySelector(".cert-name-input");
    // the name goes on its line and into bluePRNT("...") at the top
    const call = document.querySelector(".cert-mark svg.call");
    const draw = () => {
      const n = name.value.trim();
      document.querySelector(".cert-name").textContent = n || "\u00a0";
      if (call) {
        call.querySelector("text").textContent = n ? `"${n}"` : "";
        bpPlaceCall(call, true);
        document.fonts.ready.then(() => bpPlaceCall(call, true));  // a letter like Ł loads jost's extra file: measure again once it's in
      }
    };
    name?.addEventListener("input", draw);
    if (call) document.fonts.ready.then(() => bpPlaceCall(call, true));
    const date = document.querySelector(".cert-date");
    if (date) date.textContent = new Date().toLocaleDateString(undefined, { year: "numeric", month: "long", day: "numeric" });
  }

  // counts (home + syllabus) over the whole program: 11 modules and the project
  const finished = order.filter((m) => p.done.includes(m));
  const nextId = order.find((m) => !p.done.includes(m));
  document.querySelectorAll(".progress-count").forEach((el) => {
    el.textContent = finished.length ? `${finished.length} of ${order.length} finished on this device` : "";
  });
  document.querySelectorAll(".course-progress").forEach((el) => {
    el.hidden = !finished.length;
    el.querySelector(".bar span").style.width = `${(100 * finished.length) / order.length}%`;
  });
  document.querySelectorAll(".done-mark[data-module]").forEach((el) => {
    if (p.done.includes(el.dataset.module)) el.textContent = "Done";
  });

  // home course map: each module's parts, from the hand-in checklist
  document.querySelectorAll("td.st[data-module]").forEach((td) => {
    const id = td.dataset.module;
    const items = (p.items || {})[id] || [];
    td.querySelectorAll("li[data-part]").forEach((li) => {
      const on = p.done.includes(id) || (li.dataset.part === "lab" ? !!(p.codes || {})[id] : items.includes(li.dataset.part));
      li.classList.toggle("on", on);
      li.querySelector(".visually-hidden").textContent = on ? ": done" : ": not done";
    });
    const row = td.closest("tr");
    row.classList.toggle("complete", p.done.includes(id));
    row.classList.toggle("next", id === nextId && !!p.last);
  });

  // course map: a stage's sticker is earned when every module in it is finished
  document.querySelectorAll(".sticker-slot[data-mods]").forEach((el) => {
    const got = el.dataset.mods.split(" ").every((m) => p.done.includes(m));
    el.classList.toggle("earned", got);
    el.parentElement.querySelector(".stage-state").textContent = got ? " (stage finished, sticker earned)" : "";
  });

  // move page: show this device's progress code, and add one from another device
  const moveCode = document.querySelector(".move-code");
  if (moveCode) {
    const copy = document.querySelector(".move-copy");
    const show = () => {
      const any = BP_ORDER.some((id) => (p.codes || {})[id] || ((p.items || {})[id] || []).length);
      moveCode.textContent = any ? bpExport(p) : "Nothing saved on this device yet.";
      copy.hidden = !any;
    };
    show();
    copy.addEventListener("click", async () => {
      try { await navigator.clipboard.writeText(moveCode.textContent); copy.textContent = "Copied"; }
      catch { getSelection().selectAllChildren(moveCode); copy.textContent = "Selected: press Ctrl+C to copy"; }  // clipboard blocked
    });
    const input = document.querySelector(".move-in"), msg = document.querySelector(".move-msg");
    document.querySelector(".move-load").addEventListener("click", () => {
      const add = bpImport(input.value);
      msg.classList.toggle("ok", !!add);
      if (!add) { msg.textContent = "That isn't a progress code yet. Copy all of it, starting with P1."; return; }
      bpSave(bpMerge(p, add));
      msg.textContent = `Added. This device now has ${BP_ORDER.filter((id) => p.done.includes(id)).length} of ${BP_ORDER.length} parts finished.`;
      input.value = "";
      show();
    });
  }

  // lesson: the lab panel says whether its completion code is in yet
  const codeStatus = document.querySelector(".assignment.lab .code-status");
  if (codeStatus && box) {
    const code = (p.codes || {})[box.dataset.module];
    codeStatus.innerHTML = code
      ? `Your completion code is in: <code>${code}</code>`
      : 'Your completion code isn\'t in yet. The lab\'s last cell prints it; paste it in <a href="#hand-in-this-module">Hand in this module</a>.';
    codeStatus.classList.toggle("ok", !!code);
  }

  // sidebar = course map: progress on top, tick what's done, mark what's next
  const side = document.querySelector(".bd-sidebar-primary nav.bd-docs-nav");
  if (side && finished.length) {
    side.insertAdjacentHTML("beforebegin", `<div class="side-progress"><p>Your progress: ${finished.length} of ${order.length}</p>`
      + `<div class="bar" aria-hidden="true"><span style="width:${(100 * finished.length) / order.length}%"></span></div>`
      + `<a class="move-link" href="${root}move.html">Move to another device</a></div>`);
  }
  document.querySelectorAll(".bd-sidebar-primary .toctree-l1 > a").forEach((a) => {
    const id = a.href.match(/\/modules\/(\d\d)\/index\.html/)?.[1] || (/\/project\/brief\.html/.test(a.href) ? "project" : null);  // resolved url: the current page's link is "#"
    if (!id) return;
    if (p.done.includes(id)) a.insertAdjacentHTML("beforeend", '<span class="nav-mark done"><span class="visually-hidden">done</span></span>');
    else if (id === nextId && p.last) a.insertAdjacentHTML("beforeend", '<span class="nav-mark">Next</span>');
    else a.insertAdjacentHTML("beforeend", `<span class="nav-time">${id === "project" ? "4 periods" : "2½ h"}</span>`);
  });

  // privacy page: clear everything (shared chromebooks)
  document.querySelectorAll(".reset-progress").forEach((b) => b.addEventListener("click", () => {
    try { localStorage.removeItem(BP_KEY); } catch {}
    b.textContent = "Done. This device has forgotten your progress.";
    b.disabled = true;
  }));
});
