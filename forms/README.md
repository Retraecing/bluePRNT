# Anonymous forms

Two forms, built in [Tally](https://tally.so). Tally was chosen because respondents answer without signing in or making an account. Built December 2026: "How did the module go?" (tally.so/r/aO6dyB) and "Ask a question" (tally.so/r/e56RPe).

## Setup (once)

1. Create a Tally account (only you need one; learners never do).
2. Build each form from the question list below. In each form's settings:
   - turn **off** "collect email" / respondent identification,
   - turn **off** any Tally branding trackers or third-party integrations you don't need,
   - turn **off** "Save answers for later" (Settings > Behavior): it keeps unsent answers in the browser, where the next student on a shared Chromebook would see them,
   - leave "Prevent duplicate submissions" **off**: it identifies people by IP address,
   - for form 1, add a **hidden field** named `module` (it is prefilled from the link, e.g. `?module=02`).
3. Copy each form's share URL into `FORMS` in `book/conf.py`, then push. Lesson pages link to `mlblueprnt.org/forms/...`, which redirects to these URLs, so nothing else needs changing.

Never ask for names, emails, ages, schools or Colab links.

## 1. Module finished (`FORMS["finished"]`)

- Module number: hidden field `module`, prefilled from the link.
- How confident do you feel about this module? (1 to 5)
- What clicked? (optional, short text)
- What confused you? (optional, short text)
- How are you taking bluePRNT? (on my own / with a class / with a club / other)
- Reminder shown above the submit button: "Please don't include your name or any personal information."

## 2. Ask a question (`FORMS["question"]`)

- Which module? (00 to 10, project, other)
- Your question (long text)
- Reminder: "Please don't include your name or any personal information. We may answer common questions on the Troubleshooting page."

## No project form

There's no form for submitting projects: the project goes to the learner's teacher, not to us (see the project brief). An earlier plan had one, with file uploads; it was dropped so nothing a learner made is ever sent to bluePRNT.
