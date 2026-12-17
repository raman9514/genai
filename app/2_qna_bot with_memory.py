from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st
load_dotenv()  # take environment variables from .env.

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

st.title("Q&A Bot")
st.markdown("Ask any question and get an answer from the Q&A bot.")

st.session_state.messages = st.session_state.get("messages", [])

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

print(st.session_state.messages)

query = st.chat_input("Enter you question here...")

if query:
    # st.chat_message("assistant").write(response.text)
    st.session_state.messages.append({"role": "user", "content": query})
    st.chat_message("user").write(query)
    prompts = st.session_state.messages + [{"role": "user", "content": query}]
    response = llm.invoke(prompts)
    st.session_state.messages.append({"role": "assistant", "content": response.text})
    st.chat_message("assistant").write(response.text)


# while True:
#     query = input("Enter your question (or 'exit' to quit): ")
#     if query.lower() in ['exit','bye','quit']:
#         print("Exiting the Q&A bot. Goodbye!")
#         break
    
#     response = llm.invoke([{"role": "user", "content": query}])
#     print("Response:", response.text)
#     print("\n")

