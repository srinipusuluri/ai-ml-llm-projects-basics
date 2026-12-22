# Project 21 of 25: Your First LLM API Call

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.
Area: **Large Language Models** · Concept: **Calling an LLM API**

How does your own code talk to a large language model?

## How it works

Our code sends the prompt over the internet to the model, and the answer comes back as text. The API key proves who is asking, and who pays.

## Run it

```bash
pip install -r requirements.txt
python 21_first_llm_api.py
```

Or paste the file into a Google Colab cell and press Run.

## Output

This is what it prints when `OPENAI_API_KEY` is not set. With your own key, it prints the model's three-sentence answer.

```text
Please set OPENAI_API_KEY first.
```

## One thing to remember

Keep your API key private. Never paste it into your code or commit it to GitHub.

## Your challenge

Set your key, run it, then change the prompt so the answer suits a ten year old.
