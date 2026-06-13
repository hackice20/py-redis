from flask import Flask, request, jsonify, send_from_directory
import os
import logging
from backend.store import KVStore
from backend.tcp_server import parse_command

logger = logging.getLogger(__name__)

def create_app(store: KVStore, static_folder: str = '../frontend/dist'):
    app = Flask(__name__, static_folder=static_folder)

    @app.route('/api/command', methods=['POST'])
    def command():
        data = request.json
        if not data or 'command' not in data:
            return jsonify({'error': 'No command provided'}), 400
        
        command_line = data['command'].strip()
        tokens = parse_command(command_line)
        if not tokens:
            return jsonify({'response': '-ERR Command not recognized.'})
            
        cmd = tokens[0].upper()
        args = tokens[1:]
        
        try:
            if cmd == "SET":
                response = store.SET(args[0], " ".join(args[1:])) if len(args) >= 2 else "-ERR SET requires KEY and VALUE."
            elif cmd == "GET":
                response = store.GET(args[0]) if len(args) == 1 else "-ERR GET requires a KEY."
            elif cmd == "DEL":
                response = store.DEL(args[0]) if len(args) == 1 else "-ERR DEL requires a KEY."
            elif cmd == "INFO":
                response = store.INFO()
            else:
                response = f"-ERR Unknown command '{cmd}'."
        except Exception as e:
            logger.error(f"Error executing command: {e}")
            response = "-ERR Internal server error."

        return jsonify({'response': response})

    @app.route('/api/state', methods=['GET'])
    def get_state():
        with store.lock:
            # Shallow copy prevents modification during serialization
            current_store = store.store.copy()
            current_info = store.INFO()
            
        return jsonify({
            'store': current_store,
            'info': current_info
        })

    @app.route('/', defaults={'path': ''})
    @app.route('/<path:path>')
    def serve(path):
        if path != "" and os.path.exists(os.path.join(app.static_folder, path)):
            return send_from_directory(app.static_folder, path)
        else:
            return send_from_directory(app.static_folder, 'index.html')

    return app
