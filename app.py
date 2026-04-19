from flask import Flask, render_template, request, jsonify, redirect

import json

app = Flask(__name__)

# ---------- LOAD DATA ----------
def load_dataset():
    with open("dataset.json", "r") as f:
        return json.load(f)

def save_dataset(data):
    with open("dataset.json", "w") as f:
        json.dump(data, f, indent=4)

def save_chat(user, bot):
    with open("chat_history.json", "r") as f:
        data = json.load(f)

    data.append({"user": user, "bot": bot})

    with open("chat_history.json", "w") as f:
        json.dump(data, f, indent=4)

# ---------- CHAT ----------
def get_response(msg):
    msg = msg.lower()
    data = load_dataset()

    for item in data:
        for q in item["questions"]:
            if q in msg:
                return item["answer"]

    return "❗ I don't know this yet. Admin will update soon."

# ---------- ROUTES ----------
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    msg = request.json["message"]
    reply = get_response(msg)

    save_chat(msg, reply)

    return jsonify({"reply": reply})

# ---------- ADMIN ----------
@app.route("/admin")
def admin():
    return render_template("admin.html")

@app.route("/add", methods=["POST"])
def add():
    q = request.json["question"]
    a = request.json["answer"]

    data = load_dataset()

    data.append({
        "questions": [q],
        "answer": a
    })

    save_dataset(data)

    return jsonify({"status": "added"})

# ---------- CLEAR CHAT ----------
@app.route("/clear_user_chat", methods=["POST"])
def clear_chat():
    with open("chat_history.json", "w") as f:
        json.dump([], f)

    return jsonify({"status": "cleared"})

# ---------- VIEW CHAT ----------
@app.route("/get_chats")
def get_chats():
    with open("chat_history.json", "r") as f:
        data = json.load(f)
    return jsonify(data)

# ---------- RUN ----------
if __name__ == "__main__":
    app.run(debug=True)