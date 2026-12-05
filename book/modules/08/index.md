# 08 Teaching Computers to See

```{admonition} At a glance
:class: at-a-glance
**Time:** about 2½ hours · **Level:** beginner · **Prerequisites:** [Module 02](../02/index.md) (distance and test sets) and [Module 07](../07/index.md) (neural networks)

**You'll build:** a digit recognizer with no training at all, then a neural network that reads about 97 handwritten digits in 100, tested on a digit you draw yourself.
```

## Learn

### Why this matters

Phones unlock by recognising a face, post offices sort mail by reading handwritten addresses, and doctors use software that spots problems in scans. All of it starts with the same step: turning a picture into numbers a model can work with. In this module you take that step yourself, train a network that reads handwriting, and then find out how easily it can be fooled.

### Concept

A digital image is a grid of tiny squares called {term}`pixel`s, and each pixel is a number for how dark or bright it is. The digits in this module are 8 pixels by 8, with each pixel from 0 (blank) to 16 (full ink). The models you've met take one row of numbers per example, so we lay the 8 rows of pixels end to end. This is called {term}`flattening`, and it turns every image into 64 numbers.

```{image} ../../_static/fig/m08_pixels.png
:alt: Three parts. First, a handwritten zero shown as an 8 by 8 grid of numbers from 0 to 16, with the large numbers forming a ring. Second, the same grid drawn as grey squares, where the ring is clearly a zero. Third, a row of ten blurry images, the average of every training image of each digit from 0 to 9.
```

Once images are numbers, the tools from earlier modules work on them. Average every training image of a 3, pixel by pixel, and you get a blurry "typical 3". To read a new image, measure its distance to each of the 10 averages, the same subtract-square-add distance as Module 02, and pick the closest. That alone reads about 9 digits in 10.

<div class="formula"><p class="eq">distance = (p₁ − a₁)² + (p₂ − a₂)² + … + (p₆₄ − a₆₄)²</p><p class="where">where <em>p</em> is a pixel of the new image and <em>a</em> the same pixel of one average. For example, if two images differ by 0.5 in just two pixels and match everywhere else, their distance is 0.5² + 0.5² = 0.5.</p></div>

An average can only hold one way of writing each digit. A neural network from Module 07, with 64 inputs, a hidden layer and 10 outputs, does better: each hidden neuron can learn to spot a different part, like a loop at the top or a stroke on the left, and the outputs combine them. The network gives a confidence for each digit, and its guess is the most confident one. But it reads pixels, not shapes. It learns "ink in these exact squares", so the same digit moved one pixel to the side can fool it. Training on extra moved copies, called {term}`data augmentation`, helps.

## Do

### Try it

<details class="howto"><summary>How the console works</summary>
<p>Click <strong>Start the Python console</strong> and give Python a few seconds to load (up to a minute the first time). The code appears in the box at the top. Click into the box to change anything, then press <strong>Shift + Enter</strong> to run it. The result appears under the box, and your code stays there so you can change it and run it again.</p>
</details>

```{replite}
:kernel: python
:height: 440px
:prompt: Start the Python console

drawing = """
..##....
.#.#....
...#....
...#....
...#....
...#....
...#....
.#####..
"""
pixels = [1 if ch == "#" else 0 for row in drawing.split() for ch in row]
print(len(pixels), "pixels,", sum(pixels), "of them ink")
for row in drawing.split():
    print(row.replace(".", " "))
```

This is a 1, as 64 numbers. Redraw it as a different digit, keeping 8 rows of 8 characters. How many of the 64 pixels does your digit use?

### Lab (guided) – Teaching computers to see

You'll read an image as numbers and flatten it, build a recognizer from average digits with no training at all, then train a network and look at the digits it gets wrong. Finally you'll draw your own digit and see what the network makes of it, and of something that isn't a digit at all. Allow about 80 minutes.

<p><a class="lab-button" href="../../lite/notebooks/index.html?path=08_lab.ipynb" target="_blank" rel="noopener">Open the lab in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/08_lab.ipynb">or open in Colab</a> (optional, needs a Google account)</p>
<p class="lab-note">Opens in a new tab: come back here afterwards. Stuck? Try <a href="../../troubleshooting.html">troubleshooting</a>, or ask us with the <a href="https://mlblueprnt.org/forms/question/">anonymous question form</a>.</p>

