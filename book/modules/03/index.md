# 03 Learning by Walking Downhill

```{admonition} At a glance
:class: at-a-glance
**Time:** about 2½ hours · **Level:** beginner · **Prerequisites:** [Module 02](../02/index.md) (models, fit and predict). No calculus needed.

**You'll build:** a line that fits itself to data, and a slider to replay every step of its learning.
```

## Learn

### Why this matters

In Module 02 the model just remembered examples. Most models, from spam filters to the networks behind chatbots, instead start with bad guesses for their numbers and improve them step by step. This module shows that step-by-step learning on the simplest model there is: a straight line.

### Concept

A line is *y = w × x + b*. The {term}`slope` `w` says how steep it is, and the {term}`intercept` `b` says where it crosses x = 0. Learning means finding good values for `w` and `b`. For example, with w = 2 and b = 1, at x = 3 the line guesses 2 × 3 + 1 = 7.

<div class="formula"><p class="eq">y = w × x + b</p><p class="where">where <em>w</em> is the slope (<code>w</code> in the code), <em>b</em> the intercept (<code>b</code>), <em>x</em> the input and <em>y</em> the prediction.</p></div>

To improve, the model needs to know how wrong it is. That is the {term}`loss`: one number, lower is better. We use the {term}`mean squared error`: square each miss, then average. Say the line misses three points by 1, −2 and 3. The squares are 1, 4 and 9, and their average is 14 / 3 ≈ 4.7. Squaring makes every miss count as positive, and big misses count much more than small ones.

<div class="formula"><p class="eq">loss = mean((w × x + b − y)²)</p><p class="where">where <em>w × x + b</em> is the line's guess and <em>y</em> the true value, so each bracket is one miss.</p></div>

Picture the loss as a valley, with one point for every possible slope. The best line is at the bottom. The {term}`gradient` tells you which way is uphill under your feet, so you step the other way. Repeating that is {term}`gradient descent`. The size of each step is the {term}`learning rate`. Each step works like this: if the gradient for `w` is −10 (downhill is towards bigger `w`) and the learning rate is 0.02, then `w` goes up by 10 × 0.02 = 0.2.

```{image} ../../_static/fig/m03_downhill.png
:alt: A U-shaped curve of loss against slope w, lowest near w = 3. Orange dots mark gradient descent steps starting at w = 0 with a loss of about 330, then taking smaller and smaller steps down the curve towards the bottom.
```

The steps get smaller near the bottom on their own, because the valley is flatter there.

The data in this module is made up from the rule y = 3x + 4, plus random {term}`noise`. Because we know the rule, we can check that learning finds it.

## Do

### Try it

<details class="howto"><summary>How the console works</summary>
<p>click <strong>Start the Python console</strong> and give Python a few seconds to load (up to a minute the first time). The code appears in the box at the top. Click into the box to change anything, then press <strong>Shift + Enter</strong> to run it. The result appears under the box, and your code stays there so you can change it and run it again.</p>
</details>

```{replite}
:kernel: python
:height: 440px
:prompt: Start the Python console

w = 0.0
for step in range(6):
    gradient = 2 * (w - 3)
    w = w - 0.2 * gradient
    print(step, round(w, 3))
```

This code walks downhill on the loss (w - 3)², whose bottom is at w = 3. Change the learning rate `0.2` to `0.9`, then to `1.1`. What happens?

### Lab (guided) – A line that fits itself

You'll write a loss function, then the two lines of gradient descent, and watch a line fit itself. After 1,000 steps it lands on w = 2.92, b = 5.04, which is exactly what the formula gives. Along the way you'll check the gradient by nudging, read a learning curve, and finish by training on real penguin measurements. Allow about 85 minutes.

<p><a class="lab-button" href="../../lite/notebooks/index.html?path=03_lab.ipynb" target="_blank" rel="noopener">Open the lab in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/03_lab.ipynb">or open in Colab</a> (optional, needs a Google account)</p>
<p class="lab-note">Opens in a new tab: come back here afterwards. Stuck? Try <a href="../../troubleshooting.html">troubleshooting</a>, or ask us with the <a href="https://mlblueprnt.org/forms/question/">anonymous question form</a>.</p>

