// Election Assistant - Chatbot JS

async function sendMessage() {
    const input = document.getElementById('userInput');
    const message = input.value.trim();
    if (!message) return;

    addMessage(message, 'user');
    input.value = '';

    // Show typing indicator
    const typingId = addTyping();

    try {
        const res = await fetch('/chatbot/api/message', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message })
        });
        const data = await res.json();
        removeTyping(typingId);
        addMessage(data.response, 'bot');
    } catch (err) {
        removeTyping(typingId);
        addMessage("Sorry, I'm having trouble connecting. Please try again.", 'bot');
    }
}

function addMessage(text, sender) {
    const container = document.getElementById('chatMessages');
    const div = document.createElement('div');
    div.className = `message ${sender}-message`;
    div.innerHTML = `<div class="message-bubble">${text}</div>`;
    container.appendChild(div);
    container.scrollTop = container.scrollHeight;
    return div;
}

function addTyping() {
    const container = document.getElementById('chatMessages');
    const id = 'typing-' + Date.now();
    const div = document.createElement('div');
    div.id = id;
    div.className = 'message bot-message typing-indicator';
    div.innerHTML = '<div class="message-bubble">⌨️ Typing...</div>';
    container.appendChild(div);
    container.scrollTop = container.scrollHeight;
    return id;
}

function removeTyping(id) {
    const el = document.getElementById(id);
    if (el) el.remove();
}

function sendSuggestion(btn) {
    document.getElementById('userInput').value = btn.textContent;
    sendMessage();
}

function handleKey(e) {
    if (e.key === 'Enter') sendMessage();
}
