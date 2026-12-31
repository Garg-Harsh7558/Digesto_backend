from src.langchain.embedding.embedding_llm_model import vectorstore,index

def delete_all():
  try:
    stats = index.describe_index_stats()
    if stats.get("total_vector_count", 0) == 0:
        return {"message": "Pinecone is already empty"}
    vectorstore.delete(delete_all=True)
    return "all data cleared"
  except Exception as e:
    print(e)
    return({"message":str(e)})