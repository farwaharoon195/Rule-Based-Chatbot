from flask import Flask, render_template, request, jsonify
from chatbot import ChatBot

app = Flask(__name__)
bot = ChatBot()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        user_message = request.json.get("message")

        response = bot.get_response(user_message)

        return jsonify({"response": response})

    except Exception as e:
        return jsonify({"response": "Error occurred"})

if __name__ == "__main__":
    app.run(debug=True)