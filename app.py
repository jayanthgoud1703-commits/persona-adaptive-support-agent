import streamlit as st

from src.classifier import detect_persona
from src.rag_pipeline import RAGPipeline
from src.generator import generate_reply
from src.escalator import should_escalate
from src.escalator import create_handoff


st.set_page_config(
    page_title="Persona Support Agent"
)

st.title(
    "Persona Adaptive Customer Support Agent"
)

msg = st.text_area(
    "Enter your support query"
)

if st.button("Submit"):

    persona_data = detect_persona(msg)

    persona = persona_data["persona"]

    @st.cache_resource
    def get_rag():
        return RAGPipeline()
    rag = get_rag()

    result = rag.search(msg)

    docs = result["docs"]
    scores = result["scores"]
    sources = result["sources"]

    st.subheader("Detected Persona")
    st.write(persona)

    st.subheader("Retrieved Sources")
    for item in sources:
        st.success(item["source"])

    if should_escalate(msg, scores):

        st.error(
            "Conversation escalated to human support."
        )

        handoff = create_handoff(
            persona,
            msg,
            docs
        )

        st.subheader(
            "Human Handoff Summary"
        )

        st.json(handoff)

    else:

        reply = generate_reply(
            msg,
            persona,
            docs
        )

        st.subheader(
            "AI Response"
        )

        st.write(reply)