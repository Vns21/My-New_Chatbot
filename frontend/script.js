const chatbox = document.getElementById("chatbox");
const userInput = document.getElementById("userInput");

userInput.addEventListener("keypress", function (e) {
  if (e.key === "Enter") sendMessage();
});

async function sendMessage() {
  const question = userInput.value.trim();
  if (!question) return;

  appendMessage("You", question, "right");
  userInput.value = "";

  try {
    const res = await fetch("http://127.0.0.1:8000/query", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question }),
    });

    const data = await res.json();
    appendMessage("Bot", data.answer, "left");
  } catch (error) {
    appendMessage("Bot", "⚠️ Something went wrong.", "left");
  }
}

function appendMessage(sender, text, side) {
  const messageDiv = document.createElement("div");
  const isUser = side === "right";

  const bubble = document.createElement("div");
  bubble.className = `${isUser ? "bg-blue-500 text-white" : "bg-gray-300 text-black"} px-4 py-2 rounded-lg max-w-xs whitespace-pre-wrap`;

  // Optional: convert markdown-style bold to real <strong>
  const formattedText = text.replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>");

  bubble.innerHTML = `<strong>${sender}:</strong><br>${formattedText}`;

  messageDiv.className = `flex ${isUser ? "justify-end" : "justify-start"}`;
  messageDiv.appendChild(bubble);

  chatbox.appendChild(messageDiv);
  chatbox.scrollTop = chatbox.scrollHeight;
}
