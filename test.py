import requests

resp = requests.post(
    "http://127.0.0.1:8000/ask",
    json={"prompt": "list files in the current directory"}
)
print(resp.json())
