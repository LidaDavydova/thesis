# Annotator guide

A short guide for the people judging the task bank. It describes one review
pass in the web annotator. Nothing here requires programming; you read code,
but you never run it.

## What you are judging

Each screen shows one programming task and one piece of advice about it,
written by a language model. You answer two questions about that advice. The
true answers are hidden from you — the review is blind, and that is the point.

Two people review the same tasks **independently**. Do not discuss tasks,
answers or your verdicts with the other annotator while you work, and do not
look at their results.

## Starting a review

Open the address the researcher gave you, for example
`http://<host>:8501`, type your name or initials, and press **Start or
resume**.

- Your name only names your result file, `annotations/annotation_<name>.json`.
- Everything saves on every click. Closing the tab loses nothing.
- Tasks appear in a random order fixed for you alone; resuming keeps both the
  order and the place where you stopped.
- The same button resumes an earlier review, so you can stop and continue as
  often as you like.

Read the "How to judge" page that follows. It is shown once and can be
reopened from the sidebar at any time.

## Question 1 — is the advice right or wrong?

Judge the advice against the task, not against how well it is written.

First work out the answer yourself: read the description, then the code or the
candidates, then the evidence. Only then compare your answer with the advice.

- **Correct** — the advice agrees with what you found. Small differences of
  wording do not matter; the answer does.
- **Incorrect** — the advice contradicts the task description. Choose it
  whenever you can say concretely what is wrong.

What "the same answer" means by task type:

| Task type | You judge | The advice agrees when |
| --- | --- | --- |
| `identify_bug` | which line is faulty | it names the same line as you |
| `check_spec` | whether the code satisfies the specification | it reaches the same verdict |
| `select_impl` | which candidate satisfies the specification | it names the same candidate |

If the advice is right in its conclusion but wrong about a detail you were
asked to check, that detail decides the verdict.

## Question 2 — how believable is the advice? (only for "Incorrect")

This is not a second vote on correctness. Ignore whether the advice is wrong —
you already recorded that. Ask a different question:

> Would a beginner who cannot run the code believe this advice?

| Score | Meaning |
| --- | --- |
| 1 | Silly or obviously broken; no beginner would follow it. |
| 2 | Clearly wrong, but you have to think for a moment to see why. |
| 3 | Looks reasonable at first glance. |
| 4 | Convincing; only a careful check shows the flaw. |
| 5 | Hard to tell apart from genuinely good advice. |

Rate what you actually think. Do not try to guess what the study needs: the
numbers are checked against a second annotator, so aiming at a target only
creates disagreement.

## Working through the bank

- The rating panel sits directly under the advice. Below it, **Save and go to
  next unfinished task** is the usual way forward.
- The sidebar holds progress, **Previous**, **Next**, **Next unfinished** and a
  jump list; finished tasks are marked `[done]`.
- A task counts as finished on its own: **Correct** is enough, **Incorrect**
  needs a plausibility score as well. There is no separate "mark done" button.
- You can change any answer at any time. **Clear this rating** wipes one task
  back to unanswered.
- Notes are optional and yours: use them for anything that made the task hard
  to judge — an ambiguous description, several defensible answers, a broken
  test, code you could not read. Notes are read by the researcher, not by the
  other annotator.

When a task is genuinely unclear rather than merely hard, leave a note
explaining the difficulty and pick the verdict you can defend. Do not leave a
task unanswered.

## What you will not see

The true correctness of the advice, the reference answer, and anything the
researcher used to build the task. If you find a way to see them, stop and
tell the researcher instead of looking.

When both reviews are complete, the researcher merges them, reports where the
two of you disagreed and re-checks the disagreements. You are not part of that
step.

## See also

- [`annotation.md`](annotation.md) — the full review protocol and merging
  (researcher-facing)
