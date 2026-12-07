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

  // home title: the wordmark types itself, then bluePRNT("...") cycles its phrases. without js or with reduced motion
  // the page shows the static title the build wrote. the loop stops off screen, in a hidden tab, or on the pause button.
  // click the phrase (or tab to it) to write your own words; nothing is kept
  const hero = document.querySelector("h1.wordmark[data-phrases]");
  if (hero) {
    const TX = 30;  // where the argument starts, as in book/_ext/course.py lockup()
    const wm = hero.querySelector("svg.wm"), call = hero.querySelector("svg.call");
    const text = call.querySelector("text"), caret = call.querySelector(".caret");
    const rest = text.textContent;  // the static title, for when someone clears their own words
    const motion = !matchMedia("(prefers-reduced-motion: reduce)").matches;
    let own = false;  // someone is writing their own words: the cycle waits for them
    // the argument: quotes open as a pair, like an editor, with the caret between them
    const render = (typed, quoted) => {
      text.textContent = quoted ? `"${typed}"` : "";
      caret.setAttribute("x", TX + (quoted ? text.getSubStringLength(0, 1 + typed.length) : 0) - 2);
      bpPlaceCall(call);  // measured: browsers round glyph widths, so the build's ")" is only close
    };
    const blink = (on) => caret.classList.toggle("blink", on);
    document.fonts.ready.then(() => bpPlaceCall(call));

    const input = hero.parentElement.querySelector(".own-arg");
    const room = call.viewBox.baseVal.width - TX - 34;  // the call's space, kept for the longest phrase
    call.insertAdjacentHTML("afterbegin", "<title>Click to write your own</title>");
    call.addEventListener("click", () => input.focus());
    input.addEventListener("focus", () => {
      own = true;
      hero.classList.add("typing", "own");
      caret.classList.remove("off");
      call.style.visibility = "";
      render(input.value, true);
      blink(true);
    });
    input.addEventListener("input", () => {
      render(input.value, true);
      while (input.value && text.getComputedTextLength() > room) {  // keep it inside the title
        input.value = input.value.slice(0, -1);
        render(input.value, true);
      }
    });
    input.addEventListener("blur", () => {
      blink(false);
      hero.classList.remove("own");
      if (input.value.trim()) { caret.classList.add("off"); return; }  // their words stay until they clear them
      input.value = "";
      own = false;
      if (!motion) { hero.classList.remove("typing"); text.textContent = rest; bpPlaceCall(call); }
    });

    if (motion) {
      const clip = wm.querySelector("#wm-type rect"), wcaret = wm.querySelector(".caret");
      const stops = wm.dataset.stops.split(" ").map(Number);
      const phrases = JSON.parse(hero.dataset.phrases);
      const button = hero.parentElement.querySelector(".type-pause");
      let paused = false, onScreen = true;
      new IntersectionObserver(([e]) => { onScreen = e.isIntersecting; }).observe(hero);
      // a wait that only counts time while the title is running (paused, off screen, hidden tabs and own words don't use it up)
      const wait = (ms) => new Promise((done) => {
        let left = ms, last = performance.now();
        const step = () => {
          const now = performance.now();
          if (!paused && !own && onScreen && !document.hidden) left -= Math.min(now - last, 250);  // cap: a long gap means the tab was away
          last = now;
          if (left <= 0) done(); else setTimeout(step, Math.min(left, 40));
        };
        setTimeout(step, Math.min(left, 40));
      });
      const jitter = (a, b) => a + Math.random() * (b - a);  // people don't type at a metronome's pace
      button.hidden = false;
      button.addEventListener("click", () => {
        paused = !paused;
        button.setAttribute("aria-pressed", String(paused));
        button.querySelector(".visually-hidden").textContent = paused ? "Play the title animation" : "Pause the title animation";
        hero.classList.toggle("paused", paused);
      });
      (async () => {
        hero.classList.add("typing");
        call.style.visibility = "hidden";
        clip.setAttribute("width", 0);
        wcaret.setAttribute("x", 2);
        await wait(450);
        for (const x of stops) {  // the name, one letter at a time
          clip.setAttribute("width", x + 1);
          wcaret.setAttribute("x", x + 4);
          await wait(jitter(70, 140));
        }
        await wait(260);
        wcaret.remove();
        render("", false);
        call.style.visibility = "";  // "(" typed, ")" closes itself
        await wait(420);
        for (let k = 0; ; k = (k + 1) % phrases.length) {
          const p = phrases[k];
          render("", true);
          await wait(180);
          for (let j = 1; j <= p.length; j++) { render(p.slice(0, j), true); await wait(jitter(45, 105)); }
          blink(true);
          await wait(2300);
          blink(false);
          for (let j = p.length - 1; j >= 0; j--) { render(p.slice(0, j), true); await wait(28); }
          render("", false);
          await wait(380);
        }
      })();
    }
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
