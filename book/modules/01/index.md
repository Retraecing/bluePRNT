# 01 Data Is the Fuel

```{admonition} At a glance
:class: at-a-glance
**Time:** about 2½ hours · **Level:** beginner · **Prerequisites:** [Module 00](../00/index.md) (variables, lists, loops)

**You'll build:** an exploration of 344 real penguins, with 3 charts.
```

## Learn

### Why this matters

A model can only be as good as the {term}`data` it learns from. A spam filter learns from emails people marked as spam; a weather model learns from years of measurements. Before building anything, people who work in {term}`machine learning` spend a lot of time just looking at their data.

### Concept

Data usually comes as a table. In Python, the {term}`pandas` library stores tables as a {term}`DataFrame`:

- Each {term}`row` is one example: here, one penguin.
- Each {term}`column` is one measurement, such as bill length in millimetres.
- Some cells are empty. These are {term}`missing values <missing value>`, shown as `nan`.

The {term}`numpy` library does fast maths on whole columns at once, as {term}`arrays <array>`.

Most questions about a table come down to three moves:

- **Summarise** a column. The mean is the usual average; the {term}`median` is the middle value once they're sorted. If five penguins weigh 3, 3, 4, 4 and 30 kg (one made-up giant), the mean is 8.8 kg but the median is 4 kg, which describes the group much better.
- **Filter** the rows you care about: "only penguins over 5 kg".
- **Group** the rows and summarise each group: "the average mass of each species".

Charts help you see patterns that a table hides. Each chart answers a different question:

- A {term}`histogram`: what values are common?
- A {term}`scatter plot`: how do two measurements relate?
- A {term}`bar chart`: how do counts compare?

```{image} ../../_static/fig/m01_scatter.png
:alt: Scatter plot of bill length against bill depth for 333 penguins. Adelie penguins (circles) have short, deep bills; Gentoo (triangles) have long, shallow bills; Chinstrap (squares) have long, deep bills. The three species form mostly separate clusters.
```

In this scatter plot each dot is one row of the table. The three species form clusters. That pattern is what a model will learn in Module 02.

The data: the [Palmer Penguins](https://allisonhorst.github.io/palmerpenguins/) dataset, collected by Dr. Kristen Gorman at Palmer Station, Antarctica, and shared freely (CC0).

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
df = bp.load_penguins()
df.groupby("species")["flipper_length_mm"].mean()
```

Try changing `"flipper_length_mm"` to `"body_mass_g"`, or `.mean()` to `.max()`.

### Lab (guided) – Exploring the Palmer Penguins

You'll load the penguins, find and remove the missing values, summarise and filter the table, make a histogram, a scatter plot and a bar chart, build a new feature of your own, and answer questions with code. Allow about 80 minutes.

<p><a class="lab-button" href="../../lite/notebooks/index.html?path=01_lab.ipynb" target="_blank" rel="noopener">Open the lab in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/01_lab.ipynb">or open in Colab</a> (optional, needs a Google account)</p>
<p class="lab-note">Opens in a new tab: come back here afterwards. First time? Your browser downloads Python once (about 50 MB), so give it a minute; it's quicker after that. Best on a laptop or Chromebook. Stuck? Try <a href="../../troubleshooting.html">troubleshooting</a>, or ask us with the <a href="https://mlblueprnt.org/forms/question/">anonymous question form</a>.</p>

### Experiment (open-ended) – Which measurement best separates the species?

Predict first, then score each measurement with a simple "closest average" rule. Then try two measurements at once, and see why units matter. Allow about 30 minutes.

<p><a class="lab-button" href="../../lite/notebooks/index.html?path=01_experiment.ipynb" target="_blank" rel="noopener">Open the experiment in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/01_experiment.ipynb">or open in Colab</a> (optional, needs a Google account)</p>
<p class="lab-note">Opens in a new tab. Best after the lab: it builds on what you did there.</p>

## Check

### Check yourself

```{quiz}
:explain: Each row is one example; each column is one kind of measurement.
In the penguin table, what is one row?
- One measurement, such as bill length
- One penguin *
- One species
- One island
```

```{quiz}
:explain: dropna() gives back a new table; the original df is unchanged unless you store the result.
You run `df.dropna()` but `len(df)` is still 344. Why?
- dropna() is broken
- There were no missing values
- dropna() returns a new table, which you didn't store *
- You need to restart the kernel
```

```{quiz}
:explain: A scatter plot places one dot per example by two measurements.
Which chart shows how two measurements relate to each other?
- A histogram
- A scatter plot *
- A bar chart
- A table
```

```{quiz}
:explain: Colour plus marker shape means the chart still works for people who can't tell some colours apart, and in black-and-white print.
Why do our charts use different marker shapes as well as colours?
- It looks nicer
- So the chart still makes sense without colour *
- Matplotlib requires it
- To make the file smaller
```

### Challenge (optional)

Make a scatter plot of flipper length against body mass. Do the species overlap more or less than in the bill plot?

## Wrap up

### Go deeper (optional)

Look at `df.describe()`. The **standard deviation** (`std`) measures how spread out a column is: roughly, the typical distance of a value from the average. Which measurement varies most? Why is it unfair to compare spreads of columns measured in different units (mm vs g)?

### Recap

- A **DataFrame** is a table: rows are examples, columns are measurements.
- Real data has **missing values**; removing those rows is the simplest fix.
- **Histograms**, **scatter plots** and **bar charts** answer different questions.
- Good charts have a title, labelled axes with units, and don't rely on colour alone.

### You built this

The lab saves your scatter plot as `m01_penguins.png`. Click the **Download** link under that cell to keep it.

### Hand in this module

<div class="progress-box" data-module="01">
<label><input type="checkbox"> I finished this module</label>
<p class="progress-note">This is saved in your browser so you can pick up where you left off. It isn't sent anywhere.</p>
<p><a class="start-button" href="../02/index.html">Next: Module 02, What Is a Model?</a></p>
</div>

How did it go? Let us know with the [anonymous "module finished" form](https://mlblueprnt.org/forms/finished-m01/) (no names, takes about a minute).

