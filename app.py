from flask import Flask, jsonify, request
from flask_cors import CORS
import uuid

app = Flask(__name__)
CORS(app)

users = []
next_id = 1

@app.route('/users', methods=['GET', 'POST'])
def handle_users():
    global next_id
    
    if request.method == 'POST':
        data = request.get_json()
        if not data or 'username' not in data:
            return jsonify({'error': 'Username required'}), 400
        
        new_user = {
            'id': next_id,
            'username': data['username']
        }
        users.append(new_user)
        next_id += 1
        return jsonify(new_user), 201
    
    # GET - уже есть
    return jsonify(users)

@app.route('/')
def index():
    return "<h1 align='center'>Server is working</h1>"

@app.route('/users/<int:user_id>', methods=['GET', 'PUT', 'DELETE'])
def handle_user(user_id):
    user = next((u for u in users if u['id'] == user_id), None)
    
    if request.method == 'GET':
        if not user:
            return jsonify({'error': 'User not found'}), 404
        return jsonify(user)
    
    elif request.method == 'PUT':
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        data = request.get_json()
        if data.get('username'):
            user['username'] = data['username']
        return jsonify(user)
    
    elif request.method == 'DELETE':
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        users[:] = [u for u in users if u['id'] != user_id]
        return jsonify({'message': 'User deleted'}), 200

if __name__ == '__main__':
    app.run(debug=True)