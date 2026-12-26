from src.langchain.embedding.embedding_llm_model import vectorstore



def vector_search(question:str):
  # 5. Run similarity search (embeds the query automatically)
  results = vectorstore.similarity_search(
    "which technology is used in building a gen ai application",
    k=5,
  )

  # for doc in results:
  #     print(doc.page_content)
  #     print("-" * 40)
  return results