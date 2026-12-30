---
gradescope: 9273135
title: OpenCode Lab
finalized: true
direct: true
sessions:
- date: '2027-01-04'
  start: '14:30'
  end: '15:30'
---

## 1. Set up OpenCode

Download and install the desktop app: <https://opencode.ai/>.

Connect to OpenRouter via the API token that was provided to you. Set the default model to DeepSeek V4.1 Flash, which is a very cheap and reasonably capable model.

Create a folder called `Lab 1`.
Open a new session and click the dropdown on the bottom left below the chat. Click add a project and select the `Lab 1` folder.
Set the model to DeepSeek Flash.

## 2. Summarization Experiments

Find a website article about something recent. For instance a news article or a product review. The article should be pretty long (at least a few pages if you print it).

### Experiment A
1. Open a new session. Make sure the model is DeepSeek Flash. Type
`Summarize this article: URL` and hit enter. Repeat this 3+ times using a new window each time.
1. Look at the outputs. What are the similarities across chats? What are the differences? Is it similar for your partner? How much does the output vary? Is there stuff included in one that isn't included in another? Discuss with your partner what advantages and disadvantages of the outputs not being exactly repeatable might be.

### Experiment B
1. Choose something about how the chat responds that you want to change. For example, that the output is in a certain language, that the tone is warmer, that the output is very terse and direct, that it speaks like a pirate, that it formats the output like a transcript of a podcast, etc.
1. Modify the prompt, and then repeat again 3 times. Briefly describe the outputs.

### Experiment C (AGENTS.md)
1. Make a new markdown file `AGENTS.md` in the `Lab 1` folder. In this file, add instructions about how it should respond, using the same instructions you added to the prompt in Experiment B.
1. Try the original prompt from Experiment A again 3 times, using a new session each time.
    - How do the outputs compare to those from Experiments A/B?

1. Ask the LLM to tell you about what `AGENTS.md` does.
    - When might you prefer to put something in `AGENTS.md` vs using the chat?


### Experiment D (skills) {.worksheet-page}

1. Open a chat and type `@skill-creator` and then press tab or enter to select this skill.
Then type `make a new skill for this project called summarize, but leave it a template for me to fill in`.
Now go to the project folder and look for a file `.opencode/skills/summarize/SKILL.md`. You may need to show hidden folders (Command + Shift + .).
    - Fill this file in with instructions for how you want to receive summaries. You can do this manually or use the LLM to help you fill it in. For the sake of the exercise, it can help to make some specific or funny instructions that will be more visible.
1. Open a new chat and type `@summarize`. You should see the skill you just created show up. Select it and then ask it to summarize your article.


1. Discuss with your partner how you think agents files and skills files differ in their aims; i.e. when might you use one over the other? What are a few skills you might imagine would be useful for your own use cases?

### Experiment E (optional) · Teach another pair

Choose an OpenCode feature you haven’t tried yet (e.g. model switching, context compaction, subagents, permissions, custom commands or MCP servers).

1. Look it up in the [OpenCode documentation](https://opencode.ai/docs/), perhaps using the LLM to help you do this. 
What does it do? 
What would you expect to change if you used it with your article?
1. Come up with a small experiment or demo to test the feature.
1. Give another pair a one-minute demonstration. Explain the feature in your own words, show what changed (or stayed the same), and describe when you’d use it in your own project.
