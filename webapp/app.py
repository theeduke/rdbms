from flask import Flask, request, jsonify
from core.engine import Engine
from core.table.row import Row

app = Flask(__name__)

# Single in-memory engine instance
engine = Engine()

# ---- bootstrap schema 

engine.execute(
    "CREATE TABLE users (id INT, name TEXT)"
)


#  routes 

@app.route("/")
def home():
    return {
        "message": "Simple RDBMS demo",
        "routes": [
            "GET    /users",
            "POST   /users",
            "PUT    /users/<id>",
            "DELETE /users/<id>",
        ],
    }


@app.route("/users", methods=["GET"])
def list_users():
    rows = engine.execute("SELECT * FROM users")
    return jsonify(rows)


@app.route("/users", methods=["POST"])
def create_user():
    data = request.json

    if not data or "id" not in data or "name" not in data:
        return {"error": "id and name required"}, 400

    try:
        engine.execute(
            f'INSERT INTO users (id, name) VALUES ({data["id"]}, "{data["name"]}")'
        )
        return {"status": "created"}, 201
    except Exception as e:
        return {"error": str(e)}, 400


@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    data = request.json

    if not data or "name" not in data:
        return {"error": "name required"}, 400

    try:
        updated = engine.execute(
            f'UPDATE users SET name="{data["name"]}" WHERE id={user_id}'
        )

        if updated == 0:
            return {"error": "user not found"}, 404

        return {"status": "updated"}
    except Exception as e:
        return {"error": str(e)}, 400


@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    try:
        deleted = engine.execute(
            f"DELETE FROM users WHERE id={user_id}"
        )

        if deleted == 0:
            return {"error": "user not found"}, 404

        return {"status": "deleted"}
    except Exception as e:
        return {"error": str(e)}, 400



if __name__ == "__main__":
    app.run(debug=True)
