def should_escalate(msg, scores):
    text = msg.lower()

    words = [
        "refund",
        "billing",
        "legal",
        "lawsuit",
        "account ownership"
    ]

    for word in words:
        if word in text:
            return True

    if len(scores) > 0:
        if scores[0] > 1.2:
            return True

    return False


def create_handoff(persona, msg, docs):
    return {
        "persona": persona,
        "issue": msg,
        "conversation_history": [
            msg
        ],
        "documents_used": docs,
        "attempted_steps": [
            "Knowledge base search",
            "AI response generation"
        ],
        "recommendation": "Transfer to human support agent."
    }