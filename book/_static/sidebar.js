// one static paper theme: pin pydata's mode so a remembered "dark" can't pull in its dark-only colours
try { localStorage.setItem("mode", "light"); localStorage.setItem("theme", "light"); } catch {}
document.documentElement.dataset.mode = "light";
document.documentElement.dataset.theme = "light";

document.addEventListener("DOMContentLoaded", () => {
  // the book theme's sidebar toggle does nothing with this pydata version, so wire it here.
  // desktop: hide/show the sidebar. narrow screens: hand off to pydata's own drawer button (in the hidden top bar).
  document.querySelectorAll(".bd-header-article .primary-toggle").forEach((b) => b.addEventListener("click", (e) => {
    e.stopImmediatePropagation();
    b.blur();  // otherwise bootstrap's hover/focus tooltip stays up after the click
    document.querySelectorAll(".tooltip").forEach((tip) => tip.remove());
    if (window.matchMedia("(min-width: 960px)").matches) document.body.classList.toggle("bp-hide-sidebar");
    else document.querySelector(".bd-header .primary-toggle")?.click();
  }, true));

  // course map: set each module's number apart ("03 Learning by…" -> number + title) so the sequence reads at a glance
  document.querySelectorAll(".bd-sidebar-primary .toctree-l1 > a").forEach((a) => {
    const t = a.firstChild;
    const m = t && t.nodeType === 3 && t.data.match(/^(\d\d) (.+)$/);
    if (m) { t.data = m[2]; a.insertAdjacentHTML("afterbegin", `<span class="nav-num">${m[1]}</span>`); }
  });

  // copy button on lesson code, so examples move into the console or a lab without retyping
  document.querySelectorAll(".bd-article div.highlight").forEach((box) => {
    if (!navigator.clipboard) return;
    const b = document.createElement("button");
    b.type = "button"; b.className = "copy-code"; b.textContent = "Copy";
    b.addEventListener("click", async () => {
      try { await navigator.clipboard.writeText(box.querySelector("pre").innerText); b.textContent = "Copied"; }
      catch { b.textContent = "Select and copy"; }
      setTimeout(() => (b.textContent = "Copy"), 1600);
    });
    box.style.position = "relative";
    box.append(b);
  });
});
