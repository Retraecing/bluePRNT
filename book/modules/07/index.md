# 07 Build a Brain

```{admonition} At a glance
:class: at-a-glance
**Time:** about 2½ hours · **Level:** beginner · **Prerequisites:** [Module 03](../03/index.md) (gradient descent), [Module 04](../04/index.md) (weights, bias and the sigmoid) and [Module 05](../05/index.md) (validation sets)

**You'll build:** a neuron and a two-neuron network written by you, then a trained network whose curved boundary you save as a picture.
```

## Learn

### Why this matters

Neural networks are behind image recognition, speech recognition and chatbots. They can sound mysterious, but every one of them is built from the same small part, repeated: multiply some numbers by weights, add them up, and bend the result. In this module you build that part yourself and see why stacking it lets a model learn shapes that a straight line never could. Modules 08 and 10 build on it.

### Concept

A {term}`neuron` does almost what logistic regression did in Module 04: it multiplies each input by a weight, adds a bias, and puts the total through one last step called an {term}`activation function`. The most common one today is {term}`ReLU`, which turns negative numbers into 0 and lets positive numbers through unchanged.

<div class="formula"><p class="eq">neuron = relu(w₁x₁ + w₂x₂ + b)</p><p class="eq">relu(z) = max(0, z)</p><p class="where">where <em>x₁</em> and <em>x₂</em> are the inputs, <em>w₁</em> and <em>w₂</em> their weights, and <em>b</em> the bias. For example, with inputs 2 and 1, weights 1 and 1, and bias 0.5, the total is 3.5, so the neuron gives 3.5. With weights 0.5 and −1 and bias 1, the inputs 1 and 2 give a total of −0.5, so the neuron gives 0.</p></div>

One neuron makes one bend, so on its own it can only draw one straight cut. A {term}`hidden layer` puts several neurons side by side, each making its own cut, and the next layer adds them together. Many straight cuts, combined, can trace a curve. That's a {term}`neural network`: layers of neurons, where each layer's outputs are the next layer's inputs.

```{image} ../../_static/fig/m07_network.png
:alt: Three panels. Left, a diagram of a small network: two input circles, each connected by lines to three hidden-layer circles, which all connect to one output circle. Middle, two rings of points, an inner ring and an outer ring, where a straight-line model gets only 0.41 of validation points right. Right, the same rings, where a network with 8 hidden neurons draws a closed, many-sided boundary around the inner ring and gets 1.00 right.
```

Nobody sets a network's weights by hand. It starts with small random weights and learns by gradient descent, the same downhill walk as Module 03. Working out which way to nudge every weight in every layer is called {term}`backpropagation`. Because training starts from random weights, two runs of the same network can end up in different places, and a small network can get stuck with a poor answer.

## Do

### Try it

<details class="howto"><summary>How the console works</summary>
<p>Click <strong>Start the Python console</strong> and give Python a few seconds to load (up to a minute the first time). The code appears in the box at the top. Click into the box to change anything, then press <strong>Shift + Enter</strong> to run it. The result appears under the box, and your code stays there so you can change it and run it again.</p>
</details>

```{replite}
:kernel: python
:height: 440px
:prompt: Start the Python console

def relu(z):
    return max(0, z)

x1, x2 = 2, 1
w1, w2, b = 1, 1, 0.5
total = w1 * x1 + w2 * x2 + b
print("total:", total, "  neuron:", relu(total))
```

Change `b` to `-4`. What happens to the total, and what does the neuron give? Which bias makes the neuron give exactly 0 for these inputs?

### Lab (guided) – Build a brain

You'll write ReLU and a neuron, then wire two neurons by hand into a network that picks out a band no single cut can. Then you'll train a real network on two rings of points, watch its loss fall, count the numbers it learned, and save its curved boundary. Allow about 80 minutes.

