from flask import Flask, request, jsonify

app = Flask(__name__)

# Simple in-memory stores 
users_by_card = {}  # card_id -> username
drinks_by_user = {}  # username -> list of scanned barcodes

@app.route('/register_card', methods=['POST'])
def register_card():
    data = request.json
    card_id = data.get('card_id')
    username = data.get('username')

    if not card_id or not username:
        return jsonify({'error': 'card_id and username required'}), 400

    users_by_card[card_id] = username
    if username not in drinks_by_user:
        drinks_by_user[username] = []

    return jsonify({'status': 'registered', 'card_id': card_id, 'username': username})

@app.route('/scan_card', methods=['POST'])
def scan_card():
    data = request.json
    card_id = data.get('card_id')

    if not card_id:
        return jsonify({'error': 'card_id required'}), 400

    username = users_by_card.get(card_id)

    if not username:
        return jsonify({'error': 'card not registered'}), 404

    return jsonify({'username': username})

@app.route('/scan_barcode', methods=['POST'])
def scan_barcode():
    data = request.json
    card_id = data.get('card_id')
    barcode = data.get('barcode')

    if not card_id or not barcode:
        return jsonify({'error': 'card_id and barcode required'}), 400

    username = users_by_card.get(card_id)
    if not username:
        return jsonify({'error': 'card not registered'}), 404

    drinks_by_user.setdefault(username, []).append(barcode)

    return jsonify({
        'username': username,
        'barcode_received': barcode,
        'total_scanned_for_user': len(drinks_by_user[username])
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)