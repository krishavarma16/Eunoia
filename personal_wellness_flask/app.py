from flask import Flask, render_template, request, redirect, url_for, flash, session
import hashlib, os, random

app = Flask(__name__)
app.secret_key = "supersecretkey"

PASSWORD_FILE = "secure_pass.txt"

# ============ SECURITY =============
def hash_password(password, salt):
    return hashlib.sha256((password + salt).encode()).hexdigest()

def generate_salt():
    return os.urandom(16).hex()

def save_credentials(salt, hashed_password):
    with open(PASSWORD_FILE, "w") as f:
        f.write(salt + "\n" + hashed_password)

def load_credentials():
    if not os.path.exists(PASSWORD_FILE):
        return None, None
    with open(PASSWORD_FILE, "r") as f:
        salt, hashed = f.read().splitlines()
        return salt, hashed

# ============ ROUTES =============
@app.route("/", methods=["GET", "POST"])
def login():
    salt, stored_hash = load_credentials()

    if request.method == "POST":
        entered = request.form.get("password", "").strip()

        if stored_hash is None:
            if entered == "":
                flash("Password cannot be empty ❌", "danger")
                return redirect(url_for("login"))

            salt = generate_salt()
            hashed = hash_password(entered, salt)
            save_credentials(salt, hashed)
            flash("Password created successfully 🎀", "success")
            return redirect(url_for("login"))

        hashed_input = hash_password(entered, salt)
        if hashed_input == stored_hash:
            session["logged_in"] = True
            flash("Login Successful 💜", "success")
            return redirect(url_for("dashboard"))
        else:
            flash("Incorrect password ❌", "danger")
            return redirect(url_for("login"))

    return render_template("login.html", password_exists=(stored_hash is not None))

@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    if not session.get("logged_in"):
        return redirect(url_for("login"))

    fields = ["Water Intake (L)", "Sleep (hrs)", "Study (hrs)", "Screen Time (hrs)", "Mood (1–5)"]

    if request.method == "POST":
        data = {}
        for field in fields:
            value = request.form.get(field, "").strip()
            if not value.replace('.', '', 1).isdigit():
                flash(f"❌ '{field}' must be a number!", "danger")
                return redirect(url_for("dashboard"))

            if field == "Mood (1–5)":
                if not 1 <= float(value) <= 5:
                    flash("Mood must be between 1 and 5!", "danger")
                    return redirect(url_for("dashboard"))

            data[field] = value

        flash("Day saved successfully 🎉", "success")
        return redirect(url_for("dashboard"))

    return render_template("dashboard.html", fields=fields)

@app.route("/spin_wheel")
def spin_wheel():
    options = [
        "💧 Drink 2 extra glasses of water!",
        "🚶 Walk for 10 minutes!",
        "📵 No phone for 20 minutes!",
        "🧘 Do breathing exercises!",
        "🎶 Listen to your favourite song!",
        "💤 Sleep earlier today!"
    ]
    return render_template("message.html", message=random.choice(options), title="🎡 Challenge")

@app.route("/riddle")
def riddle():
    riddles = [
        "What has keys but can't open locks? → Piano 🎹",
        "What gets wetter as it dries? → Towel 🧻",
        "What has hands but can’t clap? → Clock ⏰"
    ]
    return render_template("message.html", message=random.choice(riddles), title="🧩 Riddle Time!")

@app.route("/logout")
def logout():
    session.pop("logged_in", None)
    flash("Logged out successfully", "info")
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)
