from flask import Flask, render_template, request
from summary_report import SummaryReport

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("summary.html")   # temp only

@app.route("/summary", methods=["POST"])
def summary():
    wellness_score = request.form.get("wellness_score")
    strongest = request.form.get("strongest")
    weakest = request.form.get("weakest")
    
    # Create a SummaryReport instance with the score
    # For now, we'll create a simple metrics dict with just the wellness score
    metrics = {
        "wellness_score": int(wellness_score),
        "sleep": 0,  # You'll need to get these from the form too
        "study": 0,
        "mood": 0,
        "water": 0
    }
    
    report = SummaryReport(metrics)
    badge_data = report.get_general_badge()
    
    return render_template(
        "summary.html",
        wellness_score=wellness_score,
        strongest=strongest,
        weakest=weakest,
        general_badge_name=badge_data["title"],
        general_badge_desc=badge_data["description"],
        general_badge_image=badge_data["image"]
    )

@app.route("/music", methods=["GET", "POST"])
def music():
    mood = None
    music_recommendations = []
    
    if request.method == "POST":
        mood = request.form.get("mood", "").lower()
        
        # Mood to Spotify playlist mapping
        MOOD_PLAYLISTS = {
            "happy": {
                "name": "Feeling Good",
                "spotify_link": "https://open.spotify.com/playlist/37i9dQZF1DXdPec7aLTmlC"
            },
            "sad": {
                "name": "Life Sucks",
                "spotify_link": "https://open.spotify.com/playlist/37i9dQZF1DX3YSRoSdA634"
            },
            "bored": {
                "name": "Chill Vibes",
                "spotify_link": "https://open.spotify.com/playlist/37i9dQZF1DX4WYpdgoIcn6"
            },
            "study": {
                "name": "Deep Focus",
                "spotify_link": "https://open.spotify.com/playlist/0vvXsWCC9xrXsKd4FyS8kM"
            },
            "sleep": {
                "name": "Peaceful Piano",
                "spotify_link": "https://open.spotify.com/playlist/37i9dQZF1DX4sWSpwq3LiO"
            }
        }
        
        # Get playlist for the selected mood, default to happy
        playlist = MOOD_PLAYLISTS.get(mood, MOOD_PLAYLISTS["happy"])
        music_recommendations = [playlist]
    
    return render_template(
        "music.html",
        mood=mood,
        music_recommendations=music_recommendations
    )

if __name__ == "__main__":
    app.run(debug=True)