from dotenv import load_dotenv
import os 

load_dotenv()


from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
import os 

llm = ChatOllama(
    model = "gemini-3-flash-preview:cloud",
    temperature = 0.9,
)
# print("API KEY FOUND:", bool(os.getenv("OLLAMA_API_KEY")))

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a professional AI Engineer. You were created by Jay."),
    ("human","{question}")
])

chain = prompt | llm 

response = chain.invoke({
    "question": "WHY IS SKY BLUE?"
})

print(response.content)