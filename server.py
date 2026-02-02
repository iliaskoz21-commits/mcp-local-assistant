# server.py
from fastapi import FastAPI
from mcp.server.fastmcp import FastMCP
import os
import ollama
import uvicorn

# -----------------------
# MCP Server
# -----------------------
app = FastMCP(
    name="Local MCP Assistant",
    instructions="A local Mistral-powered AI assistant with file access"
)

# -----------------------
# MCP Tools
# -----------------------
@app.tool()
def list_files(path: str = ".") -> list[str]:
    """List all files in a directory"""
    return os.listdir(path)

@app.tool()
def read_file(path: str) -> str:
    """Read a text file"""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

# -----------------------
# MCP Prompt using Ollama
# -----------------------
@app.prompt()
def ai_answer(user_text: str) -> str:
    """Send user input to Ollama Mistral and return response"""
    response = ollama.chat(
        model="mistral",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": user_text}
        ]
    )
    return response["message"]["content"]

# -----------------------
# FastAPI wrapper
# -----------------------
fastapi_app = FastAPI(title="MCP + FastAPI Local Server")

@fastapi_app.get("/")
def root():
    return {"message": "MCP server is running. POST /ask with JSON {'text': '...'}"}

@fastapi_app.post("/ask")
def ask_endpoint(data: dict):
    text = data.get("text", "")
    answer = ai_answer(text)
    return {"answer": answer}

# -----------------------
# Run FastAPI server
# -----------------------
if __name__ == "__main__":
    print("Starting MCP + FastAPI server on http://127.0.0.1:8000")
    uvicorn.run(fastapi_app, host="127.0.0.1", port=8000)
