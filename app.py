import json
import os
from flask import Flask, render_template, abort, request

app = Flask(__name__)

# Загружаем факты из JSON
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FACTS_FILE = os.path.join(BASE_DIR, "facts.json")

with open(FACTS_FILE, "r", encoding="utf-8") as f:
    DATA = json.load(f)

FACTS = DATA["facts"]


@app.route("/")
def index():
    """Главная страница с кратким введением и случайным фактом."""
    import random
    random_fact = random.choice(FACTS)
    return render_template("index.html", fact=random_fact, total=len(FACTS))


@app.route("/facts")
def facts_list():
    """Список всех фактов с фильтрацией по категории."""
    category = request.args.get("category", "").strip()
    categories = sorted({f["category"] for f in FACTS})

    if category:
        filtered = [f for f in FACTS if f["category"] == category]
    else:
        filtered = FACTS

    return render_template(
        "facts.html",
        facts=filtered,
        categories=categories,
        current_category=category,
    )


@app.route("/fact/<int:fact_id>")
def fact_detail(fact_id: int):
    """Детальная страница одного факта."""
    fact = next((f for f in FACTS if f["id"] == fact_id), None)
    if fact is None:
        abort(404)
    return render_template("fact.html", fact=fact)


@app.errorhandler(404)
def not_found(error):
    return render_template("base.html", error="Страница не найдена"), 404


if __name__ == "__main__":
    app.run(debug=True)