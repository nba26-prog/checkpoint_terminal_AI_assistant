# French Teacher Assistant

A simple terminal chatbot that acts as a French teacher for complete beginners.
It uses the OpenRouter API through the OpenAI Python SDK, keeps the conversation
history, and displays the model name and token usage after each answer.

## Requirements

- Python 3.9 or newer
- An OpenRouter account and API key (https://openrouter.ai)

## Setup

1. Open the project folder in a terminal.

2. Create and activate a virtual environment:

   Windows (PowerShell):

   python -m venv venv
   venv\Scripts\activate

   Mac / Linux:

   python3 -m venv venv
   source venv/bin/activate

3. Install the dependencies:

   pip install -r requirements.txt

4. Create your `.env` file by copying `.env.example`:

   copy .env.example .env (Windows)
   cp .env.example .env (Mac / Linux)

5. Open `.env` and replace `your_api_key_here` with your real API key:

   OPENROUTER_API_KEY=your_real_key

   Never share this file. It is listed in `.gitignore`, so Git will not track it.

## Run

python main.py

Type your question and press Enter. Type `exit` or `quit` to leave.

## Features

- Loads the API key from `.env` with python-dotenv and stops with a clear message if it is missing
- System prompt: explains simply and says so when it is not sure instead of inventing facts
- Keeps the conversation history, so the assistant remembers earlier questions
- Displays the answer, the model name and the token usage (when available)
- Handles invalid keys, rate limits, connection problems and unexpected errors without crashing

## Example interaction

French teacher ready. Type 'exit' or 'quit' to leave.
You: Comment dit-on "Thank you ?" ?
AI: On dit « Merci ». C’est la traduction de « Thank you ».
Model: nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free
Tokens - input: 162 | output: 101 | total: 263
You: Est-ce la seule traduction ?
AI: None
Model: recursive/flint-v1.1:free
Tokens - input: 171 | output: 300 | total: 471
You: Quelle est la capitale du Japon ?
AI: Je ne peux aider que avec la langue française. Puis-je vous aider avec une question sur le français ?
Model: recursive/flint-v1.1:free
Tokens - input: 181 | output: 269 | total: 450
You: quit
Goodbye!

## Project structure

.env real API key (not tracked by Git)
.env.example template to copy
.gitignore files ignored by Git
requirements.txt
README.md
main.py

## Notes

- Free models have request limits. If you see a "too many requests" message, wait a moment and try again.
- The model name is set by the `MODEL` constant in `main.py`.
