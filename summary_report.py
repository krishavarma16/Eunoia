import random

# --------------------------
# Badges & Advice dictionaries
# --------------------------

GENERAL_BADGES = {
    "high": {
        "Wellness Warrior": "The sword of wellness never shined brighter without you!",
        "Balance Boss": "Got your health on track Boss!!",
        "Mindful Monarch": "You truly rule the kingdom of mind and body",
        "Vitality Master": "Your habits are on fire — you're leading with peak wellness.",
        "Peak Performer": "Your daily routine is running at absolute top form.",
        "Zen Champion": "You balance mind and body like a pro.",
        "Thrive Titan": "You're growing stronger in every wellness area."
    },
    "mid": {
        "Steady Strider": "You're moving forward — keep the rhythm.",
        "Calm Cruiser": "You're cruising steadily through your wellness.",
        "Progress Pilot": "Your wellness journey is on the right track.",
        "Better-Each-Day Rider": "Small gains daily are adding up.",
        "Wellness Wanderer": "Exploring balance one step at a time."
    },
    "low": {
        "Reboot Beginner": "You're restarting — every small effort counts.",
        "Wellness Starter": "A fresh beginning to build healthier habits.",
        "Reset Rookie": "A simple reset can change everything.",
        "Small-Step Sprout": "Tiny steps will help you grow stronger.",
        "Fresh Start Seeker": "A new chapter begins today.",
        "Rookie Recharger": "You're starting your wellness journey — keep going."
    }
}

BADGE_IMAGES = {
    # High level badges
    "Wellness Warrior": "/static/images/badges/wellness-warrior.png",
    "Balance Boss": "/static/images/badges/balance-boss.png",
    "Mindful Monarch": "/static/images/badges/mindful-monarch.png",
    "Vitality Master": "/static/images/badges/vitality-master.png",
    "Peak Performer": "/static/images/badges/peak-performer.png",
    "Zen Champion": "/static/images/badges/zen-champion.png",
    "Thrive Titan": "/static/images/badges/thrive-titan.png",
    
    # Mid level badges
    "Steady Strider": "/static/images/badges/steady-strider.png",
    "Calm Cruiser": "/static/images/badges/calm-cruiser.png",
    "Progress Pilot": "/static/images/badges/progress-pilot.png",
    "Better-Each-Day Rider": "/static/images/badges/better-each-day-rider.png",
    "Wellness Wanderer": "/static/images/badges/wellness-wanderer.png",
    
    # Low level badges
    "Reboot Beginner": "/static/images/badges/reboot-beginner.png",
    "Wellness Starter": "/static/images/badges/wellness-starter.png",
    "Reset Rookie": "/static/images/badges/reset-rookie.png",
    "Small-Step Sprout": "/static/images/badges/small-step-sprout.png",
    "Fresh Start Seeker": "/static/images/badges/fresh-start-seeker.png",
    "Rookie Recharger": "/static/images/badges/rookie-recharger.png"
}

SPECIFIC_BADGES = {
    "high": {
        "water": ["Hydra Hero", "Hydrophile"],
        "sleep": ["Sleep Sage", "SleepySloth"],
        "mood":  ["Mood Maestro", "Moodmaster"],
        "study": ["Study Samurai", "StudyWiz"]
    },
    "mid": {
        "water": ["Hydra Helper", "Hydratingintern"],
        "sleep": ["Dream Drifter", "Sleepyowl"],
        "study": ["Steadyreader", "level5learner"],
        "mood": ["MoodMendor", "Moodwellmatched"]
    },
    "low": {
        "sleep": ["Rest Rebel", "LateNightOwl", "InsomniaVamp"],
        "water": ["Hydration Hatchling", "DryDesert"],
        "mood": ["Mood Starter", "Moodymismatch"]
    }
}

ADVICE = {
    "sleep": {
        "low": [
            "You didn't sleep well — try going to bed earlier and avoid screens 1 hour before sleep.",
            "Short sleep today. Aim for a consistent bedtime to recover your energy."
        ],
        "mid": ["Sleep was okay, but not enough. Try improving your schedule by 20–30 minutes."],
        "high": ["Great sleep! Keep maintaining your rhythm.", "You're well-rested. Protect your routine!"]
    },
    "mood": {
        "low": ["Your mood is low today. Try gentle activities like a walk or uplifting music."],
        "mid": ["Your mood is okay — a small positive habit can lift it higher."],
        "high": ["Your mood is shining — keep the energy flowing!"]
    },
    "study": {
        "low": ["Try a 20-minute focus session to get started."],
        "mid": ["Not bad! A bit more focus time will help you meet your goal."],
        "high": ["Great focus today! Keep maintaining your discipline."]
    },
    "water": {
        "low": ["Drink more water — your body needs it today."],
        "mid": ["Hydration is okay — a little more will help."],
        "high": ["Excellent hydration today! Keep sipping."]
    },
    "overall": {
        "low": ["You're struggling today. Start with one simple habit."],
        "mid": ["You're doing okay — improving one weak area will help."],
        "high": ["Amazing balance today! Keep it up!"]
    }
}

# --------------------------------------------------------
# SummaryReport CLASS - prepares everything for the UI
# --------------------------------------------------------

class SummaryReport:

    def __init__(self, metrics: dict):
        """
        metrics must contain:
        {
            "sleep": int,
            "study": int,
            "mood": int,
            "water": int,
            "wellness_score": int
        }
        """
        self.metrics = metrics
        self.score = metrics.get("wellness_score", 0)

    # ---------------- GENERAL BADGE ---------------- #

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
        
        return {
            "title": title, 
            "description": desc,
            "image": image
        }

    # ---------------- SPECIFIC BADGES ---------------- #

    def get_specific_badges(self):
        result = {}
        for cat, value in self.metrics.items():
            if cat == "wellness_score":
                continue

            if value >= 8:
                level = "high"
            elif value >= 5:
                level = "mid"
            else:
                level = "low"

            if cat in SPECIFIC_BADGES[level]:
                result[cat] = random.choice(SPECIFIC_BADGES[level][cat])
            else:
                result[cat] = None
        return result

    # ---------------- ADVICE ---------------- #

    def get_daily_advice(self):
        advice = {}
        for cat, value in self.metrics.items():
            if cat == "wellness_score":
                continue

            if value >= 8:
                level = "high"
            elif value >= 5:
                level = "mid"
            else:
                level = "low"

            advice[cat] = random.choice(ADVICE[cat][level])
        return advice

    # ---------------- STRONG & WEAK ---------------- #

    def get_strong_weak(self):
        temp = {k: v for k, v in self.metrics.items() if k != "wellness_score"}
        strongest = max(temp, key=temp.get)
        weakest = min(temp, key=temp.get)
        return strongest, weakest

    # ---------------- MASTER: PACKAGE RESPONSE ---------------- #

    def prepare_summary(self):
        strongest, weakest = self.get_strong_weak()

        return {
            "wellness_score": self.score,
            "general_badge": self.get_general_badge(),
            "specific_badges": self.get_specific_badges(),
            "advice": self.get_daily_advice(),
            "week_metrics": {k: v for k, v in self.metrics.items() if k != "wellness_score"},
            "strongest": {strongest: self.metrics[strongest]},
            "weakest": {weakest: self.metrics[weakest]},
            "focus_line": f"Focus on {weakest} to improve your balance today."
        }