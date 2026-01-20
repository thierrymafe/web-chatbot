const chatbot = document.getElementById('chatbot');
const toggleBtn = document.getElementById('chatbot-toggle');
const closeBtn = document.getElementById('close-chat');
const messages = document.getElementById('chatbot-messages');
const input = document.getElementById('chat-input');
const sendBtn = document.getElementById('send-btn');
const uploadBtn = document.getElementById('upload-btn');
const fileInput = document.getElementById('fileUpload');

toggleBtn.onclick = () => {
    chatbot.style.display = 'flex';
    toggleBtn.style.display = 'none';
};

closeBtn.onclick = () => {
    chatbot.style.display = 'none';
    toggleBtn.style.display = 'block';
};

function addMessage(text, sender) {
    const msg = document.createElement('div');
    msg.className = `message ${sender}`;
    msg.textContent = text;
    messages.appendChild(msg);
    messages.scrollTop = messages.scrollHeight;
}

sendBtn.onclick = sendMessage;
input.addEventListener('keypress', e => {
    if (e.key === 'Enter') sendMessage();
});

function sendMessage() {
    const text = input.value.trim();
    if (!text) return;

    addMessage(text, 'user');
    input.value = '';

    fetch('http://localhost:8000/chat', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({message: text})
    })
        .then(res => res.json())
        .then(data => addMessage(data.reply, 'bot'))
        .catch(() => addMessage('Server error', 'bot'));
}

uploadBtn.onclick = async () => {
    if (!fileInput.files.length) return;

    const formData = new FormData();
    formData.append('file', fileInput.files[0]);

    try {
        const res = await fetch('http://localhost:8000/api/chat/upload', {
            method: 'POST',
            body: formData
        });
        const msg = await res.text();
        addMessage(msg, 'bot');
    } catch {
        addMessage('Upload failed', 'bot');
    }
};
