from flask import Flask, render_template, request, redirect, url_for, flash, session, send_file
import hashlib, os, random, time, base64, io
from summary_report import SummaryReport
import matplotlib.pyplot as plt

app = Flask(__name__)
app.secret_key = "supersecretkey"

PASSWORD_FILE = "secure_pass.txt"
SESSION_TIMEOUT = 90  # auto logout after 90 sec inactivity


# =====================================================
# SECURITY + LOGIN
# =====================================================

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


@app.before_request
def auto_logout():
    if "last_active" in session:
        if time.time() - session["last_active"] > SESSION_TIMEOUT:
            session.clear()
            flash("⏳ Session expired due to inactivity.", "warning")
            return redirect(url_for("login"))
    session["last_active"] = time.time()



@app.route("/", methods=["GET", "POST"])
def login():
    salt, stored_hash = load_credentials()

    if request.method == "POST":
        entered = request.form.get("password", "").strip()

        if stored_hash is None:
            if not entered:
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
            session["day"] = 1
            flash("Login Successful 💜", "success")
            return redirect(url_for("dashboard"))

        flash("Incorrect password ❌", "danger")

    return render_template("login.html", password_exists=(stored_hash is not None))


# =====================================================
# DASHBOARD
# =====================================================

@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    if not session.get("logged_in"):
        return redirect(url_for("login"))

    if session.get("day", 1) > 7:
        flash("✨ All 7 days completed!", "info")
        return redirect(url_for("summary"))

    fields = ["Water Intake (L)", "Sleep (hrs)", "Study (hrs)", "Screen Time (hrs)", "Mood (1–5)"]
    day_number = session.get("day", 1)

    if request.method == "POST":
        data = {}

        for field in fields:
            value = request.form.get(field, "").strip()
            if not value.replace('.', '', 1).isdigit():
                flash(f"❌ '{field}' must be a number!", "danger")
                return redirect(url_for("dashboard"))

            value = float(value)
            if ("hrs" in field or "Screen" in field or "Study" in field) and value > 24:
                flash(f"❌ '{field}' cannot exceed 24 hours!", "danger")
                return redirect(url_for("dashboard"))

            if field == "Mood (1–5)" and not (1 <= value <= 5):
                flash("Mood must be between 1 and 5 😵", "danger")
                return redirect(url_for("dashboard"))

            data[field] = value

        if "week_data" not in session:
            session["week_data"] = {"Water": [], "Sleep": [], "Study": [], "Screen": [], "Mood": []}

        session["week_data"]["Water"].append(data["Water Intake (L)"])
        session["week_data"]["Sleep"].append(data["Sleep (hrs)"])
        session["week_data"]["Study"].append(data["Study (hrs)"])
        session["week_data"]["Screen"].append(data["Screen Time (hrs)"])
        session["week_data"]["Mood"].append(data["Mood (1–5)"])

        if session["day"] < 7:
            session["day"] += 1
        else:
            flash("🎉 You completed all 7 days! View Summary.", "success")

        session.modified = True

        flash(f"Day {day_number} saved successfully 🎉", "success")
        return redirect(url_for("dashboard"))

    return render_template("dashboard.html", fields=fields, day=day_number)




# =====================================================
# FUN MENUS: Spin Wheel, Riddle, Quote, Music
# =====================================================

@app.route("/menu")
def menu():
    return render_template("message.html", title="📌 Menu", 
                           message="Choose any feature from the navigation bar!")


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


@app.route("/quotes")
def quotes():
    q = random.choice([
        "Believe you can and you're halfway there ✨",
        "Your only competition is your past self 💪",
        "Small steps = big results 🌱"
    ])
    return render_template("message.html", title="💫 Quote of the Day", message=q)



@app.route("/music", methods=["GET", "POST"])
def music():
    mood = None
    playlists = {}

    if request.method == "POST":
        mood = request.form.get("mood", "").lower()

        data = {
            "happy": {"name": "Feeling Good","spotify_link": "https://open.spotify.com/playlist/37i9dQZF1DXdPec7aLTmlC"},
            "sad": {"name": "Life Sucks","spotify_link": "https://open.spotify.com/playlist/37i9dQZF1DX3YSRoSdA634"},
            "study": {"name": "Deep Focus","spotify_link": "https://open.spotify.com/playlist/0vvXsWCC9xrXsKd4FyS8kM"}
        }

        playlists = [data.get(mood, list(data.values())[0])]

    return render_template("music.html", mood=mood, music_recommendations=playlists)



