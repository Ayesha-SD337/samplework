from flask import Flask, request, jsonify, send_from_directory
from openai import OpenAI

app = Flask(__name__)

# 🔑 Add your API key here
client = OpenAI(api_key="YOUR_API_KEY_HERE")

# AI function
def generate_quiz(notes):
    prompt = f"""
    Create 5 quiz questions with answers from these notes:
    {notes}

    Format:
    Q1:
    A1:
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


@app.route('/')
def home():
    return send_from_directory('.', 'index.html')


@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    notes = data.get("notes")

    quiz = generate_quiz(notes)

    return jsonify({"quiz": quiz})


if __name__ == '__main__':
    app.run(debug=True)