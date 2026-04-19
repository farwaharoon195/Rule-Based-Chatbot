
// 💬 Send message
function sendMessage(text = null) {

    let input = document.getElementById("user-input");
    let message = text || input.value;

    if (!message) return;

    document.getElementById("chat-box").innerHTML +=
        `<div class='user'>You: ${message}</div>`;

    fetch("/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ message: message })
    })
    .then(res => res.json())
    .then(data => {

        let reply = data.response;

        document.getElementById("chat-box").innerHTML +=
            `<div class='bot'>Bot: ${reply}</div>`;

        // 🔊 BOT SPEAKS HERE (IMPORTANT FIX)
        speak(reply);
    });

    input.value = "";
}


// 🎤 VOICE INPUT (Speech to Text)
function startVoice() {

    let SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

    if (!SpeechRecognition) {
        alert("Your browser does not support voice input");
        return;
    }

    let recognition = new SpeechRecognition();
    recognition.lang = "en-US";

    recognition.start();

    recognition.onresult = function(event) {
        let text = event.results[0][0].transcript;
        sendMessage(text);
    };
}


// 🔊 TEXT TO SPEECH (Browser-based FIX)
function speak(text) {
    let speech = new SpeechSynthesisUtterance();
    speech.text = text;
    speech.lang = "en-US";
    speech.rate = 1;
    speech.pitch = 1;

    window.speechSynthesis.speak(speech);
}