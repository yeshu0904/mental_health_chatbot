async function sendMessage() {
    const input = document.getElementById('userInput').value;
    if (!input.trim()) return;

    const response = await fetch('/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: input })
    });

    const data = await response.json();
    const chatlog = document.getElementById('chatlog');
    chatlog.innerHTML += `<p><strong>You:</strong> ${input}</p>`;
    chatlog.innerHTML += `<p><strong>Bot:</strong> ${data.response} (Mood: ${data.mood})</p>`;
    document.getElementById('userInput').value = '';
    chatlog.scrollTop = chatlog.scrollHeight;
}