### Experiment (open-ended) – Does moving a digit fool it?

Slide the test digits one or two pixels to the side and measure what happens to the network's accuracy. Then train it on moved copies and find out what that fixes and what it doesn't. Allow about 35 minutes.

<p><a class="lab-button" href="../../lite/notebooks/index.html?path=08_experiment.ipynb" target="_blank" rel="noopener">Open the experiment in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/08_experiment.ipynb">or open in Colab</a> (optional, needs a Google account)</p>
<p class="lab-note">Opens in a new tab. Best after the lab: it builds on what you did there.</p>

## Check

### Check yourself

```{quiz}
:explain: Flattening lays the rows end to end, so an image 8 pixels wide and 8 tall becomes 8 × 8 = 64 numbers.
A grayscale image is 8 pixels wide and 8 pixels tall. How many numbers does it become when you flatten it?
- 8
- 16
- 64 *
- 256
```

```{quiz}
:explain: Between 64 inputs and 32 hidden neurons there are 64 × 32 = 2,048 weights and 32 biases. Between 32 and 10 outputs there are 320 weights and 10 biases. 2,048 + 32 + 320 + 10 = 2,410.
The lab's network has layers of sizes 64, 32 and 10. Using the counting rule from Module 07, how many weights and biases does it learn?
- 106
- 2,368
- 2,410 *
- 20,480
```

```{quiz}
:explain: The network only knows its 10 answers, so it always picks one of them, and its confidence says how much it prefers that digit to the other nine. It doesn't say whether the image is a digit at all.
You draw the letter A and the network says "4, 97% sure". What does this show?
- The network is broken
- The letter A really looks like a 4
- A model can only choose among the answers it was trained on, and high confidence doesn't mean it's right *
- It needs more hidden neurons
```

```{quiz}
:explain: The network learned which exact pixels have ink. Moving the digit puts the ink in different pixels, so it no longer matches what was learned. Training on moved copies teaches it those positions too.
A network reads 97 in 100 test digits, but only 48 in 100 after every digit is moved one pixel right. Which change helps most?
- Train on extra copies of the training digits moved a pixel left and right *
- Train for longer on the same images
- Use the test set for training
- Make the images larger
```

### Challenge (optional)

In the lab, step 6, the network gets a few test digits wrong. Use `net.predict_proba(X_test[wrong])` to see how sure it was about each mistake. Was it unsure about its mistakes, or confidently wrong? What would you want a real mail-sorting machine to do with a digit it isn't sure about?

## Wrap up

### Go deeper (optional)

The networks for photos are usually **convolutional neural networks**. Instead of giving every pixel its own weight, they slide one small detector, say 3 pixels by 3, across the whole image, so a loop is spotted the same way wherever it sits. That is why they cope with moved and resized objects much better than the network in this module. A larger, well-known set of handwritten digits, MNIST, has 70,000 images of 28 × 28 pixels, and convolutional networks read well over 99 in 100 of them.

### Recap

- An image is a grid of **pixels**, and each pixel is a number. **Flattening** turns the grid into one row of numbers a model can use.
- With no training at all, picking the closest **average digit** reads about 9 in 10.
- A neural network reads about 97 in 100, because its hidden neurons can each learn a different part of a digit.
- A network reads pixels, not shapes, so moving a digit can fool it. **Data augmentation**, training on changed copies, helps with the changes you show it.
- A model can only choose among the answers it was trained on, and being very sure doesn't make it right.

### You built this

The lab saves a digit you drew yourself, with the network's confidence in each of the 10 digits, as `m08_digit.png`.

### Finished?

<div class="progress-box" data-module="08">
<label><input type="checkbox"> I finished this module</label>
<p class="progress-note">This is saved in your browser so you can pick up where you left off. It isn't sent anywhere.</p>
<p><a class="start-button" href="../../coming-soon.html">See what's coming next</a></p>
</div>

How did it go? Let us know with the [anonymous "module finished" form](https://mlblueprnt.org/forms/finished-m08/) (no names, takes about a minute). Module 09 is being written now.
