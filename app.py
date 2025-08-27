from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

menu = [
    {"id": 1, "name": "Χωριάτικη σαλάτα", "allergens": []},
    {"id": 2, "name": "Μουσακάς", "allergens": ["γάλα", "αυγά"]},
    {"id": 3, "name": "Σουβλάκι χοιρινό", "allergens": []},
    {"id": 4, "name": "Σπαγγέτι καρμπονάρα", "allergens": ["γλουτένη", "γάλα", "αυγά"]},
    {"id": 5, "name": "Γαρίδες σαγανάκι", "allergens": ["οστρακοειδή", "γάλα"]}
]

@app.route("/menu", methods=["GET"])
def get_menu():
    return jsonify(menu), 200

@app.route("/order", methods=["POST"])
def order():
    data = request.get_json(force=True) or {}
    dish_ids = data.get("dishes", [])
    allergens = set()
    selected_items = []

    id_map = {item["id"]: item for item in menu}
    for dish_id in dish_ids:
        dish = id_map.get(dish_id)
        if dish:
            selected_items.append(dish)
            allergens.update(dish.get("allergens", []))

    return jsonify({
        "allergens": sorted(list(allergens)),
        "selected": selected_items
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
