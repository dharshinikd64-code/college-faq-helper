
from flask import Flask, render_template, request, session
from service import answer_question

app = Flask(__name__)
app.secret_key = "college-faq-helper-secret-key"


@app.route("/", methods=["GET", "POST"])
def home():

    if "chats" not in session:
        session["chats"] = []

    if request.method == "POST":

        question = request.form.get("question", "")

        result = answer_question(question)

        chats = session["chats"]

        chats.append({
            "question": question,
            "answer": result["answer"],
            "source": result["source"]
        })

        session["chats"] = chats

    return render_template(
        "index.html",
        chats=session["chats"]
    )


@app.route("/about")
def about():
    return """
    <h1>About Us</h1>
    <p>Built by PRIYADHARSHINI K.</p>
    <a href="/">Go to Chatbot</a>
    """


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(debug=True)
