# new_app.py — Enhanced Streamlit Chatbot (safe secrets, history, smooth streaming)
# ---------------------------------------------------------
# Works with: streamlit, python-dotenv, langchain, langchain-openai
# Keep your OPENAI_API_KEY in .env OR enter it in the sidebar.
# ---------------------------------------------------------

import os
import time
import streamlit as st
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser

# ---------- Bootstrapping ----------
load_dotenv()  # pick up .env if present

# Optional: LangSmith tracing (safe to leave even if unused)
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY", "")
os.environ["LANGCHAIN_TRACING_V2"] = os.getenv("LANGCHAIN_TRACING_V2", "false")
os.environ["LANGCHAIN_PROJECT"] = os.getenv("LANGCHAIN_PROJECT", "QA_Chatbot")

st.set_page_config(page_title="Enhanced Q&A ChatBot", page_icon="💬", layout="centered")
st.title("Enhanced Q&A ChatBot (OpenAI)")

# ---------- Sidebar Controls ----------
st.sidebar.title("Configurations")

# Convenience override: paste your key here for local testing
sidebar_key = st.sidebar.text_input("OpenAI API Key (optional override)", type="password")

# Offer a few common models; you can add or type a custom one
model_preset = st.sidebar.selectbox(
    "OpenAI model",
    ["gpt-4o", "gpt-4o-mini", "gpt-4.1", "gpt-4.1-mini"],
    index=0,
)
custom_model = st.sidebar.text_input("Or type a custom model name (optional)")
model_name = custom_model.strip() or model_preset

temperature = st.sidebar.slider("Temperature", 0.0, 1.0, 0.7)
max_tokens = st.sidebar.slider("Max tokens", 64, 4096, 512)
stream_output = st.sidebar.checkbox("Stream response", value=True)
concise_mode = st.sidebar.checkbox("Concise answers (4–6 sentences)", value=False)

with st.sidebar.expander("Advanced (System Prompt)"):
    default_system = (
        "You are a helpful assistant. Answer concisely (4–6 sentences) with high accuracy."
        if concise_mode
        else "You are a helpful assistant. Please respond to user queries with the highest level of accuracy and thoroughness."
    )
    # Keep a stable default unless user edits
    system_text = st.text_area("System prompt", value=default_system, height=120)
    cols = st.columns(2)
    with cols[0]:
        if st.button("Reset to default"):
            st.session_state._reset_system = True
            st.experimental_rerun()
    with cols[1]:
        clear_clicked = st.button("Clear chat")

if st.session_state.get("_reset_system"):
    st.session_state._reset_system = False
    system_text = default_system

# ---------- API Key Resolution (SAFE) ----------
def get_secret_safe(name: str) -> str | None:
    """Access st.secrets without crashing if secrets.toml is missing."""
    try:
        return st.secrets[name]  # type: ignore[index]
    except Exception:
        return None

def resolve_api_key() -> str | None:
    """
    Priority:
    1) Sidebar override (manual)
    2) Environment / .env
    3) st.secrets (only if present; handled safely)
    """
    if sidebar_key and sidebar_key.strip():
        return sidebar_key.strip()
    env_key = os.getenv("OPENAI_API_KEY")
    if env_key:
        return env_key
    return get_secret_safe("OPENAI_API_KEY")

api_key = resolve_api_key()

if clear_clicked:
    st.session_state.history = []
    st.experimental_rerun()

# ---------- Session State (chat history) ----------
if "history" not in st.session_state:
    st.session_state.history = []  # list[dict]: {"role": "user"/"assistant", "content": str}

def render_history():
    for msg in st.session_state.history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

render_history()

# ---------- Prompt & Chain ----------
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_text),
        MessagesPlaceholder(variable_name="history"),
        ("user", "{question}"),
    ]
)

def build_chain(_api_key: str, _model: str, _temp: float, _max_tokens: int):
    llm = ChatOpenAI(
        model=_model,
        api_key=_api_key,
        temperature=_temp,
        max_tokens=_max_tokens,
        timeout=40,  # seconds
    )
    # Chain: prompt -> LLM -> plain string
    return prompt | llm | StrOutputParser()

# ---------- Helper to adapt history ----------
def langchain_ready_history():
    # MessagesPlaceholder accepts a list of {role, content} dicts
    return st.session_state.history

# ---------- UI: chat input ----------
st.write("Ask anything below. Your conversation stays on this page until you refresh.")
user_input = st.chat_input("Type your message…")

if user_input:
    # Show user bubble immediately
    st.session_state.history.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Guard against missing key
    if not api_key:
        with st.chat_message("assistant"):
            st.warning(
                "No API key found. Add it in the sidebar or set `OPENAI_API_KEY` in your environment (e.g., a `.env` file)."
            )
    else:
        chain = build_chain(api_key, model_name, temperature, max_tokens)

        try:
            with st.chat_message("assistant"):
                start = time.time()
                if stream_output:
                    # Stream tokens into one live container
                    holder = st.empty()
                    chunks: list[str] = []
                    for piece in chain.stream({"question": user_input, "history": langchain_ready_history()}):
                        chunks.append(piece)
                        holder.markdown("".join(chunks))
                    answer = "".join(chunks)
                else:
                    answer = chain.invoke({"question": user_input, "history": langchain_ready_history()})
                    st.markdown(answer)

                st.session_state.history.append({"role": "assistant", "content": answer})
                elapsed = time.time() - start
                if not concise_mode:
                    st.caption(f"Responded in {elapsed:.1f}s")

        except Exception as e:
            # Friendly error with quick tips
            st.error(f"Oops — {type(e).__name__}: {e}")
            with st.expander("Common fixes"):
                st.markdown(
                    "- Verify your **OpenAI API key** and org/project access.\n"
                    "- Try a **different model** available to your account.\n"
                    "- Increase **Max tokens** if replies truncate.\n"
                    "- Update `langchain`, `langchain-openai`, `openai`, and `streamlit` to recent versions."
                )