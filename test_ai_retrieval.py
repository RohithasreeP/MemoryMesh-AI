
from retrieval_engine import answer_question

questions = [
    "What is Server A's current Python version?",
    "Tell me the previous Python version of Server A",
    "Which operating system is installed on Server A?",
    "What Windows system does Server A use?"
]

print("\nMEMORYMESH INTELLIGENT QUESTION ANSWERING")
print("------------------------------------------")

for question in questions:

    print("\nUser:", question)

    answer = answer_question(question)

    print("MemoryMesh:", answer)
