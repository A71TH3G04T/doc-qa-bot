import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("No API key found.")
    print()
    print("Create a file called .env in this folder containing:")
    print("   GEMINI_API_KEY=your_key_here")
    print()
    print("Get a free key at https://ai.google.dev")
    exit()
# ---------- 1. LOAD THE DOCUMENT ----------
filename = input("Which file do you want to ask about? ").strip()

# if they left off .txt, try adding it
if not os.path.exists(filename) and os.path.exists(filename + ".txt"):
    filename = filename + ".txt"

if not os.path.exists(filename):
    print(f"Could not find '{filename}'. Check the name and try again.")
    exit()

with open(filename, "r", encoding="utf-8") as file:
    doc_text = file.read()

if not doc_text.strip():
    print("That file is empty.")
    exit()

print(f"Loaded {filename} ({len(doc_text)} characters)")


# ---------- 2. BUILD THE BOT'S RULES + KNOWLEDGE ----------
system_instruction = f"""You answer questions about the document below.

Rules:
- Answer ONLY using information from the document.
- If the answer is not in the document, say "That's not covered in this document."
- Do not use outside knowledge, even if you know the answer.
- Keep answers clear and short.

DOCUMENT:
{doc_text}
"""

print(f"System instruction built ({len(system_instruction)} characters)")


# ---------- 3. SETUP ----------

client = genai.Client(api_key=api_key)
MODEL = "gemini-3.6-flash"

chat = client.chats.create(
    model=MODEL,
    config=types.GenerateContentConfig(
        system_instruction=system_instruction
    ),
)


# ---------- 4. THE CHAT LOOP ----------
print("\nReady. Type 'exit' to quit.\n")

while True:
    try:
        question = input("You: ")
    except (KeyboardInterrupt, EOFError):
        print("\nBye Ali.")
        break

    if question.strip().lower() == "exit":
        print("Bye Ali.")
        break

    if not question.strip():
        continue

    try:
        response = chat.send_message(question)
        print("AI:", response.text, "\n")
    except Exception as error:
        print("Failed:", type(error).__name__, "-", error, "\n")
