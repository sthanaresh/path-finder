import json
from pathlib import Path
from config import settings

class ReadData:
    def __init__(self, file_path=settings.storage_path):
        self.file_path = Path(file_path)

    def load_data(self):
        if not self.file_path.exists():
            return []

        with open(self.file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        maze = data["maze"]

        return maze
