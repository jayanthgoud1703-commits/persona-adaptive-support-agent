import os

import chromadb
from sentence_transformers import SentenceTransformer
from langchain_text_splitters import RecursiveCharacterTextSplitter


class RAGPipeline:

    def __init__(self):
        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        self.client = chromadb.PersistentClient(
            path="./chroma_db"
        )

        self.collection = self.client.get_or_create_collection(
            name="support_docs"
        )

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )

    def load_docs(self, folder):
        files = os.listdir(folder)

        for file_name in files:
            path = os.path.join(
                folder,
                file_name
            )

            if file_name.endswith(".pdf"):
                continue

            if not (
                file_name.endswith(".md")
                or file_name.endswith(".txt")
            ):
                continue

            with open(
                path,
                "r",
                encoding="utf-8"
            ) as f:
                text = f.read()

            chunks = self.splitter.split_text(
                text
            )

            for i, chunk in enumerate(chunks):
                doc_id = f"{file_name}_{i}"

                vec = self.model.encode(
                    chunk
                ).tolist()

                try:
                    self.collection.add(
                        ids=[doc_id],
                        documents=[chunk],
                        embeddings=[vec],
                        metadatas=[
                            {
                                "source": file_name
                            }
                        ]
                    )
                except:
                    pass

    def search(self, query):
        vec = self.model.encode(
            query
        ).tolist()

        result = self.collection.query(
            query_embeddings=[vec],
            n_results=3
        )

        return {
            "docs": result["documents"][0],
            "sources": result["metadatas"][0],
            "scores": result["distances"][0]
        }