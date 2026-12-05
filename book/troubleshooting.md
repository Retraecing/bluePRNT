# Troubleshooting

Something not working? Don't worry, most problems are fixed by one of the first three steps below.

## Nothing happens when I run a cell

- **Check Python is ready.** Top right of the lab it should say **Python (Pyodide)** with a small circle next to it. A filled circle means Python is busy; wait for it to empty.
- **Use Shift + Enter, not just Enter.** Enter on its own adds a new line inside the cell. Shift + Enter runs it.
- **Look at the brackets on the left of the cell.** `[*]` means it's still running. A number like `[3]` means it finished; any result is right under the cell.
- **A box asks you to "Select Kernel"?** Pick **Python (Pyodide)** and click **Select**. If you chose "No Kernel" by mistake, use **Kernel > Change Kernel…** to fix it.

## The lab is stuck or acting strangely

1. **Restart and run everything.** In the menu: **Kernel > Restart Kernel and Run All Cells**. It clears everything and runs each cell again from the top, which fixes a surprising amount.
2. **Run the setup cell first.** It's the first grey cell, just under the title, and it loads the course helpers. Wait until it prints `ready`. If you see `NameError: name 'bp' is not defined`, that first cell just hasn't run yet.
3. **Reload the page.** JupyterLite saves your edits in your browser, so reloading won't lose your work.

## The first load is slow

The first time, your browser downloads Python (about 50 MB), which can take a minute on a slow connection. After that it's stored in your browser and loads much faster.

## "NameError: name '...' is not defined"

You're using a name before the cell that creates it has run. This happens most often when you come back to a lab or reload the page: your old results still show, but Python has forgotten everything.

The fix: click the cell you want to carry on from, then choose **Run > Run All Above Selected Cell**. Then run your cell again.

```{image} _static/fig/jl_run_menu.png
:alt: The Run menu in a lab, open. Label 1 marks Run All Above Selected Cell. Label 2 marks Run All Cells and Restart Kernel and Run All Cells.
```
 If the name is `bp`, run the first code cell at the top (the one that prints `ready`).

It's also worth checking the spelling: to Python, `Temps` and `temps` are different names.

## "SyntaxError" or "IndentationError"

Python couldn't read the line. Look for a missing bracket, quote or colon, or for lines inside a loop or function that aren't indented.

## My check says "not yet"

That's normal, and the hint is there to help: it tells you what to look at. Change your code, run your cell again, then rerun the check.

## I want to start a lab over

In the lab, choose **File > Open…** to see your files. Open the `labs-…` folder, click the notebook once, then click the red **Delete** button. Reopen the lab from the lesson page and you get a fresh copy.

## The lab looks different from before

When we improve the labs, the lesson pages open the new versions automatically, in a new `labs-…` folder. Your earlier work isn't lost: choose **File > Open…** and look in the older `labs-…` folder.

## The lab won't load at all

- Use an up-to-date Chrome, Edge, Firefox or Safari.
- Private or incognito windows sometimes block the storage JupyterLite needs. Try a normal window.
- At school, ask IT to allow `mlblueprnt.org`. That's the only site it needs, because everything loads from there.

## Saving your work

JupyterLite keeps your notebooks in this browser, on this device. To keep a copy, choose **File > Download** in the lab. Charts you save have their own **Download** link under the cell. Heads-up: clearing your browser data deletes them.

## Still stuck?

Ask us with the [anonymous question form](https://mlblueprnt.org/forms/question/) and we'll do our best to help. Please leave out your name and any personal details.
