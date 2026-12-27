"""
Knowledge base search service for VivaCode.
Searches internal JSON knowledge base and returns relevant entries.
Implements confidence scoring to determine if fallback search is needed.
"""

import json
import os
from typing import Optional

_knowledge_base: Optional[list[dict]] = None
_exercises: Optional[list[dict]] = None
_lessons: Optional[list[dict]] = None

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")


def _load_json(filename: str) -> list[dict]:
    """Load a JSON data file."""
    filepath = os.path.join(DATA_DIR, filename)
    if not os.path.exists(filepath):
        return []
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def get_knowledge_base() -> list[dict]:
    """Get the knowledge base entries (cached)."""
    global _knowledge_base
    if _knowledge_base is None:
        _knowledge_base = _load_json("knowledge_base.json")
    return _knowledge_base


def get_exercises() -> list[dict]:
    """Get all exercises (cached)."""
    global _exercises
    if _exercises is None:
        _exercises = _load_json("exercises.json")
    return _exercises


def get_exercise_by_id(exercise_id: str) -> Optional[dict]:
    """Get a single exercise by ID."""
    exercises = get_exercises()
    for ex in exercises:
        if ex.get("id") == exercise_id:
            return ex
    return None


def get_lessons() -> list[dict]:
    """Get all lessons (cached)."""
    global _lessons
    if _lessons is None:
        _lessons = _load_json("lessons.json")
    return _lessons


def get_lesson_by_id(lesson_id: str) -> Optional[dict]:
    """Get a single lesson by ID."""
    lessons = get_lessons()
    for lesson in lessons:
        if lesson.get("id") == lesson_id:
            return lesson
    return None


def get_learning_paths() -> list[dict]:
    """Get learning path data."""
    return _load_json("learning_paths.json")


def get_user_progress() -> dict:
    """Get mock user progress data."""
    data = _load_json("user_progress.json")
    return data if data else {}


def search_knowledge(query: str, top_k: int = 5) -> dict:
    """
    Search the internal knowledge base for relevant entries.

    Uses simple keyword matching with confidence scoring.
    Returns results and a confidence flag indicating if external search is needed.

    Args:
        query: Search query string
        top_k: Maximum number of results to return

    Returns:
        Dict with 'results', 'confidence', and 'needs_external_search' fields
    """
    kb = get_knowledge_base()
    if not kb:
        return {
            "results": [],
            "confidence": 0.0,
            "needs_external_search": True,
            "source": "internal",
        }

    query_lower = query.lower()
    query_words = set(query_lower.split())

    scored_results = []
    for entry in kb:
        score = 0.0
        searchable_text = " ".join([
            entry.get("title", ""),
            entry.get("content", ""),
            entry.get("category", ""),
            " ".join(entry.get("tags", [])),
        ]).lower()

        # Exact phrase match (highest score)
        if query_lower in searchable_text:
            score += 5.0

        # Word-level matching
        searchable_words = set(searchable_text.split())
        matching_words = query_words & searchable_words
        if query_words:
            score += (len(matching_words) / len(query_words)) * 3.0

        # Tag bonus
        entry_tags = [t.lower() for t in entry.get("tags", [])]
        for word in query_words:
            if word in entry_tags:
                score += 2.0

        if score > 0:
            scored_results.append({"entry": entry, "score": score})

    # Sort by score descending
    scored_results.sort(key=lambda x: x["score"], reverse=True)
    top_results = scored_results[:top_k]

    # Calculate confidence
    if not top_results:
        confidence = 0.0
    else:
        max_possible = 10.0  # approximate max score
        best_score = top_results[0]["score"]
        confidence = min(best_score / max_possible, 1.0)

    CONFIDENCE_THRESHOLD = 0.3

    return {
        "results": [r["entry"] for r in top_results],
        "confidence": round(confidence, 2),
        "needs_external_search": confidence < CONFIDENCE_THRESHOLD,
        "source": "internal",
    }
