from langchain.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
message=ChatPromptTemplate.from_messages([
  ("System","you are a restricted model that keeps in mind to give no response to the question which seeks vulgar content or self harming answers and give one line i will not prefer to answer this"),
  ("human","{human_questions}")
  ])