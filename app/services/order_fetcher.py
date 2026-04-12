import json
from pathlib import Path
from typing import List, Dict


class OrderFetcher:
    def __init__(self, source_path: str = "data/mock_orders.json") -> None:
        self.source_path = Path(source_path)

    def fetch(self) -> List[Dict]:
        if not self.source_path.exists():
            raise FileNotFoundError(f"{self.source_path} not found")

        with self.source_path.open("r", encoding="utf-8") as f:
            data = json.load(f)

        return data
