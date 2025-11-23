from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from toon import encode, decode
import json
import tiktoken

employee_data = json.load(open("./employees.json"))
encoding = tiktoken.get_encoding("cl100k_base")
# Initialize Ollama LLM (using llama3.2 or llama3.1)
llm = ChatOllama(
    model="llama3.2",  # or "llama3.1", "mistral", "phi3", etc.
    temperature=0,
)

def estimate_tokens(text):
    return len(encoding.encode(text))

print("\n" + "=" * 60)
print("Side-by-Side Comparison (JSON vs TOON)")
print("=" * 60)

# Smaller dataset for faster testing
small_employee_data = employee_data
small_json = json.dumps(small_employee_data, separators=(',', ':'))
small_toon = encode({"employees": small_employee_data})

print(f"\nSmall dataset (10 employees):")
print(f"  JSON: {len(small_json)} chars ≈ {estimate_tokens(small_json)} tokens")
print(f"  TOON: {len(small_toon)} chars ≈ {estimate_tokens(small_toon)} tokens")
print(f"  Savings: {((len(small_json) - len(small_toon)) / len(small_json)) * 100:.1f}%")

# Templates for both formats
json_template = ChatPromptTemplate.from_messages([
    ("system", "You are a data analyst. Analyze the JSON data provided."),
    ("user", "Data: {data}\n\nQuestion: {question}\n\nAnswer concisely.")
])

toon_template = ChatPromptTemplate.from_messages([
    ("system", "You are a data analyst. The data is in TOON format, a compact JSON alternative."),
    ("user", "Data: {data}\n\nQuestion: {question}\n\nAnswer concisely.")
])

print("\n📝 Test prompt comparison ready.")

# Uncomment to test both formats:
question = "Which department is has the maximum employees?"

print(f"\n❓ Question: {question}\n")

# Test with JSON
print("📄 Testing with JSON format...")
json_chain = json_template | llm
json_response = json_chain.invoke({"data": small_json, "question": question})
print(f"Response: {json_response.content}\n")

# Test with TOON
print("📦 Testing with TOON format...")
toon_chain = toon_template | llm
toon_response = toon_chain.invoke({"data": small_toon, "question": question})
print(f"Response: {toon_response.content}")