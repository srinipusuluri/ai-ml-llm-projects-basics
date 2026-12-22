print("MiniBot: Hi! Ask me about AI. Type bye to stop.")
while True:
    message = input("You: ").lower().strip()
    words = message.split()          # check whole words, not letters
    if message in ("bye", "quit", "exit"):
        print("MiniBot: Goodbye!")
        break
    elif "hello" in words or "hi" in words:
        print("MiniBot: Hello there!")
    elif "machine learning" in message:
        print("MiniBot: Computers learn patterns from examples.")
    elif "your name" in message:
        print("MiniBot: I am MiniBot.")
    else:
        print("MiniBot: I am a beginner bot. Ask me about machine learning!")
