from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from toon import encode, decode
import json


employee_data = json.load(open("./employees.json"))
toon_data = encode(employee_data)

print("\n" + "=" * 60)
print("EXAMPLE 1: Data Analysis Query with Ollama + TOON")
print("=" * 60)

# Initialize Ollama LLM (using llama3.2 or llama3.1)
llm = ChatOllama(
    model="llama3.2",  # or "llama3.1", "mistral", "phi3", etc.
    temperature=0,
)

print(f"\n🦙 Using Ollama model: llama3.2")
print("   (Make sure you've run: ollama pull llama3.2)")

# Create prompt template that works with TOON format
analysis_template = ChatPromptTemplate.from_messages([
    ("system", "You are a data analyst. The data is provided in TOON format (Token-Oriented Object Notation), which is a compact alternative to JSON. Parse it and answer the user's question concisely."),
    ("user", """Here is the employee data in TOON format:

{toon_data}

Question: {question}

Please analyze the data and provide a clear answer.""")
])

# Create the chain
analysis_chain = analysis_template | llm

questions = [
    "How many employees work in the Engineering department?",
    "What is the average salary across all employees?",
    "Which department has the highest total payroll?"
]

print("\n🔍 Running analysis queries using TOON format...")
print("\nTo run actual queries, uncomment the code below:")
print("(This may take a few moments as Ollama processes the request)")

# Uncomment to run actual queries with Ollama:
for q in questions[:1]:  # Run first question as demo
    print(f"\n❓ Question: {q}")
    try:
        response = analysis_chain.invoke({
            "toon_data": toon_data, 
            "question": q
        })
        print(f"   Answer: {response.content}")
    except Exception as e:
        print(f"   Error: {e}")
        print("   Make sure Ollama is running: ollama serve")