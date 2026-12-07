---
orphan: true
---

# Accessibility

We want everyone to be able to learn with bluePRNT. We aim to meet the Web Content Accessibility Guidelines (WCAG) 2.2 at level AA. The site hasn't been independently audited, so we can't yet say it does.

## What we do

- **Every image on the site has a text description,** and an automatic test fails the build if one is missing.
- **Charts never rely on colour alone.** They use a palette chosen to work for colour-blind readers, and groups also get different marker shapes.
- **Quizzes and checklists work with a keyboard** and announce their results to screen readers.
- **Text is plain and short,** with new words explained in the [glossary](glossary.md).
- **Pages work on a phone** for reading, and the site makes no third-party requests, so it works on restricted school networks.

## What we know isn't good enough yet

- **Charts made inside the labs** come from the learner's own code, so they don't have text descriptions. The lab text says what each chart should show.
- **The lab notebooks** run in JupyterLite, whose accessibility we don't control. Screen-reader support in notebook interfaces is still limited.
- **The Module 08 lab** asks you to draw a digit, but you draw it by typing `#` and `.` characters, so it doesn't need a mouse.

## Tell us

If something on bluePRNT is hard to use, please tell us by opening an issue on [GitHub](https://github.com/Retraecing/BluePRNT/issues), or with the [anonymous question form](https://mlblueprnt.org/forms/question/). Say which page, and what got in the way.
