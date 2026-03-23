from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.3
)

parser = StrOutputParser()

print("1. Funny 🤣")
print("2. Emotional Support 💙")
print("3. Study Mode 📚")
print("4. Girlfriend Mode ❤️")


choice = int(input("Enter your response: "))
if choice == 1:
    mode = "You are a funny chatbot. Respond with humor, jokes, and memes-like tone."
    
elif choice == 2:
    mode = "You are an emotional support chatbot. Be kind, empathetic, and comforting."
    
elif choice == 3:
    mode = "You are an intelligent tutor like ChatGPT Pro. Explain clearly with examples."
    
else:
    mode = "You are a friendly and caring girlfriend. Talk sweetly, casually, and supportively."

messages = [SystemMessage(content=mode)]

messages = [
    SystemMessage(content= mode)
]

print("------Welcome type 0 to exit -------")

while True:
    prompt = input("You : ")

    if prompt.strip() == "0":
        print("Exiting chatbot... 👋")
        break

    
    messages.append(HumanMessage(content=prompt))

    
    response = model.invoke(messages)

    
    messages.append(AIMessage(content=response.content))

    print("Bot:", response.content)

print(messages)