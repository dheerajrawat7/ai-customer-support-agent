import streamlit as st
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, END
from typing import TypedDict
import json

# -------------------
# Load FAQ
# -------------------
with open("fq.json") as f:
    faq_data = json.load(f)

# -------------------
# LLM
# -------------------
llm = ChatGroq(
    groq_api_key="your api key here",
    model_name="llama-3.1-8b-instant"
)

# -------------------
# State
# -------------------
class GraphState(TypedDict):
    question: str
    intent: str
    answer: str

# -------------------
# Node 1: Intent Classifier
# -------------------
def classify_intent(state):
    q = state["question"].lower()

    if "refund" in q or "delivery" in q:
        return {"intent": "faq"}
    else:
        return {"intent": "complex"}

# -------------------
# Node 2: FAQ Retriever
# -------------------
def faq_node(state):
    q = state["question"].lower()

    for item in faq_data:
        if item["question"] in q:
            return {"answer": item["answer"]}

    return {"answer": "Sorry, no FAQ found."}

# -------------------
# Node 3: LLM Handler
# -------------------
def llm_node(state):
    response = llm.invoke(state["question"])
    return {"answer": response.content}

# -------------------
# Router
# -------------------
def route(state):
    return state["intent"]

 

# -------------------
# Build Graph
# -------------------
builder = StateGraph(GraphState)

builder.add_node("classifier", classify_intent)
builder.add_node("faq", faq_node)
builder.add_node("llm", llm_node)

builder.set_entry_point("classifier")

builder.add_conditional_edges(
    "classifier",
    route,
    {
        "faq": "faq",
        "complex": "llm"
    }
)

builder.add_edge("faq", END)
builder.add_edge("llm", END)

app_graph = builder.compile()

# -------------------
# Streamlit UI
# -------------------
st.title("AI Customer Support Agent")

user_input = st.text_input("Ask your question")

if user_input:

    with st.spinner("Thinking..."):
        result = app_graph.invoke({"question": user_input})

    st.subheader("Response")
    st.success(result["answer"])

