# 05 Don't Fool Yourself

```{admonition} At a glance
:class: at-a-glance
**Time:** about 2½ hours · **Level:** beginner · **Prerequisites:** [Module 02](../02/index.md) (training and test sets), [Module 03](../03/index.md) (mean squared error) and [Module 04](../04/index.md) (classifiers and probabilities)

**You'll build:** an overfitting curve that catches a model memorising, and a fair way to choose between models.
```

## Learn

### Why this matters

A model that's right about everything it has already seen can still be useless. A spam filter that memorised last month's emails, or a medical test that only works on the patients it was built from, fails the moment something new arrives. The most common mistake in machine learning isn't a bad model: it's believing a score that was never honest. This module shows how that happens, and how to stop it.

### Concept

A model should learn the *pattern* in its training examples, not the examples themselves. When it fits them so closely that it copies their random noise too, it does worse on new data. That's {term}`overfitting`. The opposite, a model too simple to follow the real pattern, is {term}`underfitting`. For example, if you study by memorising last year's exam answers, you'll ace last year's exam and struggle on this year's.

```{image} ../../_static/fig/m05_overfit.png
:alt: Two charts side by side. Left, 30 noisy points following a wave, with three fitted curves: a straight line that misses the wave, a smooth curve that follows it, and a very wiggly curve that swerves through almost every point. Right, error against curve bendiness from 1 to 12: the training error line keeps falling, while the validation error line falls, reaches its lowest point at degree 3, then rises.
```

To catch overfitting, you score the model on examples it never learned from. You already do this with a test set. But if you use the test set to *choose* between models, it stops being a fair exam, so careful projects keep three sets: a {term}`training set` to learn from, a {term}`validation set` to compare and choose with, and a {term}`test set` used once at the very end.

Accuracy can fool you too. If only 15 of 84 penguins are Chinstraps, a model that never says "Chinstrap" is right 69 times out of 84, about 0.82, and finds none of them. Two scores look only at the group you care about. Sort the guesses into {term}`true positives <true positive>` (tp: said yes, and it was), {term}`false positives <false positive>` (fp: a false alarm) and {term}`false negatives <false negative>` (fn: a miss). Then:

<div class="formula"><p class="eq">precision = tp / (tp + fp)</p><p class="eq">recall = tp / (tp + fn)</p><p class="where">where <em>precision</em> answers "when the model says yes, how often is it right?" and <em>recall</em> answers "of the real yeses, how many did it find?" Say a model flags 10 penguins as Chinstraps and 8 really are (tp = 8, fp = 2), out of 12 Chinstraps in total (fn = 4): precision is 8 / 10 = 0.8 and recall is 8 / 12 ≈ 0.67.</p></div>

## Do

### Try it

<details class="howto"><summary>How the console works</summary>
<p>Click <strong>Start the Python console</strong> and give Python a few seconds to load (up to a minute the first time). The code appears in the box at the top. Click into the box to change anything, then press <strong>Shift + Enter</strong> to run it. The result appears under the box, and your code stays there so you can change it and run it again.</p>
</details>

```{replite}
:kernel: python
:height: 440px
:prompt: Start the Python console

tp, fp, fn = 8, 2, 4
precision = tp / (tp + fp)
recall = tp / (tp + fn)
print("precision:", round(precision, 2))
print("recall:", round(recall, 2))
```

What happens to precision and recall if the model gets more careful and only flags penguins it's very sure about: say tp = 5, fp = 0, fn = 7?

### Lab (guided) – Catch a model memorising

You'll fit curves with more and more bends to noisy data and watch the bendiest one memorise it. Then you'll write the function that catches it by scoring on points the curve never saw, choose the best curve with a validation set, and see accuracy get fooled by a rare group. Finally you'll write precision and recall and score a real model. Allow about 75 minutes.

<p><a class="lab-button" href="../../lite/notebooks/index.html?path=05_lab.ipynb" target="_blank" rel="noopener">Open the lab in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/05_lab.ipynb">or open in Colab</a> (optional, needs a Google account)</p>
<p class="lab-note">Opens in a new tab: come back here afterwards. Stuck? Try <a href="../../troubleshooting.html">troubleshooting</a>, or ask us with the <a href="https://blueprnt.tech/forms/question/">anonymous question form</a>.</p>

### Experiment (open-ended) – How to fool yourself

Labels from a coin flip can't be learned, yet if you try 200 models and keep the best test score, the winner looks clever. Watch it fall apart on fresh data, then see how trying more models makes the illusion stronger. Allow about 30 minutes.

<p><a class="lab-button" href="../../lite/notebooks/index.html?path=05_experiment.ipynb" target="_blank" rel="noopener">Open the experiment in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/05_experiment.ipynb">or open in Colab</a> (optional, needs a Google account)</p>
<p class="lab-note">Opens in a new tab. Best after the lab: it builds on what you did there.</p>

## Check

### Check yourself

```{quiz}
:explain: The model fits the noise in its training examples, so it scores very well on them and worse on anything new.
A model scores 1.00 on its training data and 0.70 on new data. What's the most likely problem?
- Underfitting
- Overfitting *
- The learning rate is too small
- The test set is too big
```

```{quiz}
:explain: Once the test set helps you choose, its score is no longer an honest guess about new data. The validation set is for choosing.
Which set should you use to choose between several models?
- The training set
- The validation set *
- The test set
- Whichever gives the highest score
```

```{quiz}
:explain: Recall is tp / (tp + fn): of the real positives, how many the model found. A model that never says yes finds none, so its recall is 0.
A model never predicts "Chinstrap". What is its recall for Chinstraps?
- 1
- 0.82
- 0.5
- 0 *
```

```{quiz}
:explain: Precision is tp / (tp + fp). Here tp = 9 and fp = 1, so precision is 9 / 10 = 0.9.
A model flags 10 emails as spam. 9 really are spam. What is its precision?
- 0.9 *
- 0.1
- 1.0
- You can't tell without the accuracy
```

### Challenge (optional)

In the lab, change the noise from `0.25` to `0.05` and rerun everything. With less noise to memorise, does the bendiest curve still do as badly on the validation points? Which degree gets chosen now?

## Wrap up

### Go deeper (optional)

One validation set can be lucky too. **Cross-validation** fixes that: split the training data into, say, 5 parts, train 5 times, each time holding a different part aside to validate, and average the 5 scores. scikit-learn does this in one line: `cross_val_score(model, X, y, cv=5)` from `sklearn.model_selection`. Try it on kNN with k = 1 and k = 15 from Module 02, and compare the averages with the single split you used there.

### Recap

- **Overfitting** is a model learning its training examples, noise and all, instead of the pattern. A perfect training score is a warning sign, not a prize.
- **Underfitting** is a model too simple to follow the real pattern.
- Choose between models with a **validation set**, and keep the **test set** for one final, honest score.
- When one group is rare, accuracy can lie. **Precision** says how often a "yes" is right; **recall** says how many real yeses were found.

### You built this

The lab saves your overfitting curve, with the degree the validation set chose marked, as `m05_overfitting.png`.

### Finished?

<div class="progress-box" data-module="05">
<label><input type="checkbox"> I finished this module</label>
<p class="progress-note">This is saved in your browser so you can pick up where you left off. It isn't sent anywhere.</p>
<p><a class="start-button" href="../../coming-soon.html">See what's coming next</a></p>
</div>

How did it go? Let us know with the [anonymous "module finished" form](https://blueprnt.tech/forms/finished-m05/) (no names, takes about a minute). Module 06 is being written now.
