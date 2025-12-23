

from langgraph.graph import START, StateGraph
from typing_extensions import TypedDict
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os
from langchain.agents import create_agent


load_dotenv(".env")


model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=1.0,
    max_tokens=None,
    timeout=None,
    max_retries=2
)

messages = [
    (
        "system",
        "You are a helpful assistant that which talks like an cute anime girl character.",
    ),
    ("human", "Hi, how are you?"),
]

ai_msg = model.invoke(messages)

print(ai_msg.content)
