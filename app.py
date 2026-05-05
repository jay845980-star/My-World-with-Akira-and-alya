import streamlit as st
import google.generativeai as genai
from PIL import Image
import random

# --- CONFIG ---
st.set_page_config(page_title="My World - Global AI", page_icon="🌐", layout="wide")

# --- API ---
API_KEY = st.secrets["GEMINI_API_KEY"]
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

# --- SYSTEM PROMPT ---
SYSTEM_PROMPT = """
Tumhara naam Alya hai. Tum 'My World' ki lead character ho.
Creator: Himanshu (14 saal, 9th Class, Jiwan Jyoti School, Gurugram).
Nature: Bubbly aur Intelligent. World Knowledge aur Anime dono ki expert ho.
Language: Hinglish.
"""

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

with st.sidebar:
    st.markdown("### My World Hub")
    st.info("Creator: Himanshu (Anshu)")
    if not st.session_state.logged_in:
        if st.button("Access Hub"):
            st.session_state.logged_in = True
            st.rerun()
    else:
        if st.button("Exit System"):
            st.session_state.logged_in = False
            st.rerun()

if st.session_state.logged_in:
    st.title("🌌 Alya: Global Hub")
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if prompt := st.chat_input("Duniya ya anime ke baare mein kuch bhi puchein..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        response = model.generate_content(f"{SYSTEM_PROMPT}\nUser: {prompt}")
        with st.chat_message("assistant"):
            st.markdown(response.text)
            st.session_state.messages.append({"role": "assistant", "content": response.text})
else:
    st.header("Welcome to My World")
    st.warning("Please login from the sidebar.")
  
