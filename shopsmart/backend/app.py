print("Welcome to ShopSmart 🛒 - AI Shopping Assistant")

# Step 1: Import OpenAI
from openai import OpenAI
import os

# Step 2: Set API key
os.environ["OPENAI_API_KEY"] = "your_api_key_here"  # Replace with your actual key
client = OpenAI()

# Step 3: Simple chat loop
while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        print("ShopSmart: Goodbye! 🛍️")
        break

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are ShopSmart, an AI-powered shopping assistant."},
            {"role": "user", "content": user_input}
        ]
    )

    print("ShopSmart:", response.choices[0].message.content)
