# Troubleshooting

Most problems are fixed by one of the first three steps.

## The lab is stuck or acting strangely

1. **Restart and run everything.** In the menu: **Kernel > Restart Kernel and Run All Cells**. This wipes all variables and runs every cell from the top.
2. **Run the first cell first.** It loads the course helpers. If you see `NameError: name 'bp' is not defined`, the first cell hasn't run yet.
3. **Reload the page.** Your edits in JupyterLite are saved in your browser, so a reload is safe.

## The first load is slow

The first time, your browser downloads Python (about 50 MB). This can take a minute on a slow connection. After that it's cached and much faster.

## "NameError: name '...' is not defined"

You're using a variable before the cell that creates it has run. Run the cells above it, in order. Check the spelling too: Python treats `Temps` and `temps` as different names.

## "SyntaxError" or "IndentationError"

Python can't read the line. Look for a missing bracket, quote or colon, or lines inside a loop or function that aren't indented.

## My check says "not yet"

Read the hint: it says what to look at. Change your code, run your cell again, then run the check again.

## I want to start a lab over

In JupyterLite, right-click the notebook in the file browser and choose **Delete**, then reopen the lab from the lesson page. You get a fresh copy.

## The lab won't load at all

- Use an up-to-date Chrome, Edge, Firefox or Safari.
- Private or incognito windows sometimes block the storage JupyterLite needs. Try a normal window.
- At school, ask IT to allow `blueprnt.tech`. Nothing else is needed: the site loads everything from that one domain.

## Saving your work

JupyterLite keeps your notebooks in this browser on this device. To keep a copy, right-click the notebook in the file browser and choose **Download**. Clearing your browser data deletes them.

## Still stuck?

Ask a question with the [anonymous question form](https://blueprnt.tech/forms/question/). Please don't include your name or any personal information.
