from __future__ import annotations
import json
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import List, Optional

DATA_PATH = Path(__file__).parent.parent / "data" / "movies.json"

@dataclass
class Movie:
    title: str
    year: Optional[int] = None
    tags: List[str] = None
    note: str = ""
    watched: bool = False
    rating: Optional[int] = None

    def to_dict(self):
        d = asdict(self)
        # Normalize
        d["tags"] = list(self.tags or [])
        return d


def _load_raw() -> dict:
    if not DATA_PATH.exists():
        return {"movies": []}
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def _save_raw(data: dict) -> None:
    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    tmp = DATA_PATH.with_suffix(".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    tmp.replace(DATA_PATH)


def all_movies() -> List[Movie]:
    raw = _load_raw()
    return [Movie(**m) for m in raw.get("movies", [])]


def add_movie(m: Movie) -> None:
    raw = _load_raw()
    # dedupe by title (case-insensitive)
    titles = {x["title"].lower() for x in raw.get("movies", [])}
    if m.title.lower() in titles:
        raise ValueError(f"Movie already exists: {m.title}")
    raw.setdefault("movies", []).append(m.to_dict())
    _save_raw(raw)


def update_movie(title: str, **updates) -> bool:
    raw = _load_raw()
    changed = False
    for m in raw.get("movies", []):
        if m.get("title", "").lower() == title.lower():
            m.update({k: v for k, v in updates.items() if v is not None})
            changed = True
            break
    if changed:
        _save_raw(raw)
    return changed


def remove_movie(title: str) -> bool:
    raw = _load_raw()
    before = len(raw.get("movies", []))
    raw["movies"] = [m for m in raw.get("movies", []) if m.get("title", "").lower() != title.lower()]
    if len(raw["movies"]) != before:
        _save_raw(raw)
        return True
    return False


def search(query: str | None = None, tag: Optional[str] = None, pending: bool | None = None) -> List[Movie]:
    res = all_movies()
    if query:
        q = query.lower()
        res = [m for m in res if q in (m.title.lower() + " " + (m.note or "").lower())]
    if tag:
        t = tag.lower()
        res = [m for m in res if any((m.tags or []) and t in x.lower() for x in (m.tags or []))]
    if pending is not None:
        res = [m for m in res if (not m.watched) == bool(pending)] if pending else [m for m in res if m.watched]
    return res
