import os
import psycopg
from flask import Flask, jsonify, render_template

app = Flask(__name__)

# Fitted v1 model; training stays in the model repository.
weights = {'genre_match': 1.4596300155085238, 'vibe_match': 0.9800261658270312, 'size_match': 0.605295879851897, 'over_budget': -0.6947616029992435, 'crowd_age_gap': -0.08139775691237831, 'different_borough': -0.34877716167238765, 'wait_over_limit_min': -0.0358087692444455}

def predict(features):
    score = 7.013277866520579 + sum(weights[name] * float(features[name]) for name in weights)
    return {"score": score, "recommend": score >= 7}

@app.get("/")
def index():
    return render_template("index.html")

@app.get("/venues")
def venues():
    with psycopg.connect(os.environ["DATABASE_URL"]) as connection:
        rows = connection.execute(
            "SELECT name, amenity, addr FROM venues ORDER BY osm_id LIMIT 3"
        ).fetchall()
    return jsonify(rows)

if __name__ == "__main__":
    app.run(port=int(os.environ.get("PORT", 8000)), host="0.0.0.0")
