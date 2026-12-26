from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.langchain.pdf_reader import Pdf_reader

def text_splitter(data:str):
  text_splitter = RecursiveCharacterTextSplitter(separators=["\n\n","\n"],chunk_size=300, chunk_overlap=50)


  # """this section is currently because we dont have vector db so we cant embed documents so we will have to embed using text"""
  # temp=""
  # for i in data:
  #   temp+=i
  # data=temp
  # texts=text_splitter.split_text(data)
  # """we will remove this after vector store"""
  texts = text_splitter.create_documents(data)
  # print(texts)

  # for i in texts: 
  #   print("____________________________________________________________________________________")
  #   print (i)
  #   print("____________________________________________________________________________________")

  # print(len(texts))
  return texts