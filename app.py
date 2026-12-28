from flask import Flask, render_template, request, session
from data.faq_reader import read_faq, search_faq

app = Flask(__name__)
app.secret_key = "college-faq-helper-secret-key"

# Read FAQ data
sections = read_faq("data/faq.md")


@app.route("/", methods=["GET", "POST"])
def home():

    if "chats" not in session:
        session["chats"] = []

    if request.method == "POST":

        question = request.form.get("question", "").strip()

        if question:
            answer = search_faq(question, sections)

            chats = session["chats"]

            chats.append({
                "question": question,
                "answer": answer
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


# Health check route
@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(debug=True)