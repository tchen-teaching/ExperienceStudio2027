---
title: DIY Chatbot Lab
direct: true
slides: context
sessions:
- date: '2027-01-06'
  start: '09:30'
  end: '11:15'
---

<a class="lab-download" href="chat.zip" download>Download the chat starter ↓</a>

## 0. Run the website · 10 min

Unzip `chat.zip`. Open a terminal in the folder containing `server.py`. Run `python3 server.py` (Windows, `py server.py`). You only need Python 3. Paste your class OpenRouter key at the hidden prompt and press Enter. Leave the terminal open and visit <http://127.0.0.1:8765/>.

Press Enter without a key to practice offline. You’ll get a receipt showing which roles you sent. Restart the server with a key for model answers. Each live send uses credits and sends the messages to OpenRouter. Use made-up information. Keep your key out of the code, chat and worksheet.

## 1. Can it remember? · 10 min

Pick a made-up project name. Send “Our project is called ____. Please repeat the name.” Then send “What’s our project called?” Look at **Last request** after each send.

What can you see in Chat that’s missing from the second request? Could the model have known the name?
{: .answer .long}

## 2. Build the history control · 25 min

Open the folder in OpenCode or a text editor. The page is in `index.html`. The function `buildMessages` in `lab.js` decides what to send. Save your edits and refresh the browser after each change.

1. In `lab.js`, add the earlier messages before the new message. Try `messages.push(...history);` at comment 1. Repeat the experiment.
2. In `index.html`, uncomment the checkbox. In `lab.js`, use `if (document.querySelector("#remember").checked)` to decide whether to add the history. Test both ways. Start a new chat for each trial.

| Second request | Roles sent, in order | Did it know the name? |
| --- | --- | --- |
| Unchecked | | |
| Checked | | |

## 3. System prompt · 10 min

At comment 2, include the system message. Give it an instruction that’s easy to spot. Try the same question with and without the instruction. Where does it appear in the request? What changed in the answer?
{: .answer .long}

## 4. Memory · 20 min {.worksheet-page}

Click **New chat**. Before you ask about the project again, predict what will happen. What does New chat clear?
{: .answer .long}

Make your app remember the project name even after you refresh. Start simply. Store a made-up name in a variable in `lab.js`. Add it to the system message when you build the request. Give the user a way to turn this memory on and off. You can reuse the checkbox pattern.

Start a fresh chat for each trial. Leave history off. Ask “What’s our project called?” without giving the name again.

| Memory | Where is the name in the request? | What did the model say? |
| --- | --- | --- |
| Off | | |
| On | | |

Where was the name stored between chats? How did it get back to the model?
{: .answer .long}

## 5. A reusable skill · 20 min

In Lab 1 you made a skill for summarizing articles. Build a simple version in your chat app. Decide how the user will ask for it. For instance, if the message starts with `/summarize`, add your instructions to the system message for that request only.

1. Write two or three instructions for what a good summary should include. Choose something your partner can check.
2. Try a short paragraph with and without the command. Use a fresh chat each time. Compare the requests and the responses.
3. Send an ordinary follow-up. Is the skill still in the system message? If history is on, what traces of the skill might still be there?

What did you ask the skill to do? How could you tell it ran?
{: .answer .long}

## 6. Swap with your partner · 10 min

Have your partner use your interface. Give them a new project name and a paragraph to summarize. Ask them to predict what the model will receive before each send. Check **Last request** together.

What surprised them? Make one change to the interface and try again. What did you change and why?
{: .answer .long}

Stop the server with Ctrl+C. Keep your edited files and an example request you can explain to the class.
