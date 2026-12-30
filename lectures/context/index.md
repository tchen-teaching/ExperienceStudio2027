---
title: The Context Window
finalized: true
sessions:
- date: '2027-01-06'
  start: '09:00'
  end: '09:30'
---

## The base model

The base model is a **document completer**.

At each call, the output is a list of probabilities for the next token.

---

## Example

> `What is the capital of France?`

\pause

- `The capital of France is Paris.`

\pause

- `The capital of France is Paris. It is the largest city in France and a major center of culture, commerce, finance, industry, and transportation …`

\pause

- `A. Paris B. London C. Brussels D. Geneva`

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

---

## The assistant is a document

When you type into a chat window the model gets text transcript:

```text
<|im_start|>system
You are Qwen, created by Alibaba Cloud. You are a helpful assistant.<|im_end|>
<|im_start|>user
What is the capital of France?<|im_end|>
<|im_start|>assistant
```

\pause

The model continues this document. The product uses the markup to create the chat.

---

## Special tokens

Tokens like `<|im_start|>` and `<|im_end|>` carry specific meaning for the chat interface.

The model learns what they mean during training.

---

## Fine-tuning for instruct

For a chat assistant, we can use transcripts in the chat format with an ideal assistant reply to **fine-tune** the model.

\pause

This calibrates things like:

- How long should the answer be?
- How should it be formatted?
- When should the assistant refuse?

---

## The system prompt

In addition to changing the model itself, we can append on a **system prompt** that primes the model with relevant knowledge and instructions.

This is some text at the beginning of the context window that sets persona, tone, rules, and often knowledge (today’s date, the user’s name, which tools exist).

[Claude’s system prompts](https://docs.anthropic.com/en/release-notes/system-prompts)

---

<div class="transcript">
  <h2>What the user sees</h2>
  <h2>What the model sees</h2>
  <div class="lesson-chat" id="user-view"></div>
<pre><code>&lt;|im_start|&gt;system
You are a helpful assistant.&lt;|im_end|&gt;
\pause
<span>&lt;|im_start|&gt;user
<span data-speaker="user">What is the capital of France?</span>&lt;|im_end|&gt;
&lt;|im_start|&gt;assistant</span>
\pause
<span><span data-speaker="assistant">The capital of France is Paris.</span>&lt;|im_end|&gt;</span>
\pause
<span>&lt;|im_start|&gt;user
<span data-speaker="user">And its population?</span>&lt;|im_end|&gt;
&lt;|im_start|&gt;assistant</span></code></pre>
</div>

---

{.figure}
## The model is stateless

<div class="turn-diagram" aria-label="Inputs and outputs for three consecutive calls">
  <div><b>Turn 1</b><div class="turn-context"><span>System</span><span>You 1</span></div><div class="model">LLM</div><em>Reply 1</em></div>
  \pause
  <div><b>Turn 2</b><div class="turn-context"><span>System</span><span>You 1</span><em>Reply 1</em><span>You 2</span></div><div class="model">LLM</div><em>Reply 2</em></div>
  \pause
  <div><b>Turn 3</b><div class="turn-context"><span>System</span><span>You 1</span><em>Reply 1</em><span>You 2</span><em>Reply 2</em><span>You 3</span></div><div class="model">LLM</div><em>Reply 3</em></div>
</div>

\pause

The chat app includes earlier turns in the next request. The model itself doesn't know anything about your interactions.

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

---

## Mitigating context limitations

**Compacting.** Summarize the context so far and use this as the new context. What might we lose?

**Agents and tools.** Use a new model call to do a self-contained task. Keep only its output in the main conversation.

**Memory.** Save information outside the conversation and bring it back into context as needed.
