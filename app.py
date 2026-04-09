from flask import Flask, render_template, request, jsonify
from chatbot import get_bot_response

app = Flask(__name__)
app.secret_key = "secret123"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()

    user_id = data.get("user_id", "user1")
    message = data.get("message", "")

    response = get_bot_response(user_id, message)

    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)