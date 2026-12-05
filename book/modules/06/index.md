# 06 Trees and Forests

```{admonition} At a glance
:class: at-a-glance
**Time:** about 2½ hours · **Level:** beginner · **Prerequisites:** [Module 02](../02/index.md) (training and test sets) and [Module 05](../05/index.md) (overfitting and validation sets)

**You'll build:** your own penguin decision tree, saved as a picture anyone can check, and a forest you test against one tree on harder data.
```

## Learn

### Why this matters

Most models are hard to look inside: you get an answer but not a reason. A decision tree is different. It's a flowchart of plain questions, like "is the flipper longer than 206 mm?", so anyone can follow how it reached its answer and check that it makes sense. That matters when a model helps decide something about people. Forests of trees are also a strong, common choice for data in tables, the kind stored in spreadsheets.

### Concept

A {term}`decision tree` asks one yes/no question about the data, then another, until it reaches an answer. Each question is a {term}`split`, and each final answer is a {term}`leaf`. For example, to guess a penguin's species: if its flipper is longer than 206 mm, say Gentoo; if not, and its bill is longer than 43 mm, say Chinstrap; otherwise say Adelie. That small tree gets about 98 of every 100 test penguins right.

```{image} ../../_static/fig/result_m06.png
:alt: A decision tree drawn as boxes and arrows. The top box asks whether flipper length is at most 206.5 mm. The left branch then asks whether bill length is at most 43.15 mm, ending in Adelie or Chinstrap leaves. The right branch asks whether bill depth is at most 17.65 mm, ending in Gentoo or Chinstrap leaves. Each box shows how many training penguins reached it.
```

To build a tree, the computer tries every measurement and every cut, and keeps the question that leaves the two groups least mixed. It measures "mixed" with {term}`Gini impurity`:

<div class="formula"><p class="eq">gini = 1 − (p₁² + p₂² + p₃²)</p><p class="where">where each <em>p</em> is one species' share of the group. A group that's all one species has gini 0. A 50/50 group of two species has gini 1 − (0.5² + 0.5²) = 0.5. A split's score is the gini of each side, weighted by how many examples are on that side; lower is better.</p></div>

A tree can keep asking questions until every leaf is pure, and then it has memorised its training data: the overfitting from Module 05. Limiting its depth helps. A {term}`random forest` takes another route. It grows many deep trees, each on a different {term}`bootstrap sample` of the data, and lets them vote. Each tree makes different mistakes, so the mistakes tend to cancel out while the shared pattern wins.

```{image} ../../_static/fig/m06_forest.png
:alt: Two charts of noisy, interlocking half-moon data in two colours. Left, one deep tree's boundary is a jagged maze of thin boxes around single points, with validation accuracy 0.87. Right, a forest of 100 trees draws a smoother boundary with fewer boxes, with validation accuracy 0.90.
```

## Do

### Try it

<details class="howto"><summary>How the console works</summary>
<p>Click <strong>Start the Python console</strong> and give Python a few seconds to load (up to a minute the first time). The code appears in the box at the top. Click into the box to change anything, then press <strong>Shift + Enter</strong> to run it. The result appears under the box, and your code stays there so you can change it and run it again.</p>
</details>

```{replite}
:kernel: python
:height: 440px
:prompt: Start the Python console

counts = [97, 3, 0]  # adelie, chinstrap, gentoo in one leaf
total = sum(counts)
gini = 1 - sum((c / total) ** 2 for c in counts)
print("gini:", round(gini, 3))
```

This is the leaf where the penguin tree says Adelie. Change the counts to `[5, 45, 1]`, the Chinstrap leaf. Which leaf is more mixed? What counts give the biggest gini you can find for three species?

### Lab (guided) – A tree you can read

You'll write a decision tree by hand as `if` statements, then write Gini impurity and use it to find the best question to ask. You'll grow a tree with scikit-learn and read it, catch a deep tree memorising, write the vote that a forest uses, and compare a forest with one tree. Allow about 80 minutes.

