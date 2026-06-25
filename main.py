import json
from typing import TypedDict, List, Tuple
import questionary
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.prebuilt import Command

class GraphState(TypedDict, total=False):
    theme: str
    hook: str
    options: List[str]
    choice: str
    ending: str

def generate_hook_and_options(state: GraphState) -> Tuple[Command, GraphState]:
    theme = state.get("theme", "an adventure")
    prompt = (
        f"Generate a hook and three options for a text adventure about {theme}. "
        "Output JSON with keys 'hook' and 'options' (list of 3 strings)."
    )
    llm = ChatOpenAI()
    response = llm.invoke(prompt)
    try:
        data = json.loads(response.content)
        hook = data.get("hook", "You find yourself in a mysterious place.")
        options = data.get("options", ["Explore", "Run away", "Sit down"])
    except Exception:
        hook = "You find yourself in a mysterious place."
        options = ["Explore", "Run away", "Sit down"]
    state["hook"] = hook
    state["options"] = options
    payload = {"hook": hook, "options": options}
    return Command(resume=payload), state

def generate_ending(state: GraphState) -> GraphState:
    choice = state.get("choice")
    if not choice:
        ending = "You didn't make a choice."
    else:
        prompt = f"Write a short ending for the adventure where the user chose: {choice}."
        llm = ChatOpenAI()
        response = llm.invoke(prompt)
        ending = response.content.strip()
    state["ending"] = ending
    return state

def build_graph() -> StateGraph:
    graph = StateGraph(GraphState)
    graph.add_node("generate", generate_hook_and_options)
    graph.add_node("ending", generate_ending)
    graph.set_entry_point("generate")
    graph.add_edge("generate", "ending")
    graph.add_edge("ending", END)
    checkpoint = InMemorySaver()
    graph.add_persist_to_in_memory(checkpoint)
    return graph.compile()

def run_interactive():
    theme = "a mysterious forest"
    state: GraphState = {"theme": theme}
    thread_id = "interactive_adventure"
    app = build_graph()
    for chunk in app.stream(state, thread_id=thread_id):
        if chunk.type == "__interrupt__":
            payload = chunk.data
            hook = payload.get("hook", "")
            options = payload.get("options", [])
            print("\n" + hook + "\n")
            choice = questionary.select("Choose an option:", choices=options).ask()
            payload["choice"] = choice
            for subchunk in app.stream(Command(resume=payload), thread_id=thread_id):
                if subchunk.type == "text":
                    print(subchunk.content, end="", flush=True)
        elif chunk.type == "text":
            print(chunk.content, end="", flush=True)

if __name__ == "__main__":
    run_interactive()
