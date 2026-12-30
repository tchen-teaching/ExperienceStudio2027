---
gradescope: 9273140
title: Agents and Tools Lab
direct: true
sessions:
- date: '2027-01-08'
  start: '10:00'
  end: '11:00'
---

In this lab, we will build a harness for a chat tool similar to ChatGPT’s web interface. The harness is the code around the model that decides what information to send it and runs the tools it asks to use.

Work in pairs. Open the copy of your [DIY Chatbot](../chatbot/index.html) from the [Working with Agents Lab](../working-with-agents/index.html) in OpenCode. Start your server and check that you can get a response from OpenRouter. Have your conversation from the [Hallucination Lab](../hallucination/index.html) handy.

## 1. What can your chatbot do? · 10 min

Get a sense of the model’s basic capabilities. Start a new chat for each experiment.

- **Basic math.** “What is 738291 times 4659023?”
- **Tasks about words.** “How many r’s are in strawberry?”
- **Current events.** “What is the weather in Shanghai?”
- One other task that would be easy for you to figure out, but the LLM doesn’t do well on.

How did you check the answers? If it got one right, try a harder example. Using what we have learned about how LLMs work, discuss why each of these tasks might be difficult for the model.
{: .answer style="--answer-space: 3cm"}

## 2. Build a tool for doing basic math · 20 min

Yesterday you called a Python function and sent the result back to the model yourself. Show OpenCode that conversation and ask it to help you automate those steps in your back end. The examples below assume Python. If you used another language, ask OpenCode to translate them.

1. Extend yesterday’s `multiply` function into a calculator that can add, subtract, multiply and divide. Try each operation in Python first.
2. Give the model an example of how to request a calculation, e.g. `{"tool":"calculate","op":"*","a":12,"b":34}`. Have Python read the request with `json.loads`. Check the operation and numbers before calling the function. Never run code supplied by the model.
3. Add the model’s request and the calculator result to the conversation. Send it back to the model. Print each request and result in the terminal so you can follow along.

Restart the server and repeat your first experiment. Does it help? Try a different operation.

How does a tool call actually happen? What is the sequence of events, starting with your query and ending with the output? What calls your Python function? How does it get the arguments?
{: .answer style="--answer-space: 3cm"}

## 3. Build tools for the other tasks · 20 min {.worksheet-page}

Switch who’s at the keyboard. Give your chatbot a list of the tools it can use and an example of how to request each one. Have Python check that the requested tool is on your list.

### Experiment A

Write a function that takes a string and a letter and returns the number of times the letter appears in the string. Add it to the chatbot and repeat the strawberry experiment.

Now ask “How many r’s are in Raspberry, strawberry and rhubarb?” Before you try it, agree on what you think the answer should be. What did the model actually pass to your function?
{: .answer style="--answer-space: 2.5cm"}

### Experiment B

Build a tool that takes the name of a city and returns the current temperature. Try these two requests in your browser first.

1. [Look up Shanghai](https://geocoding-api.open-meteo.com/v1/search?name=Shanghai&count=1&language=en). Find the latitude and longitude in the response.
2. [Get the weather at those coordinates](https://api.open-meteo.com/v1/forecast?latitude=31.22222&longitude=121.45806&current=temperature_2m&timezone=auto). Find the temperature, units and time.

Ask OpenCode to help you put these steps together using [Open-Meteo](https://open-meteo.com/en/docs). Repeat the weather experiment. Try another city. How can you tell whether the chatbot looked up the right place?
{: .answer style="--answer-space: 2.5cm"}

## 4. Let the model decide what to do next · 10 min

Ask “How much warmer is it in Shanghai than in New York right now?” What tools would you expect it to use? In what order?
{: .answer style="--answer-space: 2cm"}

Let the model request another tool after seeing each result. Stop when it gives a final answer or after five tool calls. Restart the server and try again. Compare the calls in the terminal with your prediction. Did it need all of the tools you expected?

### If you have extra time

Go back to the fourth task you came up with. What would it take to build a tool for the AI to use? Alternatively, add a link to the weather data or a visual summary to your chatbot’s response.