<p><a class="lab-button" href="../../lite/notebooks/index.html?path=06_lab.ipynb" target="_blank" rel="noopener">Open the lab in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/06_lab.ipynb">or open in Colab</a> (optional, needs a Google account)</p>
<p class="lab-note">Opens in a new tab: come back here afterwards. Stuck? Try <a href="../../troubleshooting.html">troubleshooting</a>, or ask us with the <a href="https://mlblueprnt.org/forms/question/">anonymous question form</a>.</p>

### Experiment (open-ended) – How shaky is one tree?

Grow the same kind of tree on four slightly different samples of the data and see how different the trees come out. Then measure it: compare the spread of 20 single trees with 20 forests. Allow about 35 minutes.

<p><a class="lab-button" href="../../lite/notebooks/index.html?path=06_experiment.ipynb" target="_blank" rel="noopener">Open the experiment in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/06_experiment.ipynb">or open in Colab</a> (optional, needs a Google account)</p>
<p class="lab-note">Opens in a new tab. Best after the lab: it builds on what you did there.</p>

## Check

### Check yourself

```{quiz}
:explain: A group that's all one species has a share of 1, so gini = 1 − 1² = 0. Zero means perfectly pure.
A leaf holds 40 Gentoos and nothing else. What is its Gini impurity?
- 0 *
- 0.5
- 1
- 40
```

```{quiz}
:explain: A tree that keeps splitting until every leaf is pure fits the noise in its training data, so it scores perfectly on training data and worse on new data.
A tree with no depth limit scores 1.00 on training data and 0.87 on validation data. What's happening?
- It's underfitting
- It's overfitting *
- The validation set is broken
- It needs more depth
```

```{quiz}
:explain: Each tree is grown on its own bootstrap sample, so the trees make different mistakes. When they vote, those mistakes tend to cancel out.
Why does a random forest usually do better than one of its own trees?
- Each tree in a forest is shallower
- The trees learn from different samples and make different mistakes, which cancel out in the vote *
- A forest uses the test set to choose its trees
- A forest is easier to read than one tree
```

```{quiz}
:explain: The tree tries each question and keeps the one with the lowest weighted gini. 0.321 is the lowest, so the flipper question wins, even though the other two are close.
Three possible first questions give weighted Gini scores of 0.321 (flipper length), 0.351 (bill length) and 0.338 (bill depth). These are the real best scores for the training penguins. Which does the tree ask first?
- The flipper question *
- The bill length question
- The bill depth question
- All three at once
```

### Challenge (optional)

In the lab, step 8, change `noise=0.35` to `0.2` and rerun from there. Which depth does the best now? Does the forest still beat one deep tree, and by more or by less?

## Wrap up

### Go deeper (optional)

Forests aren't the only way to combine trees. **Gradient boosting** grows trees one after another, each one trained to fix the mistakes of the trees before it, a bit like the step-by-step corrections of gradient descent in Module 03. In scikit-learn, try `GradientBoostingClassifier()` from `sklearn.ensemble` in place of the forest in the lab, and compare their validation scores on the half-moons.

### Recap

- A **decision tree** is a flowchart of yes/no questions. Each question is a **split** and each final answer is a **leaf**, so you can read how it decided.
- A tree picks each question by trying every measurement and cut, and keeping the one with the lowest weighted **Gini impurity**.
- Deep trees memorise. Limit the depth and choose it with a validation set.
- A **random forest** grows many trees on bootstrap samples and lets them vote. It's steadier and usually more accurate than one tree, but much harder to read.

### You built this

The lab saves your penguin decision tree, a model anyone can read and check, as `m06_tree.png`.

### Finished?

<div class="progress-box" data-module="06">
<label><input type="checkbox"> I finished this module</label>
<p class="progress-note">This is saved in your browser so you can pick up where you left off. It isn't sent anywhere.</p>
<p><a class="start-button" href="../../coming-soon.html">See what's coming next</a></p>
</div>

How did it go? Let us know with the [anonymous "module finished" form](https://mlblueprnt.org/forms/finished-m06/) (no names, takes about a minute). Module 07 is being written now.
