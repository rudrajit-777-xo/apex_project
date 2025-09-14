from flask import Flask, render_template, request, jsonify, send_from_directory
from flask_cors import CORS 
import os
from openai import OpenAI
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv("chat.env")



# --- Paths ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "../frontend")

app = Flask(__name__, template_folder=FRONTEND_DIR, static_folder=FRONTEND_DIR)
CORS(app) 
# 🔑 API Keys
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# 1️⃣ Serve index.html
@app.route("/")
def home():
    return render_template("index.html")

# 2️⃣ Serve CSS/JS/Images manually from frontend folder
@app.route("/<path:filename>")
def frontend_files(filename):
    return send_from_directory(FRONTEND_DIR, filename)

# 3️⃣ Chat API
@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_msg = data.get("message", "")

    chatgpt_response = "ChatGPT not configured"
    gemini_response = "Gemini not configured"

    # ChatGPT Response
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",  # or "gpt-3.5-turbo"
            messages=[{"role": "user", "content": user_msg}]
        )
        chatgpt_response = response.choices[0].message.content.strip()

    except Exception as e:
        chatgpt_response = f"⚠️ ChatGPT Error: {str(e)}"

    # Gemini Response
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(user_msg)
        gemini_response = response.text.strip()
    except Exception as e:
        gemini_response = f"⚠️ Gemini Error: {str(e)}"

    return jsonify({
        "chatgpt": chatgpt_response,
        "gemini": gemini_response
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)


