# storage.py - persistencia simple en JSON
import json
from pathlib import Path
from typing import Any, Dict

STORAGE_FILE = Path(".synthex_state.json")

def save_state(state: Dict[str, Any]) -> None:
    STORAGE_FILE.write_text(json.dumps(state, indent=2, ensure_ascii=False))

def load_state() -> Dict[str, Any]:
    if STORAGE_FILE.exists():
        return json.loads(STORAGE_FILE.read_text())
    return {}
