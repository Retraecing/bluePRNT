// the book theme's sidebar toggle does nothing with this pydata version, so wire it here.
// desktop: hide/show the sidebar. narrow screens: hand off to pydata's own drawer button (in the hidden top bar).
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".bd-header-article .primary-toggle").forEach((b) => b.addEventListener("click", (e) => {
    e.stopImmediatePropagation();
    b.blur();  // otherwise bootstrap's hover/focus tooltip stays up after the click
    document.querySelectorAll(".tooltip").forEach((tip) => tip.remove());
    if (window.matchMedia("(min-width: 960px)").matches) document.body.classList.toggle("bp-hide-sidebar");
    else document.querySelector(".bd-header .primary-toggle")?.click();
  }, true));
});
