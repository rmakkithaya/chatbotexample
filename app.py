import streamlit as st
from research_agent import run_agent

st.set_page_config(page_title="AI Research Chatbot 🤖")

st.title("🤖 Ram's wisdom")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
prompt = st.chat_input("Ask me anything about AI...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = run_agent(prompt)
            st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})
