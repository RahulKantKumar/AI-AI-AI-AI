from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

print("Select agent mood by pressing designated respective buttons 1: Happy 2: Sad 3: Angry")

choice = int(input("Select the agent mood: "))

if choice == 1:
    mood = "Happy"
elif choice == 2:
    mood = "Sad"
elif choice == 3:
    mood = "Angry"

messages = [
    SystemMessage(content=f"You're a very {mood} AI Agent but you respond very concisely")
]

print("-----------Ask me anything (type 'exit' or '0' to quit)-----------")
while True:
    prompt = input("You : ")
    messages.append(HumanMessage(content=prompt))
    if prompt.lower() in ("exit", "0"):
        break
    # responses = model.invoke(prompt) # This would only save stuff in the message list but it won't provide context to the assistant
    responses = model.invoke(messages) # This would now provide context to the assistant but with whole previous convo attached to it i.e. short term memory
    messages.append(AIMessage(content=prompt))
    print("Bot :",responses.text)

print(messages)

