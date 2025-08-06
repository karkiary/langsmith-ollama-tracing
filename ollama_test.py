from dotenv import load_dotenv
load_dotenv()
from langchain_ollama import OllamaLLM

# Initialize the Ollama model
llm = OllamaLLM(model="gemma:2b")

# Define a prompt
prompt = "what are the most popular areas in Boston?."

# Invoke the model with the prompt
response = llm.invoke(prompt)

# Print the response
print(response)