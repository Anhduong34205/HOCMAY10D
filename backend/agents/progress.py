"""
Progress Agent — tracks exercise completion, skills, study stats.
"""

from services.knowledge_search import get_user_progress, get_exercises


async def get_profile_data() -> dict:
    """Get full user profile with progress, skills, and stats."""
    progress = get_user_progress()
    if not isinstance(progress, dict):
        progress = {}

    exercises = get_exercises()
    completed_ids = progress.get("completed_exercises", [])

    completed_exercises = [
        ex for ex in exercises if ex.get("id") in completed_ids
    ]

    return {
        "agent": "progress",
        "profile": {
            "name": progress.get("name", "Sinh Viên"),
            "department": progress.get("department", "Khoa CNTT"),
            "level": progress.get("level", 1),
            "xp": progress.get("xp", 0),
            "stats": {
                "exercises_completed": len(completed_ids),
                "study_hours": progress.get("study_hours", 0),
                "documents_read": progress.get("documents_read", 0),
                "streak_days": progress.get("streak_days", 0),
            },
            "skills": progress.get("skills", []),
            "completed_exercises": [
                {
                    "title": ex.get("title", ""),
                    "difficulty": ex.get("difficulty", ""),
                    "completed_date": ex.get("completed_date", ""),
                }
                for ex in completed_exercises
            ],
            "weaknesses": progress.get("weaknesses", []),
        },
    }


async def mark_exercise_completed(exercise_id: str) -> dict:
    """Mark an exercise as completed (in-memory for demo)."""
    progress = get_user_progress()
    if not isinstance(progress, dict):
        return {"agent": "progress", "success": False, "message": "No progress data"}

    completed = progress.get("completed_exercises", [])
    if exercise_id not in completed:
        completed.append(exercise_id)
        progress["completed_exercises"] = completed

    return {
        "agent": "progress",
        "success": True,
        "message": f"Đã đánh dấu hoàn thành bài tập {exercise_id}",
    }
