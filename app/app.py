from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory database
todos = []

@app.route("/")
def home():
    return "Welcome to the Enhanced Todo App! 🚀"

# Get all todos
@app.route("/todos", methods=["GET"])
def get_todos():
    return jsonify(todos), 200

# Add a todo
@app.route("/todos", methods=["POST"])
def add_todo():
    data = request.json
    if not data or "task" not in data:
        return jsonify({"error": "Task is required"}), 400
    todo = {"id": len(todos)+1, "task": data["task"], "done": False}
    todos.append(todo)
    return jsonify(todo), 201

# Update a todo as done
@app.route("/todos/<int:todo_id>", methods=["PUT"])
def update_todo(todo_id):
    for todo in todos:
        if todo["id"] == todo_id:
            todo["done"] = True
            return jsonify(todo), 200
    return jsonify({"error": "Todo not found"}), 404

# Delete a todo
@app.route("/todos/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    global todos
    todos = [t for t in todos if t["id"] != todo_id]
    return jsonify({"message": "Deleted"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
