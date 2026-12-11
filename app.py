from flask import Flask, render_template

app = Flask(__name__)

PROJECTS = [
    {
        "title": "Quadratic Roots",
        "category": "Python · Math",
        "description": (
            "A small solver for quadratic equations. It checks the discriminant "
            "first so it can distinguish two real roots, one repeated root, and "
            "equations with no real roots."
        ),
        "tools": ["Python", "math"],
    },
    {
        "title": "Football Tournament Bot",
        "category": "Python · Telegram",
        "description": (
            "A Telegram bot for registering teams, recording match scores, and "
            "showing league standings. The table uses points, goal difference, "
            "and goals scored to break ties."
        ),
        "tools": ["Python", "Telegram Bot API", "JSON"],
    },
    {
        "title": "Tip Calculator",
        "category": "Python · Everyday tools",
        "description": (
            "A command-line calculator that asks for a bill and tip percentage, "
            "then prints the tip and total to two decimal places."
        ),
        "tools": ["Python", "formatted output"],
    },
]


@app.route("/")
def home():
    return render_template("index.html", title="Home")


@app.route("/about")
def about():
    return render_template("about.html", title="About")


@app.route("/projects")
def projects():
    return render_template("projects.html", title="Projects", projects=PROJECTS)


@app.route("/contact")
def contact():
    return render_template("contact.html", title="Contact")


if __name__ == "__main__":
    app.run(debug=True)
