from src.rag_pipeline import RAGPipeline

rag = RAGPipeline()

rag.load_docs("data")

print("Knowledge base loaded.")