### Experiment (open-ended) – Learning rate: too small, too big, just right

Train with learning rates of 0.001, 0.02 and 0.03 and plot the loss after every step. Then try different starting points, and trade steps against learning rate. Allow about 30 minutes.

<p><a class="lab-button" href="../../lite/notebooks/index.html?path=03_experiment.ipynb" target="_blank" rel="noopener">Open the experiment in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/03_experiment.ipynb">or open in Colab</a> (optional, needs a Google account)</p>
<p class="lab-note">Opens in a new tab. Best after the lab: it builds on what you did there.</p>

## Check

### Check yourself

```{quiz}
:explain: The loss measures how wrong the model is, so training tries to make it as small as possible.
During training, what should happen to the loss?
- It should go up
- It should go down *
- It should stay the same
- It should reach exactly 1
```

```{quiz}
:explain: Squaring makes every miss positive, so a miss above the line can't cancel a miss below it.
Why does mean squared error square the misses?
- To make the numbers smaller
- So misses above and below the line can't cancel out *
- Because Python needs whole numbers
- To make training slower
```

```{quiz}
:explain: The gradient points uphill. Subtracting it moves the number downhill, so the loss drops.
In `w = w - lr * dw`, why is there a minus sign?
- It's a typo
- To step against the gradient, which is downhill *
- To make w negative
- To undo the last step
```

```{quiz}
:explain: Big steps overshoot the bottom of the valley and land higher up on the other side, again and again, so the loss grows instead of shrinking.
With a learning rate of 0.03, the loss explodes to a huge number. Why?
- The data is wrong
- Each step overshoots the bottom and lands higher on the other side *
- 200 steps is too many
- The gradient formula only works for small numbers
```

### Challenge (optional)

Start gradient descent from `w, b = 10.0, -10.0` instead of zeros. Does it still find the same line? About how many steps does it need?

## Wrap up

### Go deeper (optional)

This part uses calculus. If you haven't met it yet, skip to the last two sentences: nudging `w` gives the same number without any calculus. Where does the gradient come from? The loss is L = mean((w × x + b − y)²). Calculus gives its slope with respect to w: dL/dw = mean(2 × (w × x + b − y) × x), and with respect to b: dL/db = mean(2 × (w × x + b − y)). Those are exactly the two lines inside `gradients` in the lab. Check one: nudge `w` by 0.0001, see how much the loss changes, divide by 0.0001, and compare it with `dw`.

<div class="formula"><p class="eq">dL/dw = mean(2 × (w × x + b − y) × x)</p><p class="eq">dL/db = mean(2 × (w × x + b − y))</p><p class="where">where <em>dL/dw</em> is <code>dw</code> and <em>dL/db</em> is <code>db</code> in the lab: how much the loss changes when you nudge each number.</p></div>

### Recap

- A **loss** is one number for how wrong a model is; **mean squared error** averages the squared misses.
- The **gradient** points uphill, so stepping against it lowers the loss.
- **Gradient descent** repeats small steps downhill; the **learning rate** sets the step size.
- Too small a learning rate is slow; too big overshoots and can blow up.

### You built this

The lab saves a chart of the line at four moments while it learns (steps 0, 10, 50 and 999) as `m03_line_fit.png`.

### Hand in this module

<div class="progress-box" data-module="03">
<label><input type="checkbox"> I finished this module</label>
<p class="progress-note">This is saved in your browser so you can pick up where you left off. It isn't sent anywhere.</p>
<p><a class="start-button" href="../04/index.html">Next: Module 04, Drawing Boundaries</a></p>
</div>

How did it go? Let us know with the [anonymous "module finished" form](https://mlblueprnt.org/forms/finished-m03/) (no names, takes about a minute).

