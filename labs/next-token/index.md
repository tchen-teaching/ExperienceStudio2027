---
gradescope: 9273138
title: Next Token Lab
direct: true
sessions:
- date: '2027-01-05'
  start: '10:00'
  end: '10:45'
---

<a class="lab-download" href="qwen.ipynb" download>Download the Qwen notebook ↓</a>

## 0. Set up · 10 min

Work in pairs. Open `qwen.ipynb` in JupyterLab on your laptop. Use a Python 3.11 or 3.12 kernel. Run each cell with Shift + Enter. The first time you load Qwen, it downloads about 1 GB. No API key is needed.

If you have [uv](https://docs.astral.sh/uv/) and need JupyterLab, open a terminal in the folder with the notebook and run this command. Leave the terminal open.

`uv run --no-project --python 3.12 --with jupyterlab --with "torch>=2.6" --with "transformers>=4.51,<6" jupyter lab qwen.ipynb`

While you wait, guess how many tokens each example below will take. Put a vertical line where you think each token ends. Use ␣ for a space.

## 1. Tokens · 15 min

| Text | Your guess | Qwen’s tokens |
| --- | --- | --- |
| Shanghai | | |
| ␣Shanghai | | |
| I study in Shanghai. | | |
| 我在上海学习。 | | |

Change one thing about a sentence. Can you change the number of tokens without changing the number of words? Write down both versions.
{: .answer .long}

## 2. What comes next? · 15 min

Guess the single most likely next token before running each prompt. For the second one, leave the space after “is”. Treat Freedonia as a made-up country.

| Prompt | Your guess | Top token | Probability |
| --- | --- | --- | --- |
| The capital of France is | | | |
| The capital of France is␣ | | | |
| The capital of Freedonia is | | | |

Which distribution is most peaked? Is the top token right? Why do you think the probabilities are different?
{: .answer .long}

## 3. Your own pairs · 5 min {.worksheet-page}

Choose a partial sentence stating a fact from some domain you are interested in. For example, “The largest mammal is the”. Now replace the subject with something nonsensical or that doesn’t exist. For example, “The largest reptavian is the”. Try a second pair if you have time.

| Beginning of the sentence | Top token | Probability |
| --- | --- | --- |
| 1a. | | |
| 1b. | | |
| 2a. | | |
| 2b. | | |

What is the general outcome? Are there patterns you noticed? Anything unexpected?
{: .answer}

## 4. Predict, sample, append, repeat · Optional

Choose one of your prompts. Run the prompt cell once, then run the sampling cell three times. Write down the text **before** each step. Include the spaces.

| Text so far | Most likely | Sampled | P(sampled) |
| --- | --- | --- | --- |
| 1. | | | |
| 2. | | | |
| 3. | | | |

If you ran the prompt cell again before every step, what would you be sampling?
{: .answer}

## 5. Temperature · Optional

Draw 100 first tokens at each temperature for “My favorite number is”. Count how many distinct tokens you get. Repeat the experiment.

| Temperature | Distinct, run 1 | Distinct, run 2 | Top token, predicted % vs. observed % |
| --- | --- | --- | --- |
| 0.5 | | | |
| 1.0 | | | |
| 1.5 | | | |

What was the most common first token? Did that tell you Qwen’s favorite number? Explain what you’d need to do next.
{: .answer}
