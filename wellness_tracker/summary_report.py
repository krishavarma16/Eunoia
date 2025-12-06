import random

GENERAL_BADGES = {
    "high": {
        "Wellness Warrior": "The sword of wellness never shined brighter!",
        "Balance Boss": "Health & discipline perfectly aligned!",
        "Peak Performer": "You're functioning like a well-oiled machine!"
    },
    "mid": {
        "Steady Strider": "You're making consistent progress!",
        "Wellness Wanderer": "Exploring healthy balance one step at a time."
    },
    "low": {
        "Fresh Start Seeker": "Small efforts will build habits!",
        "Reset Rookie": "Restarting your wellness journey — proud of you!"
    }
}

BADGE_IMAGES = {
    "Wellness Warrior": "wellness_warrior.png",
    "Balance Boss": "balance_boss.png",
    "Peak Performer": "peak_performer.png",
    "Steady Strider": "steady_strider.png",
    "Reset Rookie": "reset_rookie.png",
    "Fresh Start Seeker": "fresh_start_seeker.png"
}


class SummaryReport:

    def __init__(self, metrics: dict):
        self.metrics = metrics
        self.score = metrics.get("wellness_score", 0)

    def get_general_badge(self):
        if self.score >= 80:
            level = "high"
        elif self.score >= 50:
            level = "mid"
        else:
            level = "low"

        choices = GENERAL_BADGES[level]
        title = random.choice(list(choices.keys()))
        desc = choices[title]
        image = BADGE_IMAGES[title]
        
        return {"title": title, "description": desc, "image": image}

    def get_strong_weak(self):
        temp = {k: v for k, v in self.metrics.items() if k != "wellness_score"}
        strongest = max(temp, key=temp.get)
        weakest = min(temp, key=temp.get)
        return strongest, weakest

    def prepare_summary(self):
        strongest, weakest = self.get_strong_weak()
        
        return {
            "wellness_score": self.score,
            "general_badge": self.get_general_badge(),
            "strongest": strongest,
            "weakest": weakest
        }

