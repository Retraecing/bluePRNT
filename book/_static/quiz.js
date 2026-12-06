// instant-feedback quizzes. answers stay in the page: nothing stored, nothing sent
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".quiz").forEach((q) => {
    const fb = q.querySelector(".feedback");
    q.querySelectorAll("button[data-choice]").forEach((b) => {
      b.addEventListener("click", () => {
        const right = b.dataset.choice === q.dataset.answer;
        q.dataset.result = right ? "right" : "wrong";
        q.querySelectorAll("button").forEach((x) => x.setAttribute("aria-pressed", x === b));
        fb.textContent = (right ? "Right. " : "Not quite. ") + (q.dataset.explain || "");
        updatePlacement();
        updateScore();
      });
    });
  });
});

// lesson: show the check-yourself score right above "I finished this module" (in the page only)
function updateScore() {
  const box = document.querySelector(".progress-box");
  if (!box) return;
  const qs = [...document.querySelectorAll(".quiz")];
  const n = qs.filter((q) => q.dataset.result === "right").length;
  let out = box.querySelector(".quiz-score");
  if (!out) { out = document.createElement("p"); out.className = "quiz-score"; box.prepend(out); }
  out.textContent = `Check yourself: ${n} of ${qs.length} right` + (n === qs.length ? ". Nice work." : ". Get every one right and the checklist ticks itself.");
  document.dispatchEvent(new CustomEvent("bp-quiz", { detail: { allRight: n === qs.length } }));  // progress.js ticks the quiz box
}

// placement check: recommend a track once every question is answered
function updatePlacement() {
  const box = document.querySelector(".placement");
  if (!box) return;
  const qs = [...box.querySelectorAll(".quiz")];
  const out = box.querySelector(".placement-result");
  if (qs.some((q) => !q.dataset.result)) return;
  const n = qs.filter((q) => q.dataset.result === "right").length;
  const track = n <= 2 ? "Starter. Begin with Module 00; it starts from zero." :
    n <= 4 ? "Builder. Skim Module 00, then dig into Module 01." :
    "Hero. Jump into any module, and try every Go deeper section.";
  out.textContent = `You got ${n} of ${qs.length}. We'd suggest: ${track}`;
}