<p><a class="lab-button" href="../../lite/notebooks/index.html?path=07_lab.ipynb" target="_blank" rel="noopener">Open the lab in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/07_lab.ipynb">or open in Colab</a> (optional, needs a Google account)</p>
<p class="lab-note">Opens in a new tab: come back here afterwards. Stuck? Try <a href="../../troubleshooting.html">troubleshooting</a>, or ask us with the <a href="https://mlblueprnt.org/forms/question/">anonymous question form</a>.</p>

### Experiment (open-ended) – Same network, different luck?

Train the same small network from 8 different random starts and watch the results range from excellent to worse than a coin flip. Then see whether a bigger network depends less on its luck, and how the step size changes training. Allow about 35 minutes.

<p><a class="lab-button" href="../../lite/notebooks/index.html?path=07_experiment.ipynb" target="_blank" rel="noopener">Open the experiment in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/07_experiment.ipynb">or open in Colab</a> (optional, needs a Google account)</p>
<p class="lab-note">Opens in a new tab. Best after the lab: it builds on what you did there.</p>

## Check

### Check yourself

```{quiz}
:explain: The total is 1 × 3 + 2 × (−2) + 0 = −1. ReLU turns negative numbers into 0.
A neuron has inputs 3 and −2, weights 1 and 2, and bias 0. What does it give?
- −1
- 0 *
- 1
- 7
```

```{quiz}
:explain: A straight line can only cut the plane into two halves. Separating an inner ring from an outer ring needs a boundary that curves all the way round, which a hidden layer can build from many cuts.
Why can't logistic regression separate one ring of points from a ring around it?
- It hasn't trained for long enough
- Its boundary is always a straight line *
- It needs more data
- The rings are too noisy
```

```{quiz}
:explain: Between layers of 2 and 4 there are 2 × 4 = 8 weights and 4 biases, and between 4 and 1 there are 4 weights and 1 bias: 8 + 4 + 4 + 1 = 17.
How many numbers (weights and biases) does a network with layers of sizes 2, 4 and 1 learn?
- 7
- 12
- 17 *
- 24
```

```{quiz}
:explain: Training starts from random weights and walks downhill from there, so different starts can end in different places, including poor ones.
You train the same network on the same data twice and get validation scores of 0.80 and 0.36. What's the most likely reason?
- One of the runs used the test set
- The two runs started from different random weights *
- The data changed between runs
- Neural networks give random answers
```

### Challenge (optional)

After finishing the lab, go back to step 7 and try `hidden_layer_sizes=(4, 4)`: two hidden layers of 4 neurons each. First use your `n_params` from step 9 to count its numbers: `n_params([2, 4, 4, 1])`. Does it do better or worse than one layer of 8, which has a similar number?

## Wrap up

### Go deeper (optional)

Backpropagation is the chain rule from calculus, used over and over. For one neuron with a squared-error loss, the nudge for weight w₁ is 2 × the error, times 1 if the neuron's total was positive (0 if not), times the input x₁. In other words, a weight only changes if its neuron was switched on and its input wasn't 0. Any introductory calculus text covers the chain rule if you want to work it through.

### Recap

- A **neuron** multiplies its inputs by weights, adds a bias, and puts the total through an **activation function** such as **ReLU**.
- One neuron makes one straight cut. A **hidden layer** of neurons adds many cuts together, so a **neural network** can draw curved boundaries.
- Networks learn by gradient descent. Working out the nudge for every weight is called **backpropagation**.
- Training starts from random weights, so the same network can end up better or worse. Bigger networks usually depend less on their luck.

### You built this

The lab saves your network's curved boundary, the shape a straight line could never draw, as `m07_network.png`.

### Hand in this module

<div class="progress-box" data-module="07">
<label><input type="checkbox"> I finished this module</label>
<p class="progress-note">This is saved in your browser so you can pick up where you left off. It isn't sent anywhere.</p>
<p><a class="start-button" href="../08/index.html">Next: Module 08, Teaching Computers to See</a></p>
</div>

How did it go? Let us know with the [anonymous "module finished" form](https://mlblueprnt.org/forms/finished-m07/) (no names, takes about a minute).
