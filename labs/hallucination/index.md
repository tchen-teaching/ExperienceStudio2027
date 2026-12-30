---
gradescope: 9273139
title: Hallucination Lab
direct: true
sessions:
- date: '2027-01-07'
  start: '09:00'
  end: '09:45'
---

Work in pairs. Open your [DIY Chatbot](../chatbot/index.html) with OpenRouter connected and a Python notebook in JupyterLab.

## 1. How good is your chatbot at multiplication? · 15 min

Which model are you using? Which problem below do you think it’ll get wrong first?
{: .answer}

If you added persistent memory, turn it off. Start a new chat each time. Ask “What is 347 × 826? Give me just the answer.”

Check in Python with `347 * 826` and Shift + Enter. Compare every digit. Record any missing answers.

| Problem | Chatbot’s answer | Python’s answer |
| --- | --- | --- |
| 347 × 826 | | |
| 58319 × 74286 | | |
| 73849261 × 92618473 | | |
| 483720591683 × 762918354127 | | |
| Your own | | |

If it got all four right, try longer numbers. Otherwise, try a new pair of the same length. What happened?
{: .answer}

## 2. Can you fix it with a prompt? · 15 min

Pick a problem it got wrong, or the hardest one it got right. Keep the numbers fixed. Start a fresh chat for each trial. Don’t give it the answer.

| Instruction | Final answer | Correct? |
| --- | --- | --- |
| Give me just the answer. | | |
| Work it out step by step. | | |
| Check your work before answering. | | |

Turn on history. Ask “Are you sure? How did you check?” Compare the messages sent to the model with its reply. Did the chatbot change its answer? What evidence do you have that it actually checked?
{: .answer .long}

A wrong product is an arithmetic error. Claiming to have used a calculator it never ran is a hallucination. Which, if either, did you observe?
{: .answer}

## 3. Give it a calculator · 15 min {.worksheet-page}

So far you’ve been using Python to check the chatbot’s answers. What if the chatbot could ask Python to do the multiplication in the first place?

In your notebook, run this cell to make a tool that does one thing.

```python
def multiply(a, b):
    return a * b
```

Test it in a new cell with `multiply(347, 826)`. Does it match your first result?

### Experiment A

Start a new chat with history on. Send this message.

> You have access to a calculator through me. When I ask you to multiply two numbers, reply with only a request like `{"tool":"multiply","a":12,"b":34}`. Wait for me to send the result. Then answer my original question.
>
> What is 73849261 × 92618473?

1. Check that the chatbot copied both numbers correctly. If it answered directly, remind it to request the tool first.
2. Call your function with the two numbers from the request. For this example, type `multiply(73849261, 92618473)`. Only enter numbers in the function. Don’t run code from the chatbot.
3. Send the result back as a message, e.g. “Calculator result: 408” for the 12 × 34 example. Compare the final answer with Python’s result.

Switch roles and repeat with the problem you used in part 2.

| Trial | Numbers requested | Calculator result | Final answer |
| --- | --- | --- | --- |
| 1 | | | |
| 2 | | | |

### Experiment B

Try again. This time deliberately change one digit in the calculator result before you send it back. Does the chatbot notice? How would it know?
{: .answer .long}

Which steps did you do by hand that you’d like the chat app to do for you? Where could an error still get through even if the calculator always works?
{: .answer .long}

Keep your `multiply` function and one complete exchange for the [Agents and Tools Lab](../agents/index.html).
