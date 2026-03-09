from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

items = []
current_id = 1


@app.route("/API/items", methods=["GET"])
def get_items():
    return jsonify(items)


@app.route("/API/items", methods=["POST"])
def add_item():
    global current_id
    data = request.json
    text = data.get("text")

    if not text:
        return jsonify({"error": "text required"}), 400

    item = {"id": current_id, "text": text}

    items.append(item)
    current_id += 1

    return jsonify(item), 201


@app.route("/API/items/<int:item_id>", methods=["put"])
def update_item(item_id):
    data = request.json
    text = data.get("text")

    for item in items:
        if item["id"] == item_id:
            item["text"] = text
            return jsonify(item)

    return jsonify({"error": "item not found"}), 404


@app.route("/API/items/<int:item_id>", methods=["delete"])
def delete_item(item_id):
    global items
    items = [item for item in items if item["id"] != item_id]

    return jsonify({"message": "deleted"})


if __name__ == "__main__":
    app.run(debug=True)
