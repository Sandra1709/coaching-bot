"""Chat screen. Run with: streamlit run app.py"""
import os

import streamlit as st

from bot import build_bot
from search import load_chunks

st.set_page_config(page_title="Coaching centre help bot")
st.title("Coaching centre help bot")
st.caption("Demo with a fictional brochure. Ask about courses, fees or timings.")


def setting(name, default=""):
    try:
        return st.secrets[name]
    except (KeyError, FileNotFoundError):
        return os.getenv(name, default)


@st.cache_resource
def get_bot(api_key, model):
    return build_bot(load_chunks("data/brochure.pdf"), api_key, model)


api_key = setting("GEMINI_API_KEY")
if not api_key:
    st.error("Add GEMINI_API_KEY to .streamlit/secrets.toml (see README).")
    st.stop()

bot = get_bot(api_key, setting("GEMINI_MODEL", "gemini-3.8-flash"))
history = st.session_state.setdefault("history", [])

for role, text in history:
    st.chat_message(role).write(text)

question = st.chat_input("Type your question", max_chars=300)
if question:
    st.chat_message("user").write(question)
    try:
        result = bot.invoke({"question": question})
        reply = result["answer"]
        if result["pages"]:
            reply += "\n\nSource: page " + ", ".join(map(str, result["pages"]))
    except Exception as error:  # rate limit, wrong key, no network
        print(error)
        reply = "The AI service is not responding. Please try again in a minute."
    st.chat_message("assistant").write(reply)
    history += [("user", question), ("assistant", reply)]
