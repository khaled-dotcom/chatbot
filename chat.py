import os
from groq import Groq

# Set your API key here
os.environ["GROQ_API_KEY"] = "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"

# Initialize client
client = Groq(api_key=os.environ["GROQ_API_KEY"])

print("🤖 Groq Chatbot — type 'exit' to quit")

while True:
    user_input = input("\nYou: ")
    if user_input.lower() in ["exit", "quit"]:
        break

    chat_completion = client.chat.completions.create(
        model="llama3-8b-8192",  # free Groq model
        messages=[{"role": "user", "content": user_input}],
    )

    bot_reply = chat_completion.choices[0].message.content
    print(f"Bot: {bot_reply}")
