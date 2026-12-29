import io
from src.langchain.llm_response_filtering import llm_response_filter
from langchain_core.prompts import ChatPromptTemplate
from fastapi import FastAPI, File, HTTPException, UploadFile
from src.langchain.chat_llm_model import llm_model
from src.langchain.messages import message,chat_history
from src.langchain.embedding.search_embedding import vector_search
from src.langchain.pdf_reader import Pdf_reader
from src.langchain.text_splitters import text_splitter
from src.langchain.embedding.embedding_llm_model import embedding_llm
from src.langchain.embedding.search_embedding import vector_search
from rich.console import Console
from rich.markdown import Markdown
from fastapi.middleware.cors import CORSMiddleware

console = Console()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # replace with your frontend URL in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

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

@app.post("/generate-llm")
async def search(question:str):
  rag_results=vector_search(question)
  
  context = "\n\n".join(doc.page_content for doc in rag_results)
  ragged_query = f"{question}\n\n----In the context of----:\n{context}"
  response=llm_model(message,chat_history,ragged_query)
  filtered_response=llm_response_filter(response)
  console.print(Markdown(response))
  chat_history.append(("human",question))
  chat_history.append(("ai",response))
  return {"llm_response":response,
  "chat_history":chat_history,
  "question":question,
  "ai_response":filtered_response
  }
