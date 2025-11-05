from flask import Flask, jsonify, request

app = Flask(__name__)

users = {
    1: {"id": 1, "name": "Pranav", "email": "pranav@example.com"},
    2: {"id": 2, "name": "Vinayak", "email": "vinayak@example.com"}
}
next_id = 3

@app.route('/users', methods=['GET'])
def list_users():
    return jsonify(list(users.values()))

@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    u = users.get(user_id)
    if not u:
        return jsonify({'error': 'User not found'}), 404
    return jsonify(u)

@app.route('/users', methods=['POST'])
def create_user():
    global next_id
    data = request.get_json()
    if not data or 'name' not in data or 'email' not in data:
        return jsonify({'error': 'name and email required'}), 400

    user = {'id': next_id, 'name': data['name'], 'email': data['email']}
    users[next_id] = user
    next_id += 1
    return jsonify(user), 201


if __name__ == '__main__':
    app.run(port=5001)
