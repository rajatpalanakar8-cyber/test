from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    msg = request.form.get("msg", "")
    # Flask/Jinja auto-escapes {{ msg }} when used in templates
    return f"""
        <form method="post">
            <input name="msg">
            <button>Send</button>
        </form>
        <p>You typed: {msg}</p>
    """

if __name__ == "__main__":
    app.run()
