# Start here

Welcome! BluePRNT teaches machine learning from zero. You don't need to install anything or sign up for anything.

## What you need

- A laptop or Chromebook with a modern browser (Chrome, Edge, Firefox or Safari). Phones are fine for reading, but the labs are hard on a small screen.
- About 2 hours a week.
- No coding experience. Module 00 starts from the very beginning.

## How each module works

Every module has the same parts: a short lesson, a **Try it** console, a guided **lab**, an open-ended **experiment**, a few **Check yourself** questions, and a recap. Your answers to questions are never recorded or sent anywhere.

The first time you open a lab, your browser downloads Python (about 50 MB). After that it loads much faster.

## Placement check

Six quick questions. Click an answer to see if you're right. When you've answered all six, we suggest a track. Nothing is saved.

<div class="placement">

```{quiz}
:explain: The loop runs 3 times and adds 1, 2 and 3: the total is 6.
What does this print?
    total = 0
    for n in [1, 2, 3]:
        total = total + n
    print(total)
- 3
- 6 *
- 123
- An error
```

```{quiz}
:explain: Indexes start at 0, so [0] is the first item.
In Python, what is `["a", "b", "c"][0]`?
- "a" *
- "b"
- "c"
- An error
```

```{quiz}
:explain: A function uses return to hand back a value.
Which line makes a function give back a value?
- print(x)
- return x *
- def x
- x = x
```

```{quiz}
:explain: If you test on examples the model has already seen, a high score proves little.
Why do we test a model on data it has never seen?
- To make training faster
- To check it learned a pattern, not just memorised the examples *
- Because the training data is too big
- We don't need to
```

```{quiz}
:explain: Guessing at random among 3 equally common classes is right about 1 time in 3.
A model sorts things into 3 equally common groups and gets 33% right. What does that suggest?
- It is excellent
- It is no better than random guessing *
- It is overfitting
- It needs fewer groups
```

```{quiz}
:explain: Gradient descent repeatedly takes small steps downhill on the loss.
What does gradient descent do?
- Sorts data alphabetically
- Splits data into training and test sets
- Adjusts a model step by step to make its error smaller *
- Draws decision trees
```

<p class="placement-result" aria-live="polite">Answer all six to see your suggested track.</p>
</div>

## Ready?

- **Starter:** [Module 00: Your First Code](modules/00/index.md)
- **Builder:** skim Module 00, then [Module 01: Data Is the Fuel](modules/01/index.md)
- **Hero:** pick any module from the [syllabus](syllabus.md)
