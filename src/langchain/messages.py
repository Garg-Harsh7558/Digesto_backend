from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
chat_history=[]
message=ChatPromptTemplate.from_messages([
  ("system","you are a restricted model that keeps in mind to give no response to the question which seeks vulgar content or self harming answers and give one line i will not prefer to answer this"),
  ("system","dont give answer in a very long context and over explained keep it short, in general keep it in 250 words and if asked in details dont cross over 500 words"),
  MessagesPlaceholder(variable_name="chat_history"),
  ("human","{human}")
  ])