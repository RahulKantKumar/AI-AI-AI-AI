import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

load_dotenv(Path(__file__).resolve().parent / ".env")

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
# # Use the chat interface to automatically handle multi-turn conversation history
chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config={"system_instruction": "You are JARVIS, a helpful virtual assistant. And I'm Rahul a 4 years experienced React and react native developer with strong hands on in Javascript and a bit of node"}
    )

# interaction = client.interactions.create(
#     model="gemini-3.5-flash-lite",
#     input="Explain me how I can summarise the convo in the end of the executoin before exit so that I can add it in python list before ending the chat sessions."
# )
# print(interaction.output_text)

###                  X====================X                  ###

# stream = client.interactions.create(
#     model="gemini-3.5-flash-lite",
#     input="Explain how AI works",
#     stream=True
# )
# for event in stream:
#     print(event)

###                  X====================X                  ###

# # First message / turn
# response1 = chat.send_message(
#     "I want to do a follow up conversation with you in the terminal in single"
#     " file execution/run I just started learning AI"
# )
# print(response1.text)

# # Follow-up message / turn (Gemini remembers the previous context automatically)
# response2 = chat.send_message("I'm using python and using gemini api")
# print(response2.text)

###                  X========== Chat Bot lite ==========X                  ###


while True:
    try:
        # Get input from the user in the terminal
        user_message = input("You: ")

        if user_message.lower() in ["quit", "exit"]:
            print("Goodbye!")
            break

        # Skip empty messages
        if not user_message.strip():
            continue

        # Send the message to the ongoing chat
        response = chat.send_message(user_message)

        # Print the AI's response
        print(f"\nGemini: {response.text}\n")

    except Exception as e:
        print(f"\nAn error occurred: {e}\n")
        break
