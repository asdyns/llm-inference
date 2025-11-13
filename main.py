import requests, json

def main():
    resp = requests.post(
    "http://localhost:8000/v1/completions",
    headers={"Content-Type": "application/json"},
    json={
        "model": "TinyLlama/TinyLlama-1.1B-Chat-v1.0",
        "prompt": "Explain quantum computing in simple terms:",
        "max_tokens": 150
        }
    )
    print(resp.json()["choices"][0]["text"])




if __name__ == "__main__":
    main()
