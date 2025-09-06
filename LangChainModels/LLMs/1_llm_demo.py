from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv
import os 

# Load your environment variables
load_dotenv()

# Initialize Gemini LLM (replace with gemini-pro or gemini-1.5-pro)
# llm = ChatGoogleGenerativeAI(model="gemini-pro")

# Pass API key explicitly
llm = GoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key=os.getenv("GEMINIAI_API_KEY")   # 👈 important
)

# Run a query
result = llm.invoke("What is the capital of India?")

print(result)


# for open AI
# from langchain_openai import OpenAI
# from dotenv import load_dotenv

# load_dotenv()

# llm = OpenAI(model='gpt-3.5-turbo-instruct')

# result = llm.invoke("What is the capital of India")

# print(result)