import requests

resp = requests.post(
    "http://localhost:11434/api/generate",
    json={"model": "mistral", "prompt": "Hello"}
)

print(resp.text)
