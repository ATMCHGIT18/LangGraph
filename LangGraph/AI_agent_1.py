from typing import TypedDict,List
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph,START,END
from dotenv import load_dotenv

load_dotenv()

class AgentState(TypedDict):
    messages: List[HumanMessage]

llm = ChatOpenAI(model="gpt-4o-mini")

def process(state:AgentState) -> AgentState:
    response = llm.invoke(state['messages'])
    print(f"\n AI response is: {response.content}")
    return state

## Our graph

graph = StateGraph(AgentState)
graph.add_node("process",process)
graph.add_edge(START,"process")
graph.add_edge("process",END)

app = graph.compile()

# run the code
user_input = input("User input: ")

while user_input != "exit":
    app.invoke({"messages":[HumanMessage(content=user_input)]})
    user_input = input("User Input: ")