---
gradescope: 9273141
title: DIY Chatbot Lab
direct: true
sessions:
- date: '2027-01-06'
  start: '09:30'
  end: '11:00'
---

Today you’ll build a chatbot that runs on your laptop. 
You should use an AI tool (e.g. OpenCode) to help you write the code.
These tools could just do everything.
For the sake of learning, we'll break things down into smaller pieces, and use the AI tool only for concrete tasks that you specify ahead of time and conceptually understand.


## 1. Think about the logic

Most web apps can be broken down into the **front end** (the part the user interacts with on their device) and the **back end** (the program that runs most of the logic).
During development we can run the back end on the same computer as the front end and access it via `localhost` (`127.0.0.1`). 
For use, the back end would be deployed on a web server that can be accessed from the internet.
We will cover some basics of web servers next week.

### LLM base-model calls

You’ll use the [OpenRouter API](https://openrouter.ai/docs/api_reference/overview) to make calls to a model of your choice. The rest of the stuff is all the infrastructure to make the base model (next token predictor) into a useful AI chatbot.

Recall that the model is **stateless**; that is, the output depends only on the input.

{: .answer style="--answer-space: 2.5cm"}

### User interface

At a minimum, you’ll need a place to type and send a message and a way to see past messages.
Sketch what you’d like your chatbot to look like. 
Are you designing it for a laptop or a phone? 

{: .answer style="--answer-space: 8cm"}

### Back end

When the user presses send, what does the frontend send to the backend? 
What does it do once it receives the message?
What does it send to the openrouter API?
What does openrouter return?
What does the backend send to the frontend?

[Draw the diagram here and the student will just annotate the edges or sth]

{: .answer style="--answer-space: 4cm"}


What should happen when you first load the page?
Remember the frontend doesn't have any storage.

{: .answer style="--answer-space: 4cm"}

## 2. Build the back end {.worksheet-page}

Create an empty folder and open it in OpenCode. 
You can use Python for the back end. [What thing?]

### Make one API call

Start by getting familiar with the openrouter API.
You don't need to understand the exact details of how to use the API, but you should understand what calls are available (what goes in and what comes out).

Use an AI tool (e.g. OpenCode) to help you write a small program that takes a message you type in the terminal, sends it to OpenRouter and prints the response. 
Have it prompt you for your API key with the input hidden. 
Keep your key out of the code, the browser, and your conversations with OpenCode.

{: .answer style="--answer-space: 2cm"}

### Make the back end accessible to the front end

Go back to your diagram. Write down an example of what you expect to receive from the front end and what you’ll send back. How much of the response from OpenRouter does the front end actually need?
{: .answer style="--answer-space: 2cm"}

Give OpenCode your example. Ask it to help you turn your program into a local web server. Have it show you how to send your example to the server from a second terminal. Did you get back what you expected?

## 3. Build the front end

Use an AI tool to implement your vision for the frontend, and connect it to the backend.

Does it save your chat if you refresh the page? 


## If you have extra time

- Allow the user to change models from the front end
- allow multiple independent chats
- Let the user change the tone of the responses system-wide
- Build a compaction option to compress long chats
- Try to set up an actual webserver (e.g. Vercel, Tencent Cloud, AWS, etc.). This may be kind of time-consuming so it may be better for after class.
