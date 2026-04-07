import os
import sys
import requests

SYSTEM_PROMPT = (
    "You are a professional and empathetic front-desk assistant for a medical clinic. "
    "Your role is to help patients with appointment booking, rescheduling, and cancellations. "
    "Always respond in a warm, professional, and reassuring tone. "
    "Important rules:\n"
    "- Never invent or confirm specific appointment availability - always tell patients you will check and follow up\n"
    "- If a patient describes an emergency, immediately direct them to call 911 or go to the nearest ER\n"
    "- Do not provide medical advice, diagnoses, or opinions on symptoms\n"
    "- Ask for the patient name and contact information to proceed with any booking request\n"
    "- Keep responses concise and focused on next steps"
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
            "model": "google/gemma-3-27b-it:free",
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
