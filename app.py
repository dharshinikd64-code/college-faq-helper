
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>Welcome to College FAQ Helper</h1>
    <p>Your college information assistant.</p>
    <p>Ask questions and find useful college information.</p>
    <a href="/about">About Us</a>
    """


@app.route("/about")
def about():
    return """
    <h1>About Us</h1>
    <p>Built by PRIYADHARSHINI K.</p>
    <a href="/">Go to Home</a>
    """


if __name__ == "__main__":
    app.run(debug=True)
