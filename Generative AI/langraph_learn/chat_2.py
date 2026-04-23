from dotenv import load_dotenv
from typing_extensions import TypedDict
from typing import Optional, Literal
from langgraph.graph import StateGraph, START, END
from openai import OpenAI
import json


load_dotenv()

client = OpenAI()


class State(TypedDict):
    user_query: str
    llm_output: Optional[str]
    is_good: Optional[bool]


def chatbot(state: State):
    print("chatbot Node", state)
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": state.get("user_query")}],
    )
    state["llm_output"] = response.choices[0].message.content
    return state


def evaluate_response(state: State) -> Literal["chatbot_ThinkBig", "endNode"]:
    print("evaluate_response Node", state)
    quality_check_response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": "Return a JSON object with a single key 'result' whose value is true or false.",
            },
            {"role": "user", "content": state.get("llm_output")},
        ],
        response_format={"type": "json_object"},
    )

    result_json = json.loads(quality_check_response.choices[0].message.content)
    print(result_json)
    state["is_good"] = bool(result_json["result"])

    if state["is_good"]:
        return "endNode"
    return "chatbot_ThinkBig"


def chatbot_ThinkBig(state: State):
    print("chatbot_ThinkBig Node", state)
    response = client.chat.completions.create(
        model="gpt-4.1",  # Use higher model
        messages=[{"role": "user", "content": state.get("user_query")}],
    )
    state["llm_output"] = response.choices[0].message.content
    return state


def endNode(state: State):
    print("endNode Node", state)
    return state


graph_builder = StateGraph(State)

graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("chatbot_ThinkBig", chatbot_ThinkBig)
graph_builder.add_node("endNode", endNode)

graph_builder.add_edge(START, "chatbot")
graph_builder.add_conditional_edges("chatbot", evaluate_response)

graph_builder.add_edge("chatbot_ThinkBig", "endNode")
graph_builder.add_edge("endNode", END)


graph = graph_builder.compile()

updated_response = graph.invoke(State({"user_query": "What is 2 + 2?"}))

print(updated_response)
