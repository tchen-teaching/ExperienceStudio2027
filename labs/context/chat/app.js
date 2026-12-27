// The page keeps the conversation in memory until you reload or start a new chat.
const $ = selector => document.querySelector(selector);
let conversation = [];
const input = $('textarea');
const thread = $('#thread');
const statusLine = $('#status');

function bubble(role, text) {
  const message = document.createElement('p');
  message.className = role;
  message.textContent = text;
  thread.append(message);
  thread.scrollTop = thread.scrollHeight;
}

$('#reset').onclick = () => {
  conversation = [];
  thread.replaceChildren();
  $('#request').textContent = 'No messages sent yet.';
  input.value = statusLine.textContent = '';
  input.focus();
};

$('form').onsubmit = async event => {
  event.preventDefault();
  const text = input.value.trim();
  if (!text || $('#send').disabled) return;
  $('#send').disabled = $('#reset').disabled = input.disabled = true;
  statusLine.textContent = 'Waiting for reply…';
  try {
    const messages = buildMessages(conversation.slice(), text);
    $('#request').textContent = JSON.stringify(messages, null, 2);
    const response = await fetch('/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(messages)
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error);
    if (!conversation.length) thread.replaceChildren();
    conversation.push({role: 'user', content: text}, {role: 'assistant', content: data.reply});
    bubble('user', text);
    bubble('assistant', data.reply);
    input.value = statusLine.textContent = '';
  } catch (error) {
    statusLine.textContent = error.message;
  } finally {
    $('#send').disabled = $('#reset').disabled = input.disabled = false;
    input.focus();
  }
};

input.onkeydown = event => {
  if (event.key === 'Enter' && !event.shiftKey && !event.isComposing) {
    event.preventDefault();
    $('form').requestSubmit();
  }
};

fetch('/mode').then(response => response.json()).then(data => {
  $('#mode').textContent = data.model;
  $('#send').disabled = false;
}).catch(() => {
  $('#mode').textContent = 'Start server.py and open http://127.0.0.1:8765/';
});
