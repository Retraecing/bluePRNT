// syllabus dates, the portfolio page and print buttons. all in the page: nothing is saved or sent
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".print-page").forEach((b) => b.addEventListener("click", () => window.print()));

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
