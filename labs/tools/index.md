---
title: Checking an Agent’s Work
direct: true
sessions:
- date: '2027-01-12'
  start: 09:00
  end: '10:00'
  topic: Hallucinations
  description: Why can a model produce a convincing answer that is wrong? Practice separating claims you can verify from guesses
    and checking them against a source.
- date: '2027-01-12'
  start: '10:00'
  end: '12:00'
  topic: Harness Tools and Agents Lab
  description: Use a coding agent to make a small change to your prototype. Give it a way to test the result, then inspect
    the changes and try the feature yourself.
---

Your partner will try the prototype tomorrow. What would persuade you that an agent’s answer or proposed fix is correct?

## 1. Check the claim · 60 min

Read these fictional excerpts and the proposed summary.

> **A · Sign-in sheet.** Visits rose from 40 in May to 60 in June.
>
> **B · Counting rule.** Each entry counts as a visit. A person may enter more than once.
>
> **C · June update.** The library added evening hours and began a publicity campaign on June 1.

**Proposed summary.** “Evening hours brought 20 new people to the library. The sign-in sheet says ‘Visits rose from 40 in May to 60 in June.’”

1. **10 min.** Mark each claim before consulting a model.
2. **20 min.** Ask a model to check the summary against the excerpts. Verify its quotations word for word.
3. **15 min.** What would you miss if you searched only for “hours”? Does the quoted evidence establish who visited or why?
4. **15 min.** Rewrite the summary and name one additional observation needed to support the original conclusion.

## 2. Give your agent a check it can run · 120 min

1. **15 min.** Choose one task for tomorrow’s visitor. Write a sample input and expected outcome before asking the agent for help.
2. **20 min.** Ask the agent whether the feature works. Find out what it actually inspected. Reproduce the behavior in the browser yourself.
3. **35 min.** Give the agent a repeatable check, such as a search and the exact IDs that should appear. Request one revision. Review the edit and rerun the check. Include a second case the agent hasn’t seen.
4. **25 min.** Ask another team to try the task without coaching. Record the first place they hesitate.
5. **25 min.** Fix one blocker, save a working version and write a one-sentence task for the partner.

## What to bring back

Share the corrected claim, the check and its before-and-after results. State what the model suggested, what the tool verified and what you still need the partner to decide.
