---
title: Context and Memory
opening: |
  **30 minutes**

  Yesterday we stopped at a distribution over the next token. How do we go from a base model to the stuff people actually use?

  **Sources**

  - 5M, slides 2–7 and 10–16.
  - 6M, slides 6–17.
---

## The base model

The base model is a **document completer**.

At each call, the output is a list of probabilities for the next token.

Note:
**0–2 min**

- Go back to yesterday’s example. What did we append to the text after each call? What went into the next call?
- We can reweight the probabilities, e.g. using temperature. A program can also stop generation when it reaches a length limit.

**Source**

- 5M, slides 2–3.

---

## Example

> What is the capital of France?

The capital of France is Paris.
{: .fragment}

The capital of France is Paris. It is the largest city in France and a major center of culture, commerce, finance, industry, and transportation …
{: .fragment}

A. Paris &emsp; B. London &emsp; C. Brussels &emsp; D. Geneva
{: .fragment}

Note:
**2–4 min**

- Take a few suggestions before showing each continuation. What sort of document might the last one come from?
- All three make sense as continuations. Which one would you want if you typed the question into a chat window?
- What are some other issues that a base model trained on internet text, books, etc., may demonstrate?

**Source**

- 5M, slides 4–5.

---

{.split}
## The assistant

Most people interact with LLMs via a chat interface.
You can ask questions, chat with it, etc.

Given a base model, how do we get the chat assistant?

<div class="lesson-chat">
  <div class="questioner">Can you help me figure out dinner tonight? I only want to use what’s in my fridge.</div>
  <div class="fragment">Absolutely! Tell me what you have, and I’ll come up with a few ideas.</div>
  <div class="fragment questioner">I have chicken thighs, broccoli, carrots, garlic, and a lime, plus all my pantry staples.</div>
  <div class="fragment">Perfect! You’ve got everything you need for a flavorful Garlic Lime Chicken Stir‑Fry.</div>
</div>


Note:
**4–5 min**

- Some of this is formatting. The app handles text or speech input and displays the replies.
- We also need to make the responses “chat-like”. Why does the assistant ask what’s in the fridge instead of continuing to write the user’s side of the conversation?

**Source**

- 5M, slide 10. Shortened from the original chat. Press Space for each message.

---

## The assistant is a document

What the model sees when you type into a chat window (Qwen2.5)

```text
<|im_start|>system
You are Qwen, created by Alibaba Cloud. You are a helpful assistant.<|im_end|>
<|im_start|>user
What is the capital of France?<|im_end|>
<|im_start|>assistant
```

The model continues this document. The product uses the markup to create the chat.
{: .fragment}

Note:
**7–9 min**

- Ask which words the user typed. Who supplied the rest? Where does the model begin generating?
- This chat template is a fixed text format. Different model families use different formats.

**Source**

- 5M, slide 11. Qwen2.5 template example.

---

## Special tokens

Tokens like `<|im_start|>` and `<|im_end|>` carry specific meaning for the chat interface.

The model learns what they mean during training.

Note:
**9–10 min**

- The tokenizer recognizes these special strings. The training examples show the model what tends to follow them.
- Ask what would happen if the examples contained only multiple-choice quizzes.

**Source**

- 5M, slides 12–13.

---

## What does fine-tuning teach?

For a chat assistant, we can use transcripts in the chat format with an ideal assistant reply.

How long should the answer be? How should it be formatted? When should the assistant refuse?

What if every reply in the fine-tuning data is confident and complete?
{: .fragment}

Note:
**10–11 min**

- In the example from 5M, the training loss is computed on the assistant’s tokens.
- The model may learn to give confident, complete replies even when it doesn’t “know”. Ask what an example of a good uncertain reply would look like.

**Source**

- 5M, slides 13–14.

---

## The system prompt

Many chatbots and other tools start with a “system prompt”.

This is some text at the beginning of the context window that sets persona, tone, rules, and often knowledge (today’s date, the user’s name, which tools exist).

