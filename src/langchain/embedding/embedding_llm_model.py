import os
from dotenv import load_dotenv
from langchain.embeddings import init_embeddings
from langchain_core.documents import Document
from langchain_pinecone import PineconeVectorStore
from pinecone import Pinecone, ServerlessSpec

load_dotenv()

def embedding_llm(splitted_doc:Document):
    embed_model = init_embeddings("huggingface:sentence-transformers/all-MiniLM-L6-v2")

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

    vectorstore.add_documents(splitted_doc)
    return {"embedding successful"}

