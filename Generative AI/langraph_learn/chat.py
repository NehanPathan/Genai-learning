from dotenv import load_dotenv
from typing_extensions import TypedDict
from typing import Annotated
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(model="gpt-4.1-mini")


class State(TypedDict):
    messages: Annotated[list, add_messages]


# Node-1
def chatbot(state: State):
    response = llm.invoke(state.get("messages"))
    return {"messages": [response]}


# Node-2
def sampleNode(state: State):
    print("\n\nInside sampleNode Node", state)
    return {"messages": ["Sample Node Appended"]}


# Create graph_builder with State
graph_builder = StateGraph(State)

# Add Nodes
graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("sampleNode", sampleNode)

# Add Edges
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", "sampleNode")
graph_builder.add_edge("sampleNode", END)

# Compile And Get Graph
graph = graph_builder.compile()

updated_state = graph.invoke(State({"messages": ["Hi, my name is Nehan Pathan..."]}))

print("\n\nupdated_state ", updated_state)
