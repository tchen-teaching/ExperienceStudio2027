---
gradescope: 9273138
title: Next Token Lab
finalized: true
direct: true
sessions:
- date: '2027-01-05'
  start: '10:00'
  end: '10:45'
---

<div class="notebook-links">
  <span>Notebooks</span>
  <a href="tokenizers.ipynb" download>tokenizers.ipynb</a>
  <a href="qwen-predict.ipynb" download>qwen-predict.ipynb</a>
</div>

## Tokenizers

Open `tokenizers.ipynb` in [Google Colab](https://colab.research.google.com/) (**File → Upload notebook**, default CPU) or in your local Jupyter environment. 
Run the setup cells with **Shift + Enter**. 
If you're using Colab you can use Gemini for help with the code. 
Otherwise use an AI on your device.

### Where would you split it?

Try the GPT-2 example. Change `Paris` to `Pris`. What changed in each of the two lists?

Draw a vertical line directly on each example wherever you think one token ends and the next begins. The symbol `␣` stands for a space.

| Text |
| --- |
| `Shanghai` |
| `␣Shanghai` |
| `I study in Shanghai.` |
| `我在上海学习。` |

### Visualize the tokens

Visualize the tokens for each input. Compare the results with your guesses above.

Briefly describe what you did. What’s easier to see now? Give an example.
{: .answer style="--answer-space: 11mm"}

### Choose three more tokenizers

Follow the notebook instructions to choose three models on [Hugging Face](https://huggingface.co/models?pipeline_tag=text-generation). Include at least one Chinese model, such as Qwen. Write the model names in the blank column headings. Where do you expect the biggest difference from GPT-2? Why?
{: .answer style="--answer-space: 11mm"}

Add the three tokenizers to your visualization. Record the token counts for all four models.

| Text | GPT-2 | | | |
| --- | --- | --- | --- | --- |
| `I study in Shanghai.` | | | | |
| `我在上海学习。` | | | | |
| Your own example | | | | |

How did the results compare with your guesses? If two counts match, did the tokens split in the same places?
{: .answer style="--answer-space: 11mm"}

## Next Token {.worksheet-page .next-token}

Switch who’s at the keyboard. Open `qwen-predict.ipynb` in Colab or locally and run the setup cells. While Qwen loads, write your guess for the next token directly after each prompt. Use `␣` to show any spaces.

### What comes next?

For the second prompt, leave a space after `is`. Treat Freedonia as a made-up country.

| Prompt | Top token | P(top token) |
| --- | --- | --- |
| `The capital of France is` | | |
| `The capital of France is␣` | | |
| `The capital of Freedonia is` | | |

Which prompt gives its most likely token the highest probability? What effect did the space have? If you guessed a whole word, did Qwen treat it as one token?
{: .answer style="--answer-space: 11mm"}

Add the most likely token to one of your prompts. Write down what you expect next before running `show` again. Did you get the answer you expected?
{: .answer style="--answer-space: 11mm"}

### Your own pairs

Choose a partial sentence stating a fact from some domain you are interested in. For example, `The largest mammal is the`. Now replace the subject with something nonsensical or that doesn’t exist. For example, `The largest reptavian is the`.

Ask your partner to predict which prompt will give the top token a higher probability. Try a second pair if you have time.

| Beginning of the sentence | Top token | Probability |
| --- | --- | --- |
| 1a. | | |
| 1b. | | |

Was the model more confident about the next token for the real example? How did your results compare with what you got for France and Freedonia?
{: .answer style="--answer-space: 11mm"}

### Generating text one token at a time

So far we’ve been picking the most likely token ourselves. Run the sampling cell a few times. Did Qwen always pick the most likely token?

### Visualizing the probabilities

Write a loop to do this for you. Display the text as a paragraph with the color intensity of each generated token proportional to its probability. Run this twice with the same prompt and display both paragraphs together. Where do they first differ? How likely were the two tokens Qwen picked there?
{: .answer style="--answer-space: 11mm"}

### Changing one character in the prompt (optional)

Can you get Qwen to write about something completely different by changing one character in the prompt? See if your partner can guess what you changed. How would you check whether the same thing might have happened without changing the prompt?

If you have extra time, try the temperature experiment.
