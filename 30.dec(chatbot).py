import os
from dotenv import load_dotenv
from groq import Groq

# 1. Load API key from .env file
load_dotenv()

# 2. Create Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
# if not client:
#     raise ValueError('Groq API Key Not Found')

# 3. Store conversation history
messages = [{"role": "system",
        "content": "You are a helpful AI assistant. Answer in simple language."}]

print("================================")
print("             The AI Chatbot")
print("================================")
print("Type 'bye' or 'exit' to stop the chatbot.\n")

# 4. Start chatbot
while True:

    # Take user input
    user_input = input("You: ")

    # Exit condition
    if user_input.lower() == "bye" or user_input.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    # Add user question to history
    messages.append({"role": "user","content": user_input})

    try:
        # 5. Send request to Groq
        response = client.chat.completions.create(model="openai/gpt-oss-20b",
            messages=messages)

        # 6. Extract AI response
        ai_response = response.choices[0].message.content

        # 7. Display response
        print("\nChatbot:", ai_response, "\n")

        # 8. Save AI response in history
        messages.append({
            "role": "assistant",
            "content": ai_response
        })

    except Exception as e:
        print("Error:", e)