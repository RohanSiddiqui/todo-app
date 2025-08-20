from flask import Flask, request, jsonify

app = Flask(__name__)
todos = []

@app.route('/todos', methods=['GET'])
def get_todos():
    return jsonify(todos)

@app.route('/todos', methods=['POST'])
def add_todo():
    data = request.json
    todos.append({"task": data["task"]})
    return jsonify({"message": "Task added!"}), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
