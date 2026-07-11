from groq import Groq
import os
from dotenv import load_dotenv
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))



print("Chatbot (Groq): type 'quit' or 'exit' to stop \n")

while True :
    user_input = input("you : ")
    if user_input.lower in ["quit", "exit"]:
        print("Chatbot: Goodbye!")
        break


    print("Chatbot: ",end="",flush=True)
    

    stream = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role":"system","content":"you are a helpful chatbot."},
            {"role":"user","content": user_input}

        ],
        stream=True #enable streaming
    )

    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)

        






