import threading
from typing import Any, Dict
import logging

logger = logging.getLogger(__name__)

class KVStore:
    def __init__(self):
        self.store: Dict[str, Any] = {}
        self.lock = threading.RLock()

    def SET(self, key: str, value: Any) -> str:
        if not isinstance(key, str):
            return "-ERR Key must be a string." 
        with self.lock:
            self.store[key] = value
        logger.debug(f"SET key: {key}")
        return "+OK"

    def GET(self, key: str) -> str:
        with self.lock:
            value = self.store.get(key)
        return str(value) if value is not None else "(nil)"

    def DEL(self, key: str) -> str:
        with self.lock:
            if key in self.store:
                del self.store[key]
                logger.debug(f"DEL key: {key}")
                return ":1" 
            return ":0"

    def INFO(self) -> str:
        with self.lock:
            return f"Keys stored: {len(self.store)}"
