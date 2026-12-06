# Final Project: Would You Trust This Model?

```{admonition} At a glance
:class: at-a-glance
**Time:** about 4 class periods (3 to 4 hours) · **Level:** brings the course together · **Prerequisites:** [Module 02](../modules/02/index.md) (test sets), [Module 05](../modules/05/index.md) (validation) and [Module 09](../modules/09/index.md) (scoring by group)

**You'll build:** a model for someone who would really use it, an honest test of it, and a one-page poster with your verdict: use it, don't, or only for some groups.
```

## The idea

### Why this matters

Every model in this course came with a question about trust. Does it beat a simple guess? Is it memorising? Who does it fail? In the real world, someone has to answer those questions before a model gets used on penguins, parcels or people, and the honest answer is rarely a plain yes. It's usually "yes, for these groups, if you can live with these mistakes".

This time, that someone is you. You're the reviewer: a client wants to use a model, and you build the best one you can, test it honestly, and tell them whether to trust it.

### How it works

The project is one notebook, in five steps:

1. **Plan, before any model.** Write down who will use the model, what it should answer for them, your prediction, and your **rule**: "I'd let them use it only if every group scores at least ...". Writing the rule first means the numbers can't talk you into anything later.
2. **Baseline.** Score the simplest possible guess, so you know what "better" means.
3. **Choose a model with the validation set.** Try at least three models or settings, and choose one. It doesn't have to be the top score, as long as you say why.
4. **One honest test.** Run your chosen model on the test set once. The notebook counts how many times you look, and your card says so if it was more than once.
5. **Who does it fail?** Score every group, decide on a verdict that follows your rule, and make your poster.

The checks in the notebook only confirm that your results exist and add up: that your rule has a number, that you tried three models, that your verdict doesn't break your own rule. They can't tell whether your thinking is good. That's what the rubric below is for.

## Choose a brief

Each brief has a client, a model that works well for some and worse for others, and real groups to check. Pick the one you'd most like to argue about. Each notebook opens in a new tab.

### The penguin field team

Researchers count male and female penguins every season, but telling them apart needs a blood test. Could a model do it from a few quick measurements, for all three species? You'll choose the measurements and the model, then find out which species it reads worst. Builds on Modules 02, 06 and 09.

<p><a class="lab-button" href="../lite/notebooks/index.html?path=project_penguins.ipynb" target="_blank" rel="noopener">Open the penguin brief in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/project_penguins.ipynb">or open in Colab</a> (optional, needs a Google account)</p>

### The mail sorter

A post office wants a machine to read the handwritten digits on parcels, but its camera sometimes photographs a digit off-centre. You'll find out what that does to a model, try to fix it, and decide whether you'd trust it with the post. Builds on Module 08 and its experiment.

<p><a class="lab-button" href="../lite/notebooks/index.html?path=project_digits.ipynb" target="_blank" rel="noopener">Open the mail brief in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/project_digits.ipynb">or open in Colab</a> (optional, needs a Google account)</p>

### Names for a game

A game studio wants the language model from Module 10 to invent names for its world, and they must be new, not copies. You choose the world: train on first names, or type in your own list of spells, planets, monsters or towns. You'll judge the names with a number and with a classmate, who needs about two minutes. Builds on Module 10.

<p><a class="lab-button" href="../lite/notebooks/index.html?path=project_names.ipynb" target="_blank" rel="noopener">Open the names brief in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/project_names.ipynb">or open in Colab</a> (optional, needs a Google account)</p>

<p class="lab-note">Stuck? Try <a href="../troubleshooting.html">troubleshooting</a>, or ask us with the <a href="https://mlblueprnt.org/forms/question/">anonymous question form</a>.</p>

### Good to know

- **Download as you go.** Click **File > Download** after step 2 and at the end of every lesson. Browsers on shared computers can lose work.
- **Pairs work well.** Agree on the rule together before either of you sees a score.
- **Keep your poster free of names.** It may go up on the wall next to everyone else's.

## How it's graded

Your teacher may use this rubric. The experiments use the same one, without the "Who it fails" row.

```{include} ../_snippets/rubric.md
```

## Wrap up

### You built this

The notebook saves your verdict poster as `project_poster.png`: your question, your rule, your scores and your verdict, on one page.

### Hand it in

Click **File > Download** to save the finished notebook as a `.ipynb` file, and download your poster from the link under it. Hand both in however your teacher asks, for example on your class's learning platform. Your project stays between you and your teacher: it isn't sent to us.

### Finished?

<div class="progress-box" data-module="project">
<fieldset class="handin"><legend>Hand-in checklist: tick both to finish the project</legend>
<label><input type="checkbox" data-item="notebook"> I handed in my finished notebook</label>
<label><input type="checkbox" data-item="poster"> I handed in my poster</label>
</fieldset>
<p class="progress-note">This is saved in your browser only. It isn't sent anywhere.</p>
<p><a class="start-button" href="../certificate.html">Get your certificate</a> <a class="secondary-link" href="../portfolio.html">or make your portfolio</a></p>
</div>

That's the whole course. You've gone from your first line of Python to building models, testing them honestly and deciding whether to trust them. Some ways to keep going:

- **Try another brief.** A different client means different groups and a different verdict.
- **Do the Go deeper sections** you skipped, starting with [Module 03](../modules/03/index.md#go-deeper-optional).
- **Make the names brief your own.** Train it on words from a language you speak, or on a world you're writing.

How did it go? Let us know with the [anonymous "project finished" form](https://mlblueprnt.org/forms/finished-project/) (no names, takes about a minute).
