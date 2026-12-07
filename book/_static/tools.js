// syllabus dates, the portfolio page and print buttons. all in the page: nothing is saved or sent
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".print-page").forEach((b) => b.addEventListener("click", () => window.print()));

  // module step rail: mark the step whose section is in view
  const rail = document.querySelector(".step-rail");
  if (rail) {
    const links = [...rail.querySelectorAll("a")];
    const targets = links.map((a) => document.getElementById(decodeURIComponent(a.hash.slice(1))));
    const list = rail.querySelector("ol");
    let shown = -1;
    const spy = () => {
      const line = window.innerHeight * 0.35;
      let cur = -1;
      targets.forEach((t, i) => { if (t && t.getBoundingClientRect().top < line) cur = i; });
      const last = targets.length - 1;  // the last step can't scroll up to the line: count it once it's on screen at the page's end
      if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 8 && targets[last]?.getBoundingClientRect().top < window.innerHeight) cur = last;
      if (cur !== shown && cur >= 0) list.scrollTo({ left: links[cur].parentElement.offsetLeft - 16 });  // phones: keep it on screen
      shown = cur;
      links.forEach((a, i) => {
        a.classList.toggle("current", i === cur);
        if (i === cur) a.setAttribute("aria-current", "location"); else a.removeAttribute("aria-current");
      });
    };
    addEventListener("scroll", spy, { passive: true });
    spy();
    const edge = () => rail.classList.toggle("more", list.scrollLeft + list.clientWidth < list.scrollWidth - 4);
    list.addEventListener("scroll", edge, { passive: true });
    addEventListener("resize", edge);
    edge();
    // stick just under the theme's top bar, whose height changes with the screen size
    const bar = document.querySelector(".bd-header-article");
    const stick = () => { if (bar) rail.style.top = `${Math.max(0, bar.getBoundingClientRect().height - 1)}px`; };
    addEventListener("resize", stick);
    stick();
  }

  // syllabus: a start date fills in the week each module starts ("1 (1)" = standard week (fast-track week))
  const start = document.querySelector(".start-date");
  if (start) {
    const fast = document.querySelector(".fast-track");
    const rows = [...document.querySelectorAll(".bd-article table tbody tr")].filter((r) => /^\d+ \(\d+\)/.test(r.cells[0].textContent));
    const fill = () => {
      const [y, m, d] = start.value.split("-").map(Number);
      rows.forEach((r) => {
        const [, std, quick] = r.cells[0].textContent.match(/^(\d+) \((\d+)\)/);
        let span = r.cells[0].querySelector(".wk-date");
        if (!span) r.cells[0].insertAdjacentHTML("beforeend", '<span class="wk-date"></span>');
        span = r.cells[0].querySelector(".wk-date");
        const week = Number(fast?.checked ? quick : std);
        span.textContent = start.value ? new Date(y, m - 1, d + 7 * (week - 1)).toLocaleDateString(undefined, { month: "short", day: "numeric" }) : "";
      });
    };
    start.addEventListener("input", fill);
    fast?.addEventListener("change", fill);
  }

  // verify page (teachers): which modules a pasted set of completion codes covers. bpCodeOk is in progress.js
  const vin = document.querySelector(".verify-input");
  if (vin) {
    const out = document.querySelector(".verify-result");
    document.querySelector(".verify-run").addEventListener("click", () => {
      const found = [...new Set(vin.value.toUpperCase().match(/BP-[0-9A-Z]{2}-[0-9A-Z]{4}-[0-9A-Z]{2}(?:-[0-9A-Z]{2}(?![0-9A-Z]))?/g) || [])];
      if (!found.length) { out.textContent = "No codes found. They look like BP-03-XXXX-XX-XX."; return; }
      const best = {};  // per part: "both" beats "lab"
      found.forEach((c) => { const k = bpCheckCode(c), t = c.split("-")[1]; if (k && best[t] !== "both") best[t] = k; });
      const bad = found.filter((c) => !bpCheckCode(c));
      const ok = new Set(Object.keys(best));
      const tags = [...BP_READY, "PR"];
      const says = (t) => !best[t] ? "No code" : t === "PR" ? "Genuine code" : best[t] === "both" ? "Lab and Check yourself" : "Lab only (an older code, no quiz)";
      const rows = tags.map((t) => `<tr><td>${t === "PR" ? "Final project" : "Module " + t}</td><td>${says(t)}</td></tr>`).join("");
      out.innerHTML = `<p><strong>${tags.filter((t) => ok.has(t)).length} of 12</strong> covered by a genuine code.</p>`
        + (bad.length ? `<p>Not genuine (a typo, or made up): ${bad.join(", ")}</p>` : "")
        + `<table class="verify-table"><thead><tr><th scope="col">Part</th><th scope="col">Result</th></tr></thead><tbody>${rows}</tbody></table>`;
    });
  }

  // portfolio: lay out the images the labs saved, straight from the learner's own files
  const files = document.querySelector(".portfolio-files");
  if (files) {
    const grid = document.querySelector(".portfolio-grid");
    const label = (name) => {
      const m = name.match(/^m(\d\d)_/);
      return m ? `Module ${m[1]}` : /project/.test(name) ? "Final project" : "My work";
    };
    files.addEventListener("change", () => {
      [...files.files].sort((a, b) => a.name.localeCompare(b.name)).forEach((f) => {
        const fig = document.createElement("figure");
        const img = document.createElement("img");
        img.src = URL.createObjectURL(f);  // a local blob url: the file never leaves this computer
        img.alt = `${label(f.name)}: ${f.name}`;
        const cap = document.createElement("figcaption");
        cap.textContent = label(f.name);
        fig.append(img, cap);
        grid.append(fig);
      });
      grid.hidden = !grid.children.length;
      files.value = "";  // the same file can be added again after starting over
    });
    document.querySelector(".portfolio-clear")?.addEventListener("click", () => { grid.replaceChildren(); grid.hidden = true; });
    const name = document.querySelector(".portfolio-name-input");
    name?.addEventListener("input", () => { document.querySelector(".portfolio-name").textContent = name.value.trim(); });
  }
});
