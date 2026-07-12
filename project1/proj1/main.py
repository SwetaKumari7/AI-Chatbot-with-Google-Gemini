# def main():
#     print("Hello from proj1!")


# if __name__ == "__main__":
#     main()
# from langchain_core.messages import HumanMessage
# from langchain_openai import ChatOpenAI 
# # from langchain_core.chains import tool
# from langgraph.prebuilt import create_react_agent
# from dotenv import load_dotenv


# load_dotenv()

# def main():
#     # Create a ChatOpenAI instance with the desired model and temperature
#     model = ChatOpenAI(temperature=0)
#     tools = []
#     agent_executor = create_react_agent(model,tools)
#     print("welcome to the agent executor.type 'quit' to exit.")
#     print("you can ask me to perform calculations, search for information, or any other task you have in mind.")
#     while True:
#         user_input = input("\nYou: ").strip()
#         if user_input == "quit":
            
#             break
#         print("\nAssistant: ", end="")
#         for chunk in agent_executor.stream({"messages": [HumanMessage(content=user_input)]}):
#             if "agent" in chunk and "message" in chunk["agent"]:
#                 for message in chunk["agent"]["message"]:
#                     print(message.content, end="")
#         print()  # Print a newline after the assistant's response
        
# if __name__ == "__main__":
#     main()
from dotenv import load_dotenv
from google import genai
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

print("=" * 50)
print("Gemini AI Chatbot")
print("Type 'quit' to exit")
print("=" * 50)

while True:
    user_input = input("\nYou: ").strip()

    if user_input.lower() in ["quit", "exit"]:
        print("Goodbye!")
        break

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=user_input,
        )

        print("\nGemini:", response.text)

    except Exception as e:
        print("\nError:", e)
    
    
    
    
    #to run the code, open a terminal and navigate to the directory where the main.py file is located. Then, run the following command:
    # cd .\proj1
   # dir
#    If dir shows:
# main.py
# pyproject.toml
# .venv
# uv.lock
# then run:
# uv run python main.py

