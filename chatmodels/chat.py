from dotenv import load_dotenv
load_dotenv()

# from langchain.chat_models import init_chat_model
# model = init_chat_model("gemini-3.5-flash-lite", model_provider="google_genai")
# # print(model)

# responses = model.invoke("Explain how LangChain works in one sentence.")
# print(responses.text)

from langchain_google_genai import ChatGoogleGenerativeAI

# model = ChatGoogleGenerativeAI(model="gemini-4-hydrogen", max_output_tokens=100)
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", max_output_tokens=100)

responses = model.invoke("Tell me a dad joke.")
print(responses.text)