# =====================================================
# GRAPH (REPLACED WITH YOUR PREVIOUS BEAUTIFUL ONE)
# =====================================================

def generate_graph(data):
    """
    data = {
        "Water": [...],
        "Sleep": [...],
        "Study": [...],
        "Screen": [...],
        "Mood": [...]
    }
    """

    days = [1, 2, 3, 4, 5, 6, 7]
    bar_width = 0.2
    x = [d * 1.3 for d in days]

    r1 = [i - 2*bar_width for i in x]
    r2 = [i - bar_width for i in x]
    r3 = x
    r4 = [i + bar_width for i in x]
    r5 = [i + 2*bar_width for i in x]

    plt.figure(figsize=(12, 6), facecolor="#FFFAFD")

    water_c = "#A7C7E7"
    sleep_c = "#D7BDE2"
    study_c = "#B2F7EF"
    screen_c = "#FFDAC1"
    mood_c = "#FFD1DC"

    plt.bar(r1, data["Water"], width=bar_width, color=water_c, label="Water (L)")
    plt.bar(r2, data["Sleep"], width=bar_width, color=sleep_c, label="Sleep (hrs)")
    plt.bar(r3, data["Study"], width=bar_width, color=study_c, label="Study (hrs)")
    plt.bar(r4, data["Screen"], width=bar_width, color=screen_c, label="Screen Time (hrs)")
    plt.bar(r5, data["Mood"], width=bar_width, color=mood_c, label="Mood Score")

    plt.xticks(x, [f"Day {d}" for d in days])
    plt.title("Weekly Wellness Trends")
    plt.xlabel("Days")
    plt.ylabel("Values")


    plt.grid(axis='y', linestyle='--', alpha=0.3)
    plt.legend()
    plt.tight_layout()

    if not os.path.exists("static"):
        os.makedirs("static")
    plt.savefig("static/graph.png")
    plt.close()


@app.route("/graph")
def graph_page():
    if "week_data" in session and len(session["week_data"]["Water"]) >= 7:
        generate_graph(session["week_data"])

    return render_template("graph.html", graph_url="/static/graph.png",
                           message="✨ Your weekly progress ✨")



# =====================================================
# SUMMARY + SEC DOWNLOAD
# =====================================================

@app.route("/summary")
def summary():
    if "week_data" not in session or len(session["week_data"]["Water"]) < 7:
        flash("You must enter 7 days of data first!", "warning")
        return redirect(url_for("dashboard"))

    data = session["week_data"]

    avg_sleep = sum(data["Sleep"]) / 7
    avg_water = sum(data["Water"]) / 7
    avg_study = sum(data["Study"]) / 7
    avg_screen = sum(data["Screen"]) / 7
    avg_mood = sum(data["Mood"]) / 7

    wellness_score = int((avg_mood * 15) + (avg_sleep * 5) + (avg_water * 5))
    if wellness_score > 100:
        wellness_score = 100

    metrics = {
        "sleep": avg_sleep,
        "study": avg_study,
        "water": avg_water,
        "mood": avg_mood,
        "wellness_score": wellness_score
    }

    report = SummaryReport(metrics)
    badge_data = report.get_general_badge()

    summary_text = f"""
WELLNESS REPORT 🌿

Water Avg : {avg_water:.1f} L
Sleep Avg : {avg_sleep:.1f} hours
Study Avg : {avg_study:.1f} hours
Screen Avg: {avg_screen:.1f} hours
Mood Avg  : {avg_mood:.1f}/5

Wellness Score: {wellness_score}/100
Badge Earned : {badge_data['title']}
"""

    strongest, weakest = report.get_strong_weak()

    return render_template(
        "summary.html",
        wellness_score=wellness_score,
        strongest=strongest,
        weakest=weakest,
        general_badge_name=badge_data["title"],
        general_badge_desc=badge_data["description"],
        general_badge_image=badge_data["image"],
        summary_text=summary_text
    )



@app.route("/download-sec", methods=["POST"])
def download_sec():
    text = request.form.get("summary_text")
    encoded = base64.b64encode(text.encode())

    file = io.BytesIO(encoded)
    return send_file(file, as_attachment=True, download_name="summary.sec")



@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out successfully 🚪", "info")
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)