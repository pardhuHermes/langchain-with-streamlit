import streamlit as st
from my_agent import build_agent


@st.cache_resource
def get_agent():
    return build_agent()


agent = get_agent()

user_text = st.text_input("Prompt", value="Check status for order ")

if st.button("Run") and user_text.strip():
    with st.spinner("Thinking..."):
        result = agent.invoke(
            {"messages": [{"role": "user", "content": user_text}]}
        )
    reply = result["messages"][-1].content
    st.write(reply)
