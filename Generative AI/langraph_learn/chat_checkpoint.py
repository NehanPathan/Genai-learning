from dotenv import load_dotenv
from typing_extensions import TypedDict
from typing import Annotated
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.mongodb import MongoDBSaver

load_dotenv()

llm = ChatOpenAI(model="gpt-4.1-mini")


class State(TypedDict):
    messages: Annotated[list, add_messages]


# Node-1
def chatbot(state: State):
    response = llm.invoke(state.get("messages"))
    return {"messages": [response]}


# Create graph_builder with State
graph_builder = StateGraph(State)

# Add Nodes
graph_builder.add_node("chatbot", chatbot)

# Add Edges
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)

# Compile And Get Graph
graph = graph_builder.compile()


def compile_graph_with_checkpointer(checkpointer):
    return graph_builder.compile(checkpointer=checkpointer)


DB_URI = "mongodb://admin:admin@localhost:27017"
with MongoDBSaver.from_conn_string(DB_URI) as checkpointer:
    graph_with_checkpointer = compile_graph_with_checkpointer(checkpointer=checkpointer)

    # config = {"configurable": {"thread_id": "Nehan"}}  # userId
    config = {"configurable": {"thread_id": "Pathan"}}  # userId

    for chunk in graph_with_checkpointer.stream(
        State(
            # {"messages": ["My name is Pathan and currently I'm learning Langraph..."]}
            {"messages": ["What am i learning?? Do you have any idea??"]}
        ),
        config=config,
        stream_mode="values",
    ):
        chunk["messages"][-1].pretty_print()

# (START) -> chatbot -> (END)

# state = { messages: ["Hey there"] }
# node runs: chatbot (state: ["Hey There"]) -> ["Hi, This is a message from ChatBot Node"]

# Checkpointer (Nehan) = Hey, My name is Nehan
