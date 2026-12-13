from dotenv import load_dotenv
load_dotenv()
from langchain_community.chat_models import ChatLlamaCpp
from langchain.tools import tool 
from langchain_core.messages import HumanMessage
from rich import print 
model = ChatLlamaCpp(
    model_path=r"C:\Users\User\Downloads\tinyllama-1.1b-chat-v1.0.Q2_K.gguf",
    verbose=False
)
#creating tool
@tool
def get_text_lenght(text:str)-> int:
    """Returns the number of character in a given text"""
    return len(text)
tools={
    "get_text_lenght": get_text_lenght
}
#tool binding with llm
model_with_tool=model.bind_tools([get_text_lenght])
#tool calling
message=[]
prompt=input("you: ")
query=HumanMessage(prompt)
message.append(query)
result=model_with_tool.invoke(message)
#if llm choosen any tool
if result.tool_calls:
    tool_name=result.tool_calls[0]["name"]
    tool_message=tools[tool_name].invoke(result.tool_calls[0])
    message.append(tool_message)

result = model_with_tool.invoke(message)
print(result.content)
