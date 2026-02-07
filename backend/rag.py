import os

DOC_PATH = os.path.join(os.path.dirname(__file__), "docs", "own_funds_rules.txt")


def retrieve(query: str) -> str:
    """
    Safe lightweight retrieval.
    No sklearn, no fitting, no crashes.
    Just returns regulatory text as context.
    Perfect for prototype/demo.
    """

    try:
        if not os.path.exists(DOC_PATH):
            return "COREP own funds rules reference unavailable."

        with open(DOC_PATH, "r", encoding="utf-8") as f:
            text = f.read()

        # simple return (safe for prototype)
        return text[:800]

    except Exception:
        return "Rule retrieval unavailable."
