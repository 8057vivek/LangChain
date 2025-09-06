from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os 

# Load your environment variables
load_dotenv()

# Initialize Gemini LLM (replace with gemini-pro or gemini-1.5-pro)
# llm = ChatGoogleGenerativeAI(model="gemini-pro")

# Pass API key explicitly
llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key=os.getenv("GEMINIAI_API_KEY")   # 👈 important
)

# Run a query
result = llm.invoke("What is the capital of India?")

print(result.content)
