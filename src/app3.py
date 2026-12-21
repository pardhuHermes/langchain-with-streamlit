from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
import streamlit as st
import os
from dotenv import load_dotenv
load_dotenv()
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY")


user_text = st.text_input('Ask anything...get AI response',placeholder = 'Ask...')

prompt_temp = ChatPromptTemplate.from_messages([
    ('system','you are a coding expert'),
    ('human',"{user_text}")
])

llm = ChatOpenAI(
    model='gpt-6-luna',
    streaming = True)

parser = StrOutputParser()

chain = prompt_temp | llm | parser

if st.button('',icon=':material/arrow_upward:'):
    with st.spinner('Thinking...'):
        response = chain.stream({user_text})
        st.write_stream(response)
