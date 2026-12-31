---
title: Voice and Taste
kind: activity
direct: true
sessions:
- date: '2027-01-13'
  start: '11:00'
  end: '12:00'
---

## 1. How much would you expect an LLM to change?

If I ask an LLM to fix the grammar in an email and there aren’t any grammatical errors, what should it do?

Work with a partner. Pick a language you’re both comfortable writing in.

### Write a message to your group

Suppose you’re working on the children’s library project. You’ve gotten the ISBN scanner to work for 8 of the 10 books you tried. You think you can figure out what’s going on with the other two by Friday, but you’re not sure.

Write a message to the rest of your group letting them know how things are going. Include the information above. Write it the way you’d actually send it, without using an LLM.
{: .answer style="--answer-space: 2cm"}

Compare what you wrote with your partner. You had exactly the same information to convey. Is there anything your partner wrote that you wouldn’t have said that way?
{: .answer style="--answer-space: 1.5cm"}

### Have the LLM edit what you wrote

Use the same model as your partner. Try both prompts in new chats, each time pasting in your original message.

1. Fix any grammatical errors in this message.
2. Can you improve this message?

Did the LLM change anything besides the grammar in the first case? In particular, read all three messages as if you were the person in charge of Friday’s demo. Based on each message, would you plan on using the scanner?
{: .answer style="--answer-space: 1.5cm"}

Compare the two “improved” messages. Do they sound any more alike than the originals did? Go back to something you and your partner phrased differently. What did the LLM do in each case?
{: .answer style="--answer-space: 1.5cm"}

### What did you mean by “improve”?

Pick one of the edits the LLM made. Decide individually whether you’d keep it and then compare with your partner. If you disagree, what does one of you like about the edit that the other doesn’t?
{: .answer style="--answer-space: 1.5cm"}

For more on this see [Abdulhai et al., How LLMs Distort Our Written Language](https://arxiv.org/abs/2603.18161).

## 2. Can you get the LLM to write like you? {.worksheet-page}

If you’re going to spend more time rewriting the LLM’s output than it would have taken you to write the message yourself, what’s the point of using it?

Recall the `AGENTS.md` file you made in the [OpenCode Lab](../opencode/index.html). Let’s see if we can use this to cut down on the amount of rewriting we have to do.

### First try it without any instructions about your writing

Each of you should open a new empty folder in OpenCode. Try the following prompt twice, using a new session each time. Feel free to translate it.

> Write a short message to my project group. I can’t make our meeting at 3 tomorrow. I’m free after 4. If that doesn’t work for everyone I’ll send my slides ahead of time.

Save the prompt and both responses somewhere outside the folder. What, if anything, would you change in each message before sending it?
{: .answer style="--answer-space: 1.5cm"}

### Make your own AGENTS.md

Find a few short messages you’ve written to classmates. Only use your own writing and leave out names and anything private. You can also write a few examples now. Leave out the meeting example so we can use it to test the instructions later.

In a new chat, give the LLM your examples and ask it to write instructions for another LLM to write messages the way you do. Ask it to point out where in your examples it got each idea.

Suppose you apologized in all three messages. Is this something you do a lot or did you just happen to pick three examples where you were late? Which things do you actually want the LLM to imitate?

Edit the instructions and save them in a file called `AGENTS.md` in the folder you made. Write down one of your instructions and an example of what you mean by it.
{: .answer style="--answer-space: 2cm"}

### Did it help?

Try the exact same meeting prompt twice more in the same folder. Use the same model and start a new session each time. Compare the four messages. Which sounds the most like you? Is that the one you’d have to edit the least before sending?
{: .answer style="--answer-space: 2cm"}

Recall that even with the same prompt we can get different outputs. Are the differences you see with and without `AGENTS.md` any bigger than the differences between the two runs in each case?

Pick something you still had to edit (or an edit you disagreed about in part 1). Show the LLM both versions of the sentence and explain which you prefer and why. Ask it to help you revise `AGENTS.md`.

Start a new session and try it on a different message you might actually need to write. Show your partner the instruction you changed and what the LLM did with it. Would you keep the instruction?
{: .answer style="--answer-space: 2cm"}
