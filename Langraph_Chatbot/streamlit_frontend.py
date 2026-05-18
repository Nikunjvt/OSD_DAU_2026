import streamlit as st
from langgraph_backend import chatbot
from langchain_core.messages import HumanMessage

# st.session_state -> is a type of dictionary that does not get reboot even after one complete execution
# instead of using "message_history" as an array of string to store conversation history of chatbot, st.session_state is used
CONFIG = {'configurable': {'thread_id': 'thread-1'}} #since checkpointer is used thread id is also needed to load that specific thread/chat

if 'message_history' not in st.session_state:
    st.session_state['message_history'] = [] #creation of "st.session_state" dictionary

# loading the conversation history with specific role before responding to user input
for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.text(message['content'])

#{'role': 'user', 'content': 'Hi'}
#{'role': 'assistant', 'content': 'Hello'}  

user_input = st.chat_input('Type here')

if user_input:

    # first add the message to message_history
    st.session_state['message_history'].append({'role': 'user', 'content': user_input})
    with st.chat_message('user'):
        st.text(user_input)

    #calling LLM now after user has given input and stored in st.session_state dictionary with CONFIG

    response = chatbot.invoke({'messages': [HumanMessage(content=user_input)]}, config=CONFIG)
    
    ai_message = response['messages'][-1].content #from whole system messgae only fetch AI message resposne
    # first add the message to message_history
    st.session_state['message_history'].append({'role': 'assistant', 'content': ai_message})
    with st.chat_message('assistant'):
        st.text(ai_message)