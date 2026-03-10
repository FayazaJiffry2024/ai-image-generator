import requests

# Test Ollama connection
try:
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llava",
            "prompt": "Describe a futuristic robot working on a laptop",
            "stream": False
        }
    )
    
    print("Status Code:", response.status_code)
    if response.status_code == 200:
        result = response.json()
        print("Response:", result.get("response", "No response"))
    else:
        print("Error:", response.text)
        
except Exception as e:
    print("Error:", e)
