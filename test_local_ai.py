
from local_ai_engine import ask_memorymesh_ai

question = "What is Server A's current Python version?"

print("USER:", question)

answer = ask_memorymesh_ai(question)

print("\nMEMORYMESH AI:")
print(answer)
