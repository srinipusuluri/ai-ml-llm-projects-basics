# Install with: pip install openai
# Set OPENAI_API_KEY in your environment before running.
import os
from openai import OpenAI

if not os.getenv("OPENAI_API_KEY"):
    raise SystemExit("Please set OPENAI_API_KEY first.")

client = OpenAI()                      # reads the key from the environment
answer = client.responses.create(
    model="gpt-4.1-mini",
    input="Explain machine learning to a high-school student "
          "in three sentences.")
print(answer.output_text)
