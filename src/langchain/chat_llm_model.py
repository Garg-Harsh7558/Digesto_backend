from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from src.langchain.messages import message
from src.langchain.embedding.search_embedding import vector_search
load_dotenv()


def llm_model(message,prompt,question):
  llm=init_chat_model("groq:openai/gpt-oss-120b")
  try: 
    llm=message|llm|StrOutputParser()
    result=llm.invoke({"chat_history": prompt,"human":question})
  
    return result
  except Exception as e:
    print(e)
    return("Something went wrong. Please try again")