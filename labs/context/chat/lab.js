// Edit this file. Save, then refresh the browser to try your changes.
// history contains previous messages in order. Each has a role and content.
function buildMessages(history, text) {
  const messages = [];
  const system = "Answer briefly. If a detail is missing, ask for it.";

  // 2. Include the system instruction first.
  //    messages.push({ role: "system", content: system });

  // 1. Add both sides of the earlier conversation here.
  //    For example, messages.push(...history) copies all previous messages.
  //    Can you use the checkbox in index.html to decide when to do this?

  // 3. Supply a saved fact, even after New chat. Where will you store it?
  // 4. Add instructions for a skill only when the user requests it.

  messages.push({ role: "user", content: text });
  return messages;
}
