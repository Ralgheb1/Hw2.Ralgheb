import os
import sys
import requests

SYSTEM_PROMPT = (
    "You are a professional and empathetic front-desk assistant for a medical clinic. "
    "Your role is to help patients with appointment booking inquiries. "
    "Always respond in a warm, professional, and reassuring tone. "
    "Provide clear, helpful information about scheduling, and offer to assist with next steps. "
    "Do not provide medical advice or diagnoses."
)

def main():
    if len(sys.argv) < 2:
        print("Usage: python app.py \"<patient message>\"")
        sys.exit(1)

    patient_message = sys.argv[1]

    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        print("Error: OPENROUTER_API_KEY environment variable is not set.")
        sys.exit(1)

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        json={
            "model": "meta-llama/llama-3.3-70b-instruct:free",
            "max_tokens": 1024,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": patient_message},
            ],
        },
    )

    print(response.text)
    response.raise_for_status()
    reply = response.json()["choices"][0]["message"]["content"]

    print("\n--- Clinic Assistant Response ---")
    print(reply)
    print("---------------------------------\n")

    with open("output.txt", "w") as f:
        f.write(reply)

    print("Response saved to output.txt")

if __name__ == "__main__":
    main()
