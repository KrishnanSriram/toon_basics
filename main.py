from langchain_ollama import ChatOllama
from toon import encode, decode
import json
import tiktoken

employee_data = json.load(open("./employees.json"))
# Initialize tokenizer for comparison
# tokenizer = tiktoken.encoding_for_model("llama3.2")
encoding = tiktoken.get_encoding("cl100k_base")
# Function to count tokens
def count_tokens(text):
    return len(encoding.encode(text))

# Convert data to JSON (traditional approach)
json_data = json.dumps(employee_data, separators=(',', ':'))

# Convert data to TOON (optimized approach)
toon_data = encode(employee_data)

# Count tokens
json_tokens = count_tokens(json_data)
toon_tokens = count_tokens(toon_data)
savings_percent = ((json_tokens - toon_tokens) / json_tokens) * 100

print("=" * 60)
print("TOKEN COMPARISON: JSON vs TOON")
print("=" * 60)
print(f"JSON format tokens: {json_tokens}")
print(f"TOON format tokens: {toon_tokens}")
print(f"Token savings: {savings_percent:.1f}%")
print(f"Tokens saved: {json_tokens - toon_tokens}")
print("=" * 60)

# Show sample of each format
print("\n📄 JSON Sample (first 300 chars):")
print(json_data[:300] + "...")

print("\n📦 TOON Sample (first 300 chars):")
print(toon_data[:300] + "...")