from flask import Flask, render_template, request, send_file
from summary_report import SummaryReport
import base64
import io

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("summary.html")   # temp only

@app.route("/summary", methods=["POST"])
def summary():
    wellness_score = request.form.get("wellness_score")
    strongest = request.form.get("strongest")
    weakest = request.form.get("weakest")
    
    # placeholder values
    metrics = {
        "wellness_score": int(wellness_score),
        "sleep": 0,
        "study": 0,
        "mood": 0,
        "water": 0
    }
    
    report = SummaryReport(metrics)
    badge_data = report.get_general_badge()

    # Build summary text to encode later
    summary_text = f"""
WELLNESS SUMMARY REPORT

Wellness Score: {wellness_score}
Strongest Domain: {strongest}
Weakest Domain: {weakest}

Badge Earned: {badge_data['title']}
Description: {badge_data['description']}
"""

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

# ---------------------------------------------------------
# 🔐 DOWNLOAD SEC FILE (ENCODED IN BASE64)
# ---------------------------------------------------------
@app.route("/download-sec", methods=["POST"])
def download_sec():
    text = request.form.get("summary_text")  # capture raw summary

    encoded_bytes = base64.b64encode(text.encode("utf-8"))

    # Create a file-like object for sending
    file_data = io.BytesIO(encoded_bytes)
    file_data.seek(0)

    return send_file(
        file_data,
        as_attachment=True,
        download_name="summary.sec"  # final file name
    )

# ---------------------------------------------------------
# 🔓 UPLOAD & DECODE .SEC FILE
# ---------------------------------------------------------
@app.route("/upload-sec", methods=["GET", "POST"])
def upload_sec():
    decoded_text = None

    if request.method == "POST":
        file = request.files["secfile"]
        encoded_data = file.read()
        decoded_text = base64.b64decode(encoded_data).decode("utf-8")

    return render_template("decode.html", decoded_text=decoded_text)

# ---------------------------------------------------------

@app.route("/music", methods=["GET", "POST"])
def music():
    mood = None
    music_recommendations = []
    
    if request.method == "POST":
        mood = request.form.get("mood", "").lower()
        
        MOOD_PLAYLISTS = {
            "happy": {"name": "Feeling Good","spotify_link": "https://open.spotify.com/playlist/37i9dQZF1DXdPec7aLTmlC"},
            "sad": {"name": "Life Sucks","spotify_link": "https://open.spotify.com/playlist/37i9dQZF1DX3YSRoSdA634"},
            "bored": {"name": "Chill Vibes","spotify_link": "https://open.spotify.com/playlist/37i9dQZF1DX4WYpdgoIcn6"},
            "study": {"name": "Deep Focus","spotify_link": "https://open.spotify.com/playlist/0vvXsWCC9xrXsKd4FyS8kM"},
            "sleep": {"name": "Peaceful Piano","spotify_link": "https://open.spotify.com/playlist/37i9dQZF1DX4sWSpwq3LiO"}
        }
        
        playlist = MOOD_PLAYLISTS.get(mood, MOOD_PLAYLISTS["happy"])
        music_recommendations = [playlist]
    
    return render_template("music.html", mood=mood, music_recommendations=music_recommendations)

if __name__ == "__main__":
    app.run(debug=True)
