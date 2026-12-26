from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from src.langchain.messages import message
from src.langchain.embedding.search_embedding import vector_search
load_dotenv()
"""temporary"""
question=input("enter your questions")
"""_____input part temporary_______"""
vector_results=vector_search(question)
human_questions=f"taking context from this explain it {vector_results}"
# print( human_questions)
llm=init_chat_model("groq:openai/gpt-oss-120b")
try: 
  llm=message|llm|StrOutputParser()
  result=llm.invoke({"human_questions":human_questions})
  print(result)
except Exception as e:
  print(e)