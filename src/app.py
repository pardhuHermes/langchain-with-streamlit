import streamlit as st
from my_agent import build_agent
import langchain 

def get_agent():
    return build_agent()

agent = get_agent()

st.title("LLM Chain with UI")
user_input = st.text_input(label = "CHATGPT-6-LUNA",placeholder = 'Ask anything...')

if st.button("",icon=':material/arrow_upward:', type="primary") and user_input.strip():
        with st.spinner('Thinking...'):
            result = agent.invoke(
            {"messages": [{"role": "user", "content": user_}]})
        reply = result["messages"][-1].content
        st.write(reply)

