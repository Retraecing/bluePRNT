# 04 Drawing Boundaries

```{admonition} At a glance
:class: at-a-glance
**Time:** about 2½ hours · **Level:** beginner · **Prerequisites:** [Module 02](../02/index.md) (fit, predict, train/test split) and [Module 03](../03/index.md) (how a model learns its numbers)

**You'll build:** a boundary explorer where you drag a line with sliders to tell two penguin species apart, then a model that finds a better line by itself.
```

## Learn

### Why this matters

A lot of machine learning is sorting: is this email spam or not, is this photo a cat or a dog, is this transaction normal or suspicious. A model that sorts things into groups is a {term}`classifier`. Every classifier, however fancy, ends up drawing a line somewhere between the groups. This module shows you that line.

### Concept

Adelie and Chinstrap penguins look alike, but Chinstraps tend to have longer bills. Plot every penguin by bill length and bill depth, and you can draw a line with mostly Adelies on one side and mostly Chinstraps on the other. That line is the {term}`decision boundary`: on one side the model guesses Adelie, on the other Chinstrap.

{term}`Logistic regression` is a classifier that finds the line for you. It gives each penguin a score, worked out like the line's guess in Module 03 but with two inputs: 0 exactly on the line, bigger the further you go onto the Chinstrap side, more negative on the Adelie side. The {term}`sigmoid` function squashes that score into a {term}`probability` between 0 and 1. A score of 0 becomes 0.5 (a coin flip), a score of 2 becomes about 0.88 ("probably Chinstrap"), and a score of −2 becomes about 0.12 ("probably Adelie"). However big the score gets, the probability never goes past 1. It learns where to put the line with a smarter version of what you did in Module 03: walking downhill on a loss.

```{image} ../../_static/fig/m04_boundary.png
:alt: Two charts side by side. Left, Adelie penguins as blue circles and Chinstrap penguins as orange squares, plotted by bill length and bill depth, with a slanted dark line between them; the area on each side is lightly shaded in that species' colour. Right, an S-shaped sigmoid curve rising from 0 to 1, with a dashed line at probability 0.5 and an arrow pointing to the middle, labelled on the line: 50/50.
```

The model guesses whichever species is more likely, so the boundary is exactly where it's 50/50. Penguins right next to the line are the ones it's least sure about.

## Do

### Try it

<details class="howto"><summary>How the console works</summary>
<p>click <strong>Start the Python console</strong> and give Python a few seconds to load (up to a minute the first time). The code appears in the box at the top. Click into the box to change anything, then press <strong>Shift + Enter</strong> to run it. The result appears under the box, and your code stays there so you can change it and run it again.</p>
</details>

```{replite}
:kernel: python
:height: 440px
:prompt: Start the Python console

import math
def sigmoid(z):
    return 1 / (1 + math.exp(-z))

for score in [-4, -1, 0, 1, 4]:
    print(score, round(sigmoid(score), 3))
```

Add `10` and `-10` to the list of scores and run it again. How close to 1 and 0 does the sigmoid get?

### Lab (guided) – Drawing boundaries

You'll draw your own boundary with two sliders, write the sigmoid, then let logistic regression find the line. It gets 0.98 on the test penguins, while always guessing the more common species gets 0.70. Can your hand-drawn line get close? Then you'll work out the model's score by hand, write the log loss it learns from, move the cut-off to trade one mistake for another, and sort all three species. Allow about 80 minutes.

<p><a class="lab-button" href="../../lite/notebooks/index.html?path=04_lab.ipynb" target="_blank" rel="noopener">Open the lab in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/04_lab.ipynb">or open in Colab</a> (optional, needs a Google account)</p>
<p class="lab-note">Opens in a new tab: come back here afterwards. Stuck? Try <a href="../../troubleshooting.html">troubleshooting</a>, or ask us with the <a href="https://mlblueprnt.org/forms/question/">anonymous question form</a>.</p>

### Experiment (open-ended) – When the groups overlap

Make two clouds of points, slide them closer and closer together, and watch what happens to the best accuracy a straight line can get. Then test whether more data can beat overlap. Allow about 30 minutes.

<p><a class="lab-button" href="../../lite/notebooks/index.html?path=04_experiment.ipynb" target="_blank" rel="noopener">Open the experiment in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/04_experiment.ipynb">or open in Colab</a> (optional, needs a Google account)</p>
<p class="lab-note">Opens in a new tab. Best after the lab: it builds on what you did there.</p>

## Check

### Check yourself

```{quiz}
:explain: A classifier puts examples into groups, like Adelie or Chinstrap.
What does a classifier do?
- Predicts a number, like a penguin's weight
- Sorts examples into groups *
- Cleans missing values
- Draws charts
```

```{quiz}
:explain: The model guesses whichever group is more likely, so it switches exactly where both are 50/50.
On the decision boundary, what probability does logistic regression give?
- 0
- 0.5 *
- 1
- It depends on the penguin's island
```

```{quiz}
:explain: The sigmoid squashes any score, however big or small, into a probability between 0 and 1.
What does the sigmoid function do?
- Turns a score into a probability between 0 and 1 *
- Splits the data into training and test sets
- Draws the boundary line
- Removes penguins near the line
```

```{quiz}
:explain: When the groups overlap, some points sit on the "wrong" side of any straight line you draw, so no line can get every point right.
Two groups overlap a lot. Why can't any straight line get 100% accuracy?
- The model needs more training steps
- Some points sit on the wrong side of any line you draw *
- Logistic regression only works on penguins
- The test set is too small
```

### Challenge (optional)

Swap `bill_depth_mm` for `flipper_length_mm` and redo the lab. Does the boundary get better or worse? Look at the chart: do the two species overlap more or less?

## Wrap up

### Go deeper (optional)

Logistic regression's score is z = w₁ × bill length + w₂ × bill depth + b, the same kind of formula as the line in Module 03, just with two inputs. After fitting, the numbers are in `model.coef_` (w₁ and w₂) and `model.intercept_` (b). The boundary is where z = 0. Rearrange that to get bill depth = −(w₁ × bill length + b) / w₂, then plot it on top of `bp.plot_boundary` and check it lands exactly on the black line. Training uses a loss called log loss, which punishes confident wrong guesses much harder than unsure ones.

<div class="formula"><p class="eq">z = w₁ × bill length + w₂ × bill depth + b</p><p class="eq">boundary: bill depth = −(w₁ × bill length + b) / w₂</p><p class="where">where <em>w₁, w₂</em> are <code>model.coef_</code>, <em>b</em> is <code>model.intercept_</code>, and <em>z</em> is the score the sigmoid turns into a probability.</p></div>

### Recap

- A **classifier** sorts examples into groups, and its **decision boundary** is where its guess switches.
- **Logistic regression** gives each example a score, and the **sigmoid** turns it into a probability.
- The boundary is exactly where the model is 50/50, so examples near it are the least certain.
- When groups overlap, no straight line can be perfect.

### You built this

The lab saves your boundary over every penguin, with the shaded areas showing what the model would guess anywhere on the chart, as `m04_boundary.png`.

### Hand in this module

<div class="progress-box" data-module="04">
<label><input type="checkbox"> I finished this module</label>
<p class="progress-note">This is saved in your browser so you can pick up where you left off. It isn't sent anywhere.</p>
<p><a class="start-button" href="../05/index.html">Next: Module 05, Don't Fool Yourself</a></p>
</div>

How did it go? Let us know with the [anonymous "module finished" form](https://mlblueprnt.org/forms/finished-m04/) (no names, takes about a minute).

