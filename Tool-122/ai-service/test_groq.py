from services.groq_client import ask_groq

response = ask_groq("Explain internal audit in simple words")

print(response)