# 09 ML in the Real World

```{admonition} At a glance
:class: at-a-glance
**Time:** about 2½ hours · **Level:** beginner · **Prerequisites:** [Module 02](../02/index.md) (kNN and test sets) and [Module 05](../05/index.md) (an honest test)

**You'll build:** a check that scores a model group by group, and a dataset card for the penguin data, written by you.
```

## Learn

### Why this matters

Models now help decide who gets a loan, which job applications get read, and which patients get extra care. A model that works well "on average" can still fail one group of people again and again, and the people it fails are often the ones who were missing from its data. In this module you catch a model doing exactly that, find out why, and learn the habits that stop it: count who is in the data, score every group, and write down what the data can and can't be trusted for.

### Concept

A model learns only from its training data. If a group is missing or rare in that data, the model has little or nothing to learn about them, and it may treat them like the groups it has seen. When the data doesn't represent the people or things the model will be used on, that's called {term}`sampling bias`. (This "bias" means unfair or lopsided, and has nothing to do with the bias number inside a neuron.)

Sampling bias is easy to miss, because a test set collected the same way is missing the same group. To find it, split the test set into groups and score each one: {term}`group accuracy`.

<div class="formula"><p class="eq">group accuracy = right guesses for the group ÷ examples in the group</p><p class="where">For example, if a model is right for 95 of 100 people in group A and 9 of 20 in group B, its overall accuracy is 104 ÷ 120 ≈ 0.87, which looks fine. But its accuracy for group B is 9 ÷ 20 = 0.45, worse than a coin flip.</p></div>

In the lab, a research team builds a model to tell male and female penguins apart by size, from penguins on just two islands. No Gentoo live there, and Gentoo are much bigger, so the model calls nearly every Gentoo male. Its own test looked good; scoring each species shows the problem.

```{image} ../../_static/fig/m09_gap.png
:alt: Two charts. Left, a scatter plot of flipper length against body mass for all penguins, with circles for females and triangles for males. Gentoo penguins sit in the top right, and Gentoo females are heavier than most Adelie and Chinstrap males. Right, a bar chart for a model trained on penguins from two islands: 0.87 accuracy on its own test from those islands, 0.70 on every island, and 0.47 on Gentoo only.
```

The fix is usually better data, not a cleverer model. And whatever data you have, a {term}`dataset card` writes down where it came from, who is in it, who is missing, and what it should and shouldn't be used for, so the next person doesn't make the same mistake.

## Do

### Try it

<details class="howto"><summary>How the console works</summary>
<p>Click <strong>Start the Python console</strong> and give Python a few seconds to load (up to a minute the first time). The code appears in the box at the top. Click into the box to change anything, then press <strong>Shift + Enter</strong> to run it. The result appears under the box, and your code stays there so you can change it and run it again.</p>
</details>

```{replite}
:kernel: python
:height: 440px
:prompt: Start the Python console

groups = {"A": (95, 100), "B": (9, 20)}  # (right, total)
right = sum(r for r, t in groups.values())
total = sum(t for r, t in groups.values())
print("overall:", round(right / total, 2))
for name, (r, t) in groups.items():
    print("group", name, round(r / t, 2))
```

This is the example above. Change group B to `(90, 200)`: the same accuracy for B, but ten times as many people. What happens to the overall score? Which version hides group B better?

### Lab (guided) – Who does the model work for?

You'll count who is in the penguin data and where each species was measured. Then you'll train a model on two islands only, catch it failing a whole species even though its own test looked good, and fix it with better data. Last, you'll write a dataset card for the penguin data in your own words. Allow about 80 minutes.

<p><a class="lab-button" href="../../lite/notebooks/index.html?path=09_lab.ipynb" target="_blank" rel="noopener">Open the lab in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/09_lab.ipynb">or open in Colab</a> (optional, needs a Google account)</p>
<p class="lab-note">Opens in a new tab: come back here afterwards. Stuck? Try <a href="../../troubleshooting.html">troubleshooting</a>, or ask us with the <a href="https://mlblueprnt.org/forms/question/">anonymous question form</a>.</p>

