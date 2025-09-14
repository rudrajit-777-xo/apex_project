function toggleTheme() {
    document.body.classList.toggle("dark-mode");
    let btn = document.querySelector(".toggle-btn");
    if (document.body.classList.contains("dark-mode")) {
      btn.textContent = "☀️";
    } else {
      btn.textContent = "🌙";
    }
}



  const msgInput = document.getElementById("msgInput");
  const chatMessages = document.getElementById("chatMessages");
  
  function scrollToBottom() {
    chatMessages.scrollTop = chatMessages.scrollHeight;
  }
  
  async function sendMsg() {
    const message = msgInput.value.trim();
    if (!message) return;
  
    // Show user message
    const userBubble = document.createElement("div");
    userBubble.classList.add("user-msg");
    userBubble.textContent = message;
    chatMessages.appendChild(userBubble);
  
    msgInput.value = "";
    scrollToBottom();
  
    try {
      const response = await fetch("/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message })
      });
  
      const data = await response.json();
  
     // ChatGPT response
const chatGPTBubble = document.createElement("div");
chatGPTBubble.classList.add("ai-msg");
chatGPTBubble.innerHTML = `<span class="ai-label chatgpt">ChatGPT</span><br>` + marked.parse(data.chatgpt || "");
chatMessages.appendChild(chatGPTBubble);

// Gemini response
const geminiBubble = document.createElement("div");
geminiBubble.classList.add("ai-msg");
geminiBubble.innerHTML = `<span class="ai-label gemini">Gemini</span><br>` + marked.parse(data.gemini || "");
chatMessages.appendChild(geminiBubble);

      scrollToBottom();
    } catch (err) {
      console.error("Error:", err);
    }
  }
  
  // Send message on Enter
  msgInput.addEventListener("keypress", function (e) {
    if (e.key === "Enter") sendMsg();
  });
  