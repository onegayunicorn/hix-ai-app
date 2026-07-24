# src/core/asset_manager.py
# HIX AI APP — Asset Manager

import json
import csv
import logging
from typing import Dict, List, Optional

logger = logging.getLogger(__name__)

ASSET_CATEGORIES = [
    "General", "Creative & Design", "Marketing & Growth",
    "Research & Insights", "Learning & Education", "Unclassified",
]
ASSET_TYPES = [
    "Image", "Slides", "Video", "Story to Video",
    "Social Media Post", "Poster Design", "Rich Text",
]
LANGUAGES = ["English", "Japanese", "Korean", "Portuguese", "Spanish"]


class AssetManager:
    def __init__(self, index_path: str = "config/asset_index.csv"):
        self.index_path = index_path
        self.assets: List[Dict] = []
        self._load_index()

    def _load_index(self):
        try:
            with open(self.index_path, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                self.assets = list(reader)
            logger.info(f"Loaded {len(self.assets)} assets from index")
        except FileNotFoundError:
            logger.warning("Asset index not found, starting empty")

    def list(self, category: Optional[str] = None,
             asset_type: Optional[str] = None,
             language: Optional[str] = None) -> List[Dict]:
        result = self.assets
        if category:
            result = [a for a in result if a.get("category") == category]
        if asset_type:
            result = [a for a in result if a.get("type") == asset_type]
        if language:
            result = [a for a in result if a.get("language") == language]
        return result

    def get(self, asset_id: str) -> Optional[Dict]:
        for a in self.assets:
            if a.get("id") == asset_id:
                return a
        return None

    def search(self, keyword: str) -> List[Dict]:
        kw = keyword.lower()
        return [a for a in self.assets
                if kw in a.get("name", "").lower()
                or kw in a.get("category", "").lower()]

    def stats(self) -> Dict:
        by_cat: Dict[str, int] = {}
        by_type: Dict[str, int] = {}
        by_lang: Dict[str, int] = {}
        for a in self.assets:
            by_cat[a.get("category", "Unknown")] = by_cat.get(a.get("category"), 0) + 1
            by_type[a.get("type", "Unknown")] = by_type.get(a.get("type"), 0) + 1
            by_lang[a.get("language", "Unknown")] = by_lang.get(a.get("language"), 0) + 1
        return {
            "total": len(self.assets),
            "by_category": by_cat,
            "by_type": by_type,
            "by_language": by_lang,
        }
