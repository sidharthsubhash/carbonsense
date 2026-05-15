from flask import Flask, jsonify, request
from simulator import get_simulated_data
from data_loader import get_dataset_data
from ai_logic import process_ai
from db import init_db, log_data

app = Flask(__name__)

MODE = "dataset"

init_db()


@app.route("/health")
def health():
    return jsonify({
        "status": "ok"
    })


@app.route("/mode", methods=["GET", "POST"])
def mode():
    global MODE

    if request.method == "POST":
        new_mode = request.json.get("mode")

        if new_mode in ["sim", "dataset"]:
            MODE = new_mode

            return jsonify({
                "mode": MODE
            })

        return jsonify({
            "error": "Invalid mode"
        }), 400

    return jsonify({
        "mode": MODE
    })


@app.route("/data")
def data():
    if MODE == "sim":
        raw_data = get_simulated_data()
    else:
        raw_data = get_dataset_data()

    processed = process_ai(raw_data)

    log_data(processed)

    return jsonify(processed)


if __name__ == "__main__":
    app.run(debug=True)