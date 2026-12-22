from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)

# Demo only. Never use this key in a real deployment.
app.secret_key = "local-demo-key-change-before-deployment"

USERS = {
    "Admin": "Administrator",
    "User": "Regular User",
    "Guest": "Guest User"
}

ANNOUNCEMENTS = [
    "Welcome to the demo application.",
    "Access is controlled according to user roles."
]


@app.route("/")
def home():
    return render_template("index.html", users=USERS)


@app.route("/dashboard", methods=["POST"])
def dashboard():
    role = request.form.get("role")

    if role not in USERS:
        return "Invalid role selected", 400

    session["role"] = role

    return render_template(
        "dashboard.html",
        role=role,
        role_name=USERS[role],
        announcements=ANNOUNCEMENTS
    )


@app.route("/admin")
def admin():
    if session.get("role") != "Admin":
        return "Access denied: Admin permission required.", 403

    return "Admin-only demo page. Access granted."


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)