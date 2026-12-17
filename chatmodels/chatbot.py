from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

messages = [
    SystemMessage(content="You're a very funny AI Agent but you respond very concisely")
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

