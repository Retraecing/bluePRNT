# Anonymous forms

Three forms, built in [Tally](https://tally.so). Tally was chosen because respondents can answer and upload files without signing in (checked December 2026; free plan caps uploads at 10 MB per file). Google Forms requires respondents to sign in for file uploads, so it isn't used.

## Setup (once)

1. Create a Tally account (only you need one; learners never do).
2. Build each form from the question list below. In each form's settings:
   - turn **off** "collect email" / respondent identification,
   - turn **off** any Tally branding trackers or third-party integrations you don't need,
   - for form 1, add a **hidden field** named `module` (it is prefilled from the link, e.g. `?module=02`).
3. Copy each form's share URL into `FORMS` in `book/conf.py`, then push. Lesson pages link to `mlblueprnt.org/forms/...`, which redirects to these URLs, so nothing else needs changing.

Never ask for names, emails, ages, schools or Colab links.

## 1. Module finished (`FORMS["finished"]`)

- Module number: hidden field `module`, prefilled from the link.
- How confident do you feel about this module? (1 to 5)
- What clicked? (optional, short text)
- What confused you? (optional, short text)
- How are you taking BluePRNT? (on my own / with a class / with a club / other)
- Reminder shown above the submit button: "Please don't include your name or any personal information."

## 2. Ask a question (`FORMS["question"]`)

- Which module? (00 to 10, project, other)
- Your question (long text)
- Reminder: "Please don't include your name or any personal information. We may answer common questions on the Troubleshooting page."

## 3. Submit a project (`FORMS["project"]`)

- Submission code (paste from `blueprnt.submission_code()` in your project notebook)
- Your figure or GIF (optional file upload, max 10 MB)
- May we show your project anonymously in the gallery, using only its random ID? (yes / no)
- Reminder: "Please don't include your name or any personal information. Don't share Colab links: they can show your account name."
