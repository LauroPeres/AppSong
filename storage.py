import flet as ft
import flet_audio as fta
import search as sr
import time
import json
import os
import sys
from pathlib import Path


def get_storage_path():
    import sys
    import os
    from pathlib import Path
    

    if getattr(sys, 'frozen', False):
        base_path = Path(sys.executable).parent
    else:
        base_path = Path(__file__).parent
    

    data_dir = base_path / "data"
    data_dir.mkdir(exist_ok=True)
    
    return data_dir / "playlists.json"

def save_playlists(playlists):
    try:
        file_path = get_storage_path()
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(playlists, f, indent=2, ensure_ascii=False)
        return True
    except Exception as e:
        return False

def load_playlists():
    try:
        file_path = get_storage_path()
        if file_path.exists():
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data
    except:
        pass
    return []