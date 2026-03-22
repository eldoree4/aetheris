"""Flask dashboard for real-time monitoring."""
from flask import Flask, render_template, jsonify
from flask_socketio import SocketIO
import json
import os

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route('/')
def index():
    return render_template('dashboard.html')

@app.route('/api/logs')
def get_logs():
    if not os.path.exists('campaign.log'):
        return jsonify([])
    with open('campaign.log') as f:
        lines = f.readlines()
    logs = [json.loads(line) for line in lines[-100:]]
    return jsonify(logs)

@socketio.on('connect')
def handle_connect():
    socketio.emit('connected', {'data': 'Connected'})

def start(port=5000):
    # Bind ke semua interface (0.0.0.0) agar bisa diakses dari luar
    socketio.run(app, host='0.0.0.0', port=port, debug=False)
