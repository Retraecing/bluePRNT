# 10 How AI Writes: Build a Tiny Language Model

```{admonition} At a glance
:class: at-a-glance
**Time:** about 2½ hours · **Level:** beginner · **Prerequisites:** [Module 05](../05/index.md) (memorising) and [Module 07](../07/index.md) (neural networks)

**You'll build:** a tiny language model that learns from 828 first names and invents new ones, one letter at a time.
```

## Learn

### Why this matters

Chatbots can write essays, stories and code, and it's easy to imagine there's something magical going on. There isn't: at their core, they repeat one simple step, guessing what comes next. In this module you build that step yourself, from counting to writing, so you can see what a chatbot is really doing, why it can sound sure of itself and still be wrong, and why it sometimes repeats its training text.

### Concept

A {term}`language model` learns, from its training text, what tends to come next. Ours works on letters: it counts, across 828 first names, which letter follows which. A `.` before and after each name marks where it starts and stops. Those counts become probabilities.

<div class="formula"><p class="eq">P(next letter is b, after a) = (times b follows a) ÷ (times anything follows a)</p><p class="where">For example, "q" appears 6 times in the names, and every time the next letter is "u", so P(u after q) = 6 ÷ 6 = 1. After "ja", the next letter is "n" 6 times out of 26, so P(n after ja) = 6 ÷ 26 ≈ 0.23.</p></div>

To write, the model starts at `.`, picks the next letter at random using those probabilities, adds it on, and repeats until it picks `.` again. Remembering more letters, a longer {term}`context`, makes the names more believable. But with only 828 names, a long context has usually been seen in just one name, so the model starts copying names instead of inventing them: memorising, as in Module 05. A setting called {term}`temperature` trades safe, common choices for surprising ones.

```{image} ../../_static/fig/m10_model.png
:alt: Two charts. Left, a 27 by 27 grid of blue squares, one row and one column for each letter plus a dot that marks the start and end of a name; darker squares show which letter most often follows which. The darkest squares show names ending after a, and n following a. Right, a bar chart of what comes after the letters j a, with a memory of 2: n is most likely at about 0.23, then c, m and s.
```

A chatbot works the same way, with three differences. It works on {term}`token`s, which are words or pieces of words. Its context is thousands of tokens long. And because there are far too many contexts to count, it uses a neural network, trained on huge amounts of text, to predict the probabilities. It learns what text usually comes next, which is not the same as what's true.

## Do

### Try it

<details class="howto"><summary>How the console works</summary>
<p>Click <strong>Start the Python console</strong> and give Python a few seconds to load (up to a minute the first time). The code appears in the box at the top. Click into the box to change anything, then press <strong>Shift + Enter</strong> to run it. The result appears under the box, and your code stays there so you can change it and run it again.</p>
</details>

```{replite}
:kernel: python
:height: 440px
:prompt: Start the Python console

from collections import Counter
text = ".anna.hannah.ann.nina."
this = "n"
after = Counter(text[i + 1] for i in range(len(text) - 1) if text[i] == this)
total = sum(after.values())
for letter, count in after.most_common():
    print(repr(letter), count, round(count / total, 2))
```

This counts what follows "n" in four tiny names. Change `this` to `"a"`. How likely is a name to end after an "a"? Then add a name of your own to `text`, between dots, and see how the probabilities change.

### Lab (guided) – A tiny language model

You'll turn 828 names into letter pairs, count them into a table, and turn the counts into probabilities. Then you'll write the loop that invents a name one letter at a time, give the model a longer memory, and try temperature. Allow about 80 minutes.

<p><a class="lab-button" href="../../lite/notebooks/index.html?path=10_lab.ipynb" target="_blank" rel="noopener">Open the lab in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/10_lab.ipynb">or open in Colab</a> (optional, needs a Google account)</p>
<p class="lab-note">Opens in a new tab: come back here afterwards. Stuck? Try <a href="../../troubleshooting.html">troubleshooting</a>, or ask us with the <a href="https://mlblueprnt.org/forms/question/">anonymous question form</a>.</p>

