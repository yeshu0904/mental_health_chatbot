from flask import Flask, render_template, request
import os
import requests

app = Flask(__name__)

# Your OpenRouter API key (⚠️ Do NOT hardcode this in production)
OPENROUTER_API_KEY = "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"

# Function to get response from OpenRouter
def get_bot_response(user_input):
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "openai/gpt-3.5-turbo",  # or try "google/gemma-7b-it", etc.
        "messages": [
            {"role": "system", "content": "You are a compassionate mental health assistant."},
            {"role": "user", "content": user_input}
        ],
        "temperature": 0.7,
        "max_tokens": 150
    }

    try:
        response = requests.post("https://openrouter.ai/api/v1/chat/completions", headers=headers, json=data)
        response.raise_for_status()
        return response.json()['choices'][0]['message']['content'].strip()
    except Exception as e:
        return f"⚠️ Sorry, an error occurred: {str(e)}"

# Routes
@app.route('/')
def index():
    return render_template('chat.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.form['user_input']
    bot_reply = get_bot_response(user_input)
    return render_template('chat.html', user_input=user_input, bot_reply=bot_reply)

if __name__ == '__main__':
    app.run(debug=True)
