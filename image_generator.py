from dotenv import load_dotenv
import os
import requests
import json
import base64
from PIL import Image
import io

# Load API key
load_dotenv()

print("AI Image Generator (using Ollama)\n")

prompt = input("Describe the image you want: ")

# Use Ollama API (make sure Ollama is running)
try:
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llava",
            "prompt": f"Describe what this image would look like: {prompt}",
            "stream": False
        }
    )
    
    if response.status_code == 200:
        result = response.json()
        description = result.get("response", "No description generated")
        print(f"\nImage Description: {description}")
        print("\nNote: This provides a text description of what the image would look like.")
        print("For actual image generation, consider using Stable Diffusion or DALL-E with credits.")
    else:
        print(f"Error: {response.status_code} - {response.text}")

except requests.exceptions.ConnectionError:
    print("Error: Cannot connect to Ollama. Make sure Ollama is running:")
    print("1. Check if Ollama is running in background")
    print("2. If not, run: ollama serve")
    print("3. Pull model: ollama pull llava")
except Exception as e:
    print(f"Error: {e}")