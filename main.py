import os
import sys

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


# Load variables from the .env file
load_dotenv(override=True)

openai_key = os.getenv("OPENAI_API_KEY")
langsmith_key = os.getenv("LANGSMITH_API_KEY")
tracing_enabled = os.getenv("LANGSMITH_TRACING")
project_name = os.getenv("LANGSMITH_PROJECT")


# Check required API keys
if openai_key:
    print("OPENAI_API_KEY is configured.")
else:
    print("OPENAI_API_KEY is missing.")
    sys.exit(1)

if langsmith_key:
    print("LANGSMITH_API_KEY is configured.")
else:
    print("LANGSMITH_API_KEY is missing.")
    sys.exit(1)


# Display LangSmith configuration
print("LangSmith tracing:", tracing_enabled)
print("LangSmith project:", project_name)


# Create the OpenAI model through LangChain
model = ChatOpenAI(model="gpt-4.1-mini")


# Ask the user for a prompt
prompt = input("\nEnter your prompt: ").strip()

if not prompt:
    prompt = "Tell me a fun fact about Tamil Nadu."


print("\nInput:", prompt)


# Send the prompt to the model
try:
    response = model.invoke(prompt)
    print("\nOutput:", response.content)

except Exception as error:
    print("\nAn error occurred:")
    print(error)