---
title: The Context Window
sessions:
- date: '2027-01-06'
  start: '09:00'
  end: '09:30'
opening: |
  **30 minutes**

  Yesterday we stopped at a distribution over the next token. How do we go from a base model to the stuff people actually use?

  **Sources**

  - 5M, slides 2–7 and 10–16.
  - 6M, slides 6–9 and 17.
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
  <div>Absolutely! Tell me what you have, and I’ll come up with a few ideas.</div>
  <div class="questioner">I have chicken thighs, broccoli, carrots, garlic, and a lime, plus all my pantry staples.</div>
  <div>Perfect! You’ve got everything you need for a flavorful Garlic Lime Chicken Stir‑Fry.</div>
</div>


Note:
**4–5 min**

- Some of this is formatting. The app handles text or speech input and displays the replies.
- We also need to make the responses “chat-like”. Why does the assistant ask what’s in the fridge instead of continuing to write the user’s side of the conversation?

**Source**

- 5M, slide 10. Shortened from the original chat. The exchange plays automatically. Use the control beneath the chat to pause or replay it.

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

## Fine-tuning for instruct

For a chat assistant, we can use transcripts in the chat format with an ideal assistant reply to **fine-tune** the model.

This calibrates things like: How long should the answer be? How should it be formatted? When should the assistant refuse?
{: .fragment}

Note:
**10–11 min**

- In the example from 5M, the training loss is computed on the assistant’s tokens.
- The model may learn to give confident, complete replies even when it doesn’t “know”. Ask what an example of a good uncertain reply would look like.

**Source**

- 5M, slides 13–14.

---

## The system prompt

In addition to changing the model itself, we can append on a “system prompt” that primes the model with relevant knowledge and instructions.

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

<div class="transcript">
  <h2>What the user sees</h2>
  <h2>What the model sees</h2>
  <div class="lesson-chat" id="user-view"></div>
<pre><code>&lt;|im_start|&gt;system
You are a helpful assistant.&lt;|im_end|&gt;
<span class="fragment">&lt;|im_start|&gt;user
<span data-speaker="user">What is the capital of France?</span>&lt;|im_end|&gt;
&lt;|im_start|&gt;assistant
</span><span class="fragment"><span data-speaker="assistant">The capital of France is Paris.</span>&lt;|im_end|&gt;
</span><span class="fragment">&lt;|im_start|&gt;user
<span data-speaker="user">And its population?</span>&lt;|im_end|&gt;
&lt;|im_start|&gt;assistant</span></code></pre>
</div>

Note:
**15–17 min**

- Advance once for the question, once for the reply and once for the follow-up. Ask what “its” refers to.
- What would “its” mean without the first exchange? Could the user still mean France instead of Paris?

**Source**

- 6M, slide 7.

---

{.figure}
## The model is stateless

<div class="turn-diagram" aria-label="Inputs and outputs for three consecutive calls">
  <div><b>Turn 1</b><div class="turn-context"><span>System</span><span>You 1</span></div><div class="model">LLM</div><em>Reply 1</em></div>
  <div class="fragment"><b>Turn 2</b><div class="turn-context"><span>System</span><span>You 1</span><em>Reply 1</em><span>You 2</span></div><div class="model">LLM</div><em>Reply 2</em></div>
  <div class="fragment"><b>Turn 3</b><div class="turn-context"><span>System</span><span>You 1</span><em>Reply 1</em><span>You 2</span><em>Reply 2</em><span>You 3</span></div><div class="model">LLM</div><em>Reply 3</em></div>
</div>

The chat app includes earlier turns in the next request. The model itself doesn't know anything about your interactions.

Note:
**17–18 min**

- Trace “you 1” across all three rows. Ask students to find “reply 1” in the third row. Who kept it between calls?
- This shows the logical input. Implementations can cache work for earlier tokens. An app can also omit or summarize old messages.

**Source**

- 6M, slide 8. Press Space to add each turn.

---

{.figure}
## The context

The **context** consists of everything that gets passed into the model.

Some modern LLMs have context windows of about 1 million tokens.

<div class="context-budget">
  <div>
    <b>Example session · 200,000 tokens</b>
    <div class="token-dots" aria-hidden="true"></div>
    <div class="dot-caption">Each dot represents 1,000 tokens.</div>
  </div>
  <div class="token-key">
    <div style="--dot: var(--ink)">System prompt <span>3,000</span></div>
    <div style="--dot: var(--red)">Project instructions <span>2,000</span></div>
    <div style="--dot: #9460ae">Tool definitions <span>8,000</span></div>
    <div style="--dot: #158374">Your messages and replies <span>45,000</span></div>
    <div style="--dot: var(--blue)">Files and tool results <span>110,000</span></div>
    <div style="--dot: #d3dcec">Available <span>32,000</span></div>
  </div>
</div>

Note:
**18–19 min**

- These are rounded example counts for a long coding session. The proportions depend on the conversation, the tools enabled and how much material they return.
- Ask what happens when the assistant reads a long file. The request to read it might take a few tokens. The text returned could take thousands.

**Sources**

- [GPT-4.1 context window](https://developers.openai.com/api/docs/models/compare?model=gpt-4.1)
- [Project instructions](https://opencode.ai/docs/rules/) and [tools](https://opencode.ai/docs/tools/)

---

## Mitigating context limitations

**Compacting.** Summarize the context so far and use this as the new context. What might we lose?

**Agents and tools.** Use a new model call to do a self-contained task. Keep only its output in the main conversation.

**Memory.** Save information outside the conversation and bring it back into context as needed.

Note:
**19–21 min**

- Which of these approaches would you use if the chat were about to run out of space? Start with compacting.

**Source**

- 6M, slide 17.
