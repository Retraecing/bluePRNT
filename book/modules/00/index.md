# 00 Your First Code

```{admonition} At a glance
:class: at-a-glance
**Time:** about 2½ hours · **Level:** complete beginner · **Prerequisites:** none

**You'll build:** a tiny program that works out an average, doubles numbers and counts vowels, plus your first chart.
```

## Learn

### Why this matters

Every machine-learning model is code. Before a computer can learn to recognise a digit or write text, someone has to type instructions for it. This module gives you the handful of building blocks you'll use in every lab after this one.

### Concept

Code lives in a {term}`notebook`, split into boxes called {term}`cells <cell>`. When you run a cell, Python does what it says and shows the result underneath.

```{image} ../../_static/fig/m00_cell.png
:alt: Diagram with three boxes and arrows. A code cell containing print(2 + 3), an arrow labelled Shift + Enter to a box saying Python runs it, then an arrow to an output box showing 5.
```

You only need six ideas for now. Each one comes with a tiny example; the lab lets you try every one of them.

- A {term}`variable` stores a value: `temperature = 21`.
- A {term}`list` stores many values in order: `temps = [18, 21, 19]`. The first item is at {term}`index` 0.
- A {term}`loop` repeats code for each item: `for t in temps:` runs the indented lines once for 18, once for 21, once for 19.
- `if` makes a decision: `if t > 20:` runs the indented lines only on warm days. `elif` and `else` handle the other cases.
- A {term}`function` is a reusable recipe. It hands back a result with {term}`return`: after `def double(x): return 2 * x`, writing `double(4)` gives 8.
- An {term}`error` is a clue about what went wrong, not a failure.

#### How to use notebooks

The labs open in **JupyterLite**: Jupyter running inside your browser.

```{image} ../../_static/fig/m00_jupyterlite.png
:alt: Screenshot of a lab open in JupyterLite. Numbered labels mark 1 the Run button in the toolbar, 2 the Python (Pyodide) status at the top right, 3 a text cell, 4 a code cell that has run, and 5 its output underneath.
```

