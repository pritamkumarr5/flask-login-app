import os

from flask import Flask, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

import db

app = Flask(__name__)

# Flask uses this key to sign the session cookie.
# On a real server, set SECRET_KEY as an environment variable.
app.secret_key = os.environ.get("SECRET_KEY", "dev-key-only-for-local-use")
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

# Create the users table if it does not exist yet.
db.create_table()


def check_signup_data(name, email, password):
    """Return an error message, or None if the data is fine."""
    if not name or not email or not password:
        return "All fields are required."
    if "@" not in email:
        return "Please enter a valid email."
    if len(password) < 8:
        return "Password must be at least 8 characters."
    return None


@app.route("/")
def home():
    if "user_id" in session:
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/signup", methods=["GET", "POST"])
def signup():
    # GET: the user only opened the page, so show the empty form.
    if request.method == "GET":
        return render_template("signup.html")

    # POST: the user submitted the form.
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")

    error = check_signup_data(name, email, password)
    if error:
        flash(error, "error")
        return render_template("signup.html", name=name, email=email)

    # Never save the real password. Save only its hash.
    password_hash = generate_password_hash(password)

    if not db.add_user(name, email, password_hash):
        flash("This email is already registered.", "error")
        return render_template("signup.html", name=name, email=email)

    flash("Account created. Please log in.", "success")
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")

    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")

    user = db.get_user_by_email(email)

    # Same message for both cases, so nobody can find out which emails exist.
    if user is None or not check_password_hash(user["password_hash"], password):
        flash("Wrong email or password.", "error")
        return render_template("login.html", email=email)

    # Remember the user. The browser sends this cookie with every request.
    session.clear()
    session["user_id"] = user["id"]
    return redirect(url_for("dashboard"))


@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        flash("Please log in first.", "error")
        return redirect(url_for("login"))

    user = db.get_user_by_id(session["user_id"])
    if user is None:  # the account no longer exists in the database
        session.clear()
        return redirect(url_for("login"))

    return render_template("dashboard.html", user=user)


@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    flash("You are logged out.", "success")
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
