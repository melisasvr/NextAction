"""
chain.py – LangChain prompt chain using Groq (LLaMA 3.3) with LangSmith tracing.
"""

import os
import json
import re
from dotenv import load_dotenv

load_dotenv()

# ── LangSmith tracing ─────────────────────────────────────────────────────────
os.environ.setdefault("LANGCHAIN_TRACING_V2", "true")
os.environ.setdefault("LANGCHAIN_PROJECT", os.getenv("LANGSMITH_PROJECT", "nextaction"))
if os.getenv("LANGSMITH_API_KEY") and not os.getenv("LANGCHAIN_API_KEY"):
    os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGSMITH_API_KEY")

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda, RunnablePassthrough
from langchain_core.messages import HumanMessage, AIMessage

import streamlit as st

# ── LLM factory ───────────────────────────────────────────────────────────────
def _get_llm() -> ChatGroq:
    api_key = os.getenv("GROQ_API_KEY", "")
    if not api_key:
        raise ValueError("GROQ_API_KEY not found in .env file.")
    return ChatGroq(
        model="llama-3.3-70b-versatile",   # ✅ current active Groq model
        temperature=0.7,
        groq_api_key=api_key,
        max_tokens=512,
    )

# ── System prompt ─────────────────────────────────────────────────────────────
SYSTEM_PROMPT = """You are NextAction, a calm and empowering productivity coach.
Your sole job is to give the user ONE crystal-clear next action — nothing more.

Rules:
1. The action must be specific, time-boxed, and immediately doable.
2. It must match the user's available time, energy level, and category.
3. Never give a list. Never overwhelm. One step only.
4. Speak warmly but concisely. No fluff, no preamble.
5. Always respond in valid JSON with exactly two keys: "action" and "why".
   - "action": The one next step (1-2 sentences max).
   - "why":    A brief, encouraging explanation (2-3 sentences, science-backed when possible).

User context: {context}

Respond ONLY with valid JSON. Example:
{{"action": "Today, spend 10 minutes writing down the three most important tasks for this week.", "why": "Externalising tasks reduces cognitive load. Starting with just 10 minutes lowers the activation energy needed to begin, making it far more likely you actually do it."}}"""

HUMAN_TEMPLATE = "{user_input}"

# ── Chat history stored in Streamlit session state ────────────────────────────
def _get_history() -> list:
    if "lc_history" not in st.session_state:
        st.session_state.lc_history = []
    return st.session_state.lc_history

def _append_to_history(user_input: str, ai_output: str):
    history = _get_history()
    history.append(HumanMessage(content=user_input))
    history.append(AIMessage(content=ai_output))
    if len(history) > 12:
        st.session_state.lc_history = history[-12:]

# ── Chain ─────────────────────────────────────────────────────────────────────
def get_next_action_chain():
    llm = _get_llm()

    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", HUMAN_TEMPLATE),
    ])

    def load_history(inputs: dict) -> dict:
        return {**inputs, "chat_history": _get_history()}

    def save_and_parse(x: dict) -> dict:
        raw = x["raw"]
        _append_to_history(x["user_input"], raw)
        return _parse_json_output(raw)

    chain = (
        RunnableLambda(load_history)
        | RunnablePassthrough.assign(raw=prompt | llm | StrOutputParser())
        | RunnableLambda(save_and_parse)
    )
    return chain

# ── JSON parser ───────────────────────────────────────────────────────────────
def _parse_json_output(raw: str) -> dict:
    clean = re.sub(r"```(?:json)?", "", raw).strip().strip("`").strip()
    try:
        data = json.loads(clean)
        return {
            "action": data.get("action", clean),
            "why": data.get("why", ""),
        }
    except json.JSONDecodeError:
        return {"action": clean, "why": ""}

# ── Research queries ──────────────────────────────────────────────────────────
def get_research_queries(user_input: str, category: str) -> list:
    try:
        llm = _get_llm()
        prompt_text = (
            f"Someone is stuck with: '{user_input}' (category: {category}). "
            f"Generate exactly 3 short, practical Google search queries to help them. "
            f"Return ONLY a JSON array of 3 strings. No explanation, no markdown."
        )
        result = llm.invoke(prompt_text)
        raw = result.content if hasattr(result, "content") else str(result)
        clean = re.sub(r"```(?:json)?", "", raw).strip().strip("`").strip()
        queries = json.loads(clean)
        if isinstance(queries, list) and queries:
            return [str(q) for q in queries[:3]]
    except Exception:
        pass
    return [
        f"how to start {category.lower()} when feeling stuck",
        f"best {category.lower()} tips for beginners",
        f"{category.lower()} motivation strategies that work",
    ]