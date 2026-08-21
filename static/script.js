// const messages = document.getElementById('messages');
// const input = document.getElementById('userInput');
// const sendBtn = document.getElementById('sendBtn');
// const categorySelect = document.getElementById('category');

// function addMessage(text, cls) {
//     const p = document.createElement('div');
//     p.className = 'msg ' + cls;
//     p.innerText =  text;
//     messages.appendChild(p);
//     messages.scrollTop = messages.scrollHeight;
// }

// async function sendMessage() {
//     const text = input.value.trim();
//     if (!text) return;
//     addMessage(text, 'user');
//     input.value = '';

//     const category = categorySelect.value;

//     try {
//         const res = await fetch('/get_response', {
//             method: 'POST',
//             headers: { 'Content-Type': 'application/json' },
//             body: JSON.stringify({ message: text, category: category })
//         });
//         const data = await res.json();
//         addMessage(data.response, 'bot');
//     } catch (err) {
//         addMessage('Error contacting server.', 'bot');
//         console.error(err);
//     }
// }

// sendBtn.addEventListener('click', sendMessage);
// input.addEventListener('keydown', (e) => { if (e.key === 'Enter') sendMessage(); });

// // Greeting
// addMessage('Hello! Select a category and ask a question.', 'bot');

const messages = document.getElementById("messages");
const input = document.getElementById("userInput");
const sendBtn = document.getElementById("sendBtn");
const categorySelect = document.getElementById("category");

function addMessage(text, cls) {
    const p = document.createElement("div");
    p.className = "msg " + cls;
    p.innerText = text;
    messages.appendChild(p);
    messages.scrollTop = messages.scrollHeight;
}

async function sendMessage() {
    const text = input.value.trim();
    if (!text) return;

    addMessage(text, "user");
    input.value = "";

    const category = categorySelect.value;

    try {
        const res = await fetch("/get_response", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message: text, category: category })
        });

        const data = await res.json();
        addMessage(data.response, "bot");

    } catch (e) {
        addMessage("Error contacting server.", "bot");
    }
}

sendBtn.addEventListener("click", sendMessage);
input.addEventListener("keydown", (e) => {
    if (e.key === "Enter") sendMessage();
});

addMessage("Hello! Choose a category and ask a question.", "bot");
