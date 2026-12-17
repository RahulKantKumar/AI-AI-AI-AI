from dotenv import load_dotenv
load_dotenv()

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

llm = HuggingFaceEndpoint(
    repo_id="deepseek-ai/DeepSeek-V4.1-Flash-1017"
)

model = ChatHuggingFace(llm=llm)

response = model.invoke("Who are you?")
print(response.text)

# import os
# from dotenv import load_dotenv
# from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

# load_dotenv()

# token = os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN", "").strip()
# print("Token starts with hf_:", token.startswith("hf_"), "Length:", len(token))

# llm = HuggingFaceEndpoint(
#     repo_id="deepseek-ai/DeepSeek-V4.1-Flash-1017",
#     huggingfacehub_api_token=token,
# )

# model = ChatHuggingFace(llm=llm)
# response = model.invoke("Who are you?")
# print(response.content)