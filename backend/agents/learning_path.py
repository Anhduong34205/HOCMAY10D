"""
Learning Path Agent — manages learning progression, recommends next topics.
"""

from services.knowledge_search import get_learning_paths, get_user_progress


async def get_current_path() -> dict:
    """Get the current learning path with progress overlay."""
    paths = get_learning_paths()
    progress = get_user_progress()
    completed_topics = progress.get("completed_topics", []) if isinstance(progress, dict) else []

    # Overlay progress onto learning path
    for chapter in paths:
        completed_in_chapter = 0
        sub_goals = chapter.get("sub_goals", [])
        for goal in sub_goals:
            if goal.get("id") in completed_topics:
                goal["status"] = "completed"
                completed_in_chapter += 1
            elif goal.get("status") != "locked":
                goal["status"] = goal.get("status", "locked")

        total = len(sub_goals) if sub_goals else 1
        chapter["progress"] = round((completed_in_chapter / total) * 100)

    return {
        "agent": "learning_path",
        "path": paths,
    }


async def recommend_next(progress_data: dict = None) -> dict:
    """Recommend the next topic to study based on progress."""
    if progress_data is None:
        progress_data = get_user_progress()

    completed = progress_data.get("completed_topics", []) if isinstance(progress_data, dict) else []
    paths = get_learning_paths()

    # Find first incomplete topic
    for chapter in paths:
        for goal in chapter.get("sub_goals", []):
            if goal.get("id") not in completed and goal.get("status") != "locked":
                return {
                    "agent": "learning_path",
                    "recommendation": {
                        "chapter": chapter.get("title", ""),
                        "topic": goal.get("title", ""),
                        "difficulty": goal.get("difficulty", ""),
                        "description": goal.get("description", ""),
                    },
                }

    return {
        "agent": "learning_path",
        "recommendation": {
            "chapter": "Hoàn thành!",
            "topic": "Bạn đã hoàn thành tất cả chủ đề",
            "difficulty": "",
            "description": "Chúc mừng! Hãy thử các bài tập nâng cao.",
        },
    }
