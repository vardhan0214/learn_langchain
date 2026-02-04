from dotenv import load_dotenv
import os

# from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
import os

load_dotenv()

llm = ChatOllama(
    model = "kimi-k2.5",
    temperature = 0.2,
    # base_url="https://ollama.com", 
    # headers={
    #     "Authorization": f"Bearer {os.getenv('OLLAMA_API_KEY')}"
    # }
)

# model = OllamaLLM(model="kimi-k2.5")       # For Local LLM in OLLAMA model downloaded without API Key

# print("API KEY FOUND:", bool(os.getenv("OLLAMA_API_KEY")))  #Checking

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant."),
    ("human","{question}")
])

chain = prompt | llm

response = chain.invoke({
    "question": "Explain Langchain in one paragraph."
})

print(response.content)