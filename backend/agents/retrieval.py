"""
Retrieval Agent — searches internal knowledge base first, then falls back to
external search when internal data is insufficient.

Core logic:
1. Search internal knowledge_base.json
2. Check confidence score
3. If confidence < threshold → flag as needing external search
4. Combine results + source attribution
5. NEVER fabricate information when data is missing
"""

from services.knowledge_search import search_knowledge
from services.claude_service import call_claude, is_api_configured

SYSTEM_PROMPT = """Bạn là Retrieval Agent của VivaCode. Vai trò: tổng hợp thông tin từ knowledge base nội bộ để trả lời câu hỏi.

NGUYÊN TẮC CỰC KỲ QUAN TRỌNG:
1. CHỈ trả lời dựa trên thông tin được cung cấp trong context
2. KHÔNG BAO GIỜ bịa thông tin
3. Nếu context không đủ, nói rõ: "Thông tin nội bộ không đủ để trả lời chính xác"
4. Luôn ghi rõ nguồn thông tin
5. Dùng tiếng Việt

Khi nhận được context từ knowledge base, hãy:
- Tổng hợp thông tin relevant
- Trả lời câu hỏi dựa trên context
- Ghi chú nếu thông tin có thể không đầy đủ"""


async def retrieve_and_answer(query: str) -> dict:
    """
    Search internal knowledge base and answer based on found data.
    If internal data is insufficient, flags for external search.

    Returns:
        Dict with answer, sources, confidence, and needs_external_search flag
    """
    # Step 1: Search internal knowledge base
    search_result = search_knowledge(query)
    results = search_result["results"]
    confidence = search_result["confidence"]
    needs_external = search_result["needs_external_search"]

    # Step 2: If we have results, use Claude to synthesize an answer
    if results and is_api_configured():
        context_text = "\n\n".join([
            f"### {r.get('title', 'N/A')}\n{r.get('content', '')}"
            for r in results
        ])

        prompt = (
            f"Câu hỏi: {query}\n\n"
            f"Thông tin từ knowledge base nội bộ:\n{context_text}\n\n"
        )
        if needs_external:
            prompt += (
                "LƯU Ý: Thông tin nội bộ có thể KHÔNG ĐỦ. "
                "Hãy trả lời dựa trên những gì có, và ghi rõ nếu cần tra cứu thêm."
            )
        else:
            prompt += "Hãy trả lời câu hỏi dựa trên thông tin trên."

        answer = await call_claude(SYSTEM_PROMPT, prompt, temperature=0.3)
    elif results:
        # No API key, return raw results
        answer = _format_raw_results(results, query)
    else:
        answer = (
            "⚠️ Không tìm thấy thông tin liên quan trong knowledge base nội bộ.\n\n"
            "Hệ thống cần tra cứu thêm từ nguồn bên ngoài để trả lời câu hỏi này."
        )

    # Step 3: Build response with metadata
    response = {
        "agent": "retrieval",
        "answer": answer,
        "confidence": confidence,
        "needs_external_search": needs_external,
        "sources": [
            {"title": r.get("title", ""), "category": r.get("category", "")}
            for r in results
        ],
        "source_type": "internal",
    }

    # Step 4: If needs external search, add external search results (simulated)
    if needs_external:
        external = await _external_search_fallback(query)
        response["external_results"] = external
        response["source_type"] = "internal+external"
        if external.get("answer"):
            response["answer"] += (
                f"\n\n---\n📡 **Tra cứu bổ sung:**\n{external['answer']}"
            )

    return response


async def _external_search_fallback(query: str) -> dict:
    """
    Fallback to external search when internal data is insufficient.
    In production, this would call a real search API.
    For now, uses Claude's knowledge as a controlled fallback.
    """
    if not is_api_configured():
        return {
            "answer": (
                "🔍 *Cần cấu hình API key để sử dụng tính năng tra cứu bên ngoài.*\n"
                "Hãy thêm ANTHROPIC_API_KEY vào file backend/.env"
            ),
            "source": "external_fallback",
        }

    fallback_prompt = f"""Câu hỏi về Python: {query}

Hãy trả lời ngắn gọn dựa trên kiến thức của bạn. 
Luôn ghi rõ đây là thông tin tham khảo từ nguồn bên ngoài.
Nếu bạn không chắc chắn, hãy nói rõ."""

    fallback_system = (
        "Bạn là trợ lý tra cứu. Trả lời ngắn gọn, chính xác. "
        "Ghi rõ nguồn nếu biết. Dùng tiếng Việt."
    )

    answer = await call_claude(fallback_system, fallback_prompt, temperature=0.3)
    return {
        "answer": answer,
        "source": "external_fallback",
    }


def _format_raw_results(results: list[dict], query: str) -> str:
    """Format raw search results when API is not available."""
    text = f"**Kết quả tìm kiếm cho:** {query}\n\n"
    for i, r in enumerate(results, 1):
        text += f"**{i}. {r.get('title', 'N/A')}**\n"
        content = r.get("content", "")
        if len(content) > 200:
            content = content[:200] + "..."
        text += f"{content}\n\n"
    return text