### Experiment (open-ended) – How many is enough?

Add the missing Gentoo back into the training data a few at a time and measure how many it takes before the model reads them as well as the others. Then see whether choosing different measurements helps. Allow about 35 minutes.

<p><a class="lab-button" href="../../lite/notebooks/index.html?path=09_experiment.ipynb" target="_blank" rel="noopener">Open the experiment in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/09_experiment.ipynb">or open in Colab</a> (optional, needs a Google account)</p>
<p class="lab-note">Opens in a new tab. Best after the lab: it builds on what you did there.</p>

## Check

### Check yourself

```{quiz}
:explain: The test penguins came from the same two islands as the training penguins, so the test was missing the Gentoo too. A test set can only find problems with the groups that are in it.
The team's model scored 0.87 on its own test, but only 0.47 on Gentoo. Why didn't the team's test catch the problem?
- The test set was too small
- The test set came from the same two islands, so it had no Gentoo either *
- kNN can't be tested fairly
- The team used the test set for training
```

```{quiz}
:explain: (900 × 0.95 + 100 × 0.45) ÷ 1000 = 0.90. The big group pulls the overall score up, so the 0.45 for group B disappears into the average.
A model is right for 0.95 of the 900 people in group A and 0.45 of the 100 people in group B. What is its overall accuracy?
- 0.45
- 0.70
- 0.90 *
- 0.95
```

```{quiz}
:explain: The model learned exactly what its data showed. Adding the missing group to the training data fixed it without changing the model at all.
In the lab, what fixed the model for Gentoo penguins?
- More neighbours in kNN
- Training for longer
- Adding penguins from the island the team had missed *
- Removing the Gentoo from the test set
```

```{quiz}
:explain: A dataset card describes the data itself: where it came from, what's in it, who is missing, and what it is and isn't good for. A model's score belongs in a description of the model.
Which of these belongs in a dataset card?
- The best accuracy anyone has reached on it
- Which groups are missing or rare in the data *
- The code used to train a model
- The names of the people in the data
```

### Challenge (optional)

At the end of the lab, score the team's model by sex instead of species: `group_accuracy(list(test["sex"]), preds, list(test["sex"]))`. Does it fail females or males more often? Using the scatter plot from step 5, explain why.

## Wrap up

### Go deeper (optional)

Dataset cards are based on real proposals from machine-learning researchers: **Datasheets for Datasets** (Gebru and others, 2018) for describing data, and **Model Cards** (Mitchell and others, 2019) for describing trained models. Many public datasets and models now ship with one. Researchers also measure fairness in several ways, such as equal accuracy for every group, or equal rates of false alarms, and researchers have shown that some of these can't all be met at once when groups differ. Choosing which matters most is a decision about people, not only about maths.

### Recap

- A model learns only from its data. If a group is missing, the model knows nothing about it, and that's **sampling bias**.
- A test set collected the same way is missing the same group, so a good test score can hide the problem.
- Score every group separately (**group accuracy**), and always ask which group a model serves worst.
- The fix is often better data, not a better model.
- A **dataset card** writes down where data came from, who is in it, who is missing, and what it should and shouldn't be used for.

### You built this

The lab saves your dataset card as `m09_dataset_card.md`, and a chart of each species' accuracy before and after the missing island was added, as `m09_groups.png`.

### Finished?

<div class="progress-box" data-module="09">
<label><input type="checkbox"> I finished this module</label>
<p class="progress-note">This is saved in your browser so you can pick up where you left off. It isn't sent anywhere.</p>
<p><a class="start-button" href="../../coming-soon.html">See what's coming next</a></p>
</div>

How did it go? Let us know with the [anonymous "module finished" form](https://mlblueprnt.org/forms/finished-m09/) (no names, takes about a minute). Module 10 is being written now.
