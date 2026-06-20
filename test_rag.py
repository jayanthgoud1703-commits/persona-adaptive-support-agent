from src.rag_pipeline import RAGPipeline

rag = RAGPipeline()

rag.load_docs("data")

query = input("Question: ")

result = rag.search(query)

print(result)