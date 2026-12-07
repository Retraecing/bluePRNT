---
orphan: true
---

# Teachers

BluePRNT is a free, self-paced machine-learning course for high-school students and other beginners. Python runs inside the web page, so students don't install anything or make accounts, and we don't collect any student data: no names, no emails, no logins. You can share it with a class exactly as it is.

## Ready now

| Module | Time | Students build |
|---|---|---|
| [00 Your First Code](modules/00/index.md) | about 2½ hours | A tiny program and a first chart, from zero coding experience |
| [01 Data Is the Fuel](modules/01/index.md) | about 2½ hours | An exploration of 344 real penguins with 3 charts |
| [02 What Is a Model?](modules/02/index.md) | about 2½ hours | A species guesser, checked against a simple baseline |
| [03 Learning by Walking Downhill](modules/03/index.md) | about 2½ hours | A line that learns its own slope by gradient descent, with no calculus |
| [04 Drawing Boundaries](modules/04/index.md) | about 2½ hours | A hand-drawn boundary with sliders, then logistic regression |
| [05 Don't Fool Yourself](modules/05/index.md) | about 2½ hours | An overfitting curve that catches a model memorising, plus precision and recall |
| [06 Trees and Forests](modules/06/index.md) | about 2½ hours | A decision tree they can read, then a random forest that beats a single deep tree |
| [07 Build a Brain](modules/07/index.md) | about 2½ hours | A neuron and a tiny network written by hand, then a trained network that draws a curved boundary |
| [08 Teaching Computers to See](modules/08/index.md) | about 2½ hours | Images as numbers, a digit recognizer from averages, then a network tested on a digit the student draws |
| [09 ML in the Real World](modules/09/index.md) | about 2½ hours | Who is in a dataset, a model that fails a group its data left out, scoring by group, and a dataset card the student writes |
| [10 How AI Writes](modules/10/index.md) | about 2½ hours | A language model built from letter counts that invents names, and why more memory leads to copying |
| [Final project](project/brief.md) | about 4 class periods | A model for a client, tested honestly, with a verdict poster: use it, don't, or only for some groups |

The [syllabus](syllabus.md) shows the whole plan.

## Three ways to use it

- **One lesson (about 1 to 2 class periods): Module 02 or 03.** In 02, students train their first model and learn why you test on data the model has never seen. In 03, they watch a model learn by gradient descent. If your class has never coded, start with Module 00.
- **A 4-week unit: Modules 01 to 05.** Data, models, how models learn, boundaries, and testing honestly. Add Module 06 (decision trees) for a fifth week.
- **A capstone: the final project.** Four periods after Modules 02, 05 and 09, plus 08 or 10 for those briefs. See [the final project in four periods](#the-final-project-in-four-periods).
- **Independent study or club track: the whole course.** About 2½ hours a week. Students go at their own pace, and the [placement check](placement.md) helps them pick where to start.

Every module has the same shape: a short lesson, a Python console right in the page, a guided lab, an open-ended experiment, and self-check questions with instant feedback. The labs check each step and give specific hints, so students can keep going without waiting for you.

## A module in three class periods

Each module is about 2½ hours of work, which fits three 50-minute periods. Students can work alone or in pairs; pairs talk through the predictions, which is where much of the learning happens.

| Period | Students do | You can |
|---|---|---|
| 1 | Read the lesson, run the code in the page console, answer the "Check yourself" questions | Pause after "Check yourself" and discuss the question most students missed |
| 2 | Work through the guided lab: every task checks itself | Circulate. A student stuck for over five minutes can open the folded worked answer under the check |
| 3 | Finish the lab, then do the open-ended experiment and write its explanation | Ask two or three students to share their prediction and what really happened |

## Checking work

- **Inside the labs:** every task is checked as soon as it runs, with a ✅ or a specific hint. Under each check, a folded worked answer shows one way to do it.
- **Answer keys:** a complete solved copy of every lab is in the [`solutions` folder](https://github.com/Retraecing/BluePRNT/tree/main/solutions) of the course's public repository. Students can find it too, so grade the experiment write-up rather than the lab. The final project has no answer key: every student's choices are different.
- **Handing in:** in the lab, **File > Download** saves the notebook as a `.ipynb` file that students can upload to your learning platform. Each lab also saves one finished chart as an image, which works well for a quick check.
- **Completion codes:** the last cell of every lab prints a code, but only once every check in that lab has passed. Students paste it into the lesson's hand-in checklist, and once Check yourself is all right too, the checklist gives them a longer hand-in code, like `BP-03-XXXX-XX-XX`, that covers both. Paste any codes into the [code checker](verify.md) to see which modules they cover and whether they're genuine. A code shows the checks passed, not who did the work, so look at the notebook too.
- **Notes for each lesson:** every module ends with a folded **For teachers** section: two things to watch for, one question to ask the class, and what to look for in the experiment write-up. Modules <a href="modules/00/index.html#for-teachers">00</a> · <a href="modules/01/index.html#for-teachers">01</a> · <a href="modules/02/index.html#for-teachers">02</a> · <a href="modules/03/index.html#for-teachers">03</a> · <a href="modules/04/index.html#for-teachers">04</a> · <a href="modules/05/index.html#for-teachers">05</a> · <a href="modules/06/index.html#for-teachers">06</a> · <a href="modules/07/index.html#for-teachers">07</a> · <a href="modules/08/index.html#for-teachers">08</a> · <a href="modules/09/index.html#for-teachers">09</a> · <a href="modules/10/index.html#for-teachers">10</a>.
- **Finishing and certificates:** a module counts as finished when its hand-in checklist is complete: the lab's completion code, the lab and image saved, and every Check yourself answer right (that box ticks itself). When every module and the final project are ticked, the [certificate page](certificate.md) prints a certificate with a line for your signature. There are no accounts, so it's self-reported: sign it once you've seen the work. The [portfolio page](portfolio.md) prints every image a student's labs saved on one sheet, which makes a quick end-of-course check. The syllabus defines [finishing the course](syllabus.md#finishing-the-course).
- **A dated schedule:** on the [syllabus](syllabus.md), pick your class's start date and every week gets its date, ready to print.
- **Grading:** one rubric fits every experiment and the final project. Experiments ask students to predict, run and explain, so they use every row except "Who it fails". The project uses all four.

```{include} _snippets/rubric.md
```

## The final project in four periods

In the [final project](project/brief.md), each student reviews a model for a client: the penguin field team, a mail sorter, or a game studio that wants invented names for a world the student chooses. Before seeing any score, they write a rule for "good enough". Then they choose a model on a validation set, test it once, score it group by group, and give a verdict that has to follow their own rule. The notebook makes a one-page poster of it.

| Period | Students do | You can |
|---|---|---|
| 1 | Read the project page, choose a brief, look at the training data, write the plan and rule (step 1), score the baseline, download | Check that every rule covers every group before anyone trains a model |
| 2 | Try at least three models or settings on validation and choose one (step 3) | Ask "why that one?" The best score isn't the only good answer |
| 3 | Run the test once, score each group, and, on the names brief, the two-minute person test with a classmate (steps 4 and 5) | Remind everyone to run the test cell once. The notebook counts the looks |
| 4 | Write the card and verdict, make the poster, then a gallery walk, then hand in | Run the gallery walk |

**The gallery walk (about 10 minutes):** put the posters up, printed or open on laptops around the room. Students walk round and leave one question on two posters, for example "would you change your rule now?". Posters hold no names or personal data, so they're safe to display.

The notebook's checks only confirm that results exist and add up: a rule with a number, three models tried, a test that was run, a verdict that doesn't break the student's own rule. They can't judge the thinking. Grade that with the rubric above, from the notebook and the poster.

## Standards

The modules and the final project support these CSTA K–12 Computer Science Standards (2017 revision). Please check them against your own state's standards, which often build on CSTA.

| Standard | What it asks | Where |
|---|---|---|
| 3A-DA-11 | Create interactive data visualizations to help others understand real-world phenomena | Modules 00, 01 and 04 (charts and the boundary sliders) |
| 3A-DA-12 | Create computational models of the relationships in data from a phenomenon | Modules 02, 03, 04, 06, 07, 08 and 10, and the final project (every model students train) |
| 3B-DA-05 | Use data analysis tools and techniques to identify patterns in data | Modules 01, 02 and 06 |
| 3B-DA-07 | Evaluate the ability of models to test and refine hypotheses | Modules 02, 05, 06, 08 and 09, and the final project (fair tests, validation, overfitting, a model's blind spots, a decision rule set before testing) |
| 3A-IC-25 | Test and refine computational artifacts to reduce bias and equity deficits | Module 09 and the final project (scoring a model group by group, and fixing its data) |

The course also follows the third of the [AI4K12 "Five Big Ideas in AI"](https://ai4k12.org/), computers can learn from data, Module 08 touches the first, perception, Module 10 the fourth, natural interaction, and Module 09 the fifth, societal impact.

## Short links for a slide

- **mlblueprnt.org/start**: where everyone begins
- **mlblueprnt.org/m00** to **mlblueprnt.org/m10**: straight to one module
- **mlblueprnt.org/project**: the final project
- **mlblueprnt.org/teachers**: this page
- **mlblueprnt.org/verify**: check students' completion codes

Prefer paper? The [one-page teacher guide](teacher-guide.md) prints on a single sheet.

## What students need

- A laptop or Chromebook with Chrome, Edge, Firefox or Safari. Phones are fine for reading, but the labs are fiddly on a small screen.
- The first lab downloads Python once (about 50 MB). On a slow school network, it helps to have everyone open the lab at the start of the period.

## Network checklist

- Allow `mlblueprnt.org`. That's it. Python, the course helpers and the data all come from that one site.
- Every lab also has an optional "open in Colab" link, which needs a Google account. It's always labelled optional, and nobody needs it to finish the course.

## Progress and privacy

- Students tick the hand-in checklist at the end of each lesson. The ticks live only in that browser, on that device. On a shared Chromebook, they can clear them on the [privacy page](privacy.md).
- You can't see students' progress, and neither can we. To check work, ask students to show you their finished lab or the chart it saves.
- Students can tell us how a module went through an anonymous form. We only ever publish totals.

Questions, or something that didn't work in your classroom? Tell us with the [anonymous question form](https://mlblueprnt.org/forms/question/).