[Claude’s system prompts](https://docs.anthropic.com/en/release-notes/system-prompts)

Note:
**11–13 min**

- Return to “You are Qwen … You are a helpful assistant.” What would you change to give the assistant a different persona?
- In the original lab, groups wrote a hidden system prompt and another group had ten questions to infer it. Which would be easier to detect, a persona or a single forbidden topic?
- Relate this to the instructions students put in AGENTS.md on Monday. Ask whether typing a new instruction changes the trained parameters.

**Source**

- 5M, slides 15–17.

---

## What the model actually reads

<div class="transcript">
<pre><code>&lt;|im_start|&gt;system
You are a helpful assistant.&lt;|im_end|&gt;
<span id="turn-one">&lt;|im_start|&gt;user
What is the capital of France?&lt;|im_end|&gt;
&lt;|im_start|&gt;assistant
The capital of France is Paris.&lt;|im_end|&gt;
</span>&lt;|im_start|&gt;user
And <strong>its</strong> population?&lt;|im_end|&gt;
&lt;|im_start|&gt;assistant</code></pre>
<div class="actions"><button id="toggle-history" aria-controls="turn-one" aria-expanded="true">Hide first turn</button></div>
</div>

Note:
**15–17 min**

- The chat template from a few slides ago. One long document. Ask what “its” refers to.
- Hide the first turn. What does the model have to work with now? Bring the first turn back. Could the user still mean France instead of Paris?

**Source**

- 6M, slide 7.

---

{.figure}
## The model is stateless

<div class="turn-diagram" aria-label="Inputs and outputs for three consecutive calls">
  <div><b>Turn 1</b><span>System</span><span>You 1</span><i>LLM</i><em>Reply 1</em></div>
  <div class="fragment"><b>Turn 2</b><span>System</span><span>You 1</span><em>Reply 1</em><span>You 2</span><i>LLM</i><em>Reply 2</em></div>
  <div class="fragment"><b>Turn 3</b><span>System</span><span>You 1</span><em>Reply 1</em><span>You 2</span><em>Reply 2</em><span>You 3</span><i>LLM</i><em>Reply 3</em></div>
</div>

The chat app includes earlier turns in the next request.

Note:
**17–19 min**

- Trace “you 1” across all three rows. Ask students to find “reply 1” in the third row. Who kept it between calls?
- This shows the logical input. Implementations can cache work for earlier tokens. An app can also omit or summarize old messages.

**Source**

- 6M, slide 8. Press Space to add each turn.

---

{.split}
## How big is the window?

The **context window** limits how many tokens the model can work with at once.

In English, roughly 1.3 tokens per word, depending on the model.

Chinese, code, numbers? Different rates.

<div class="window-demo">
  <label for="used-tokens">Context used</label>
  <output for="used-tokens" id="percent-used"></output>
  <input id="used-tokens" type="range" min="0" max="200000" value="168600" step="100">
  <div id="token-usage"></div>
  <div id="remaining"></div>
  <button type="button" id="reset-window">Reset</button>
</div>

Note:
**19–20 min**

- Ask how many tokens will fit if we add a document. Try dragging the slider. Reset returns to the original example with 31,400 tokens left.
- Recall yesterday’s Chinese tokenization example. Why can’t we quote a universal page count?

**Source**

- 6M, slide 9, context meter values and English rule of thumb.

---

## Why is there a limit?

**Compute.** In full causal attention, each token can attend to every earlier token.

If we double the number of tokens, roughly how many times as many pairs are there?

**About four times as many.**
{: .fragment}

**Memory.** The model can keep earlier keys and values in a “KV cache” so it doesn’t have to recompute them.
{: .fragment}

Note:
**20–21 min**

- Count earlier-token pairs for a short sequence. The total is n(n−1)/2. Doubling n gives roughly four times the pairs for a full pass.
- The cache grows as we add tokens. Distinguish a cache used to speed up computation from saved memories between chats.

**Source**

- 6M, slide 10.

---

{.figure}
## Does the quality change?

> “Does ChatGPT quietly get worse in long conversations for you too?”

<small>Question from a user on r/ChatGPT</small>

How would you test this?

Note:
**21–22 min**

- This is a user report. What would we hold fixed? Can we change the length of the input while asking exactly the same question?

**Source**

- 6M, slide 11. Question from the r/ChatGPT post shown in the original screenshot.

---

{.figure}
## Needle in a haystack

The standard test: hide one fact in a long text, then ask for it.

![Needle retrieval results for Claude 2.1 by context length and depth in the text](images/needle.png)
{: .wide .heatmap}

Note:
**22–24 min**

- Click the plot to enlarge it. Read a column of the plot. The length stays fixed while the position of the fact changes. Now read a row. Green indicates better retrieval.
- Ask why a question that repeats the exact words in the hidden passage might make the task easier. What if we hide several facts?
- RULER tested harder variants such as tracing and aggregation. Only about half of the models met the authors’ performance criterion at 32K tokens.

**Sources**

- 6M, slides 12–13. [Greg Kamradt, Needle in a Haystack](https://github.com/gkamradt/LLMTest_NeedleInAHaystack).
- [Hsieh et al., RULER, 2024](https://arxiv.org/abs/2404.06654).

---

{.split}
## Lost in the middle

Give the model 20 documents. One has the answer. Move it around.

Best at the start, good at the end, worst in the middle.

<small>Illustration of the GPT-3.5 example in Liu et al. (2024)</small>

<div class="position-demo">
  <svg viewBox="0 0 540 320" role="img" aria-label="Schematic. Accuracy drops toward the middle and rises again near the end.">
    <text x="18" y="28">Accuracy</text>
    <path d="M20 48V277H520" stroke="#9aabc7" stroke-width="2" fill="none"/>
    <path d="M20 212H520" stroke="#54617a" stroke-width="2" stroke-dasharray="7 6"/>
    <text x="270" y="198" text-anchor="middle">No documents</text>
    <path id="accuracy-curve" d="M20 56 Q270 420 520 82" fill="none" stroke="#4e81ee" stroke-width="6"/>
    <path id="doc-guide" stroke="#d32f4e" stroke-width="2"/>
    <circle id="doc-point" r="10" fill="#d32f4e"/>
    <text x="20" y="309">First</text><text x="270" y="309" text-anchor="middle">Middle</text><text x="520" y="309" text-anchor="end">Last</text>
  </svg>
  <input aria-label="Position of the document with the answer" type="range" id="doc-position" min="1" max="20" value="1">
  <output for="doc-position"></output>
</div>

Note:
**24–25 min**

- Drag the document from the start to the end. Point to the dashed baseline. In the middle, GPT-3.5 did worse than with no documents at all in this example.
- The curve is schematic. The result depends on the model and task. Ask why including more documents might make the answer harder to find.

**Sources**

- 6M, slide 14. Redrawn schematic with a qualitative vertical axis.
- [Liu et al., Lost in the Middle, 2024](https://aclanthology.org/2024.tacl-1.9/).

---

## Harder needles

> Actually, Yuki lives next to the Semper Opera House.

Which character has been to Dresden?

The Semper Opera House is in Dresden.
{: .fragment}

Real questions rarely repeat the words of the passage that answers them.
{: .fragment}

Note:
**25–26 min**

- Ask what extra knowledge someone needs to connect the question with Yuki. Then reveal the location. How would the task change if the question mentioned the opera house directly?
- In NoLiMa, GPT-4o’s score dropped from 99.3% on short inputs to 69.7% at 32K tokens.

**Sources**

- 6M, slide 15.
- [Modarressi et al., NoLiMa, 2025](https://arxiv.org/abs/2502.05167).

---

## Context rot

What if we ask the same questions twice?

- Once with about 300 tokens of relevant text.
- Once with about 113,000 tokens of full chat history.

In Chroma’s experiment, every model they tested did better with the focused context.
{: .fragment}

Note:
**26–27 min**

- Ask for a prediction before revealing the result. The longer version still contained the relevant information. What else did the model have to sort through?
- Distractors are plausible near-misses. Ask for an example of something from an earlier turn that could distract the model later.

**Sources**

- 6M, slide 16.
- [Hong, Troynikov and Huber, Context Rot, 2025](https://www.trychroma.com/research/context-rot).

---

## Mitigating context limitations

**Compacting.** Summarize the context so far and use this as the new context. What might we lose?

**Agents and tools.** Use a new model call to do a self-contained task. Keep only its output in the main conversation.

**Memory.** Save information outside the conversation and bring it back into context as needed.

Note:
**27–30 min**

- Think about a PDF converted to text earlier in a long conversation. What would you keep? When would you want the original back?
- If you save a fact for tomorrow, what has to happen before it can affect the next prediction?
- Return to the first transcript. Ask a student to describe what the app would have to add for “And its population?” to make sense in a new chat.

**Source**

- 6M, slide 17.
