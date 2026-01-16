from langgraph.graph import StateGraph
from groq import Groq
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Read API key safely
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

client = Groq(api_key=GROQ_API_KEY)


def log_interaction_tool(data):
    return {"status": "Logged", "data": data}

def edit_interaction_tool(data):
    return {"status": "Edited", "data": data}

def sentiment_tool(text):
    res = client.chat.completions.create(
        model="gemma2-9b-it",
        messages=[{"role": "user", "content": f"Find sentiment: {text}"}]
    )
    return res.choices[0].message.content

def summary_tool(text):
    res = client.chat.completions.create(
        model="gemma2-9b-it",
        messages=[{"role": "user", "content": f"Summarize: {text}"}]
    )
    return res.choices[0].message.content

def followup_tool(text):
    res = client.chat.completions.create(
        model="gemma2-9b-it",
        messages=[{"role": "user", "content": "Suggest follow up"}]
    )
    return res.choices[0].message.content


graph = StateGraph(dict)
graph.add_node("log", log_interaction_tool)
graph.add_node("edit", edit_interaction_tool)
graph.add_node("sentiment", sentiment_tool)
graph.add_node("summary", summary_tool)
graph.add_node("followup", followup_tool)

graph.set_entry_point("log")
agent = graph.compile()
