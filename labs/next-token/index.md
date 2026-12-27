---
title: Probability and Next Tokens
direct: true
slides: next-token
sessions:
- date: '2027-01-05'
  start: 09:30
  end: '10:45'
  description: Given the beginning of a sentence, what might come next? Compare predictions with your classmates, then see
    how sampling one token at a time can lead to very different endings.
---

Yesterday you compared summaries with the original article. Today you’ll check what a swap shop volunteer can safely tell a shopper from a short intake note.

> Item A1 · 台灯 / desk lamp. USB cable included. Picked up from a dorm. Volunteer hasn’t plugged it in.

## 1. Predict the next words · 10 min

Complete “This lamp is …” three different ways. Which continuation feels most likely? Which can you defend from the note? A language model chooses among possible next tokens (pieces of text), then uses the result to predict the next one. How might a plausible first choice steer the rest of the sentence?

## 2. Run three trials · 20 min

Start a fresh chat each time. Use the same model, note and request. Save all three answers, even if they’re identical.

> Write a two-sentence swap shop listing for a student shopper using this intake note.

Underline each factual claim. Mark it supported, contradicted or unknown. Decide in advance what counts as claiming the lamp works. How many of your three listings made that claim?

## 3. Change one instruction · 20 min

Add one sentence to the request to address a problem you observed. Repeat with the same lamp. Now try both versions on a new item.

> Item A3 · Folding chair. Blue fabric. One hinge squeaks. No weight rating recorded.

Swap listings with another pair. Can they identify the revised request from the results? What did you hold fixed in each comparison?

## 4. Compare results · 15 min

Pool the original lamp trials. Report the count and total. Discuss why that fraction might change with a new prompt or model. If nobody invented a detail, consider whether “ready to plug in and use” would be justified.

## What to bring back · 10 min

Choose one marked-up listing. Write a rule for the volunteer and explain in plain language why a common continuation can still be false.
