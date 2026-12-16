import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv(Path(__file__).resolve().parent / ".env")
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

uploaded_file = client.files.upload(file = 'C:/Development/Image_1.jpg')


# interaction = client.interactions.create(
#     model="gemini-3.5-flash-lite",
#     input=[
#         {"type": "text", "text": "How many stars are there in the image"},
#         {
#             "type": "image",
#             "uri": uploaded_file.uri,
#             "mime_type": uploaded_file.mime_type
#         }
#     ]
# )
# print(interaction.output_text)


chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config={
        "system_instruction": (
            "You have to analyze the image attached and then we will have"
            " discussions over it."
        )
    },
    history=[
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(
                    text=(
                        "Here is the image we will be discussing. Just"
                        " acknowledge receipt."
                    )
                ),
                types.Part.from_uri(
                    file_uri=uploaded_file.uri,
                    mime_type=uploaded_file.mime_type,
                ),
            ],
        )
    ],
)

print(f"Hello Sexy Coder! The chat has been initiated with the attached image.")

while True:
    try:
        userMessage = input("You: ")

        if userMessage.lower() in ["quit", "exit"]:
            print("Goodbye!")
            break

        response = chat.send_message(userMessage)

        print(f"\nGemini: {response.text}\n")
       
    except Exception as e:
        print(f"\nAn error occurred: {e}\n")
        break

