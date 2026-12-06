# 02 What Is a Model?

```{admonition} At a glance
:class: at-a-glance
**Time:** about 2½ hours · **Level:** beginner · **Prerequisites:** [Module 01](../01/index.md) (DataFrames, charts)

**You'll build:** a penguin species guesser that is right about 99% of the time on penguins it has never seen.
```

## Learn

### Why this matters

A {term}`model` turns examples into a rule you never had to write yourself. Music apps suggest songs based on what similar listeners played. Phones group photos of the same face. This module builds the same idea at its simplest, and shows how to test it honestly.

### Concept

We want to guess a penguin's species from three measurements.

- The measurements are the {term}`features <feature>`, called `X`.
- The species is the {term}`label`, called `y`.

To test a model fairly, we hide some penguins from it, the same way a teacher doesn't put the exact homework questions on the exam. This is the {term}`train/test split`: the model learns from the {term}`training set` and is graded on the {term}`test set`. A {term}`random seed` (`random_state=0`) keeps the random split the same every run.

Our model is {term}`k-nearest neighbours`. To guess a new penguin, it finds the *k* most similar training penguins and takes the most common species among them. For example, with k = 3: if the three penguins with the closest measurements are Adelie, Adelie and Gentoo, the guess is Adelie, two votes to one.

```{image} ../../_static/fig/m02_knn.png
:alt: Scatter plot of penguins by bill length and flipper length, with Adelie as circles, Chinstrap as squares and Gentoo as triangles. A dark star marks a new penguin; dark rings mark its 5 nearest neighbours, which are mostly Gentoo triangles.
```

Two steps, the same for almost every model in scikit-learn:

1. {term}`fit`: learn from the training set.
2. {term}`predict`: guess the labels of new examples.

Then we measure {term}`accuracy` on the test set: the fraction of guesses that are right. Getting 80 of 84 test penguins right is 80 / 84 ≈ 0.95. A score only means something next to a {term}`baseline`, the score of a lazy strategy like always guessing the most common species. If that lazy strategy also gets 0.95, the model has learned nothing useful.

## Do

### Try it

<details class="howto"><summary>How the console works</summary>
<p>click <strong>Start the Python console</strong> and give Python a few seconds to load (up to a minute the first time). The code appears in the box at the top. Click into the box to change anything, then press <strong>Shift + Enter</strong> to run it. The result appears under the box, and your code stays there so you can change it and run it again.</p>
</details>

```{replite}
:kernel: python
:height: 440px
:prompt: Start the Python console

%pip install -q blueprnt
import blueprnt as bp
from sklearn.neighbors import KNeighborsClassifier
df = bp.load_penguins(dropna=True)
model = KNeighborsClassifier(n_neighbors=5).fit(df[bp.PENGUIN_FEATURES].values, df["species"])
model.predict([[45.0, 15.0, 215.0]])
```

Change the three numbers (bill length, bill depth, flipper length) and see how the guess changes.

### Lab (guided) – A penguin species guesser

You'll split the data, fit a kNN model, measure its accuracy and compare it with a baseline. Spoiler: the model scores about 0.99 on the test set, while always guessing the most common species gets 0.50. Then you'll look inside its mistakes with a confusion matrix, build kNN yourself from scratch, and see why measurements need a fair scale. Allow about 80 minutes.

<p><a class="lab-button" href="../../lite/notebooks/index.html?path=02_lab.ipynb" target="_blank" rel="noopener">Open the lab in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/02_lab.ipynb">or open in Colab</a> (optional, needs a Google account)</p>
<p class="lab-note">Opens in a new tab: come back here afterwards. Stuck? Try <a href="../../troubleshooting.html">troubleshooting</a>, or ask us with the <a href="https://mlblueprnt.org/forms/question/">anonymous question form</a>.</p>

### Experiment (open-ended) – How does k change accuracy?

Try every k from 1 to 60 and plot training and test accuracy. Then find out how much one lucky split can change the score. Allow about 25 minutes.

<p><a class="lab-button" href="../../lite/notebooks/index.html?path=02_experiment.ipynb" target="_blank" rel="noopener">Open the experiment in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/02_experiment.ipynb">or open in Colab</a> (optional, needs a Google account)</p>
<p class="lab-note">Opens in a new tab. Best after the lab: it builds on what you did there.</p>

## Check

### Check yourself

```{quiz}
:explain: The label is the answer the model learns to guess.
In the penguin guesser, what is the label?
- Bill length
- The species *
- The island
- The number k
```

```{quiz}
:explain: Testing on seen examples rewards memorising. The test set must stay hidden during training.
Why keep a test set aside?
- To save memory
- To check the model works on penguins it has never seen *
- Because kNN can't use all the data
- To make training faster
```

```{quiz}
:explain: With k = 1, each training penguin's nearest neighbour is itself, so training accuracy is perfect even if the model is just memorising.
With k = 1, training accuracy is 1.0. Why isn't that impressive?
- Because 1.0 is too low
- Because each training penguin is its own nearest neighbour *
- Because k must be even
- It is impressive
```

```{quiz}
:explain: Half the test penguins are Adelie, so always guessing Adelie scores 0.50. A model must beat that.
Always guessing "Adelie" scores 0.50. Our model scores 0.99. What is 0.50 called?
- The baseline *
- The label
- The random seed
- The training set
```

### Challenge (optional)

Add `body_mass_g` as a fourth feature. Does accuracy go up or down? (Hint: body mass is in grams, so its numbers are about 20 times bigger than the others. kNN measures distance, so big numbers dominate.)

## Wrap up

### Go deeper (optional)

kNN measures "similar" with straight-line (Euclidean) distance: the square root of the sum of squared differences across features. Scale the features first with `sklearn.preprocessing.StandardScaler` and redo the challenge. Why does scaling change the result?

### Recap

- A **model** learns a pattern from examples; **features** go in, a **label** comes out.
- **Split** the data and grade the model only on the **test set**.
- **kNN** guesses using the k most similar training examples.
- Always compare with a **baseline**.

### You built this

The lab saves a chart of the model's test guesses, with wrong guesses circled, as `m02_species_guesser.png`.

### Hand in this module

<div class="progress-box" data-module="02">
<label><input type="checkbox"> I finished this module</label>
<p class="progress-note">This is saved in your browser so you can pick up where you left off. It isn't sent anywhere.</p>
<p><a class="start-button" href="../03/index.html">Next: Module 03, Learning by Walking Downhill</a></p>
</div>

How did it go? Let us know with the [anonymous "module finished" form](https://mlblueprnt.org/forms/finished-m02/) (no names, takes about a minute).