### Experiment (open-ended) – More memory, more copying?

Give the model a memory of 1 to 5 letters and count how many of its names are copies of training names. Then find out whether more training text makes it copy less. Allow about 35 minutes.

<p><a class="lab-button" href="../../lite/notebooks/index.html?path=10_experiment.ipynb" target="_blank" rel="noopener">Open the experiment in JupyterLite</a> <a href="https://colab.research.google.com/github/Retraecing/BluePRNT/blob/main/notebooks/10_experiment.ipynb">or open in Colab</a> (optional, needs a Google account)</p>
<p class="lab-note">Opens in a new tab. Best after the lab: it builds on what you did there.</p>

## Check

### Check yourself

```{quiz}
:explain: There are 3 + 1 = 4 letters after "x", and 3 of them are "a", so the probability is 3 ÷ 4 = 0.75.
In some training names, the letter "x" is followed by "a" 3 times and by "e" once. What probability does the model give to "a" after "x"?
- 0.25
- 0.33
- 0.75 *
- 3
```

```{quiz}
:explain: With a long memory, most contexts appear in only one training name, so there's only one way to continue, and the model spells out that name.
With a memory of 5 letters, nearly every name the model writes is a copy of a training name. Why?
- The model is broken
- Most 5-letter contexts appear in only one training name, so there's only one way to continue *
- Temperature is set too high
- Longer memory always gives better results
```

```{quiz}
:explain: Low temperature makes likely choices even likelier, so the model sticks to safe, common patterns. High temperature gives unlikely choices more of a chance.
You want a model to write only safe, very common names. Which temperature should you use?
- A low temperature, like 0.3 *
- Exactly 1
- A high temperature, like 2
- Temperature doesn't matter
```

```{quiz}
:explain: A chatbot uses tokens, a much longer context and a neural network, but it writes with the same loop: predict probabilities for what comes next, pick one, add it on, repeat.
What does a chatbot have in common with the model you built?
- It stores a table of every sentence it has seen
- It writes by predicting what comes next, picking, adding it on and repeating *
- It looks up the answer on the internet
- It always picks the single most likely next letter
```

### Challenge (optional)

Train the model on your own text. At the end of the lab, set `names` to a list of at least 40 lowercase words of your choosing, such as place names, animals or made-up spells, then rerun the cells from step 6. With so little text, which memory length gives the best new words before it starts copying?

## Wrap up

### Go deeper (optional)

Counting what follows each short run of letters is called an **n-gram model**, and it's an old idea. In his 1948 paper *A Mathematical Theory of Communication*, Claude Shannon used letter and word statistics like these to generate text that looked more and more like English as the context grew. Modern models replaced the counting table with a neural network, but they're still trained the same way at heart: show the model text, ask it to predict the next token, and nudge its weights by gradient descent (Module 03) to make that prediction better.

### Recap

- A **language model** learns what tends to come next from its training text, then writes by repeating: predict, pick, add, repeat.
- Our model is a table of counts. Counts become probabilities, and each pick is random, weighted by those probabilities.
- A longer **context** makes text more believable, but with little training text the model starts copying instead of inventing.
- **Temperature** trades safe, common choices for surprising ones.
- Chatbots do the same with **tokens**, a far longer context and a neural network. They learn what text usually comes next, not what's true.

### You built this

The lab saves a list of names your model invented, new names only and not copies, as `m10_names.png`.

### Finished?

<div class="progress-box" data-module="10">
<label><input type="checkbox"> I finished this module</label>
<p class="progress-note">This is saved in your browser so you can pick up where you left off. It isn't sent anywhere.</p>
<p><a class="start-button" href="../../coming-soon.html">See what's coming next</a></p>
</div>

How did it go? Let us know with the [anonymous "module finished" form](https://mlblueprnt.org/forms/finished-m10/) (no names, takes about a minute). The final project is being written now.