1. **Run button** (▶): runs the selected cell. The shortcut is **Shift + Enter**.
2. **Python status:** it says **Python (Pyodide)**. While Python is busy the circle next to it is filled; when it's empty, Python is ready for the next cell.
3. **Text cells** explain what to do. To write in one (you'll do this for predictions in the experiments), double-click it, type, then press **Shift + Enter**.
4. **Code cells** hold Python. Click inside one and just start typing to change it, then press **Shift + Enter** to run it. The brackets on the left show `[*]` while it runs and a number like `[2]` when it's done.
5. **Output** appears under the cell after it runs.

Start at the top and run the cells in order. The first grey cell, just under the title, loads the course helpers: run it first and wait until it prints `ready`.

Useful shortcuts:

| Keys | What it does |
|---|---|
| Shift + Enter | Run this cell and move to the next |
| Ctrl + Enter (Cmd + Enter on Mac) | Run this cell and stay |
| Esc then A / B | Add a cell above / below |
| Ctrl + Z | Undo typing |

**Coming back to a lab, or reloaded the page?** Python forgets everything, even though your old results still show. Click the cell you want to carry on from and choose **Run > Run All Above Selected Cell** (label 1 below). **Run All Cells** runs the whole notebook (label 2).

```{image} ../../_static/fig/jl_run_menu.png
:alt: The Run menu, open. Label 1 marks Run All Above Selected Cell. Label 2 marks Run All Cells and Restart Kernel and Run All Cells.
```

Errors appear in a red box. The last line says what went wrong (label 1). If a name "is not defined", a 👉 note underneath tells you the fix (label 2).

```{image} ../../_static/fig/jl_error.png
:alt: A red error box under a code cell. Label 1 marks the line NameError: name 'temps' is not defined. Label 2 marks a note explaining the fix, Run All Above Selected Cell.
```

The Module 00 lab starts with a full picture tour of the buttons and menus.

**When it breaks:** choose **Kernel > Restart Kernel and Run All Cells**. The {term}`kernel` is the running Python; restarting it wipes everything, and running from the top rebuilds it. See [Troubleshooting](../../troubleshooting.md) for more.

**Prefer Colab?** Every lab has an optional "Open in Colab" badge at the top. Colab works the same way (Shift + Enter runs a cell) but needs a Google account; its menu says **Runtime** where JupyterLite says **Kernel**.

## Do

### Try it

Click **Start the Python console** and give Python a few seconds to load (up to a minute the first time). The code appears in the box at the top. Click into the box to change anything, then press **Shift + Enter** to run it. The result appears under the box, and your code stays there so you can change it and run it again.

```{replite}
:kernel: python
:height: 440px
:prompt: Start the Python console

temps = [18, 21, 19, 24]
for t in temps:
    print(t, "degrees")
print("days:", len(temps))
```

Add two more temperatures to the list, say `23` and `17`, and run it again. Which lines of the output change? Then misspell `print` as `pritn` and see what Python tells you.

### Lab (guided) – Your first code

You'll write a tiny program, one small step at a time, then go further: make decisions with `if`, write your own version of `max`, and fix a classmate's buggy code. After each "your turn" cell there's a check that tells you if you've got it, and gives you a hint if not. Allow about 85 minutes.

<p><a class="lab-button" href="../../lite/notebooks/index.html?path=00_lab.ipynb" target="_blank" rel="noopener">Open the lab in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/00_lab.ipynb">or open in Colab</a> (optional, needs a Google account)</p>
<p class="lab-note">Opens in a new tab: come back here afterwards. First time? Your browser downloads Python once (about 50 MB), so give it a minute; it's quicker after that. Best on a laptop or Chromebook. Stuck? Try <a href="../../troubleshooting.html">troubleshooting</a>, or ask us with the <a href="https://mlblueprnt.org/forms/question/">anonymous question form</a>.</p>

### Experiment (open-ended) – Break code on purpose

You get six broken bits of code. Run each one, read the error message, and fix it. Reading errors calmly is a real skill, and this is where you practice it. Then read a real traceback and make a function that refuses to crash. Allow about 35 minutes.

<p><a class="lab-button" href="../../lite/notebooks/index.html?path=00_experiment.ipynb" target="_blank" rel="noopener">Open the experiment in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/00_experiment.ipynb">or open in Colab</a> (optional, needs a Google account)</p>
<p class="lab-note">Opens in a new tab. Best after the lab: it builds on what you did there.</p>

## Check

### Check yourself

```{quiz}
:explain: Python starts counting at 0, so index 1 is the second item.
What is `[5, 10, 15][1]`?
- 5
- 10 *
- 15
- An error
```

```{quiz}
:explain: The loop body runs once for every item in the list.
How many times does the indented line run in `for t in [3, 6, 9, 12]:`?
- 1
- 3
- 4 *
- 12
```

```{quiz}
:explain: Without return, a function gives back None.
A function works out an answer but you get `None` back. What's the most likely cause?
- The function has no return line *
- The variable name is too long
- You ran the cell twice
- Lists can't be used in functions
```

```{quiz}
:explain: A NameError means Python doesn't know that name: usually a typo or a cell that hasn't run yet.
You see `NameError: name 'tmeps' is not defined`. What should you check first?
- Your internet connection
- The spelling of the name, and whether the cell that creates it has run *
- Whether the numbers are too big
- Nothing: errors mean the computer is broken
```

### Challenge (optional)

Write a function `longest_word(words)` that takes a list of words and returns the longest one. Test it on `["cat", "giraffe", "dog"]`. Hint: it's the "biggest so far" pattern from the lab, but compare `len(word)` instead of the numbers themselves.

## Wrap up

### Go deeper (optional)

Python has a shortcut for building lists, called a *list comprehension*: `[t * 2 for t in temps]` doubles every item in one line. Try rewriting your vowel counter as `sum(1 for letter in word.lower() if letter in "aeiou")`. Is it easier or harder to read?

### Recap

- Notebooks are made of **cells**; run one with Shift + Enter.
- **Variables** store values and **lists** store many in order, counted from 0.
- **Loops** repeat code; **functions** package code and `return` a result.
- **Error messages** say what kind of problem happened and where.
- If things get weird: restart the kernel and run all cells.

### You built this

The lab ends by saving your chart as `m00_my_first_chart.png`. Click the **Download** link under that cell to keep it.

### Hand in this module

<div class="progress-box" data-module="00">
<label><input type="checkbox"> I finished this module</label>
<p class="progress-note">This is saved in your browser so you can pick up where you left off. It isn't sent anywhere.</p>
<p><a class="start-button" href="../01/index.html">Next: Module 01, Data Is the Fuel</a></p>
</div>

How did it go? Let us know with the [anonymous "module finished" form](https://mlblueprnt.org/forms/finished-m00/) (no names, takes about a minute).

