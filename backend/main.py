import threading
import logging
import sys
import os
from backend.config import Config
from backend.store import KVStore
from backend.tcp_server import start_tcp_server
from backend.api import create_app

# Configure structured logging
logging.basicConfig(
    level=logging.DEBUG if Config.DEBUG else logging.INFO,
    format='%(asctime)s [%(levelname)s] %(name)s: %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger(__name__)

# Initialize single global store
store = KVStore()

# Create Flask app
static_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'frontend/dist')
app = create_app(store, static_folder=static_dir)

def run():
    logger.info("Starting Redis-Lite application...")
    
    # Start TCP server in a daemon thread
    tcp_thread = threading.Thread(
        target=start_tcp_server, 
        args=(Config.HOST, Config.TCP_PORT, store), 
        daemon=True
    )
    tcp_thread.start()
    logger.info("TCP server thread started.")

    # Start HTTP server using a production-grade WSGI server
    from waitress import serve
    logger.info(f"Starting HTTP WSGI server on {Config.HOST}:{Config.HTTP_PORT}")
    serve(app, host=Config.HOST, port=Config.HTTP_PORT)

if __name__ == '__main__':
    run()
