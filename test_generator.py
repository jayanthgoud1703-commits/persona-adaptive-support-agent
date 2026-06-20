from src.classifier import detect_persona
from src.rag_pipeline import RAGPipeline
from src.generator import generate_reply
from src.escalator import should_escalate
from src.escalator import create_handoff

msg = input("Question: ")

persona_data = detect_persona(msg)

persona = persona_data["persona"]

rag = RAGPipeline()

result = rag.search(msg)

docs = result["docs"]
scores = result["scores"]

if should_escalate(msg, scores):
    print("\nESCALATED")

    handoff = create_handoff(
        persona,
        msg,
        docs
    )

    print(handoff)

else:
    reply = generate_reply(
        msg,
        persona,
        docs
    )

    print("\nPersona:")
    print(persona)

    print("\nReply:")
    print(reply)