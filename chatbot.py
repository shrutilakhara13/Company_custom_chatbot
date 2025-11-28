from dotenv import load_dotenv
import os
from groq import Groq

# Load API key
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

# Initialize Groq client
client = Groq(api_key=api_key)

# Load company info
with open("company_info.txt", "r", encoding="utf-8") as file:
    company_knowledge = file.read()

def ask_groq_stream(question, context):
    prompt = f"""
You are a helpful company assistant that must only answer using the information provided below.
If you do not find the answer in the context, say exactly:
"I don’t have that information in the company records."

Company Context:
{context}

Question: {question}
Answer:
"""

    completion = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": "You are a company information assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
        max_completion_tokens=400,
        top_p=1,
        reasoning_effort="medium",
        stream=True
    )

    print("Bot: ", end="", flush=True)
    full_response = ""
    for chunk in completion:
        content = chunk.choices[0].delta.content or ""
        print(content, end="", flush=True)
        full_response += content
    print()
    return full_response

def chat():
    print("Welcome to the Company Chatbot! Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ").strip().lower()

        # ✅ Check exit BEFORE sending to model
        if user_input in ["exit", "quit", "bye"]:
            print("Goodbye! 👋")
            break

        # If input is empty, skip iteration
        if not user_input:
            continue

        ask_groq_stream(user_input, company_knowledge)
        print()

if __name__ == "__main__":
    chat()
