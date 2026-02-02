# llm.py
import ollama

def call_llm(prompt: str) -> str:
    response = ollama.chat(
        model="mistral",
        messages=[
            {"role": "system", "content": "You are a helpful local AI assistant."},
            {"role": "user", "content": prompt}
        ]
    )
    return response["message"]["content"]
