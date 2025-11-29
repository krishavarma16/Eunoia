from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("summary.html")   # temp only

@app.route("/summary", methods=["POST"])
def summary():
    # Your UI will POST these values
    wellness_score = request.form.get("wellness_score")
    strongest = request.form.get("strongest")
    weakest = request.form.get("weakest")

    # Pass only these values to UI
    return render_template(
        "summary.html",
        wellness_score=wellness_score,
        strongest=strongest,
        weakest=weakest
    )


@app.route("/music", methods=["GET", "POST"])
def music():
    mood = None
    music_recommendations = []

    if request.method == "POST":
        mood = request.form.get("mood", "").lower()

        # Example simple mapping mood → songs
        MOOD_PLAYLISTS = {
    "joy": "https://open.spotify.com/playlist/37i9dQZF1DXdPec7aLTmlC",
    "moody": "https://open.spotify.com/playlist/37i9dQZF1DX3YSRoSdA634",
    "bored": "https://open.spotify.com/playlist/37i9dQZF1DX4WYpdgoIcn6",
    "productive": "https://open.spotify.com/playlist/0vvXsWCC9xrXsKd4FyS8kM",
    "calming": "https://open.spotify.com/playlist/37i9dQZF1DX4sWSpwq3LiO"
}


        # Default to neutral if mood not recognized
        music_recommendations = mood_songs_map.get(mood, mood_songs_map["joy"])

    return render_template(
        "music.html",
        mood=mood,
        music_recommendations=music_recommendations
    )

if __name__ == "__main__":
    app.run(debug=True)
