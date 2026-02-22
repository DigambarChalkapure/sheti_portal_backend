from flask import Flask, jsonify, request
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')

def load_data(filename):
    filepath = os.path.join(DATA_DIR, filename)
    if not os.path.exists(filepath):
        return []
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_data(filename, data):
    filepath = os.path.join(DATA_DIR, filename)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

@app.route('/api/schemes', methods=['GET'])
def get_schemes():
    return jsonify(load_data('schemes.json'))

@app.route('/api/rainfall', methods=['GET'])
def get_rainfall():
    return jsonify(load_data('rainfall.json'))

@app.route('/api/market_prices', methods=['GET'])
def get_market_prices():
    return jsonify(load_data('market_prices.json'))

@app.route('/api/irrigation', methods=['GET'])
def get_irrigation():
    return jsonify(load_data('irrigation.json'))

@app.route('/api/crops', methods=['GET'])
def get_crops():
    return jsonify(load_data('crops.json'))

@app.route('/api/beneficiaries', methods=['GET'])
def get_beneficiaries():
    users = load_data('users.json')
    # Return only necessary details for public list
    beneficiaries = [{
        'name': u['name'],
        'district': u['district'],
        'taluka': u['taluka']
    } for u in users]
    return jsonify(beneficiaries)

@app.route('/api/register', methods=['POST'])
def register():
    data = request.json
    users = load_data('users.json')
    
    # Simple validation (check if adhaar already exists)
    for user in users:
        if user.get('adhaar') == data.get('adhaar'):
            return jsonify({'error': 'User already registered with this Adhaar'}), 400
            
    users.append(data)
    save_data('users.json', users)
    return jsonify({'message': 'Registration successful', 'user': data}), 201

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    users = load_data('users.json')
    
    # Simple login by Mobile and Adhaar (as password replacement for simplicity)
    mobile = data.get('mobile')
    adhaar = data.get('adhaar')
    
    for user in users:
        if user.get('mobile') == mobile and user.get('adhaar') == adhaar:
            return jsonify({'message': 'Login successful', 'user': user}), 200
            
    return jsonify({'error': 'Invalid credentials'}), 401

if __name__ == '__main__':
    app.run(debug=True, port=5000)
