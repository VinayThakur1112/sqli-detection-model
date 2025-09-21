from flask import Flask, render_template, request

app = Flask(__name__)

# Dummy username/password for demo
VALID_USER = "admin"
VALID_PASS = "password123"

@app.route("/")
def home():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")

    # TODO: Hook your ML model here for SQLi detection
    # For now, just a simple check
    if "'" in username or "'" in password:
        return "❌ Blocked: Suspicious input detected!"

    if username == VALID_USER and password == VALID_PASS:
        return "✅ Login successful! Welcome, admin."
    else:
        return "❌ Invalid credentials."

if __name__ == "__main__":
    app.run(debug=True)