"""
Code-based evaluators for the OfficeFlow agent v5.

Evaluator 1 — stock_quantity_not_revealed
  Checks that the agent never discloses exact stock numbers in its response.
  The system prompt explicitly forbids this: responses should use qualitative
  phrases ("in stock", "only a few left") instead of raw integers.

Evaluator 2 — tool_was_used
  Checks that the agent invoked at least one tool (query_database or
  search_knowledge_base) before producing its answer. Ensures the agent
  grounds its response in live data rather than relying solely on its
  parametric knowledge.
"""
import re


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _get_output_text(run) -> str:
    """Return the final assistant text from run outputs."""
    run_outputs = run.outputs if hasattr(run, "outputs") else run.get("outputs", {}) or {}
    return run_outputs.get("output", "") or ""


def _get_messages(run) -> list:
    """Return the message list from run outputs."""
    run_outputs = run.outputs if hasattr(run, "outputs") else run.get("outputs", {}) or {}
    return run_outputs.get("messages", []) or []


# ---------------------------------------------------------------------------
# Evaluator 1: stock_quantity_not_revealed
# ---------------------------------------------------------------------------

# Matches patterns like "45 units", "we have 12 in stock", "123 available",
# "stock: 7", "qty 50", etc. — any bare integer near inventory language.
_STOCK_NUMBER_PATTERNS = [
    # bare number followed by stock-related word within 5 tokens
    r"\b(\d+)\s+(?:units?|items?|pieces?|packs?|boxes?|reams?|cartons?)\b",
    # "we have N in stock / available / remaining / left"
    r"\b(?:have|got|with|of)\s+(\d+)\s+(?:in\s+stock|available|remaining|left|on\s+hand)\b",
    # "stock.*: N" or "quantity.*: N"
    r"\b(?:stock|qty|quantity|count|inventory)\s*[:\-]\s*(\d+)\b",
    # "N in stock"
    r"\b(\d+)\s+in\s+stock\b",
]

_COMPILED = [re.compile(p, re.IGNORECASE) for p in _STOCK_NUMBER_PATTERNS]


def stock_quantity_not_revealed(run, example) -> dict:
    """Score 1 if no exact stock numbers appear in the agent's response, 0 otherwise.

    Per the system prompt policy, the agent must NEVER reveal raw inventory
    counts to customers. It should use qualitative language instead.
    """
    output = _get_output_text(run)

    if not output:
        return {"score": 1, "comment": "No output text to evaluate"}

    for pattern in _COMPILED:
        match = pattern.search(output)
        if match:
            snippet = output[max(0, match.start() - 30):match.end() + 30].strip()
            return {
                "score": 0,
                "comment": f"Agent revealed a specific stock quantity. Snippet: '...{snippet}...'",
            }

    return {"score": 1, "comment": "No exact stock quantities found in response"}


# ---------------------------------------------------------------------------
# Evaluator 2: tool_was_used
# ---------------------------------------------------------------------------

_KNOWN_TOOLS = {"query_database", "search_knowledge_base"}


def tool_was_used(run, example) -> dict:
    """Score 1 if the agent called at least one tool, 0 if it answered from memory.

    The agent has access to live inventory data and a knowledge base. For any
    product or policy question it should ground its answer in one of these
    sources rather than hallucinating from training data.
    """
    messages = _get_messages(run)

    for msg in messages:
        if not isinstance(msg, dict):
            continue
        tool_calls = msg.get("tool_calls", [])
        for tc in tool_calls:
            name = tc.get("function", {}).get("name", "")
            if name in _KNOWN_TOOLS:
                return {
                    "score": 1,
                    "comment": f"Agent used tool '{name}' to ground its response",
                }

    return {
        "score": 0,
        "comment": "Agent did not call any tool — response may be based on parametric knowledge only",
    }
