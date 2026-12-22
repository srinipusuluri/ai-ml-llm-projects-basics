# Project 22 of 25: Build Your First Chatbot

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.
Area: **Large Language Models** · Concept: **The message loop**

What is the loop at the heart of every chatbot?

## How it works

The bot reads your message, checks it against its rules, prints a reply, and waits for the next message. Chatbots built on large language models use the same loop.

## Run it

```bash
python 22_offline_chatbot.py
```

Or paste the file into a Google Colab cell and press Run.

## Output

The output below came from typing: `hi`, `what is machine learning`, `what is your name`, `tell me a joke`, `bye`.

```text
MiniBot: Hi! Ask me about AI. Type bye to stop.
You: hi
MiniBot: Hello there!
You: what is machine learning
MiniBot: Computers learn patterns from examples.
You: what is your name
MiniBot: I am MiniBot.
You: tell me a joke
MiniBot: I am a beginner bot. Ask me about machine learning!
You: bye
MiniBot: Goodbye!
```

## One thing to remember

Simple keyword rules break easily. The letters h i hide inside the word machine, so the code checks whole words.

## Your challenge

Add a rule that answers what is deep learning, then test it.

The portal version checked `"hi" in message`, which also matched the letters inside "machine". This version checks whole words.
