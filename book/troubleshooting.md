# Troubleshooting

Something not working? Don't worry, most problems are fixed by one of the first three steps below.

## The lab is stuck or acting strangely

1. **Restart and run everything.** In the menu: **Kernel > Restart Kernel and Run All Cells**. It clears everything and runs each cell again from the top, which fixes a surprising amount.
2. **Run the first cell first.** It loads the course helpers. If you see `NameError: name 'bp' is not defined`, that first cell just hasn't run yet.
3. **Reload the page.** JupyterLite saves your edits in your browser, so reloading won't lose your work.

## The first load is slow

The first time, your browser downloads Python (about 50 MB), which can take a minute on a slow connection. After that it's stored in your browser and loads much faster.

## "NameError: name '...' is not defined"

You're using a name before the cell that creates it has run. Run the cells above it, in order. It's also worth checking the spelling: to Python, `Temps` and `temps` are different names.

## "SyntaxError" or "IndentationError"

Python couldn't read the line. Look for a missing bracket, quote or colon, or for lines inside a loop or function that aren't indented.

## My check says "not yet"

That's normal, and the hint is there to help: it tells you what to look at. Change your code, run your cell again, then rerun the check.

## I want to start a lab over

In JupyterLite, right-click the notebook in the file browser and choose **Delete**, then reopen the lab from the lesson page. You get a fresh copy.

## The lab won't load at all

- Use an up-to-date Chrome, Edge, Firefox or Safari.
- Private or incognito windows sometimes block the storage JupyterLite needs. Try a normal window.
- At school, ask IT to allow `blueprnt.tech`. That's the only site it needs, because everything loads from there.

## Saving your work

JupyterLite keeps your notebooks in this browser, on this device. To keep a copy, right-click the notebook in the file browser and choose **Download**. Heads-up: clearing your browser data deletes them.

## Still stuck?

Ask us with the [anonymous question form](https://blueprnt.tech/forms/question/) and we'll do our best to help. Please leave out your name and any personal details.
