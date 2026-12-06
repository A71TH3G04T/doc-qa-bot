# Document Q&A Bot

A terminal chatbot that answers questions about one text file, and only that file. If the answer isn't in the document, it says so instead of guessing.

I built this to see how far a system instruction alone can go: no database, no search, just the whole document and a few strict rules handed to Gemini.

## How it works

1. You type the name of a `.txt` file. Typing `.txt` at the end is optional.
2. The bot reads the file and puts the whole text into Gemini's system instruction, along with these rules:
   - answer only from the document
   - if the answer isn't there, reply "That's not covered in this document."
   - don't use outside knowledge, even if the model knows the answer
3. You ask questions until you type `exit` or press Ctrl+C.

It checks the boring things first, so it fails with a clear message instead of a traceback:

- no `GEMINI_API_KEY` in `.env`: prints how to create one
- file not found, or file empty: says so and stops
- Ctrl+C or end of input: exits cleanly

## Try it

The repo includes `notes.txt`, a set of HVAC course notes to test with.

```
pip install -r requirements.txt
```

Put your Gemini API key in a file called `.env` next to `chat.py`:

```
GEMINI_API_KEY=your_key_here
```

Then run:

```
python chat.py
```

When it asks which file, type `notes`. Some questions to try:

- "What is the standard airflow per ton?" (it's in the notes)
- "When was R-22 phased out?" (also in the notes)
- "What's the capital of France?" (not in the notes, so it should refuse)

## Limits

- The whole document goes into every request, so this suits short files. Long files cost more tokens on every question.
- That limit is why my next project uses RAG: [hvac-rag-bot](https://github.com/A71TH3G04T/hvac-rag-bot) searches the document first and sends Gemini only the most relevant chunks.
- The conversation lives only while the program runs. Nothing is saved between runs.

## Built with

Python, the Gemini API (`google-genai`) and `python-dotenv`.
