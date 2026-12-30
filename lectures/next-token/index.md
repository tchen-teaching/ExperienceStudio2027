---
title: Probability and Next Tokens
finalized: true
sessions:
- date: '2027-01-05'
  start: '09:30'
  end: '10:00'
---

{.question}
What comes to mind when you hear the word *probabilistic*?

---

{.split}
## Rolling a die

If we roll a fair die 60 times, how many times do you expect to get a 3?

What if we get a 3 only 8 times?

![A die with three red dots on top](images/die.svg)

---

## Ask the LLM

> What is your favorite number from 0-9?

<div id="favorites"></div>

---

{.question}
Random does not mean all outcomes are *equally likely*.

---

## Next letter prediction

Guess the next character (A–Z or ␣ for a space).

<div id="letters" data-start="There is no " data-answer="reverse on a motorcycle">
  <p class="debrief" hidden>What does this tell us about language?</p>
</div>

---

{.figure}
## Language is Structured

![Shannon’s passage with a guess count beneath each character. Many counts are 1.](images/shannon.png)

<small>Claude Shannon, <em>Prediction and Entropy of Printed English</em> (1951)</small>

---

## What comes next?

> The capital of France is …

It's pretty clear what the possible next words are..

---

## Next-token prediction

LLMs essentially try to predict the next word in a sequence, repeatedly.<sup>*</sup>

<div id="prediction" data-prompt="The capital of France is"></div>

<small><sup>*</sup> actually, it predicts something called tokens (next slide).</small>

---

## Tokenization

So far, we’ve been stating things in terms of *next word prediction*. There are too many words!

In practice, we actually use **tokens**. These are the base elements that make up the vocabulary.

Tokens can include common words, parts of words, spaces, newlines, tabs and special symbols.

---

## Tokenization continued

<div class="vocab-counts">
  <p><strong>≈375,000</strong> entries in <span lang="zh">《汉语大词典》</span></p>
  <p><strong>500,000+</strong> entries in the <em>Oxford English Dictionary</em></p>
  <p><strong>129,280</strong> tokens shared across languages in DeepSeek V4.1 Flash</p>
</div>

<div class="token-comparison">
  <p><b>4 words</b><span lang="zh">我 / 喜欢 / 吃 / 小笼包</span></p>
  \pause
  <p><b>5 tokens</b><span lang="zh">我喜欢 / 吃 / 小 / 笼 / 包</span></p>
</div>
