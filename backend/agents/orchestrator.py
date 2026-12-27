"""
Multi-Agent Orchestrator — routes incoming requests to the appropriate agent(s)
and coordinates multi-agent responses.

This is the brain of the VivaCode multi-agent system.
"""

from agents import coding_practice, tutor, retrieval


def classify_intent(message: str) -> str:
    """
    Classify user intent to determine which agent(s) to invoke.

    Returns one of:
        "code_help"    → Coding Practice Agent
        "theory"       → Tutor Agent
        "search"       → Retrieval Agent
        "debug"        → Coding Practice Agent (debug mode)
        "general"      → Tutor + Retrieval
    """
    msg_lower = message.lower()

    # Code-related keywords
    code_keywords = [
        "code", "lỗi code", "debug", "chạy", "compile", "syntax",
        "chương trình", "hàm", "function", "biến", "variable",
        "vòng lặp", "loop", "if else", "class", "import",
        "sửa code", "fix", "bug", "error", "exception",
        "print", "input", "def ", "return", "for ", "while ",
    ]
    debug_keywords = ["debug", "lỗi", "error", "bug", "sai", "không chạy", "fix"]
    theory_keywords = [
        "là gì", "giải thích", "khái niệm", "lý thuyết", "tại sao",
        "cách hoạt động", "ý nghĩa", "so sánh", "khác nhau",
        "khi nào", "nên dùng", "best practice", "pep 8",
        "thuật toán", "algorithm", "complexity", "big o",
    ]
    search_keywords = [
        "tìm", "search", "tra cứu", "tài liệu", "documentation",
        "reference", "ví dụ", "example", "cú pháp", "syntax of",
    ]

    # Check debug first (subset of code)
    if any(kw in msg_lower for kw in debug_keywords):
        if any(kw in msg_lower for kw in ["code", "chương trình", "```"]):
            return "debug"

    # Check code help
    if any(kw in msg_lower for kw in code_keywords):
        return "code_help"

    # Check theory
    if any(kw in msg_lower for kw in theory_keywords):
        return "theory"

    # Check search
    if any(kw in msg_lower for kw in search_keywords):
        return "search"

    # Default: general question → use tutor + retrieval
    return "general"


async def orchestrate(
    message: str,
    code: str = "",
    language: str = "python",
    exercise_context: str = "",
    conversation_history: list[dict] | None = None,
) -> dict:
    """
    Main orchestration function. Classifies intent and routes to agents.

    Args:
        message: User's message
        code: Optional code context
        language: Programming language (default: python)
        exercise_context: Optional exercise description for context
        conversation_history: Optional chat history

    Returns:
        Dict with agent responses from multiple agents
    """
    intent = classify_intent(message)
    responses = {
        "intent": intent,
        "agents_invoked": [],
        "responses": [],
    }

    if intent == "debug":
        # Coding Practice Agent handles debug
        debug_result = await coding_practice.debug_code(
            code=code or message,
            language=language,
        )
        responses["agents_invoked"].append("coding_practice")
        responses["responses"].append(debug_result)

        # Also check retrieval for related knowledge
        retrieval_result = await retrieval.retrieve_and_answer(message)
        if retrieval_result["confidence"] > 0.2:
            responses["agents_invoked"].append("retrieval")
            responses["responses"].append(retrieval_result)

    elif intent == "code_help":
        # Coding Practice Agent for code analysis
        if code:
            analysis = await coding_practice.analyze_code(
                code=code,
                language=language,
                exercise_context=exercise_context,
            )
            responses["agents_invoked"].append("coding_practice")
            responses["responses"].append(analysis)
        else:
            # No code provided, treat as tutor question about coding
            answer = await tutor.answer_question(message)
            responses["agents_invoked"].append("tutor")
            responses["responses"].append(answer)

    elif intent == "theory":
        # Tutor Agent for theory
        answer = await tutor.answer_question(message)
        responses["agents_invoked"].append("tutor")
        responses["responses"].append(answer)

        # Also search knowledge base for supplementary info
        retrieval_result = await retrieval.retrieve_and_answer(message)
        if retrieval_result["confidence"] > 0.3:
            responses["agents_invoked"].append("retrieval")
            responses["responses"].append(retrieval_result)

    elif intent == "search":
        # Retrieval Agent first
        retrieval_result = await retrieval.retrieve_and_answer(message)
        responses["agents_invoked"].append("retrieval")
        responses["responses"].append(retrieval_result)

    else:
        # General: Tutor + Retrieval
        tutor_result = await tutor.answer_question(message)
        responses["agents_invoked"].append("tutor")
        responses["responses"].append(tutor_result)

        retrieval_result = await retrieval.retrieve_and_answer(message)
        if retrieval_result["confidence"] > 0.1:
            responses["agents_invoked"].append("retrieval")
            responses["responses"].append(retrieval_result)

    # Build final combined response text
    combined = _combine_responses(responses)
    responses["final_answer"] = combined

    return responses


def _combine_responses(responses: dict) -> str:
    """Combine multiple agent responses into a single coherent answer."""
    parts = []
    for r in responses["responses"]:
        agent = r.get("agent", "unknown")
        # Extract the main text from each agent's response
        text = (
            r.get("answer")
            or r.get("analysis")
            or r.get("debug_result")
            or r.get("explanation")
            or r.get("hint")
            or ""
        )
        if text:
            parts.append(text)

    if not parts:
        return "Xin lỗi, tôi không thể xử lý yêu cầu này lúc này."

    # If only one agent responded, return its text directly
    if len(parts) == 1:
        return parts[0]

    # Multiple agents: combine with separator
    return "\n\n---\n\n".join(parts)
