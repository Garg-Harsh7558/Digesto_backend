import os
from dotenv import load_dotenv
# from langchain_huggingface import HuggingFaceEmbeddings
# from langchain.embeddings import init_embeddings
from langchain_core.documents import Document
from langchain_pinecone import PineconeVectorStore
from pinecone import Pinecone, ServerlessSpec
from langchain_core.embeddings import Embeddings
from fastembed import TextEmbedding

load_dotenv()


class FastEmbedWrapper(Embeddings):
    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        self.model = TextEmbedding(model_name=model_name)

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return [vec.tolist() for vec in self.model.embed(texts)]

    def embed_query(self, text: str) -> list[float]:
        return next(self.model.embed([text])).tolist()


embed_model = FastEmbedWrapper(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
# embed_model = init_embeddings("huggingface:sentence-transformers/all-MiniLM-L6-v2")
pc = Pinecone()
index_name = "pdf-digester"  # hyphens (-), not underscores (_)
if not pc.has_index(index_name):
    pc.create_index(
        name=index_name,
        dimension=384,  # matches all-MiniLM-L6-v2
        metric="cosine",
        spec=ServerlessSpec(cloud="aws", region="us-east-1"),
    )
index = pc.Index(index_name)
vectorstore = PineconeVectorStore(
    index=index,
    embedding=embed_model,
    )
def embedding_llm(splitted_doc: list[Document]):
    vectorstore.add_documents(splitted_doc, async_req=False)
    return {"message": "embedding successful"}

