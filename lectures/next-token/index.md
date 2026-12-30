---
title: Probability and Next Tokens
finalized: true
sessions:
- date: '2027-01-05'
  start: '09:30'
  end: '10:00'
opening: |
  **0–1 min**

  Yesterday you ran the same prompt several times. Did anyone get exactly the same summary each time? Keep one difference in mind.
---

{.question}
What comes to mind when you hear the word *probabilistic*?

Note:
**1–2 min**

- Take two answers. If someone says “unpredictable,” ask whether they could still predict which answers will show up more often.

**Source**

- Week 2 Monday, slide 3.

---

{.split}
## Rolling a die

If we roll a fair die 60 times, how many times do you expect to get a 3?

What if we get a 3 only 8 times?

![A die with three red dots on top](images/die.svg)

Note:
**2–4 min**

- Ask for a prediction before doing the arithmetic. Each roll has a 1 in 6 chance of a 3. We expect 10 threes in 60 rolls.
- We observed 8 out of 60 in this example. What fraction should we report if someone asks what happened? Would you change your prediction for the next roll?
- Probabilities of events are associated with the relative frequencies of outcomes.

**Sources**

- Week 2 Monday, slides 4 and 8.

---

## Ask the LLM

> What is your favorite number from 0-9?

<div id="favorites"></div>

Note:
**4–6 min**

- Ask students to call out their answers. Type each digit as you hear it. Backspace undoes the last entry.
- Do you expect each one to come up 1/10 of the time? What would you expect to see if we repeated this with another class?

**Source**

- Week 3 Wednesday, slides 2–3.

---

{.question}
Random does not mean all outcomes are *equally likely*.


Note:
**6–8 min**

- Imagine a bag with nine slips marked 7 and one marked 4. Draw a slip, put it back and shake the bag. What would you predict? Could you draw 7 three times in a row?
- The bag is an example. We haven’t measured the model’s preferences. Three identical answers alone wouldn’t settle whether it samples.

**Sources**

- Week 3 Wednesday, slide 3. Week 2 Monday, slide 5.

---

## Next letter prediction

Guess the next character (A–Z or ␣ for a space).

<div id="letters" data-start="There is no " data-answer="reverse on a motorcycle">
  <p class="debrief" hidden>What does this tell us about language?</p>
</div>

Note:
**8–12 min**

- Ask for one character at a time. Type each guess. Space or underscore guesses a space. The number under each character counts mistakes at that position. Backspace undoes the last action.
- Press Enter to reveal a difficult character. Compare the guesses after “no” with those after “motor”. The discussion question appears when you finish the sentence.
- The goal is to predict the wording of a particular passage. Whether the claim holds for every motorcycle is a separate question.

**Source**

- Week 3 Wednesday, slides 8–9.

---

{.figure}
## Language is Structured

![Shannon’s passage with a guess count beneath each character. Many counts are 1.](images/shannon.png)

<small>Claude Shannon, <em>Prediction and Entropy of Printed English</em> (1951)</small>

Note:
**12–14 min**

- Point to the 5 under R in THERE, then to the run of 1s near the end of MOTORCYCLE. Each number counts guesses for the character above it.
- Ask what would happen if we chose each letter and space uniformly at random. With 27 choices, a first guess would succeed about 1 time in 27.

**Sources**

- Week 3 Wednesday, slide 10. Original scan from the lecture.
- [Claude Shannon, 1951, pp. 56–57, example 9](https://fizyka.umk.pl/~milosz/KKK/shannon-1951.pdf#page=6).

---

## What comes next?

> The capital of France is …

It's pretty clear what the possible next words are..

Note:
**14–17 min**

- Collect a vote, then ask for a sentence in which “a” makes sense. For instance, “The capital of France is a city on the Seine.”
- Ask what changes if you add “a”. Who changed their prediction and why? The probabilities depend on what came before. We call these conditional probabilities.
- A language model assigns a probability to each possible next token. Together those probabilities add up to 1.

**Source**

- Week 4 Monday, slide 8.

---

## Next-token prediction

LLMs essentially try to predict the next word in a sequence, repeatedly.<sup>*</sup>

<div id="prediction" data-prompt="The capital of France is"></div>

<small><sup>*</sup> actually, it predicts something called tokens (next slide).</small>

Note:
**17–19 min**

- Pause after “a” joins the input. Which word would you predict now? Step through the next round. Each time, the model uses the entire sequence so far, including its own output. This is called autoregressive generation.
- The animation replays one possible sequence with illustrative probabilities.
- The first sentence is shorthand. Tokens typically include common words, characters like space, new line, tab, parts of words, and special symbols.
- The model learns patterns from examples of text during training. When we use it, it computes a distribution over its vocabulary given the text so far.

**Sources**

- Week 4 Monday, slides 2 and 13.

---

## Tokenization

So far, we’ve been stating things in terms of *next word prediction*. There are too many words!

In practice, we actually use **tokens**. These are the base elements that make up the vocabulary.

Tokens can include common words, parts of words, spaces, newlines, tabs and special symbols.

Note:
**19–21 min**

- Ask how a model with one entry per word would handle a name it had never seen. Smaller pieces let it build unfamiliar words. Some tokens also have special roles, like marking the end of a message.
- Ask whether one token per word would work for a model that handles many languages.

**Source**

- Week 4 Monday, slide 13.

---

## Tokenization continued

<div class="vocab-counts">
  <p><strong>≈375,000</strong> entries in <span lang="zh">《汉语大词典》</span></p>
  <p><strong>500,000+</strong> entries in the <em>Oxford English Dictionary</em></p>
  <p><strong>129,280</strong> tokens shared across languages in DeepSeek V4.1 Flash</p>
</div>

<div class="token-comparison">
  <p><b>4 words</b><span lang="zh">我 / 喜欢 / 吃 / 小笼包</span></p>
  <p class="fragment"><b>5 tokens</b><span lang="zh">我喜欢 / 吃 / 小 / 笼 / 包</span></p>
</div>

Note:
**21–24 min**

- “I like eating xiaolongbao.” Ask how students would divide this sentence into words. The first row shows one natural reading.
- Could the model give every entry in either dictionary its own token? DeepSeek shares one vocabulary across Chinese, English and other languages, as well as punctuation and code.
- Ask for a token count, then press Space. DeepSeek groups 我 and 喜欢 together, but splits 小笼包 into three tokens. Ask whether you could predict the number of tokens just by counting characters.
- The dictionaries use different criteria for entries. Both include phrases, so these figures illustrate scale rather than a total word count for either language. The tokenizer has 128,000 base entries and 1,280 additional distinct IDs. The sentence count excludes chat formatting and special tokens.

**Sources**

- [Guizhou Education University Library, 《汉语大词典》 database](https://lib.gznc.edu.cn/info/1022/2693.htm)
- [Oxford University Press, September 2026 OED update](https://corp.oup.com/news/new-to-the-oxford-english-dictionary-september-2026/)
- [DeepSeek V4.1 Flash tokenizer](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/tokenizer.json). Verified with Hugging Face Tokenizers 0.22.1 using `encode("我喜欢吃小笼包", add_special_tokens=False)`.
