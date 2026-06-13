import socket
import threading
import logging
from typing import List
from backend.store import KVStore

logger = logging.getLogger(__name__)

def parse_command(data: str) -> List[str]:
    """Parses the raw command string into a list of command tokens."""
    return data.strip().split()

def handle_client(conn: socket.socket, addr: tuple, store: KVStore):
    """Handles a single client connection."""
    logger.info(f"New connection from {addr}")
    conn.sendall(b"Welcome to Redis-Lite. Available commands: SET, GET, DEL, INFO, QUIT\r\n> ")
    
    try:
        while True:
            data = conn.recv(1024)
            if not data:
                break
            
            command_line = data.decode('utf-8').strip()
            if not command_line:
                conn.sendall(b"> ")
                continue
            
            tokens = parse_command(command_line)
            if not tokens:
                response = "-ERR Command not recognized."
            else:
                cmd = tokens[0].upper()
                args = tokens[1:]
                
                if cmd == "SET":
                    response = store.SET(args[0], " ".join(args[1:])) if len(args) >= 2 else "-ERR SET requires KEY and VALUE."
                elif cmd == "GET":
                    response = store.GET(args[0]) if len(args) == 1 else "-ERR GET requires a KEY."
                elif cmd == "DEL":
                    response = store.DEL(args[0]) if len(args) == 1 else "-ERR DEL requires a KEY."
                elif cmd == "INFO":
                    response = store.INFO()
                elif cmd == "QUIT":
                    conn.sendall(b"Goodbye!\r\n")
                    break
                else:
                    response = f"-ERR Unknown command '{cmd}'."

            conn.sendall(response.encode('utf-8') + b"\r\n> ")
    except ConnectionResetError:
        logger.warning(f"Connection reset by peer: {addr}")
    except Exception as e:
        logger.error(f"Error handling client {addr}: {e}")
    finally:
        conn.close()
        logger.info(f"Connection closed for {addr}")

def start_tcp_server(host: str, port: int, store: KVStore):
    """Initializes and starts the multi-threaded TCP server."""
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    try:
        server_socket.bind((host, port))
        server_socket.listen(5)
        logger.info(f"TCP Server running on {host}:{port}")
        
        while True:
            conn, addr = server_socket.accept()
            client_thread = threading.Thread(target=handle_client, args=(conn, addr, store))
            client_thread.daemon = True
            client_thread.start()
            
    except Exception as e:
        logger.error(f"TCP server error: {e}")
    finally:
        server_socket.close()
