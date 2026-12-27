import io
from src.langchain.embedding.search_embedding import vector_search
from fastapi import FastAPI, File, HTTPException, UploadFile
from src.langchain.pdf_reader import Pdf_reader
from src.langchain.text_splitters import text_splitter
from src.langchain.embedding.embedding_llm_model import embedding_llm
from src.langchain.embedding.search_embedding import vector_search

app=FastAPI()

@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):
  # 1. Basic validation
  if file.content_type != "application/pdf":
    raise HTTPException(status_code=400, detail="Only PDF files are allowed")
  # 2. Read raw bytes asynchronously
  contents = await file.read()
  pdf_texts = Pdf_reader(contents)
  splitted_text_documents=text_splitter(pdf_texts)
  embed=embedding_llm(splitted_text_documents)
  
  return {
    "filename": embed
  }

@app.post("/search-rag")
async def search(question:str):
  results=vector_search(question)
  return {"results":results}
