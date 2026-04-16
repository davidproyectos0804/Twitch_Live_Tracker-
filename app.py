from flask import Flask, jsonify, request, render_template
from services.twitch_service import get_streams
import config
app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/streamers")
def streamers():
    data = get_streams(config.STREAMERS)
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)