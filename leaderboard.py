import json
import os
import turtle

SCORES_FILE = "scores.json"

def load_scores():
    if not os.path.exists(SCORES_FILE):
        return []
    try:
        with open(SCORES_FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_score(name, score):
    scores = load_scores()
    scores.append({"name": name, "score": score})
    scores.sort(key=lambda x: x["score"], reverse=True)
    scores = scores[:10]
    with open(SCORES_FILE, "w") as f:
        json.dump(scores, f, indent=2)

def show_leaderboard(wn):
    scores = load_scores()

    t = turtle.Turtle()
    t.hideturtle(); t.penup()
    t.color("yellow"); t.goto(0, 210)
    t.write("LEADERBOARD", align="center", font=("Courier", 22, "bold"))

    if not scores:
        t.color("white"); t.goto(0, 150)
        t.write("No scores yet!", align="center", font=("Courier", 14, "normal"))
    else:
        y = 160
        for i, entry in enumerate(scores):
            line = str(i + 1) + ".  " + entry["name"] + " - " + str(entry["score"])
            t.color("gold" if i == 0 else "white")
            t.goto(0, y)
            t.write(line, align="center", font=("Courier", 14, "normal"))
            y -= 30

    wn.update()