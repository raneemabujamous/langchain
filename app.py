# app.py
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Load env variables
load_dotenv()

# Initialize the model
llm = ChatOpenAI(model="gpt-4o-mini")

# Ask it something
response = llm.invoke("Write me a haiku about coding in VS Code.")

print(response.content)
