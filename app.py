from flask import Flask, request, jsonify
from flask_cors import CORS
from advanced_assistant import get_ai_response

app = Flask(__name__)
CORS(app)

@app.route("/command", methods=["POST"])
def command():
    data = request.get_json()
    user_command = data.get("command", "")

    reply = get_ai_response(user_command)

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)