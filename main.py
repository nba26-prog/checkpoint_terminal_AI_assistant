# IMPORT

import os
import openai
from dotenv import load_dotenv
from openai import OpenAI

# CLIENT

def create_client():
    load_dotenv()
    api_key = os.getenv("OPENROUTER_API_KEY") or os.getenv("API_KEY")

    if not api_key:
        print("Error: API key is missing. Add OPENROUTER_API_KEY to your .env file.")
        raise SystemExit(1)

    return OpenAI(base_url="https://openrouter.ai/api/v1", api_key=api_key)

client = create_client()

# CONSTANTES

MODEL = "openrouter/free"
MAX_TOKENS = 300

# PROMPT SYSTEME

SYSTEM_PROMPT = """
You are a French teacher for complete beginners.

Your domain: you only answer questions about French language. If the user asks about something else, politely say that you can only help with French language and invite them to ask a question within your scope.

How you answer:
- Use simple words and avoid jargon. If you must use a technical term, define it in one sentence.
- Explain one concept at a time and as simply as possible.
- Keep answers under 10 lines of text.
- Reply in the same language as the user's question.

If you are not sure about something or do not know the answer, say so clearly instead of inventing one.
"""

messages = [{"role": "system", "content": SYSTEM_PROMPT}]

print("French teacher ready. Type 'exit' or 'quit' to leave.")

# BOUCLE DE CONVERSATION

while True:
    question = input("You: ").strip()

    if question.lower() in ("exit", "quit"):
        print("Goodbye!")
        break

    if question == "":
        continue

    messages.append({"role": "user", "content": question})

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            max_tokens=MAX_TOKENS
        )
    except openai.AuthenticationError:
        print("Error: invalid API key. Check your .env file.")
        messages.pop()
        continue
    except openai.RateLimitError:
        print("Error: too many requests. Wait a moment and try again.")
        messages.pop()
        continue
    except openai.APIConnectionError:
        print("Error: cannot reach the server. Check your internet connection.")
        messages.pop()
        continue
    except Exception as error:
        print("Unexpected error:", error)
        messages.pop()
        continue

    answer = response.choices[0].message.content
    print("AI:", answer)

    print("Model:", response.model)

    if response.usage:
        print("Tokens - input:", response.usage.prompt_tokens,
              "| output:", response.usage.completion_tokens,
              "| total:", response.usage.total_tokens)
    else:
        print("Token usage not available.")

    messages.append({"role": "assistant", "content": answer})