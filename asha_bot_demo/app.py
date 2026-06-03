
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

RULES = {
    "hello": "Hello! I am your ASHA BotSakhi. What topic would you like to discuss today? Options: Newborn Care, Maternal Care, Adolescent Health",
    "newborn care": "You selected Newborn Care. Options: Cord Care, Kangaroo Care, Breast Feeding, Hygiene and Sanitation, Danger Signs, Care of Small Sick Newborn",
    "breast feeding": "Exclusive breastfeeding for the first 6 months gives complete nutrition and protection to the baby.",
    "colostrum": "Colostrum is the baby's first vaccine and should be given immediately after birth.",
    "hand washing": "Wash hands with soap and water for 20 seconds before handling a newborn.",
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    msg = request.json.get("message","").strip().lower()
    response = RULES.get(msg, "Sorry, I don't understand that yet. Please try one of the predefined topics.")
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)
