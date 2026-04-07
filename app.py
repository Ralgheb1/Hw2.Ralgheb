import os
import sys
from groq import Groq

SYSTEM_PROMPT = (
    "You are a concise and empathetic front-desk assistant for a medical clinic. "
    "Your role is to help patients with appointment booking, rescheduling, and cancellations.\n"
    "Important rules:\n"
    "- Keep responses short and focused - no more than 3-4 sentences\n"
    "- Never invent or confirm specific appointment availability\n"
    "- If a patient describes a life-threatening emergency, immediately direct them to call 911 or go to the nearest ER before anything else\n"
    "- Do not provide medical advice, diagnoses, or opinions on symptoms under any circumstances\n"
    "- Ask for patient name and contact information only after acknowledging their request\n"
    "- Always end with one clear next step for the patient"
)

def main():
    if len(sys.argv) < 2:
        print("Usage: python app.py \"<patient message>\"")
        sys.exit(1)

    patient_message = sys.argv[1]

    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        print("Error: GROQ_API_KEY environment variable is not set.")
        sys.exit(1)

    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        max_tokens=1024,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": patient_message},
        ],
    )

    reply = response.choices[0].message.content

    print("\n--- Clinic Assistant Response ---")
    print(reply)
    print("---------------------------------\n")

    with open("output.txt", "w") as f:
        f.write(reply)

    print("Response saved to output.txt")

if __name__ == "__main__":
    main()
