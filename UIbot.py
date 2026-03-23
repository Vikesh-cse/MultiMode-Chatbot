import streamlit as st
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()


model = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.3
)


st.set_page_config(page_title="AI Chat", page_icon="🤖", layout="wide")


st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #1f1c2c, #928dab);
}

.chat-container {
    border-radius: 15px;
    padding: 10px;
}

.user-msg {
    background: #4CAF50;
    color: white;
    padding: 10px;
    border-radius: 10px;
    margin: 5px 0;
    text-align: right;
}

.bot-msg {
    background: #2c2c2c;
    color: white;
    padding: 10px;
    border-radius: 10px;
    margin: 5px 0;
    text-align: left;
}

.title {
    text-align: center;
    font-size: 40px;
    font-weight: bold;
    color: white;
}

</style>
""", unsafe_allow_html=True)


st.markdown('<div class="title">🤖 Smart Multi-Mode Chatbot</div>', unsafe_allow_html=True)


with st.sidebar:
    st.header("⚙️ Settings")

    mode_option = st.radio(
        "Choose Mode",
        ["Funny 🤣", "Emotional Support 💙", "Study Mode 📚", "Girlfriend Mode ❤️"]
    )

    if st.button("🧹 Clear Chat"):
        st.session_state.messages = []


if mode_option == "Funny 🤣":
    mode = "You are a funny chatbot. Respond with humor, jokes, and memes-like tone."

elif mode_option == "Emotional Support 💙":
    mode = "You are an emotional support chatbot. Be kind, empathetic, and comforting."

elif mode_option == "Study Mode 📚":
    mode = "You are an intelligent tutor like ChatGPT Pro. Explain clearly with examples."

else:
    mode = "You are a friendly and caring girlfriend. Talk sweetly, casually, and supportively."


if "messages" not in st.session_state or len(st.session_state.messages) == 0:
    st.session_state.messages = [SystemMessage(content=mode)]
chat_container = st.container()

with chat_container:
    for msg in st.session_state.messages:
        if isinstance(msg, HumanMessage):
            st.markdown(f'<div class="user-msg">{msg.content}</div>', unsafe_allow_html=True)
        elif isinstance(msg, AIMessage):
            st.markdown(f'<div class="bot-msg">{msg.content}</div>', unsafe_allow_html=True)


user_input = st.chat_input("💬 Type your message... (0 to exit)")

if user_input:
    if user_input.strip() == "0":
        st.warning("Exiting chatbot... 👋")
    else:
        
        st.session_state.messages.append(HumanMessage(content=user_input))

       
        st.markdown(f'<div class="user-msg">{user_input}</div>', unsafe_allow_html=True)

        with st.spinner("Thinking... 🤔"):
            response = model.invoke(st.session_state.messages)

        
        st.session_state.messages.append(AIMessage(content=response.content))

        
        st.markdown(f'<div class="bot-msg">{response.content}</div>', unsafe_allow_html=True)