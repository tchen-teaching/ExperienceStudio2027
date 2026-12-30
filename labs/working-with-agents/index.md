---
title: Working with Agents Lab
direct: true
sessions:
- date: '2027-01-08'
  start: '09:00'
  end: '10:00'
---

Work in pairs. Make a copy of your [DIY Chatbot](../chatbot/index.html) folder and open it in OpenCode.

Suppose you ask an agent to add a feature to your chatbot. It works, but now something that worked yesterday is broken. How would you figure out what happened? How would you get back to yesterday’s version?

## 1. Find your way around · 10 min

Let your partner take the keyboard. Ask OpenCode to trace what happens when you press **Send**. Have it point you to the relevant files and functions without making any changes.

Find the part of the code that decides which messages get passed to the model. How could you check that OpenCode’s explanation is correct?
{: .answer style="--answer-space: 1.5cm"}

## 2. Save a working version · 15 min

Run the chatbot. Try sending two messages and starting a new chat. Make a note of what happens so you can repeat the same test later.

Use OpenCode to help you set up Git in the copy of your project. Ask it to explain what will be included in your first commit. Check the list yourself. Leave out API keys, local settings and installed dependencies.

Make a local commit. Can your partner identify it in the Git log?

## 3. Make a change · 20 min

Choose a small improvement. For example, what happens if you press **Send** twice while you’re waiting for a response? Agree on what you’d like to happen.

Ask the agent for a plan. Which files does it expect to change? Once you agree on the plan, have it make the change and leave it uncommitted.

Look at the changes together using `git diff` and check `git status` for new files. Did the agent change anything you didn’t ask it to? Try the new feature and repeat your earlier test. What did you find?
{: .answer style="--answer-space: 1.5cm"}

## 4. Go back · 15 min

Switch who’s at the keyboard. Commit the change. Ask OpenCode how to undo just that commit using `git revert`. Predict what you’ll see in the app and in the Git log. Try it and check both.

Can you get the feature back without asking the agent to write it again?
{: .answer style="--answer-space: 1.5cm"}

Keep a working version of your chatbot for the [Agents and Tools Lab](../agents/index.html).
