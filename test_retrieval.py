
from retrieval_engine import answer_question

questions = [
    "What is Server A's current Python version?",
    "What was Server A's previous Python version?",
    "What operating system does Server A use?"
]

for question in questions:
    print("\nQuestion:", question)
    print("MemoryMesh:", answer_question(question))
