// instant-feedback quizzes. answers stay in the page: nothing stored, nothing sent
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".quiz").forEach((q) => {
    const fb = q.querySelector(".feedback");
    q.querySelectorAll("button[data-choice]").forEach((b) => {
      b.addEventListener("click", () => {
        const right = b.dataset.choice === q.dataset.answer;
        q.dataset.result = right ? "right" : "wrong";
        q.querySelectorAll("button").forEach((x) => x.setAttribute("aria-pressed", x === b));
        fb.textContent = (right ? "✅ Right. " : "💡 Not quite. ") + (q.dataset.explain || "");
        updatePlacement();
      });
    });
  });
});

// placement check: recommend a track once every question is answered
function updatePlacement() {
  const box = document.querySelector(".placement");
  if (!box) return;
  const qs = [...box.querySelectorAll(".quiz")];
  const out = box.querySelector(".placement-result");
  if (qs.some((q) => !q.dataset.result)) return;
  const n = qs.filter((q) => q.dataset.result === "right").length;
  const track = n <= 2 ? "Starter: begin at Module 00." :
    n <= 4 ? "Builder: skim Module 00, then start Module 01." :
    "Hero: jump to any module and do every Go deeper section.";
  out.textContent = `You got ${n} of ${qs.length}. Suggested track: ${track}`;
}
