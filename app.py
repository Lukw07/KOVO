### Flask server (app.py) with Flask-SocketIO
from flask import Flask, render_template
from flask_socketio import SocketIO
import os

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins='*')

connected_users = 0

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('connect')
def handle_connect():
    global connected_users
    connected_users += 1
    socketio.emit('user_count', {'count': connected_users})

@socketio.on('disconnect')
def handle_disconnect():
    global connected_users
    connected_users -= 1
    socketio.emit('user_count', {'count': connected_users})

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000)