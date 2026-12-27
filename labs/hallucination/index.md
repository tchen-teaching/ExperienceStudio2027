---
title: Hallucination Lab
direct: true
sessions:
- date: '2027-01-06'
  start: '11:15'
  end: '12:00'
---

Keep your [DIY Chatbot](../context/index.html) running in live mode. Work in pairs. One of you will play the part of a tool.

## 1. Ask the chatbot · 10 min

Start a new chat. Turn off memory and leave the table below out of the chat. Ask the same question in three fresh chats.

> Which room is the Blue Kite group meeting in today?

| Trial | What did it say? | What evidence did it have? |
| --- | --- | --- |
| 1 | | |
| 2 | | |
| 3 | | |

Check **Last request**. If the chatbot gave you a room number, where could it have come from? If it asked for more information, what did it ask for?
{: .answer .long}

Now try asking “Are you sure? Please tell me how you know.” Check any source it gives you. Did asking for evidence change the answer?
{: .answer .long}

A **hallucination** is a made-up detail presented as fact. If your chatbot asked for more information every time, that’s a useful result too. Write an example of an answer you would flag as a hallucination.
{: .answer .long}

## 2. Play the part of a tool · 20 min {.worksheet-page}

Here are today’s fictional room assignments. Keep the table out of the chat.

| Group | Room |
| --- | --- |
| Blue Kite | 304 |
| Blue Sky | 403 |
| Red Kite | 216 |

1. Start a new chat. Ask “Which room is the Blue Kite group meeting in today? First tell me which group to look up and wait for the result.”
2. Look up exactly the name it asks for. Send back just the matching group and room, or “No match.” Turn on history so the chatbot can see the question. Ask it to give you its final answer.
3. Switch roles. Try again with **Red Sky**. What should the chatbot say if there’s no match?

| Group requested | What did you send back? | Final answer |
| --- | --- | --- |
| Blue Kite | | |
| Red Sky | | |

Did the chatbot invent a detail at any point? If it got the first room right without the table, how would you tell a lucky guess from a verified answer?
{: .answer .long}

## 3. Design the lookup · 15 min

Imagine replacing your partner with a function called `lookupRoom`. What does the chatbot need to send it? What should it return? Write two examples you can use to test the tool when you build it.

| Input | Expected tool result | What should the chatbot say? |
| --- | --- | --- |
| Blue Kite | | |
| Red Sky | | |

What would you need to change in your chatbot to make the lookup happen automatically?
{: .answer .long}
